# gatheluck/dinov3-7b-coco2017-lora

## Resumen

DINOv3-7B COCO 2017 LoRA es un conjunto de tres adaptadores LoRA (uno por semilla) entrenados sobre el backbone de vision auto-supervisado DINOv3 ViT-7B/16 de Meta, junto con las cabezas de deteccion Faster R-CNN necesarias para la tarea de deteccion de objetos en COCO. Lo publica el equipo Vision Model Baselines (cuenta `gatheluck`) como material reproducible del experimento de bounding boxes de la figura 3 del articulo *Revisiting Vision Model Baselines in the Deep Learning Era*.

No es un modelo generativo ni un LLM: es un artefacto de investigacion que demuestra como adaptar un ViT de 7.000 millones de parametros, preentrenado de forma auto-supervisada sobre 1.689 millones de imagenes (LVD-1689M), a deteccion de objetos con un coste de entrenamiento minimo (LoRA de rango 16) y manteniendo el backbone congelado. El resultado es un detector que alcanza 52,63 ± 0,04 AP de bounding box en COCO val2017, una cifra competitiva para un enfoque de adaptacion ligera.

Su relevancia es doble: por un lado, sirve de referencia reproducible para comparar recetas de adaptacion de backbones de vision a gran escala; por otro, valida que un ViT de 7B con adaptadores de bajo rango puede igualar o superar cabezas de deteccion entrenadas de forma completa, lo que abarata enormemente el coste de reutilizar modelos fundacionales de vision. El repositorio ocupa solo 0,2 GB porque unicamente contiene los pesos de los adaptadores y las cabezas, no el backbone base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-7B/16 (DINOv3) congelado + adaptadores LoRA (rango 16, alpha 16) en proyecciones de atencion + cabezas Faster R-CNN (FPN, RPN, ROI) |
| Parametros totales | no disponible (el backbone base ViT-7B/16 tiene ~7.000 M; el repo solo contiene adaptadores y cabezas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase de COCO estan en ingles) |
| Licencia | DINOv3 License (license_name: dinov3, license: other) |
| Formato de pesos | safetensors (BF16), un fichero por semilla en `weights/seed-{0,1,2}.safetensors` |

## Arquitectura y entrenamiento

El backbone es el ViT-7B/16 de DINOv3, un transformer de vision con parches de 16x16 y aproximadamente 7.000 millones de parametros, preentrenado por Meta de forma auto-supervisada sobre el dataset LVD-1689M (1.689 millones de imagenes). Sobre ese backbone congelado se aplica LoRA de rango 16 con alpha 16 a cuatro proyecciones de atencion en cada uno de los 40 bloques del transformer, lo que da 320 matrices LoRA no fusionadas. A ello se suman 22 parametros entrenables de las cabezas de deteccion: feature pyramid (SimpleFeaturePyramid), RPN y ROI heads de un detector Faster R-CNN con clasificador de 91 ranuras COCO.

El entrenamiento original uso 12 epocas sobre COCO y una resolucion de entrada con lado corto de 800 pixeles y limite de lado largo de 1.333 pixeles. Se entrenaron tres semillas independientes; cada fichero safetensors contiene 342 tensores (320 matrices LoRA + 22 parametros de deteccion) y se verifico que la carga desde safetensors produce exactamente las mismas cajas, puntuaciones y etiquetas enteras que el checkpoint nativo de entrenamiento en tres imagenes de COCO val2017. La evaluacion completa de 5.000 imagenes no se repitio para los ficheros convertidos, pero el experimento original reporta 52,63 ± 0,04 AP de bbox en las tres semillas.

## Capacidades

- Deteccion de objetos con cajas delimitadoras sobre las 80 categorias de COCO (clasificador de 91 ranuras, incluyendo la clase de fondo y huecos).
- Extraccion de caracteristicas visuales de alta calidad a partir del backbone DINOv3 ViT-7B/16, reutilizable para otras tareas de vision previa congelacion.
- Adaptacion ligera mediante LoRA: los adaptadores pueden combinarse con el backbone base fijo sin reentrenar los 7.000 millones de parametros.
- Reproducibilidad multi-semilla: tres adaptadores independientes con AP muy proximo (52,590-52,662), utiles para estimar varianza de entrenamiento.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision para deteccion.
- No incluye modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la deteccion sobre imagen.

## Casos de uso

- Reproduccion de experimentos academicos: cargar el backbone fijo `facebook/dinov3-vit7b16-pretrain-lvd1689m` en la revision indicada y adjuntar los tensores por nombre para replicar la figura 3 del articulo y comparar recetas de adaptacion.
- Baseline para investigacion en adaptacion eficiente: usar los tres adaptadores como referencia de AP (52,63 ± 0,04) al evaluar nuevas tecnicas de PEFT (LoRA, adapters, prefix tuning) sobre backbones de vision a gran escala.
- Deteccion de objetos en dominios cercanos a COCO: desplegar el detector como punto de partida para anotacion asistida o preetiquetado en pipelines de datos, dado su AP competitivo con coste de adaptacion bajo.
- Estudio de varianza entre semillas: comparar las salidas de seed-0, seed-1 y seed-2 para cuantificar la estabilidad del entrenamiento y calibrar intervalos de confianza en resultados publicados.
- Extraccion de caracteristicas para tareas downstream: congelar el backbone y usar las representaciones ViT-7B/16 para clasificacion, segmentacion o recuperacion, reutilizando el mismo backbone ya validado en deteccion.
- Verificacion de conversiones de checkpoints: el repo documenta un test de equivalencia entre safetensors y checkpoint nativo, util como plantilla para validar pipelines de conversion en otros modelos.

## Benchmarks y rendimiento

| Semilla | COCO val2017 bbox AP |
|---|---:|
| 0 | 52,662 |
| 1 | 52,590 |
| 2 | 52,639 |
| Media ± desv. tip. | 52,63 ± 0,04 |

Evaluacion sobre las 5.000 imagenes de COCO val2017. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que ademas no aplican a un modelo de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el backbone ViT-7B/16 en BF16 requiere del orden de 14 GB solo para pesos, mas activaciones y cabezas de deteccion, por lo que en la practica se necesita una GPU con 24 GB o mas.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para el backbone completo en BF16; GPUs consumer de 16 GB requeririan cuantizacion o descarga parcial, no documentada.
- Cabe en GPU consumer: RTX 4090 de 24 GB en BF16 con margen ajustado; en GPUs de 16 GB o menos no esta garantizado sin cuantizacion, que el autor no proporciona.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y el codigo de adaptacion del repo `gatheluck/VisionModelBaselines`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un detector).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | COCO bbox AP | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| DINOv3-7B COCO 2017 LoRA (este) | ~7.000 M backbone + LoRA | Deteccion de objetos | 52,63 ± 0,04 | DINOv3 License | Hugging Face (adaptadores) |
| DINOv3 ViT-7B/16 base | ~7.000 M | Vision auto-supervisada (backbone) | no disponible | DINOv3 License | Hugging Face (Meta) |
| Faster R-CNN clasico (ResNet-50 FPN) | ~41 M | Deteccion de objetos | no disponible en esta ficha | BSD / MIT segun implementacion | Ampliamente disponible |

No se dispone en la informacion proporcionada de resultados comparables de otros detectores sobre COCO val2017 con la misma receta, por lo que la comparativa cuantitativa con alternativas queda como "no disponible".

## Limitaciones y advertencias

- Modelo de vision especializado en deteccion; no genera texto ni soporta interaccion conversacional, tool calling ni agentes.
- Entrenado exclusivamente sobre COCO (80 categorias); el rendimiento fuera de ese dominio no esta caracterizado y puede degradarse notablemente.
- No se han publicado analisis de sesgos; COCO tiene desequilibrios conocidos de representacion por categoria y contexto que pueden propagarse al detector.
- Riesgo de falsos positivos y negativos inherente a la deteccion; el AP de 52,63 no implica precision uniforme entre clases.
- La evaluacion completa de 5.000 imagenes no se repitio para los ficheros safetensors convertidos; solo se verifico equivalencia en tres imagenes frente al checkpoint nativo.
- Licencia DINOv3 (license: other): es necesario revisar `LICENSE.md` antes de cualquier uso comercial; no es una licencia permisiva estandar y puede imponer restricciones.
- Los pesos base, imagenes, anotaciones y codigo upstream se obtienen por separado; el repo solo distribuye adaptadores y cabezas.
- No se documentan cuantizaciones ni formatos alternativos, lo que limita el despliegue en hardware modesto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-coco2017-lora
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Revision fija del base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m/tree/b80367753773648a6793235ab9c65cdbb029506f
- Protocolo de entrenamiento: https://github.com/gatheluck/VisionModelBaselines/blob/main/docs/current_protocols/BASIC5_LORA_v2.md
- Codigo de adaptacion y evaluacion: https://github.com/gatheluck/VisionModelBaselines/blob/main/docs/CVPR_ADAPTATION.md
- Licencia DINOv3: https://huggingface.co/gatheluck/dinov3-7b-coco2017-lora/blob/main/LICENSE.md
- NOTICE: https://huggingface.co/gatheluck/dinov3-7b-coco2017-lora/blob/main/NOTICE
