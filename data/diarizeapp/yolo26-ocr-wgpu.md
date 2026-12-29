# diarizeapp/yolo26-ocr-wgpu

## Resumen

`diarizeapp/yolo26-ocr-wgpu` es un repositorio de pesos empaquetados para OCR derivados de los modelos Ultralytics `yolo26n-ocr.pt` y `yolo26m-ocr.pt`, convertidos al formato propietario `.y26w` (`Y26O` v1). El objetivo es alimentar `GpuYolo26Ocr`, un motor de inferencia escrito íntegramente en Rust sobre `wgpu` y shaders WGSL 1.0, pensado para ejecutar OCR acelerado por GPU sin depender de Python ni de CUDA.

Cada pack es autocontenido: cabecera alineada a 16 bytes, vocabulario UTF-8 de 21.513 tokens que cubre nueve sistemas de escritura, cintas de operaciones para `_DetNet` y `_Head` y arenas selectivas de pesos en FP16/FP32. El repositorio pesa 0,3 GB y contiene dos variantes: una nano de 8,93 MB y una medium de 78,50 MB.

Su relevancia es de nicho pero clara: permite desplegar OCR YOLO26 en entornos Rust con `wgpu` (Vulkan, Metal, DX12), útil para aplicaciones de escritorio, móviles o servidores sin stack Python/CUDA. La licencia heredada del upstream Ultralytics es AGPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red YOLO26 de deteccion/reconocimiento de texto (`_DetNet` + `_Head`), empaquetada como cintas de operaciones para motor WGSL |
| Parametros totales | No disponible (dos variantes: `yolo26n-ocr` y `yolo26m-ocr`, sin cifra de parametros publicada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 y FP32 (arenas selectivas con split FP16/FP32); no se documentan cuantizaciones enteras |
| Idiomas soportados | No disponible como lista de idiomas; el vocabulario embebido cubre 21.513 tokens UTF-8 en 9 sistemas de escritura |
| Licencia | AGPL-3.0 (heredada de Ultralytics) |
| Formato de pesos | `.y26w` (`Y26O` v1); upstream original en `.pt` de Ultralytics |

Ficheros incluidos:

| Fichero | Tamano | SHA-256 |
|---|---|---|
| `yolo26n-ocr.y26w` | 8,93 MB (9.364.828 bytes) | `d70e9e13f3b15f1b689c46b77f9ca4182bc43cebc7b1d09f3b8b786710358204` |
| `yolo26m-ocr.y26w` | 78,50 MB (82.316.156 bytes) | `108011701c7ee2421b4bedd4f17babf2842a52d0a4b954492e65253ba3ffa85c` |

## Arquitectura y entrenamiento

El modelo subyacente es la variante OCR de la familia YOLO26 de Ultralytics, una red de vision en dos etapas funcionales (`_DetNet` para deteccion de regiones de texto y `_Head` para la prediccion final). El formato `.y26w` no almacena el grafo original de PyTorch, sino una representacion intermedia propia: cabecera `Y26O` v1 alineada a 16 bytes, vocabulario UTF-8 de 21.513 tokens para nueve escrituras, cintas de operaciones linealizadas y arenas de pesos separadas en FP16 y FP32 segun la precision requerida por cada capa.

El motor de ejecucion es `GpuYolo26Ocr`, implementado en Rust puro sobre `wgpu` con shaders WGSL 1.0, lo que permite ejecutar inferencia sobre Vulkan, Metal o DX12 sin bindings de CUDA ni runtime Python. Los packs se convierten "directamente" desde los `.pt` oficiales de Ultralytics, segun indica la model card.

No se publican datos sobre el conjunto de entrenamiento, numero de tokens, composicion del dataset, si hubo ajuste fino con RLHF/DPO ni innovaciones tecnicas adicionales mas alla de la propia conversion y del diseno de arenas selectivas FP16/FP32. Tampoco se detalla el proceso de cuantizacion ni si existe distillation entre la variante `n` y la `m`.

## Capacidades

- OCR sobre imagenes: deteccion y reconocimiento de texto en escena, aparentemente con soporte para nueve sistemas de escritura segun el vocabulario embebido.
- Ejecucion acelerada por GPU via `wgpu` con backend WGSL 1.0 (Vulkan, Metal, DX12).
- Empaquetado autocontenido: un unico fichero `.y26w` con pesos, vocabulario y cintas de operaciones, sin dependencias de Python ni de librerias CUDA.
- Dos escalas de modelo: `n` (8,93 MB) y `m` (78,50 MB) para ajustar calidad frente a latencia y huella de memoria.
- Verificabilidad: hashes SHA-256 publicados para ambos packs.
- No se documenta soporte de tool calling, agentes, modos de razonamiento ni capacidades multimodales mas alla del OCR.

## Casos de uso

- Digitalizacion de documentos en aplicaciones de escritorio Rust: el pack `y26w` se carga directamente en `GpuYolo26Ocr` sin runtime Python, simplificando el empaquetado distribuible.
- OCR embebido en dispositivos Apple o Windows sin CUDA: al ejecutarse sobre `wgpu` con backend Metal o DX12, aprovecha la GPU integrada del sistema.
- Extraccion de texto en pipelines de procesamiento por lotes: la variante `n` (8,93 MB) permite escanear grandes volumenes de imagenes con bajo coste de carga.
- Aplicaciones de captura de recibos o etiquetas: la variante `m` (78,50 MB) ofrece mas capacidad de reconocimiento para texto denso o degradado.
- Escenarios multilingues con escrituras no latinas: el vocabulario de 21.513 tokens en nueve sistemas de escritura cubre entradas en alfabetos distintos al latino.
- Integracion en herramientas CLI o servicios Rust sin stack de IA: el empaquetado autocontenido reduce la superficie de dependencias frente a soluciones Python/CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible numericamente. Los pesos ocupan 8,93 MB (`y26n`) y 78,50 MB (`y26m`) en disco; en memoria de GPU hay que anadir activaciones y buffers de entrada, no cuantificados en la informacion.
- GPU recomendadas: no disponible. El requisito funcional es un adaptador compatible con `wgpu` (Vulkan, Metal o DX12); no se enumeran modelos concretos.
- Compatibilidad con GPU de consumo: previsiblemente si para ambas variantes dado el tamano reducido de los pesos, aunque no se confirma en la informacion.
- Opciones de despliegue: `GpuYolo26Ocr`, el motor Rust con `wgpu` y shaders WGSL 1.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia cualitativa, los propios modelos Ultralytics `yolo26n-ocr.pt` y `yolo26m-ocr.pt` son el origen de estos packs, pero no se ofrecen cifras de comparacion (parametros, mAP, velocidad) en la model card.

## Limitaciones y advertencias

- Licencia AGPL-3.0 heredada de Ultralytics: impone obligaciones de copyleft y puede resultar incompatible con productos propietarios o servicios cerrados sin revision legal.
- No se publican metricas de precision, recall, mAP ni tasas de error por sistema de escritura, por lo que no se puede validar la calidad del OCR en produccion sin evaluacion propia.
- No se detalla el conjunto de entrenamiento ni los idiomas concretos; el vocabulario de 21.513 tokens en nueve escrituras no equivale necesariamente a soporte linguistico completo.
- El formato `.y26w` es propietario y solo lo consume `GpuYolo26Ocr`; no es interoperable con otros runtimes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-29, por lo que la madurez y el soporte comunitario son nulos.
- Los pesos pueden contener sesgos heredados de los datasets de entrenamiento de Ultralytics; no se documentan analisis de sesgo.
- La informacion no especifica requisitos minimos de memoria por capa ni tolerancia a errores en entradas de baja calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/diarizeapp/yolo26-ocr-wgpu
- Licencia Ultralytics AGPL-3.0: https://ultralytics.com/license
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo, demo) en la informacion disponible.
