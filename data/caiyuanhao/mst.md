# CaiYuanhao/MST

## Resumen

MST es una familia de modelos de reconstruccion de imagenes hiperespectrales (HSI) basados en transformers, publicada originalmente en CVPR 2022 por Yuanhao Cai, Jing Lin, Xiaowan Hu, Haoqian Wang, Xin Yuan, Yulun Zhang, Radu Timofte y Luc Van Gool. El repositorio de Hugging Face `CaiYuanhao/MST` no contiene un modelo de lenguaje, sino un zoo de checkpoints de PyTorch para *spectral compressive imaging* (SCI): reconstruir un cubo hiperespectral de 28 bandas a partir de una unica medida comprimida codificada por una mascara de sensing. Incluye 20 checkpoints de 12 familias de modelos (MST, CST, DAUHST, BiSRNet, MST++, HDNet, ADMM-Net, BIRNAT, DGSMP, GAP-Net, λ-Net y otras).

La arquitectura MST original es un transformer con atencion guiada por la mascara de sensing y orientada al eje espectral, que modela dependencias entre canales espectrales en lugar de entre parches espaciales. El objetivo es resolver un problema inverso mal condicionado: la camara CASSI captura una sola imagen 2D que mezcla informacion espacial y espectral, y el modelo aprende a deshacer esa mezcla. La tarea es distinta de la reconstruccion espectral a partir de fotografias RGB convencionales (esa es la tarea de MST++, tambien incluido en el ecosistema).

El interes actual del repositorio radica en que agrupa en un unico paquete de 0,5 GB los pesos preentrenados de referencia para la mayoria de metodos publicados de SCI entre 2019 y 2023, lo que facilita la comparacion reproducible. La licencia Apache 2.0 permite uso comercial. No es un modelo generativo de texto ni un modelo multimodal de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion espectral guiada por mascara (MST); el zoo incluye tambien modelos de unfolding, CNN y binarizados |
| Parametros totales | no disponible (varia por checkpoint; el repo contiene 20 checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch `.pth`) |
| Idiomas soportados | no disponible (ingles en la model card; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch state dict) |

## Arquitectura y entrenamiento

MST (Mask-guided Spectral-wise Transformer) procesa la medida comprimida 2D junto con la mascara de sensing y aplica atencion a lo largo de la dimension espectral: cada token corresponde a una banda espectral de un parche espacial, y la atencion calcula afinidades entre bandas. Esto reduce la complejidad respecto a la atencion espacial clasica y explota la correlacion espectral fuerte de las escenas naturales. La mascara de sensing se inyecta para condicionar la reconstruccion al patron de codificacion concreto, lo que permite generalizar entre distintas configuraciones de camara. La simulacion del repositorio reconstruye 28 bandas espectrales.

El zoo incluye variantes con filosofias distintas: CST (transformer de sparse attention coarse-to-fine, ECCV 2022), DAUHST (unfolding con half-shuffle transformer y conciencia de degradacion, NeurIPS 2022), BiSRNet (red binarizada, NeurIPS 2023), HDNet (aprendizaje dual en dominio espacial y espectral, CVPR 2022) y metodos de unfolding clasicos como ADMM-Net y GAP-Net. Los detalles exactos de datos de entrenamiento (numero de escenas, tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada; los papers asociados describen los protocolos, pero no se reproducen aqui.

## Capacidades

- Reconstruccion de cubos hiperespectrales de 28 bandas a partir de medidas comprimidas de tipo CASSI con la mascara de sensing correspondiente.
- Modelado de dependencias entre canales espectrales mediante atencion espectral.
- Condicionamiento por mascara de sensing, lo que permite adaptar la reconstruccion a distintos patrones de codificacion.
- Reconstruccion espectral desde imagenes RGB (variante MST++, ganadora del NTIRE 2022 Spectral Recovery from RGB Images Challenge).
- Mejora de imagen en condiciones de baja iluminacion (variante Retinexformer, publicada en repositorio separado `CaiYuanhao/Retinexformer`, segundo puesto en NTIRE 2024).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Investigacion en imagen hiperespectral: servir de baseline reproducible para comparar nuevos metodos de SCI contra MST, CST, DAUHST y el resto de checkpoints incluidos en el zoo.
- Validacion de pipelines CASSI: usar los pesos preentrenados para verificar que la simulacion de mascara, la medida comprimida y el preprocesado son correctos antes de entrenar un modelo propio.
- Teledeteccion y agricultura de precision: reconstruir firmas espectrales de cultivos a partir de capturas snapshot, utiles para estimar indices de vegetacion (NDVI, PRI) sin escaner espectral.
- Inspeccion industrial y control de calidad: detectar defectos o contaminantes que solo son visibles en bandas fuera del rango RGB, usando la reconstruccion de 28 bandas como entrada a un clasificador posterior.
- Imagen medica y biologica experimental: reconstruir cubos hiperespectrales de muestras teñidas o tejidos donde la adquisicion por barrido es demasiado lenta.
- Docencia y divulgacion: los demos Gradio en Hugging Face Spaces permiten ilustrar el problema inverso de SCI y la diferencia entre reconstruccion espectral y fotografia RGB convencional.
- Benchmarking de eficiencia: comparar variantes ligeras (MST-S, CST-S) frente a variantes grandes (MST-L, CST-L) en terminos de calidad de reconstruccion y coste computacional.
- Transferencia a nuevos sensores: reajustar la mascara de sensing y hacer fine-tuning de los checkpoints para camaras CASSI con distinto patron de codificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los papers asociados (arXiv 2111.07910, 2203.04845, 2205.10102, 2305.10299, 2203.02149) y al repositorio de GitHub para las tablas comparativas, pero no reproduce cifras (PSNR, SSIM, SAM) en el texto proporcionado. No se inventan numeros.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo completo ocupa 0,5 GB, por lo que un unico checkpoint es manejable en GPUs de consumo, pero la resolucion de entrada (parches espaciales y 28 bandas) condiciona el pico de memoria.
- GPU recomendadas: no especificadas en la model card; por el tipo de tarea (transformers sobre parches espaciales con atencion espectral) se beneficia de GPUs con al menos 8-12 GB, como RTX 3060/4070 o superiores; para entrenamiento, A100 o H100.
- Cabe en GPU de consumo: probablemente si para inferencia de un checkpoint individual; no confirmado con cifras.
- Opciones de despliegue: PyTorch nativo (los checkpoints son `.pth`), con scripts del repositorio de GitHub; los demos Gradio de Hugging Face Spaces sirven como referencia de despliegue. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Familia | Parametros | Contexto / bandas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MST (este repo) | Transformer espectral | no disponible | 28 bandas | Apache 2.0 | Pesos en HF |
| CST | Transformer sparse coarse-to-fine | no disponible | 28 bandas | Apache 2.0 | Pesos en HF (mismo repo) |
| DAUHST | Unfolding + half-shuffle transformer | no disponible | 28 bandas | Apache 2.0 | Pesos en HF (mismo repo) |
| HDNet | CNN dual-domain | no disponible | 28 bandas | Apache 2.0 | Pesos en HF (mismo repo) |
| MST++ | Transformer multi-stage (RGB a HSI) | no disponible | 31 bandas (NTIRE) | Apache 2.0 | Repo separado `MST-plus-plus` |

Las alternativas comparables son en su mayoria variantes incluidas en el propio zoo, lo que limita la comparacion externa. No se dispone de cifras de parametros ni de rendimiento para construir una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; cualquier uso en ese sentido es un error de interpretacion.
- La reconstruccion depende de la mascara de sensing y del modelo de medida; usar una mascara distinta a la de entrenamiento degrada la calidad sin fine-tuning.
- Solo se documenta la simulacion de 28 bandas; el rendimiento en capturas reales de camara puede diferir del simulado.
- La model card esta en ingles y no detalla sesgos, composicion del dataset ni evaluacion de robustez; no hay informacion sobre sesgos conocidos.
- Riesgo de artefactos y alucinacion espectral: en escenas fuera de distribucion (iluminacion extrema, materiales no vistos) el modelo puede inventar estructuras espectrales plausibles pero incorrectas.
- La licencia Apache 2.0 permite uso comercial, pero los papers asociados pueden tener terminos adicionales sobre los datasets de entrenamiento; conviene revisarlos antes de un despliegue en produccion.
- El repositorio mezcla checkpoints de familias muy distintas con convenciones de entrada posiblemente distintas; no se garantiza compatibilidad directa entre todos ellos sin adaptar el codigo del toolbox.
- No hay garantia de mantenimiento: la ultima actualizacion del repo es de noviembre de 2026 segun los metadatos, pero la informacion sobre issues abiertos o soporte no esta disponible.

## Enlaces

- Hugging Face: https://huggingface.co/CaiYuanhao/MST
- GitHub del toolbox: https://github.com/caiyuanhao1998/MST
- Paper MST (CVPR 2022): https://arxiv.org/abs/2111.07910
- Paper CST (ECCV 2022): https://arxiv.org/abs/2203.04845
- Paper DAUHST (NeurIPS 2022): https://arxiv.org/abs/2205.10102
- Paper BiSRNet (NeurIPS 2023): https://arxiv.org/abs/2305.10299
- Paper HDNet (CVPR 2022): https://arxiv.org/abs/2203.02149
- Proyecto MST++ (NTIRE 2022): https://github.com/caiyuanhao1998/MST-plus-plus
- Demo SCI reconstruction: https://huggingface.co/spaces/CaiYuanhao/MST
- Demo RGB-to-HSI (MST++): https://huggingface.co/spaces/CaiYuanhao/MST-plus-plus
- Repo Retinexformer (NTIRE 2024): https://huggingface.co/CaiYuanhao/Retinexformer
- Articulo de divulgacion MST (Zhihu): https://zhuanlan.zhihu.com/p/501101943
- Articulo de divulgacion CST (Zhihu): https://zhuanlan.zhihu.com/p/544979161
- Articulo de divulgacion DAUHST (Zhihu): https://zhuanlan.zhihu.com/p/576280023
