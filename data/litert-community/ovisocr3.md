# litert-community/OvisOCR3

## Resumen
OvisOCR3 es un modelo de vision-lenguaje especializado en OCR y comprension de documentos, desarrollado por ATH-MaaS y empaquetado por la comunidad litert-community para ejecutarse en dispositivos Android mediante LiteRT-LM. Construido sobre Qwen3.5-0.8B, el modelo resuelve tareas de extraccion de texto de imagenes: reconocimiento de tablas, formulas, derivaciones manuscritas y extraccion de informacion clave (KIE) a partir de fotografias de documentos, tickets y paginas densas.

Su relevancia radica en el despliegue en el borde (on-device): los tres ficheros publicados en formato `.litertlm` en cuantizacion int8 ocupan 4,0 GB en total y se ejecutan completamente en CPU o GPU de telefonos y Mac sin conexion a la nube. El contexto soportado es de 4096 tokens y la licencia Apache 2.0 permite uso comercial. El modelo esta verificado en Galaxy S26 (Snapdragon SM8850) y Pixel 11 Pro (Tensor G6), y el repositorio documenta tolerancias frente al modelo original en 14 de 18 casos de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-lenguaje basada en Qwen3.5-0.8B (transformer multimodal) |
| Parametros totales | no disponible (el modelo base es de 0,8 B; los ficheros son int8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | .litertlm (variantes: `OvisOCR3_int8.litertlm`, `OvisOCR3_int8_gpu_v0200.litertlm`, `OvisOCR3_int8_gpu_snapdragon_s26.litertlm`) |

## Arquitectura y entrenamiento
OvisOCR3 es un modelo de vision-lenguaje (pipeline `image-text-to-text`) derivado de Qwen3.5-0.8B, del que hereda el backbone transformer y la codificacion de imagenes. La version publicada por litert-community es una relacion `quantized` del modelo base ATH-MaaS/OvisOCR3: los pesos originales se cuantizan a int8 y se compilan al formato LiteRT-LM para inferencia en el borde.

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si hubo etapas de RLHF o DPO. La innovacion destacable es el empaquetado: tres variantes binarias con el mismo peso pero distintas rutas de ejecucion, siendo `OvisOCR3_int8.litertlm` exclusiva para CPU (la documentacion advierte explicitamente de no usarla en GPU), y las dos `gpu` destinadas a diferentes versiones del runtime LiteRT-LM. El runtime declara `stateful: true`, temperatura por defecto 0.0 y sin modo thinking (`thinking.declared: false`).

## Capacidades
- OCR de texto impreso y manuscrito en imagenes de documentos.
- Reconocimiento de tablas (`table-recognition`) y reconstruccion estructurada.
- Reconocimiento de formulas matematicas (`formula-recognition`).
- Extraccion de informacion clave (KIE) de campos en documentos.
- Comprension de documentos en general (parsing de recibos, paginas densas, derivaciones).
- Entrada imagen-texto con salida texto (pipeline `image-text-to-text`).
- Multilingue limitado a ingles y chino.
- Sin soporte de audio, sin modo thinking, sin tool calling documentado.
- Capacidad agentica y de razonamiento multi-paso: no documentada en la informacion proporcionada.

## Casos de uso
- Digitalizacion de tickets y recibos en movil: la variante CPU (`OvisOCR3_int8.litertlm`) extrae texto y campos clave de fotografias de recibos directamente en el dispositivo, util para apps de contabilidad personal sin subir imagenes a la nube. La documentacion advierte que un recibo pequeno fue uno de los casos fallidos, por lo que conviene validar con documentos de mayor formato.
- Reconocimiento de tablas en formularios e informes: el modelo soporta `table-recognition` y puede convertir capturas de tablas en texto estructurado, adecuado para inspeccion de documentos en app android de gestion documental.
- Extraccion de formulas y derivaciones matematicas: util para asistencia a estudiantes que fotografian apuntes con formulas; cabe senalar que la derivacion manuscrita y la pagina de ecuaciones densas fueron casos fallidos en las pruebas de la comunidad.
- KIE en flujos offline: integracion en procesos de onboarding o verificacion documental donde no se permite enviar imagenes a servidores, aprovechando la ventana de 4096 tokens y la cuantizacion int8 para caber en 4,0 GB de repo total.
- Lectura accesible de textos en pantalla: apps de lectura que procesan fotografias de paginas impresas en ingles o chino y devuelven texto para lectores de pantalla, con latencias de 10-13 s en CPU de Galaxy S26 para un parrafo o una pagina.
- Procesamiento de documentos en Mac mediante el runtime GPU: la variante `OvisOCR3_int8_gpu_v0200.litertlm` se verifico en Apple M5 Max via API Python de LiteRT-LM, adecuada para prototipos de escritorio sin GPU dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card documenta comparaciones internas entre la salida del modelo cuantizado y el modelo original:

| Metrica | Valor |
|---|---|
| Casos de prueba con tolerancia cumplida (CPU, `OvisOCR3_int8.litertlm`) | 14 de 18 |
| Casos fallidos en CPU | recibo pequeno, muestra de caligrafia, pagina de ecuaciones densas, derivacion manuscrita |
| Latencia CPU Galaxy S26 (parrafo) | 10,1–11,3 s |
| Latencia CPU Galaxy S26 (pagina) | 13,2–13,4 s |
| Latencia CPU Pixel 11 Pro (parrafo) | 19,4–21,0 s |
| Latencia CPU Pixel 11 Pro (pagina) | 23,2–24,5 s |
| Casos fallidos en GPU con fichero CPU | 5 de 18 |
| Penalizacion GPU vs CPU (fichero CPU en GPU Snapdragon) | 3,5–5,4 veces mas lento |
| Salida de `OvisOCR3_int8_gpu_v0200.litertlm` (Galaxy S26 GPU, 0.21.0; Mac M5 Max GPU, 0.20.0–0.21.0) | identica a la variante Snapdragon en 0.19.0 (909 caracteres en el caso medido) |

## Requisitos de hardware
- Repositorio total: 4,0 GB en tres ficheros `.litertlm` int8; cada variante se carga de forma independiente, por lo que la memoria necesaria es la del fichero activo mas el overhead del runtime (no desglosado en la documentacion).
- GPU recomendadas en movil: Galaxy S26 con Snapdragon SM8850 (GPU verificada con LiteRT-LM 0.21.0 y fichero `OvisOCR3_int8_gpu_v0200.litertlm`) y Pixel 11 Pro con Tensor G6 (verificado solo en CPU).
- Escritorio: Apple M5 Max verificado con GPU y `OvisOCR3_int8_gpu_v0200.litertlm` (LiteRT-LM 0.20.0, 0.20.1 y 0.21.0).
- `OvisOCR3_int8_gpu_snapdragon_s26.litertlm` falla al cargar en GPU de Mac y en GPU emulada por software (`litert_lm_engine_create failed with status UNKNOWN (2)`).
- El fichero GPU `OvisOCR3_int8_gpu_v0200.litertlm` escribe salida sin sentido con LiteRT-LM 0.19.x; en 0.19.x debe usarse `OvisOCR3_int8_gpu_snapdragon_s26.litertlm`. A partir de 0.20.0, usar la variante `v0200`; la Snapdragon no carga en 0.20.0–0.21.0.
- Version minima de runtime: 0.19.0 para CPU y variante Snapdragon; 0.20.0 para `v0200`.
- No cabe en GPU consumer de escritorio estandar: el formato `.litertlm` esta orientado a LiteRT-LM en Android y macOS, no a vLLM/llama.cpp/Ollama. No consta soporte en TGI.
- Throughput no documentado; las latencias medidas corresponden a procesos nuevos con cache escrita y posteriormente leida, con `top_k: 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OvisOCR3 (litert-community) | base 0,8 B, int8 | 4096 | `.litertlm` | apache-2.0 | orientado a movil, 3 variantes |
| ATH-MaaS/OvisOCR3 | no disponible | no disponible | original | no disponible | modelo base; litert es relacion `quantized` |
| Qwen3.5-0.8B | 0,8 B | no disponible | no disponible | no disponible | backbone del modelo |
| Otras alternativas OCR (PaddleOCR, Donut, GOT-OCR2.0) | no disponible | no disponible | no disponible | no disponible | no se han proporcionado datos de comparacion |

No se ha proporcionado informacion suficiente para una comparativa con alternativas de la misma categoria; los modelos de terceros citados son contexto general y sus datos no estan verificados en la informacion disponible.

## Limitaciones y advertencias
- No usar `OvisOCR3_int8.litertlm` en GPU: se documenta que falla en 5 de 18 casos y es 3,5–5,4 veces mas lento que en CPU en Snapdragon.
- Riesgo de alucinacion en OCR: el modelo reprodujo la salida original en 14 de 18 casos, pero fallo en un recibo pequeno, una muestra de caligrafia, una pagina de ecuaciones densas y una derivacion manuscrita; no conviene usarlo como unico validador en esos tipos de documento.
- Incompatibilidades de runtime: usar el fichero segun version de LiteRT-LM (0.19.x frente a 0.20.0–0.21.0); `OvisOCR3_int8_gpu_v0200.litertlm` produce texto sin sentido en 0.19.x. No se probo LiteRT-LM 0.20.2.
- `OvisOCR3_int8_gpu_snapdragon_s26.litertlm` no carga en GPU de Mac ni en GPU emulada por software; su ejecucion en Galaxy S26 GPU no pudo probarse, solo con el fichero `v0200`. La variante `v0200` no se probo en el resto de imagenes de test ni se calculo su error de caracteres.
- Idioma: solo ingles y chino (`en`, `zh`); no hay soporte documentado de castellano.
- Contexto corto (4096 tokens) para documentos extensos; una pagina densa puede acercarse a ese limite.
- Sin modo thinking ni tool calling documentados, lo que limita integraciones agenticas.
- Latencias de 13–25 s por pagina en CPU; no apto para procesamiento de alto throughput.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base `ATH-MaaS/OvisOCR3` (no disponible en la informacion) y las condiciones de LiteRT-LM.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/litert-community/OvisOCR3
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
