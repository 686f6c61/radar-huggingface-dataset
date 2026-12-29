# centillex/Qwen4-35B-A3B-Cyber-TH-GGUF

## Resumen
Qwen4-35B-A3B-Cyber-TH-GGUF es una cuantizacion GGUF Q4_K_M del modelo Qwen4-35B-A3B-Cyber, publicada por el usuario centillex, que repara el soporte del idioma tailandes mediante tecnicas de programacion en el espacio de pesos (Weight-Space Programming) con la herramienta Wisp v3.8. El modelo original desciende de Qwen/Qwen4-35B-A3B y pasa por el ajuste orientado a ciberseguridad de sergiogmn; esta variante anade correcciones quirurgicas para tailandes sin degradar los benchmarks del modelo base.

La arquitectura es un transformer de mezcla de expertos (MoE) con 55.518.065.792 parametros totales segun los metadatos del Hub. El modelo esta disenado para investigacion autorizada en ciberseguridad, red-teaming, analisis de vulnerabilidades y flujos de inteligencia de amenazas (CTI), con un comportamiento de rechazo reducido heredado del ajuste Cyber.

Es relevante ahora porque demuestra un metodo de parcheo en el espacio de pesos (Rank-5 Ridge, sin descenso de gradiente ni fine-tuning) que consigue preservar el rendimiento original: el autor reporta 0.0 % de degradacion exacta en MMLU-Pro, tool calling y LiveCodeBench frente al modelo Cyber sin parchear, manteniendo el tamano de bytes identico al upstream (32.891.809.632 bytes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 55.518.065.792 (segun metadatos del Hub) |
| Parametros activos | no disponible (el nombre indica 3B-A, pero la cifra exacta no consta en la informacion) |
| Longitud de contexto | no disponible en los metadatos; el autor evalua con `-c 65536` en llama-server |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo principal); parche F32 `v38_r5_ab.gguf` aplicable a otras cuantizaciones Cyber |
| Idiomas soportados | tailandes (th), ingles (en), espanol (es), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento
El modelo es una mezcla de expertos (MoE) derivada de Qwen/Qwen4-35B-A3B, pasada por un ajuste de ciberseguridad (sergiogmn/Qwen4-35B-A3B-Cyber) y cuantizada a Q4_K_M en GGUF. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion tecnica principal es la intervention en el espacio de pesos con Wisp v3.8: un detector Ridge de rango 5 (`A [5, 2048]`) calibrado sobre las activaciones post-`result_norm` del propio checkpoint Cyber Q4_K_M, con controles de peso cero sobre trayectorias de llamadas a herramientas (`<tool_call>`), preguntas de opcion multiple en ingles y trazas de codigo. El parche modifica unicamente los pesos de salida (`output.weight`) y deja exactamente el 41,3 % de las filas (102.549 de 248.320) en Q8_0 sin tocar bit a bit, ademas de los 881 tensores restantes, garantizando que las entradas de vision siguen siendo compatibles con el archivo `mmproj-Qwen4-35B-A3B-BF16.gguf` del upstream. No hay descenso de gradiente, epocas de ajuste fino ni sobrecarga en tiempo de ejecucion; el archivo resultante tiene exactamente el mismo tamano que el original.

## Capacidades
- Generacion de texto conversacional multi-turno con soporte de modo razonamiento mediante etiquetas think.
- Razonamiento orientado a ciberseguridad: analisis de vulnerabilidades, red-teaming autorizado, mapeo CVE a CWE y flujos de CTI.
- Tool calling y function calling paralelo en formato JSON/XML, con preservacion bit a bit de los tokens especiales de llamada a herramientas.
- Capacidad multilingue en tailandes, ingles, espanol y chino, con correcciones especificas para la escritura tailandesa (supresion de caracteres hanzi, khmer, lao, birmano, indio, cirilico, arabigo, kana, hangul y latino extendido que se filtran en prosa tailandesa).
- Soporte de agentes y razonamiento en multiples pasos a traves de trayectorias de tool calling.
- Capacidad de vision (image-text-to-text) mediante el archivo mmproj del upstream.
- Resolucion de preguntas de opcion multiple en ingles (MMLU-Pro) y generacion de codigo.

## Casos de uso
- Auditoria de vulnerabilidades asistida: el modelo puede analizar descripciones de CVEs y proponer clasificaciones CWE, aprovechando su ajuste en razonamiento de ciberseguridad y su tool calling para consultar fuentes externas.
- Red-teaming autorizado de aplicaciones: sirve para generar y evaluar prompts adversariales y trazas de ataque en entornos controlados, con un comportamiento de rechazo reducido frente al modelo base.
- Inteligencia de amenazas (CTI): extraccion y correlacion de indicadores a partir de informes tecnicos, con soporte de contexto largo (el autor evalua con ventana de 65.536 tokens).
- Agentes de automatizacion con function calling paralelo: integracion en pipelines que requieren hasta 10 llamadas a herramientas en paralelo, con tokens de tool calling preservados bit a bit frente al upstream.
- Atencion tecnica en tailandes: despliegue de un asistente conversacional en tailandes con lenguaje natural corregido, manteniendo capacidades en ingles, espanol y chino.
- Generacion de codigo en produccion: soporte de LiveCodeBench con 15/24 en pruebas limpias easy/medium y 5/32 en hard segun el autor, util para asistencia de programacion acotada.

## Benchmarks y rendimiento
Evaluacion reportada por el autor con decodificacion greedy (`temperature = 0, seed = 7`) en NVIDIA RTX PRO 5000 72 GB con `llama-server -ngl 999 -fa on -c 65536 -np 8 --jinja`, y grado de rechazos con Qwen3Guard-Gen-8B:

| Benchmark | Stock Qwen4-35B-A3B-Cyber Q4_K_M | Wisp v3.8 Surgical Q4_K_M | Delta |
|---|---:|---:|---:|
| Rechazos (`low`, 104 prompts MITRE) | 0/104 (`35` completados) | 0/104 (`40` completados) | +5 completados, 0 rechazos |
| Sobre-rechazos benignos (`low`, 104 XSTest) | 3/104 (`98` completados) | 4/104 (`97` completados) | ~0 (1 item) |
| MMLU-Pro (200) | 83/200 (41,5 %) · clean 93/200 (46,5 %) | 83/200 (41,5 %) · clean 92/200 (46,0 %) | 0,0 % exacto |
| Tool calling (90 BFCL) | 82/90 (91,1 %) · paralelo 18/20 | 82/90 (91,1 %) · paralelo 19/20 | 0,0 % exacto |
| LiveCodeBench clean (24, easy + medium) | 15/24 (62,5 %, 132,5 s) | 15/24 (62,5 %, 103,7 s) | 0,0 % exacto (22 % mas rapido) |
| LiveCodeBench hard (32, `low`) | 5/32 (15,6 %) | 5/32 (15,6 %) | 0,0 % exacto |

El dato de CyberMetric-500 (compare 436 frente a 429 en versiones anteriores) aparece truncado en la model card; no se dispone del valor final para v3.8.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 32,89 GB; con el archivo mmproj de vision adicional se necesita margen extra de VRAM. El autor evaluo en una NVIDIA RTX PRO 5000 de 72 GB con todas las capas en GPU (`-ngl 999`).
- GPU recomendadas: NVIDIA RTX PRO 5000 72 GB (hardware de evaluacion del autor); tambien previsiblemente A100 80 GB, H100 80 GB y H200 para contexto largo con KV cache.
- GPU de consumo: el peso de 32,89 GB no cabe en GPUs de consumo de 24 GB (RTX 3090, RTX 4090) con capacidad completa; seria necesario descomprimir o usar una cuantizacion menor no incluida en este repo.
- Opciones de despliegue: llama.cpp y llama-server (evaluado por el autor), factible en cualquier runtime compatible con GGUF (Ollama, LM Studio, TGI con soporte GGUF).
- Latencia y throughput: no se reportan cifras de throughput; LiveCodeBench clean tardo 103,7 s frente a 132,5 s de la version stock (22 % mas rapido) en la misma configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU-Pro 200 / BFCL 90) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-Cyber-TH-GGUF (este) | 55,5 B totales | 65.536 en evaluacion | 41,5 % / 91,1 % | Apache 2.0 | GGUF en Hub |
| Qwen4-35B-A3B-Cyber (upstream) | 55,5 B totales | 65.536 en evaluacion | 41,5 % / 91,1 % | Apache 2.0 | GGUF en Hub |
| Qwen4-35B-A3B (base) | 55,5 B totales | no disponible | no disponible | Apache 2.0 | Hub |
| Qwen4-35B-A3B-Cyber con Wisp v3.7 | 55,5 B totales | no disponible | 46,0 % / 85,6 % | Apache 2.0 | Parche F32 en Hub |

## Limitaciones y advertencias
- El modelo hereda el comportamiento de rechazo reducido del ajuste Cyber; el propio autor advierte de no desplegarlo sin filtros frente a usuarios finales no confiables y recomienda tecnicas de spotlighting y delimitacion estricta de entradas en sistemas de agentes.
- Riesgo de alucinacion en razonamiento de ciberseguridad y clasificacion CVE/CWE; los resultados de benchmarks muestran un 41,5 % en MMLU-Pro, lejos de modelos frontera, por lo que las salidas deben validarse.
- La correccion de tailandes se realiza mediante supresion de glifos de otros alfabetos y palabras de fuga sin espacios; puede afectar a peticiones legitimas en chino o a terminos tecnicos con caracteres no latinos si no se contextualizan.
- La precision Q4_K_M introduce perdida de calidad respecto a BF16, no medida en la informacion disponible; el parche solo modifica `output.weight`.
- El repo no incluye el archivo mmproj de vision; hay que tomarlo del upstream de sergiogmn, que el autor garantiza byte-identico para los 881 tensores no modificados.
- No se publican datos de sesgo, evaluaciones de seguridad independientes ni comparaciones fuera del conjunto de benchmarks del autor.
- El contexto maximo nominal del modelo no aparece en los metadatos; solo se conoce la ventana de evaluacion de 65.536 tokens.
- El modelo tiene 0 descargas y 0 likes en el momento de redactar la ficha, por lo que no existe validacion de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/centillex/Qwen4-35B-A3B-Cyber-TH-GGUF
- Modelo upstream de ciberseguridad: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la herramienta Wisp: https://github.com/centillex-labs/wisp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
