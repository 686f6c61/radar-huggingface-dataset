# fastforks/hgnetv2

## Resumen

HGNetV2 (PP-HGNetV2) es una familia de clasificadores de imagen convolucionales desarrollada originalmente en PaddlePaddle y portada al ecosistema PyTorch/timm. Emplea bloques de agregacion con convoluciones ligeras de 5x5, fue destilada mediante SSLD (Self-Supervised Learning Distillation) sobre ImageNet-21k y afinada posteriormente sobre ImageNet-1k. Esta ficha describe el repositorio `fastforks/hgnetv2`, que no aloja pesos propios sino que actua como tarjeta de modelo y verificador: descarga los pesos de los repositorios oficiales de timm y comprueba su integridad mediante SHA-256.

El modelo resuelve clasificacion de imagenes en 1000 clases (ImageNet-1k) a partir de una unica imagen RGB de 224x224. Es relevante porque ofrece una relacion precision/coste muy favorable para tareas de vision en produccion: los modelos van desde B0 hasta B6, con consumo de memoria que arranca por debajo de 50 MiB en el backend portable y tiempos de inferencia de pocos milisegundos, lo que permite desplegarlo en GPU de consumo.

La integracion en `fastforks` (libreria experimental, tier "experimental") anade dos backends: `portable` y `kernels`, el segundo con kernels optimizados que aceleran la inferencia entre 4,5x y 6,1x respecto al backend portable y hasta 8,9x respecto a la implementacion original en fp32. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (HGNetV2 / PP-HGNetV2) con bloques de agregacion y convoluciones ligeras 5x5 |
| Parametros totales | no disponible (varia por variante B0-B6; no se publican cifras en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen; entrada fija 224x224) |
| Tipos de cuantizacion | no disponible; probado en fp16 en el backend portable |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | safetensors (pesos alojados en repos de timm, no en este repo) |

## Arquitectura y entrenamiento

HGNetV2 es una red neuronal convolucional disenada para clasificacion de imagenes. Su bloque distintivo es un modulo de agregacion que combina convoluciones ligeras de 5x5 con conexiones residuales, buscando un equilibrio entre campo receptivo amplio y coste computacional reducido. La familia cubre siete variantes (B0 a B6) de complejidad creciente.

El entrenamiento parte de ImageNet-21k / ImageNet-22k (version completa de ImageNet, publicada en otono de 2011) y se afina sobre ImageNet-1k (ILSVRC 2012). La destilacion SSLD (Self-Supervised Learning Distillation) se aplica en dos etapas, siendo la segunda la que da nombre a las variantes (`ssld_stage2_ft_in1k`). No se especifican en la informacion disponible el numero exacto de tokens ni detalles de RLHF/DPO (no aplicables a un clasificador de vision). La entrada es fija: redimensionado con lado corto 232 y recorte central a 224x224.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k; salida de logits.
- Entrada de una unica imagen RGB de 224x224 (tamano fijo).
- Backends `portable` (implementacion generica) y `kernels` (kernels optimizados para CUDA).
- Verificacion de integridad de pesos mediante SHA-256.
- No soporta tool calling, generacion de texto, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni multimodalidad.

## Casos de uso

- Moderacion de contenido visual: clasificar imagenes subidas por usuarios en categorias ImageNet para filtrar contenido no deseado antes de su publicacion, aprovechando la baja latencia (3,46 ms en B0 con backend portable).
- Etiquetado automatico de catalogos de producto: asignar categorias a fotos de inventario usando las 1000 clases de ImageNet o mediante fine-tuning sobre las clases propias del negocio.
- Preprocesamiento en pipelines de vision por computador: usar HGNetV2 como extractor de caracteristicas o clasificador previo en un sistema mayor, con consumo de memoria inferior a 50 MiB en B0 portable.
- Clasificacion en dispositivos de borde: las variantes B0 y B1 caben en GPU de consumo con cuantizacion fp16 y tiempos de inferencia por debajo de 4 ms, adecuadas para camaras inteligentes o sistemas embebidos con GPU.
- Deteccion de defectos en linea de fabricacion: fine-tuning sobre imagenes de producto para clasificar piezas correctas frente a defectuosas, con throughput alto gracias al bajo coste por inferencia.
- Investigacion en vision: servir como baseline CNN en experimentos de destilacion, transferencia de aprendizaje o comparativas de arquitecturas, dado que los pesos son Apache-2.0 y verificables por hash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (top-1, top-5) en la informacion disponible. Si se incluyen datos de velocidad y memoria medidos en una RTX 5060 Ti 16 GB:

| Variante | Entrada | Original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs portable | Memoria pico portable (MiB alloc/res) |
|---|---|---|---|---|---|---|
| B0 | 224x224 | 4,45 | 3,46 | 0,568 | 6,1x | 48 / 70 |
| B1 | 224x224 | 4,57 | 3,47 | 0,603 | 5,7x | 50 / 68 |
| B2 | 224x224 | 6,25 | 4,55 | 0,765 | 5,9x | 59 / 94 |
| B3 | 224x224 | 7,16 | 5,22 | 0,909 | 5,7x | 76 / 114 |
| B4 | 224x224 | 7,06 | 4,53 | 0,864 | 5,2x | 82 / 116 |
| B5 | 224x224 | 11,4 | 7,04 | 1,29 | 5,5x | 114 / 150 |
| B6 | 224x224 | 16,5 | 9,44 | 2,10 | 4,5x | 198 / 224 |

## Requisitos de hardware

- VRAM estimada: entre 48 y 224 MiB de memoria pico en el backend portable (fp16) segun variante, desde B0 hasta B6.
- GPU recomendadas: cualquier GPU CUDA moderna; probado en RTX 5060 Ti 16 GB. Las variantes B0-B2 son viables en GPU de consumo de gama baja; B5 y B6 requieren algo mas de memoria pero siguen siendo ligeras.
- Cabe en GPU de consumo: si, todas las variantes, incluidas las mas grandes, con amplio margen.
- Opciones de despliegue: libreria `fastforks` (backends `portable` y `kernels`); los pesos originales son compatibles con timm y PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de vision).
- Latencia: de 0,568 ms (B0, kernels) a 2,10 ms (B6, kernels) por imagen en RTX 5060 Ti 16 GB. El primer arranque con backend kernels tarda 1,74 s en B0 (carga) y 0,05 s la primera llamada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de precision de HGNetV2 ni de modelos comparables (por ejemplo, otras familias CNN de clasificacion como ResNet, EfficientNet o MobileNet) que permitan una comparacion rigurosa. Se indica "no disponible" para los campos de rendimiento y precision. A nivel de licencia y disponibilidad, HGNetV2 se distribuye bajo Apache-2.0 con pesos verificables por SHA-256, lo que facilita su adopcion comercial, pero no se aportan cifras de exactitud frente a alternativas.

## Limitaciones y advertencias

- Limitado a clasificacion de imagenes en 1000 clases de ImageNet-1k; no genera texto ni realiza tareas generativas.
- Entrada fija de 224x224: no admite resoluciones variables sin adaptacion.
- No se publican cifras de precision (top-1/top-5) en la informacion disponible, lo que impide evaluar su calidad frente a alternativas.
- El repositorio es una tarjeta de modelo sin pesos: requiere descargar los pesos de los repositorios de timm y verificar el SHA-256.
- Tier "experimental" en fastforks: la libreria se describe como paquete de uso en investigacion; conviene revisar las condiciones antes de usarla en produccion.
- Riesgo de sesgos inherentes al dataset ImageNet-21k/1k (clases y distribucion desequilibradas, sesgos culturales y de representacion).
- Aunque la licencia es Apache-2.0 y permite uso comercial, la model card advierte que las cadenas de licencia del codigo original se registran tal cual y deben comprobarse antes de cualquier otro uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/hgnetv2
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original (timm): https://github.com/huggingface/pytorch-image-models (commit `0df212b369a5`)
- Pesos B0: https://huggingface.co/timm/hgnetv2_b0.ssld_stage2_ft_in1k
- Pesos B1: https://huggingface.co/timm/hgnetv2_b1.ssld_stage2_ft_in1k
- Pesos B2: https://huggingface.co/timm/hgnetv2_b2.ssld_stage2_ft_in1k
- Pesos B3: https://huggingface.co/timm/hgnetv2_b3.ssld_stage2_ft_in1k
- Pesos B4: https://huggingface.co/timm/hgnetv2_b4.ssld_stage2_ft_in1k
- Pesos B5: https://huggingface.co/timm/hgnetv2_b5.ssld_stage2_ft_in1k
- Pesos B6: https://huggingface.co/timm/hgnetv2_b6.ssld_stage2_ft_in1k
- Evidencia de licencia: https://huggingface.co/timm/hgnetv2_b0.ssld_stage2_ft_in1k/blob/9e0a904b210d65e4fcd6582f8ca6e0921fac2650/README.md
- Hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/hgnetv2/card.toml
