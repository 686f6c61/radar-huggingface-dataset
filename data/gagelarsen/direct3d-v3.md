# gagelarsen/Direct3D-V3

## Resumen

Direct3D-V3 es un modelo de difusion para generacion de mallas 3D a partir de una imagen de referencia, desarrollado por investigadores de la Nanjing University, DreamTech, The University of Hong Kong y la University of Oxford, y presentado en ACM Transactions on Graphics (SIGGRAPH Asia 2026). Su propuesta central es prescindir del cuello de botella VAE que caracteriza a los pipelines de difusion latente: en lugar de comprimir la geometria a un espacio latente, el modelo difunde directamente sobre rejillas de vóxeles SDF (campos de distancia con signo) en el dominio nativo.

El sistema funciona como una cascada de tres denoisers basados en transformers (512, 1024 y 1536 de resolucion), condicionados por caracteristicas extraidas de cuatro capas de un codificador DINOv3. La generacion de la malla gruesa inicial delega en VecShape, un generador de malla coarse del mismo equipo, tras lo cual Direct3D-V3 refina la geometria hasta obtener detalle de superficie fino. El repositorio ocupa 15,3 GB e incluye los pesos en safetensors de las tres etapas de la cascada.

Es relevante ahora porque elimina la perdida de detalle asociada a la compresion latente en la generacion image-to-3D, y porque el equipo ha publicado el codigo de inferencia junto con los pesos bajo licencia MIT. La version liberada genera mallas con detalle superficial sustancialmente mas fino que la evaluada en el paper, segun indica la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformers sin espacio latente, operando sobre vóxeles SDF nativos; cascada de tres denoisers (512, 1024, 1536) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo image-to-3D, no textual) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF ni cuantizadas documentadas) |
| Idiomas soportados | no disponible (modelo multimodal imagen-a-malla; no procesa lenguaje de forma generativa) |
| Licencia | MIT |
| Formato de pesos | safetensors (estructura por etapas: `shape_transformers_512/`, `shape_transformers_1024/`, `shape_transformers_1536/`) |

## Arquitectura y entrenamiento

Direct3D-V3 es un diffusion transformer que modela directamente rejillas de vóxeles SDF, evitando el autoencoder variational que en los pipelines de difusion latente introduce perdida de informacion geometrica. La generacion se organiza en cascada: la etapa de 512 refina una malla gruesa producida por VecShape, la etapa de 1024 aumenta la resolucion y una etapa opcional de 1536 anade detalle adicional. Cada denoiser se carga con su propia configuracion de arquitectura y muestreo desde su subdirectorio correspondiente.

El condicionamiento por imagen combina caracteristicas de cuatro capas del codificador DINOv3, lo que segun el equipo mejora la fidelidad geometrica respecto a versiones anteriores. El entrenamiento emplea el optimizador Muon, que segun la model card acelero la convergencia y mejoro la calidad de las mallas generadas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables en un modelo generativo 3D de este tipo). El codigo de entrenamiento aun no se ha liberado.

## Capacidades

- Generacion de mallas 3D de alta fidelidad a partir de una unica imagen de referencia (image-to-3D).
- Refinamiento de mallas propias: acepta un OBJ, GLB o PLY alineado mediante `--coarse-mesh`, saltandose VecShape y el preprocesado con Qwen.
- Cascada de resolucion configurable: 1024 por defecto (etapas 512 y 1024) o 1536 para anadir la etapa final de detalle.
- Generacion diversa: al ser un modelo de difusion, produce multiples mallas plausibles para una misma entrada.
- Condicionamiento geometrico enriquecido: funciona mejor con mapas de normales de superficie o renders de arcilla blanca, que aportan senales de geometria fina (surcos, bordes afilados, estructuras delgadas).
- Preprocesado integrado: la model card documenta el uso de Qwen-Image-2.1-Turbo para eliminacion de textura y de Lotus-2 como alternativa para prediccion de mapas de normales.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual-geometrico.

## Casos de uso

- Prototipado de assets para videojuegos: a partir de un concept art o render de referencia se genera una malla con detalle de superficie suficiente para evaluar silueta y volumen antes de la produccion final, usando la cascada de 1536 para capturar surcos y bordes finos.
- Refinamiento de mallas existentes en pipelines de arte: pasando un OBJ o GLB alineado con `--coarse-mesh`, el modelo mejora el detalle de un modelo bloqueado sin rehacer el trabajo de modelado previo.
- Generacion de assets para impresion 3D: la salida en mallas SDF permite obtener geometria cerrada y con detalle fino, adecuada para piezas que requieren reproducir pequenas hendiduras o estructuras delgadas.
- Escaneo a malla limpia: a partir de una foto de un objeto fisico y un mapa de normales generado con Lotus-2, se reconstruye una malla 3D editable para catalogos o inventarios digitales.
- Iteracion rapida en diseno de producto: el caracter estocastico del modelo permite generar varias variantes de un mismo concepto a partir de una unica imagen, utiles para exploracion de formas en fases tempranas.
- Investigacion en generacion 3D: al ser codigo y pesos abiertos bajo MIT, sirve como base para experimentar con difusion en dominio de vóxeles sin VAE, comparando frente a pipelines de difusion latente.
- Previsualizacion en comercio electronico: generar mallas 3D de productos a partir de fotografias para visores web, con la etapa de 1024 como compromiso entre calidad y coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas con metricas como Chamfer Distance, F-Score, CLIP-score ni comparaciones cuantitativas frente a otros metodos image-to-3D.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 15,3 GB en safetensors, correspondientes a los tres denoisers de la cascada; cargar las tres etapas simultaneamente en GPU (`.to("cuda")` coloca los tres denoisers en el dispositivo seleccionado) implica una huella de memoria considerable, ademas del codificador DINOv3 y de VecShape.
- GPU recomendadas: no disponibles en la informacion proporcionada. El stack requiere CUDA 13.0, PyTorch 2.14.1 y FlashAttention 2 compilado con C++20, lo que apunta a GPUs de datacenter (A100, H100) o a GPUs consumer recientes con soporte de CUDA 13.
- Ajuste en GPU consumer: no confirmado. La carga de las tres etapas en una sola GPU y el peso del repositorio hacen plausible que solo quepa en tarjetas de gama alta con 24 GB o mas, pero no hay dato oficial.
- Opciones de despliegue: inferencia via `infer.py` (CLI) y `app.py` (interfaz Gradio 6.32.0); extensiones CUDA propias para voxelizacion y relleno de huecos; integracion con VecShape como generador de malla gruesa. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Cascada / resolucion | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Direct3D-V3 | Difusion sin latente sobre vóxeles SDF nativos | Tres etapas (512, 1024, 1536) | DINOv3 multi-capa + malla gruesa de VecShape | MIT | Pesos y codigo de inferencia publicados |
| Modelos de difusion latente image-to-3D | Difusion en espacio latente comprimido por VAE | Variable | Codificador de imagen | Variable | Amplia |
| Modelos de reconstruccion por multi-vista | Prediccion de vistas + reconstruccion | No aplica | Imagen de referencia | Variable | Amplia |

No se dispone en la informacion proporcionada de nombres, parametros ni resultados de modelos comparables concretos, por lo que la comparacion cuantitativa figura como no disponible.

## Limitaciones y advertencias

- Dependencia de la calidad del condicionamiento: la propia model card recomienda mapas de normales o renders de arcilla blanca; con una imagen RGB plana el detalle geometrico generado sera menor.
- Dependencia de VecShape: sin `--coarse-mesh`, el pipeline requiere VecShape para la malla gruesa, anadiendo una dependencia externa y un paso adicional de generacion.
- Requisitos de entorno estrictos: Python 3.12, PyTorch 2.14.1, CUDA 13.0, compilador C++20 y FlashAttention 2 compilado manualmente; esto complica el despliegue en entornos estandarizados.
- Sin codigo de entrenamiento ni modelo de textura: el repositorio aun no libera el entrenamiento ni el generador de texturas sin latente, lo que limita la reproducibilidad y el uso en produccion con materiales.
- Riesgo de alucinacion geometrica: como modelo generativo, puede inventar geometria no presente en la imagen de referencia, especialmente en zonas ocluidas o ambiguas.
- Sesgos: no documentados en la informacion disponible; cabe esperar sesgos derivados de la distribucion del dataset de entrenamiento (no publicada).
- Idiomas: no aplica, pero conviene senalar que el modelo no procesa texto ni instrucciones en lenguaje natural.
- Licencia MIT: permisiva para uso comercial, pero el usuario debe verificar las licencias de las dependencias (VecShape, DINOv3, Qwen-Image-2.1-Turbo, Lotus-2), que pueden tener terminos distintos.
- Sin benchmarks publicados: no es posible evaluar de forma objetiva su rendimiento frente a alternativas antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gagelarsen/Direct3D-V3
- Repositorio de pesos referenciado en la model card: https://huggingface.co/wushuang98/Direct3D-V3
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/wushuang98/Direct3D-V3
- Pagina del proyecto: https://dreamtechai.github.io/Direct3D-V3
- Codigo en GitHub: https://github.com/DreamTechAI/Direct3D-V3
- Paper (ACM DL): https://dl.acm.org/doi/10.1145/3842524
- arXiv: https://arxiv.org/abs/2611.26511
- VecShape (generador de malla gruesa): https://github.com/DreamTechAI/VecShape
- Lotus-2 (prediccion de mapas de normales): https://github.com/EnVision-Research/Lotus-2
