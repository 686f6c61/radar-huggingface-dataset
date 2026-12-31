# fastforks/u2net

## Resumen

U²-Net (U-squared Net) es un modelo de segmentación de objetos salientes y matting desarrollado originalmente por Qin et al. (Pattern Recognition, 2020). Su propuesta principal es una arquitectura de dos niveles anidados con estructura en U: seis bloques residuales U (RSU) en el codificador y cinco en el decodificador, que fusionan un mapa sigmoide a 320 x 320 píxeles. El resultado es una máscara alfa en el rango [0, 1] que permite eliminar fondos y separar primer plano de fondo.

Este repositorio, `fastforks/u2net`, no aloja los pesos: es únicamente una model card que documenta cómo el framework fastforks descarga los pesos originales de los autores y los valida mediante SHA-256. Incluye tres variantes: `u2net` (modelo general de objetos salientes entrenado en DUTS-TR), `u2netp` (versión ligera de 1,1 M de parámetros) y `u2net-human-seg` (segmentación de personas entrenada con Supervisely Person Dataset).

Es relevante ahora porque U²-Net es el removedor de fondo por defecto de `rembg`, una de las herramientas de matting más usadas en producción. La integración de fastforks añade dos backends (portable y kernels) con mejoras medidas de hasta 7,6x en latencia y reducciones de memoria de hasta un 75 % frente al código original, manteniendo los pesos y la licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con estructura en U de dos niveles anidados (RSU: Residual U-blocks), 6 en codificador y 5 en decodificador |
| Parametros totales | no disponible para `u2net` y `u2net-human-seg`; 1,1 M para `u2netp` |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de cualquier H x W >= 32, rellenada a multiplo de 32) |
| Tipos de cuantizacion | fp16 y fp32 (según el protocolo de benchmarks); no se documentan otros formatos cuantizados |
| Idiomas soportados | no disponible (no aplica; tarea de vision) |
| Licencia | Apache-2.0 (codigo y pesos de las tres variantes, uso comercial permitido) |
| Formato de pesos | `.pth` (PyTorch) descargados desde enlaces de los autores; no alojados en el repo |
| Tamano de entrada de referencia | 320 x 320 (mapa sigmoide fusionado); entrada dinamica hasta 3000x4000 probado |
| Salida | máscara alfa `[H, W]` en [0, 1], 1 = primer plano |
| Backends | `portable`, `kernels` (y comparativa con código original, `torch.compile` y TensorRT) |

## Arquitectura y entrenamiento

U²-Net emplea una arquitectura totalmente convolucional con una estructura en U de dos niveles anidados. El codificador contiene seis bloques residuales U (RSU) y el decodificador cinco, cada uno de los cuales es a su vez una mini-red con estructura en U con conexiones residuales. La salida es un mapa sigmoide fusionado a 320 x 320 píxeles que se reescala al tamaño de entrada para producir una máscara alfa de segmentación dicotómica (primer plano frente a fondo). Esta configuración permite capturar tanto contexto global como detalles finos sin necesidad de módulos de atención ni de una columna vertebral preentrenada externa.

El entrenamiento de `u2net` y `u2netp` se realizó sobre DUTS-TR (10.553 imágenes de objetos salientes), mientras que `u2net-human-seg` se entrenó con Supervisely Person Dataset para segmentación de personas. No se documentan en la información disponible detalles sobre técnicas de RLHF, DPO ni datos adicionales de entrenamiento. La innovación técnica destacable en esta integración de fastforks es doble: validación de integridad de los pesos mediante SHA-256 y un backend `kernels` con kernels optimizados que reducen latencia y memoria, además de soporte experimental de `torch.compile` y TensorRT.

## Capacidades

- Segmentación de objetos salientes (salient object detection) con salida de máscara alfa binaria o continua.
- Matting y eliminación de fondo en imágenes RGB arbitrarias.
- Segmentación dicotómica primer plano/fondo.
- Variante específica de segmentación de personas (`u2net-human-seg`).
- Variante ligera de 1,1 M de parámetros para despliegues con restricciones de memoria (`u2netp`).
- Entrada de imagen dinámica: cualquier resolución H x W >= 32 (rellenada a múltiplo de 32), probada hasta 3000x4000 (12 MP).
- Compatibilidad con backends `portable`, `kernels`, `torch.compile` y TensorRT.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni visión más allá de la segmentación.

## Casos de uso

- Eliminación de fondo en aplicaciones de fotografía: el modelo produce una máscara alfa utilizable directamente para recortar sujetos en imágenes de usuario, con latencias de 3-9 ms a 1080x1920 en GPU consumer.
- Procesamiento por lotes de catálogo de e-commerce: `u2net` o `u2netp` permiten generar recortes de producto de forma masiva; el rendimiento medido (1,95-3,98 ms por imagen a 1080x1920 con el backend kernels) hace viable procesar miles de imágenes por hora en una única RTX 5060 Ti.
- Segmentación de personas en flujos de videollamada o edición de vídeo: `u2net-human-seg` está entrenado específicamente para personas, lo que mejora la máscara frente al modelo general en rostros y cuerpos.
- Herramienta de escritorio y plugins de edición de imagen (estilo `rembg`): U²-Net es el removedor de fondo por defecto de `rembg`, de modo que integrarlo con fastforks reduce la memoria pico a 153 MiB (kernels) y el tiempo de arranque a ~0,4 s.
- Preprocesado para modelos de visión posteriores: la máscara alfa puede usarse para recortar regiones de interés antes de pasar la imagen a clasificadores, VLM o pipelines de OCR, reduciendo ruido de fondo.
- Pipelines de matting guiado con trimap: el modelo acepta entradas con trimap (fondo / desconocido / primer plano) y devuelve la máscara refinada, útil en herramientas de rotoscopia y edición profesional.
- Investigación en segmentación saliente: el código original y los pesos permiten reproducir experimentos sobre DUTS y comparativas con métodos de matting en un entorno de licencia Apache-2.0 y uso comercial permitido.

## Benchmarks y rendimiento

Los únicos datos disponibles son mediciones de velocidad y memoria de esta integración de fastforks (RTX 5060 Ti 16 GB, sm_120). No se publican resultados de precisión (MAE, F-beta) en la información disponible, aunque la model card menciona que la precisión se evalúa con MAE del alfa y max F-beta (beta² = 0,3) sobre 256 umbrales en datasets públicos.

| Modelo | Backend | Tiempo 1080x1920 (ms) | Memoria pico asignada / reservada (MiB) | Load (s) | First call (s) |
|---|---|---|---|---|---|
| `u2net` | original | 15,9 | 476 / 502 | 0,64 | 0,40 |
| `u2net` | portable | 6,61 | 236 / 298 | 0,42 | 0,10 |
| `u2net` | kernels | 3,20 | 153 / 240 | 0,67 | 0,05 |
| `u2net-human-seg` | original | 16,0 | 476 / 502 | 0,54 | 0,38 |
| `u2net-human-seg` | portable | 6,62 | 236 / 298 | 0,43 | 0,10 |
| `u2net-human-seg` | kernels | 3,23 | 153 / 240 | 0,70 | 0,04 |
| `u2netp` | original | 14,8 | 280 / 314 | 0,18 | 0,47 |
| `u2netp` | portable | 3,98 | 138 / 194 | 0,24 | 0,18 |
| `u2netp` | kernels | 1,95 | 69 / 130 | 0,38 | 0,07 |

| Modelo | Compilación | TensorRT fp16 | Preparación compile | Preparación ONNX + engine |
|---|---|---|---|---|
| `u2net` | 9,09 ms | 3,07 ms | – | 36,0 s |
| `u2net-human-seg` | 6,18 ms | 3,08 ms | – | 34,7 s |
| `u2netp` | 5,73 ms | 1,87 ms | – | 26,1 s |

A 12 MP (3000x4000), la memoria pico asignada es de 0,8 GiB para `u2net` y `u2net-human-seg` y 0,7 GiB para `u2netp`, con 1,0 GiB reservada.

## Requisitos de hardware

- VRAM estimada: 0,7-0,8 GiB para entradas de 12 MP con los tres modelos en fp16; a 1080x1920 la memoria pico asignada es de 69-236 MiB según backend y variante.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de los benchmarks); cualquier GPU NVIDIA con soporte sm_120 o superior para los kernels optimizados. Modelo pequeño, funciona también en GPUs consumer de gama media.
- Cabe en GPU consumer: sí, en cualquier GPU NVIDIA con >= 2 GiB de VRAM, incluso modelos integrados o portátiles.
- Opciones de despliegue: backends `portable` y `kernels` de fastforks, código original de U²-Net en PyTorch, `torch.compile`, TensorRT (ONNX + engine); no se documenta soporte de llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: 3,20 ms (kernels) a 6,61 ms (portable) por imagen 1080x1920 en `u2net`; 1,95 ms (kernels) para `u2netp`. El backend kernels logra hasta 2,1x de aceleración frente a portable y 5,0x frente al código original en 1080x1920.

## Comparativa con modelos similares

| Aspecto | U²-Net (`u2net`) | `u2netp` | `u2net-human-seg` |
|---|---|---|---|
| Parámetros | no disponible | 1,1 M | no disponible |
| Tarea | Segmentación saliente general | Segmentación saliente ligera | Segmentación de personas |
| Dataset | DUTS-TR (10.553 imgs) | DUTS-TR | Supervisely Person Dataset |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| 1080x1920 kernels | 3,20 ms / 153 MiB | 1,95 ms / 69 MiB | 3,23 ms / 153 MiB |
| Disponibilidad | Pesos por enlace de autores + validación SHA-256 | Igual | Igual |

No se dispone en la información proporcionada de comparativas con alternativas como BiRefNet (mencionado solo por su protocolo de evaluación), MODNet u otros modelos de matting. No disponible.

## Limitaciones y advertencias

- La model card se etiqueta como "experimental"; el tier experimental implica que la integración puede cambiar sin aviso.
- El repositorio no aloja los pesos: los descarga desde enlaces de Google Drive de los autores y valida SHA-256; si esos enlaces dejan de estar disponibles, la instalación falla.
- Las licencias del código original se registran como strings literales de un paquete de uso de investigación; hay que revisarlas antes de usos distintos de la investigación. Los pesos de las tres variantes son Apache-2.0 con uso comercial permitido según la tabla de la model card.
- Riesgo de alucinación: no aplica directamente al ser un modelo de segmentación, pero sí puede producir máscaras incorrectas en objetos poco representados en DUTS-TR o en fondos de similar color al sujeto.
- Sesgos conocidos: `u2net` está entrenado para objetos salientes, por lo que puede fallar en imágenes con múltiples sujetos o en escenas sin un objeto dominante; `u2net-human-seg` está sesgado a personas del Supervisely Person Dataset.
- Limitación de contexto: no aplica ventana de texto; la entrada de imagen está limitada a H x W >= 32 rellenado a múltiplo de 32.
- En producción, conviene fijar el SHA-256 de los pesos y monitorizar los costes de compilación (36 s para ONNX + engine en TensorRT) antes de desplegar en entornos con arranques frecuentes.
- No se documentan datos de precisión (MAE o F-beta) en la información disponible; hay que medirla en el dominio concreto antes de sustituir un sistema existente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/u2net
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernel-libs
- Código original de U²-Net: https://github.com/xuebinqin/U-2-Net (commit ac7e1c817eca)
- Licencia original: https://github.com/xuebinqin/U-2-Net/blob/ac7e1c817ecab7c7dff5ce6b1abba61cd213ff29/LICENSE
- README original: https://github.com/xuebinqin/U-2-Net/blob/ac7e1c817ecab7c7dff5ce6b1abba61cd213ff29/README.md
- Benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/matting/models/u2net/card.toml
- Pesos `u2net.pth`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1ao1ovG1Qtx4b7EoskHXmi2E9rp5CHLcZ
- Pesos `u2net_human_seg.pth`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1m_Kgs91b21gayc2XLW0ou8yugAIadWVP
- Pesos `u2netp.pth`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1rbSTGKAE-MTxBYHd-51l2hMOQPT_7EPy
