# ggufvault/Phi-4-reasoning-vision-15B-GGUF

## Resumen

Phi-4-reasoning-vision-15B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Microsoft Phi-4-reasoning-vision-15B, publicada por ggufvault. El modelo original es un modelo de lenguaje y vision (image-text-to-text) de 15.120 millones de parametros con arquitectura Phi4ForCausalLMV (variante phi4-siglip, que combina un backbone de lenguaje Phi-4 con un codificador visual SigLIP) y una ventana de contexto maxima de 32.768 tokens.

El problema que resuelve es el despliegue local de un modelo de razonamiento multimodal de tamano medio: la cuantizacion GGUF con fichero mmproj permite ejecutar tanto el modelo de lenguaje como el proyector de vision en llama.cpp, Ollama, LM Studio, Jan u Open WebUI sin necesidad de GPU de datacenter. Incluye cuantizaciones estaticas Q8_0, Q6_K, Q5_K_M y Q4_K_M, calibradas sobre un corpus especifico de OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal.

Es relevante ahora porque ofrece capacidades de vision-language, OCR, math reasoning sobre imagenes y GUI grounding (ScreenSpot_v2 de 88,2) en un paquete ejecutable en hardware de consumo, con licencia MIT y plantilla de chat ChatML compatible con modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi4ForCausalLMV (phi4-siglip, transformer multimodal con codificador visual SigLIP) |
| Parametros totales | 15,12 B (14.659.507.200 pesos segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) + fichero mmproj para el proyector de vision |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo causal LM con proyector visual: el backbone de lenguaje procede de la linea Phi-4-reasoning y la torre de vision es SigLIP (de ahi la denominacion phi4-siglip). El pipeline declarado es image-text-to-text, con entrada conjunta de texto e imagen y salida de texto. El contexto maximo es de 32.768 tokens y la plantilla de chat es ChatML ("Qwen / Thinking-Ready", 2.619 caracteres, compatible con `--jinja`), con tokens de parada `<|im_end|>` y `<|im_start|>`. Los valores por defecto de generacion en `generation_config.json` son temperature=0,8 y top_p=0,95.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO. Si se documenta el proceso de cuantizacion: los ficheros son quants estaticos generados con llama.cpp mas mmproj, calibrados con el corpus `vlm_multimodal` (VLM Vision / OCR / GUI Calibration Mix), cuya composicion declarada es "VLM OCR/GUI/Chart Probes" + Bartowski v5 + teknium/OpenHermes-2.5, orientado a prompts de layout OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal. Existe ademas un repositorio separado con quants ponderados por iMatrix (i1-GGUF).

## Capacidades

- Razonamiento multimodal: analisis de imagenes acompanado de cadena de pensamiento (modo thinking con etiquetas think, activable o forzable a "nothink").
- OCR y comprension de documentos: extraccion de texto y comprension de layout en capturas, formularios y documentos (OCRBench 76 en la version base).
- Analisis de graficos y tablas: interpretacion de charts y figuras (ChartQA 83,3).
- Razonamiento matematico sobre imagenes: resolucion de problemas visuales (MathVista MINI 75,2, MathVision MINI 36,2, MathVerse MINI 44,9).
- GUI grounding y computer-use: localizacion de elementos de interfaz por coordenadas (ScreenSpot_v2 88,2), util para agentes que operan interfaces.
- Generacion de texto conversacional multi-turno en ingles.
- Integracion con runtimes locales via GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatizacion de escritorio y agentes computer-use: el modelo puede recibir una captura de pantalla y devolver coordenadas del elemento a pulsar gracias a su rendimiento en ScreenSpot_v2 (88,2), lo que permite construir agentes que operan interfaces graficas mediante grounding visual.
- Procesamiento de documentos escaneados: extraccion de texto y estructura de facturas, formularios o contratos con OCR (OCRBench 76) y contexto de 32K tokens para documentos largos en una sola pasada.
- Analisis de informes financieros o cientificos con graficos: interpretacion de charts (ChartQA 83,3) y razonamiento sobre figuras para generar resumenes o responder preguntas sobre tendencias.
- Tutoria matematica asistida por imagen: resolucion de problemas fotografiados o diagramados con explicacion paso a paso gracias al modo reasoning y MathVista de 75,2.
- Asistente multimodal local en estaciones de trabajo sin conexion: despliegue con Ollama o LM Studio en una GPU de consumo mediante Q4_K_M o Q5_K_M, sin enviar imagenes a servicios en la nube.
- Automatizacion de QA visual y pruebas de UI: comparacion de capturas de pantalla entre versiones, deteccion de regresiones de layout y localizacion de controles en pipelines de integracion.
- Analisis de contenido visual en flujos de moderacion o catalogacion: descripcion de imagenes y extraccion de texto embebido en lotes usando llama.cpp o vLLM con el formato GGUF.

## Benchmarks y rendimiento

Resultados del modelo base (pre-cuantizacion) copiados de la model card, modo instruct/nothink:

| Benchmark | Phi-4-reasoning-vision-15B | force nothink | Phi-4-mm-instruct | Kimi-VL-A3B-Instruct | gemma-3-12b-it | Qwen3-VL-8B-Instruct-4K | Qwen3-VL-32B-Instruct-32K |
|---|---|---|---|---|---|---|---|
| AI2D_TEST | 84,8 | 84,7 | 68,6 | 84,6 | 80,4 | 82,7 | 85,0 |
| ChartQA_TEST | 83,3 | 76,5 | 23,5 | 87,0 | 39,0 | 83,1 | 84,0 |
| HallusionBench | 64,4 | 63,1 | 56,0 | 65,2 | 65,3 | 73,5 | 74,9 |
| MathVerse_MINI | 44,9 | 43,8 | 32,4 | 41,7 | 29,8 | 54,5 | 64,2 |
| MathVision_MINI | 36,2 | 34,2 | 20,0 | 28,3 | 31,9 | 45,7 | 60,5 |
| MathVista_MINI | 75,2 | 68,7 | 50,5 | 67,1 | 57,4 | 77,1 | 81,8 |
| MMMU_VAL | 54,3 | 52,0 | 42,3 | 52,0 | 50,0 | 60,7 | 70,6 |
| MMStar | 64,5 | 63,3 | 45,9 | 60,0 | 59,4 | 68,9 | 74,3 |
| OCRBench | 76,0 | 75,6 | 62,6 | 86,5 | 75,3 | 89,2 | 88,5 |
| ScreenSpot_v2 | 88,2 | 88,3 | 28,5 | 89,8 | 3,5 | 91,5 | 93,9 |

Resultados del modelo base en modo thinking:

| Benchmark | Phi-4-reasoning-vision-15B | force thinking | Kimi-VL-A3B-Thinking | gemma3-12b-it | Qwen3-VL-8B-Thinking-4K | Qwen3-VL-32B-Thinking-40K |
|---|---|---|---|---|---|---|
| AI2D_TEST | 84,8 | 79,7 | 81,2 | 80,4 | 83,5 | 87,2 |
| ChartQA_TEST | 83,3 | 82,9 | 73,3 | 39,0 | 78,0 | 79,1 |
| HallusionBench | 64,4 | 63,9 | 70,6 | 65,3 | 71,6 | 76,6 |
| MathVerse_MINI | 44,9 | 53,1 | 61,0 | 29,8 | 67,3 | 78,2 |
| MathVision_MINI | 36,2 | 36,2 | 50,3 | 31,9 | 43,1 | 58,6 |
| MathVista_MINI | 75,2 | 74,1 | 78,6 | 57,4 | 77,7 | 83,8 |
| MMMU_VAL | 54,3 | 55,0 | 60,2 | 50,0 | 59,3 | 72,2 |
| MMStar | 64,5 | 63,9 | 69,6 | 59,4 | 69,3 | 75,7 |
| OCRBench | 76,0 | 73,7 | 79,9 | 75,3 | 81,2 | 85,0 |
| ScreenSpot_v2 | 88,2 | 88,1 | 81,8 | 3,5 | 93,3 | 83,1 |

Nota: estas cifras corresponden al modelo base microsoft/Phi-4-reasoning-vision-15B antes de la cuantizacion; no se publican resultados de benchmarks medidos sobre los ficheros GGUF de ggufvault.

## Requisitos de hardware

- VRAM estimada para inferencia (15,12 B de parametros, aproximacion habitual de llama.cpp): Q8_0 en torno a 16-17 GB; Q6_K en torno a 12-13 GB; Q5_K_M en torno a 10-11 GB; Q4_K_M en torno a 9-10 GB. Debe sumarse la memoria del proyector visual (mmproj) y el margen para el contexto y las imagenes procesadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para Q8_0 y contextos largos; RTX 4090 (24 GB) permite Q8_0 y contextos amplios con holgura; RTX 3090/4080 (16-24 GB) cubren Q6_K y Q5_K_M.
- GPU de consumo: si cabe en consumer GPU. Q4_K_M y Q5_K_M son las opciones realistas para tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070) reduciendo contexto y resolucion de imagen; en 8 GB de VRAM solo sera viable con cuantizaciones mas agresivas del repositorio i1-GGUF (IQ4_XS, IQ3_M) y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con la API de llama.cpp (tag endpoints_compatible). El repositorio incluye mmproj para el modulo de vision.
- Tamano del repositorio completo: 48,7 GB, al contener todas las cuantizaciones estaticas; para descarga selectiva debe elegirse un unico fichero GGUF y su mmproj correspondiente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntos fuertes medidos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-reasoning-vision-15B (este) | 15,12 B | 32.768 | ChartQA 83,3; ScreenSpot_v2 88,2; MathVista 75,2; OCRBench 76,0 | MIT | GGUF estatico e iQuant; modelo base en Microsoft |
| Kimi-VL-A3B-Instruct / Thinking | no disponible (A3B, MoE) | no disponible | OCRBench 86,5; ChartQA 87,0 (instruct); MMStar 69,6 (thinking) | no disponible | modelo de referencia en la tabla de Microsoft |
| gemma-3-12b-it | 12 B (aprox.) | no disponible | MathVista 57,4; OCRBench 75,3; ScreenSpot_v2 3,5 | no disponible | modelo de referencia en la tabla de Microsoft |
| Qwen3-VL-8B-Instruct-4K | 8 B | 4K | MMMU 60,7; OCRBench 89,2; ScreenSpot_v2 91,5 | no disponible | modelo de referencia en la tabla de Microsoft |
| Qwen3-VL-32B-Instruct-32K | 32 B | 32K | MMMU 70,6; MathVision MINI 60,5; ScreenSpot_v2 93,9 | no disponible | modelo de referencia en la tabla de Microsoft |

En conjunto, Phi-4-reasoning-vision-15B destaca en ChartQA (83,3, por delante de Kimi-VL-A3B-Instruct y gemma-3-12b), en razonamiento matematico visual frente a gemma-3-12b (MathVista 75,2 frente a 57,4) y en GUI grounding frente a gemma-3-12b (88,2 frente a 3,5). Queda por detras de los Qwen3-VL de 8B y 32B en la mayoria de benchmarks y por detras de Kimi-VL en OCRBench y MMStar.

## Limitaciones y advertencias

- Modelo solo en ingles: el pipeline y los tags declaran `en`; el rendimiento multilingue (incluido espanol) no esta garantizado ni documentado.
- Contexto maximo de 32.768 tokens: suficiente para la mayoria de tareas visuales, pero inferior a las variantes de 40K de los modelos comparados; las imagenes de alta resolucion consumen tokens de contexto, reduciendo el espacio efectivo disponible.
- Riesgo de alucinacion en OCR y grounding: como todo VLM, puede transcribir texto inexistente o devolver coordenadas erroneas; OCRBench de 76 y HallusionBench de 64,4 indican margen de error relevante en entornos de alta precision.
- Las cifras de benchmarks son del modelo base sin cuantizar; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar la precision numerica y el rendimiento en tareas de OCR o grounding sensible.
- Licencia MIT: permisiva para uso comercial, pero se recomienda revisar los terminos del modelo base microsoft/Phi-4-reasoning-vision-15B por si imponen condiciones adicionales de uso responsable.
- El repositorio contiene multiples cuantizaciones (48,7 GB en total); descargar el fichero GGUF correcto junto a su mmproj es imprescindible para que la vision funcione.
- No se han publicado metricas de latencia o throughput para los ficheros GGUF, por lo que la planificacion de produccion debe medirse en el entorno objetivo.
- El soporte de tool calling, agentes complejos o audio no esta documentado en la informacion proporcionada y no debe asumirse.
- El template ChatML requiere `--jinja` en llama.cpp y el uso correcto de los tokens de parada `<|im_end|>`/`<|im_start|>`; una configuracion erronea degrada la coherencia de la salida.
- Los ficheros se publicaron el 22-12-2026 y se actualizaron el 29-12-2026; con 0 likes y 4.418 descargas, la adopcion es temprana y conviene verificar la integridad de los ficheros antes de uso en produccion.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/ggufvault/Phi-4-reasoning-vision-15B-GGUF
- Repositorio i1-GGUF (quants ponderados iMatrix): https://huggingface.co/ggufvault/Phi-4-reasoning-vision-15B-i1-GGUF
- Organizacion ggufvault: https://huggingface.co/ggufvault
- Modelo base Microsoft: https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B
- Linea upstream Phi-4-reasoning: https://huggingface.co/microsoft/Phi-4-reasoning
- llama.cpp: https://github.com/ggml-org/llama.cpp
