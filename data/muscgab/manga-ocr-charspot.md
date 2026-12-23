# muscgab/manga-ocr-charspot

## Resumen

`manga-ocr-charspot` es un modelo de OCR especializado en texto de manga japones, desarrollado por el usuario muscgab y publicado en Hugging Face bajo licencia Apache-2.0. Su particularidad es que no emplea un decodificador de texto: detecta caracteres, los clasifica y predice el orden de lectura directamente, lo que reduce drasticamente la latencia frente a pipelines OCR tradicionales basados en encoder-decoder.

El repositorio unifica tres variantes de la familia CharSpot: `base` (44,2 M de parametros), `small` (11,0 M) y `nano` (1,7 M), todas con el mismo vocabulario de 6.817 caracteres y disponibles en ONNX (FP32 y cuantizacion de 8 bits) y PyTorch safetensors. La variante `base` alcanza un 94,84 % de exactitud de coincidencia (EM) en JMangaBench_Read v1.3.3 y un 89,56 % en JMangaBench_Hard v1.1, con una latencia de 3,70 ms por imagen en GPU (RTX 2080 Ti, PyTorch).

Es relevante porque ofrece una alternativa muy ligera y rapida para digitalizacion de manga, con modelos de entre 2,2 MB y 177 MB que pueden ejecutarse en CPU de portatil o Raspberry Pi, y con una licencia permisiva que facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deteccion, clasificacion de caracteres y prediccion de orden de lectura sin decodificador de texto (familia CharSpot) |
| Parametros totales | 44,2 M (`base`) / 11,0 M (`small`) / 1,7 M (`nano`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32 y 8 bits `MatMulNBits` (ONNX, requiere `onnxruntime>=1.18`) |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP32, FP32 con cascada 2x2, q8, q8 con cascada) y safetensors (PyTorch FP32 con reparametrizacion plegada) |

## Arquitectura y entrenamiento

La familia CharSpot se aparta del esquema clasico encoder-decoder de los sistemas OCR: en lugar de generar una secuencia de texto token a token, el modelo detecta los caracteres presentes en la imagen, los clasifica directamente contra un vocabulario de 6.817 caracteres y predice el orden de lectura en una sola pasada. Esta aproximacion elimina el coste autoregresivo del decodificador, lo que explica las latencias de milisegundos por imagen incluso en CPU.

Los pesos PyTorch se distribuyen con la reparametrizacion plegada (`reparam-folded`), de modo que la inferencia no requiere fusionar ramas en tiempo de ejecucion. Existen variantes ONNX con layout NHWC (optimizado para CUDA EP) y NCHW (optimizado para CPU), ademas de variantes `*_fast.onnx` que embeben una cascada `If` de primera pasada 2x2 para acelerar CPU x86 a costa de una ligera perdida de precision (0,54 puntos de EM en Hard para `base`). El entrenamiento se realizo sobre el dataset `JustANormalTinkerer/animetext-ocr`; no se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de vision de este tipo).

## Capacidades

- Deteccion de cajas de texto en paginas de manga japones.
- Clasificacion de caracteres contra un vocabulario de 6.817 caracteres japoneses.
- Prediccion del orden de lectura sin decodificador de texto.
- Reconocimiento de texto impreso y no impreso (rotulos, onomatopeyas, texto manuscrito estilizado).
- Manejo de texto horizontal, con una exactitud de coincidencia del 87,70 % en `base` sobre 439 cajas horizontales.
- Inferencia en CPU (x86 y ARM64) y GPU (CUDA via PyTorch o ONNX Runtime CUDA EP).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues fuera del japones.

## Casos de uso

- Digitalizacion de manga para editoriales: el modelo `base` procesa cada caja de texto en 3,70 ms en GPU y alcanza un 94,84 % de EM en JMangaBench_Read, lo que permite reconstruir el texto de un volumen completo en minutos y con revision humana posterior.
- Traduccion automatica de manga en tiempo real: al predecir el orden de lectura sin decodificador, el pipeline puede encadenar deteccion, OCR y traduccion con una latencia total baja, adecuada para aplicaciones de lectura asistida en movil.
- Indexacion y busqueda de texto en archivos de manga: la variante `nano` (6,9 MB en ONNX) permite ejecutar OCR masivo en CPU de servidor (6,29 ms por imagen en Xeon 6148) para construir indices de busqueda sobre bibliotecas grandes.
- Aplicaciones de lectura en dispositivo: `nano/model_q8.onnx` ocupa 2,2 MB y corre en 5,74 ms en Apple Silicon (4 hilos), lo que lo hace viable en apps de movil o en Raspberry Pi para superponer traducciones sobre la pagina original.
- Extraccion de dialogos para analisis de personajes: la deteccion de cajas y el orden de lectura permiten asociar cada frase a su globo y construir grafos de conversacion para estudios de narrativa o sistemas de recomendacion.
- Control de calidad en escaneo: la diferencia entre EM de texto impreso (96,97 %) y no impreso (88,28 %) en `base` sirve para marcar automaticamente paginas con onomatopeyas o rotulos que requieran revision manual.
- Procesamiento por lotes en CI/CD de contenidos: los formatos ONNX y los checksums SHA-256 del repositorio facilitan integrar el modelo en pipelines reproducibles de digitalizacion editorial.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre JMangaBench_Read v1.3.3 (7.789 cajas) y JMangaBench_Hard v1.1 (2.980 cajas), usando el `model.onnx` por defecto de cada variante y el script oficial `eval/score.py` (RIN v1.2):

| Metrica | `base` | `small` | `nano` |
|---|---|---|---|
| Parametros | 44,2 M | 11,0 M | 1,7 M |
| ONNX por defecto | 176,9 MB | 44,0 MB | 6,9 MB |
| Read v1.3.3 Composite (mayor mejor) | 98,42 | 97,17 | 95,75 |
| Read v1.3.3 CER % (menor mejor) | 0,95 | 1,37 | 2,14 |
| Read v1.3.3 EM % (mayor mejor) | 94,84 | 92,37 | 89,40 |
| EM impreso / no impreso % | 96,97 / 88,28 | 96,49 / 79,71 | 95,59 / 70,35 |
| EM horizontal % (439 cajas) | 87,70 | 75,40 | 65,83 |
| JMB-Hard v1.1 Score | 96,23 | 90,30 | 85,33 |
| JMB-Hard v1.1 CER % | 4,36 | 11,01 | 17,47 |
| JMB-Hard v1.1 EM % | 89,56 | 75,17 | 66,04 |
| CPU M1 Pro fp32, 8T / 4T (ms) | 75,4 / no disponible | 24,7 / 26,4 | 6,96 / 6,54 |
| CPU Xeon 6148 fp32, 8T (ms) | 68,1 | 21,9 | 6,29 |
| GPU RTX 2080 Ti, PyTorch (ms) | 3,70 | 7,2 | 5,2 |
| GPU RTX 2080 Ti, ONNX CUDA EP (ms) | 15,2 | 10,7 | 9,3 |

Notas de rendimiento adicionales publicadas: `base/model_fast.onnx` reduce la latencia en x86 a 41,7 ms (M1 Pro) y 45,3 ms (Xeon 6148), y `base/model_q8_fast.onnx` alcanza 31,5 ms en M1 Pro. En ARM64, `nano/model_q8.onnx` baja a 5,74 ms (4 hilos). En GPU, `nano/model_gpu.onnx` (NHWC) consigue 9,3 ms frente a los 26,4 ms de `nano/model.onnx`.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo `base` en FP32 ocupa 176,9 MB de pesos; con overhead de activaciones, cabe holgadamente en cualquier GPU con 2 GB o mas. `small` (44 MB) y `nano` (6,9 MB) no presentan requisitos relevantes de VRAM.
- GPU recomendadas: RTX 2080 Ti (medida oficial, 3,70 ms con PyTorch en `base`), cualquier GPU NVIDIA con CUDA para ONNX Runtime CUDA EP o PyTorch CUDA. En GPU conviene usar PyTorch (`*/model.safetensors`) o, en ONNX, `base/model.onnx`, `small/model.onnx` y `nano/model_gpu.onnx`; las variantes `*_fast` son mas lentas en GPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con CUDA, e incluso en CPU sin GPU. En Apple Silicon, `base/model_q8_fast.onnx` da 31,5 ms por imagen; en Xeon 6148, `base/model.onnx` da 68,1 ms.
- Opciones de despliegue: ONNX Runtime (`onnxruntime>=1.18` para `q8`), PyTorch, y el paquete CLI `manga-ocr-charspot` instalable con `pip install "git+https://github.com/muscgab/manga-ocr-charspot[cpu]"`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: 3,70 ms por imagen en RTX 2080 Ti con PyTorch (`base`), 6,29 ms en Xeon 6148 (`nano`), 5,74 ms en M1 Pro con `nano/model_q8.onnx` a 4 hilos. El throughput no se publica de forma agregada; se puede derivar de la latencia por imagen.
- Nota de compatibilidad: no usar `q8` en CPU x86 sin VNNI; no usar `*_fast` en GPU.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas directas con otros modelos OCR de manga (como manga-ocr de kha-white ni MangaOCR basados en encoder-decoder). La unica comparativa interna disponible es entre las tres variantes de la propia familia:

| Variante | Parametros | ONNX por defecto | Read EM % | Hard EM % | Latencia GPU PyTorch (ms) | Licencia |
|---|---|---|---|---|---|---|
| `base` | 44,2 M | 176,9 MB | 94,84 | 89,56 | 3,70 | Apache-2.0 |
| `small` | 11,0 M | 44,0 MB | 92,37 | 75,17 | 7,2 | Apache-2.0 |
| `nano` | 1,7 M | 6,9 MB | 89,40 | 66,04 | 5,2 | Apache-2.0 |

## Limitaciones y advertencias

- El modelo solo soporta japones; no reconoce texto en otros idiomas.
- La exactitud cae de forma notable en texto no impreso (88,28 % en `base`, 70,35 % en `nano`) y en texto horizontal (87,70 % en `base`, 65,83 % en `nano`), por lo que onomatopeyas, rotulos y texto horizontal requieren revision.
- El rendimiento en escenarios dificiles (JMangaBench_Hard) es sensible a la variante: `nano` baja a 66,04 % de EM y 17,47 % de CER, insuficiente para produccion sin revision.
- Las variantes `*_fast.onnx` introducen una cascada 2x2 que reduce la precision (0,54 puntos de EM en Hard para `base`) y son mas lentas en GPU; no deben usarse en CUDA.
- La cuantizacion `q8` requiere `onnxruntime>=1.18` y es mas lenta en CPU x86 sin VNNI; no se han publicado mediciones en CPU consumer x86 con VNNI.
- No se dispone de informacion sobre sesgos del dataset `JustANormalTinkerer/animetext-ocr` ni sobre su composicion, por lo que el comportamiento fuera del dominio de manga japones no esta caracterizado.
- Riesgo de alucinacion: al clasificar caracteres sin decodificador, el modelo puede producir caracteres plausibles pero incorrectos en cajas de baja calidad; la metrica CER de 0,95 % en `base` sobre Read indica que el error existe y debe gestionarse con umbrales de confianza.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio incluye `NOTICE.md` de procedencia de datos que conviene revisar antes de redistribuir pesos.
- El repositorio pesa 0,8 GB en total; el autor recomienda descargar solo los ficheros necesarios en lugar de clonar el repositorio completo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 22 de diciembre de 2026; se trata de un lanzamiento muy reciente sin validacion independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/muscgab/manga-ocr-charspot
- GitHub (codigo y documentacion): https://github.com/muscgab/manga-ocr-charspot
- Informe tecnico de la variante `nano` / v1: https://github.com/muscgab/manga-ocr-charspot/blob/main/nano/TECHNICAL_REPORT.md
- Seccion de benchmarks en GitHub: https://github.com/muscgab/manga-ocr-charspot#benchmarks
- JMangaBench_Read: https://github.com/muscgab/JMangaBench_Read
- Dataset de entrenamiento: https://huggingface.co/datasets/JustANormalTinkerer/animetext-ocr
