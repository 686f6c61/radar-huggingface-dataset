# dakeldani/RED-SNOW-5.3-Flash-EXL3-4bpw

## Resumen

RED-SNOW-5.3-Flash-EXL3-4bpw es una cuantizacion EXL3 a 4,0 bits por peso (bpw) del modelo Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16, un fine-tune de red-team y ciberseguridad derivado de GLM-5.3-Flash. La publica el usuario dakeldani en Hugging Face y esta pensada para ejecutarse con el stack TensorFold de GLM-5.3-Flash sobre dos equipos NVIDIA DGX Spark (GB10) en tensor paralelismo TP=2.

El modelo conserva la arquitectura MoE del GLM-5.3-Flash original, con 87.811.119.966 parametros segun los metadatos del Hub, y una ventana de contexto de 1.048.576 tokens segun la validacion del motor. Unicamente se cuantizan los expertos enrutados (mas la capa MTP); el resto de tensores (atencion, expertos compartidos, embeddings, lm_head, torre de vision y normas) se mantiene en BF16, lo que reduce la perdida de fidelidad a unos 0,015 de divergencia KL.

Su relevancia practica es doble: por un lado ofrece un checkpoint de 164 GiB con decodificacion de hasta 35,41 tok/s por flujo y una tasa de acierto del 97,7 % en la bateria de calidad propia; por otro, documenta todo el proceso de cuantizacion, verificacion e inferencia con evidencia reproducible, algo poco habitual en publicaciones comunitarias de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM-5.3-Flash) con capa MTP y torre de vision |
| Parametros totales | 87.811.119.966 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (segun validacion del motor TensorFold) |
| Tipos de cuantizacion | EXL3 4,0 bpw en expertos enrutados (capas 3-44) y capa MTP (capa 45); salida en BF16 del resto de componentes, codebook MCG, head_bits 16, embed_bits 16, vision_bits 16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3/MCG, 120 shards, 175.622.979.576 bytes, ~164 GiB) |

## Arquitectura y entrenamiento

El checkpoint deriva de `Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16`, revision `c0a7b6e3`, que es a su vez un fine-tune de red-team de GLM-5.3-Flash. La arquitectura mantiene el patron MoE del modelo original: 288 expertos triangulares y 3 proyecciones por capa en las capas 3 a 45, con una capa MTP adicional. La cuantizacion se realizo con exllamav3 v1.6.6 mediante `convert.py` y la receta `experts4.yaml` (target_bpw 4,0, `"*": 16`, expertos a 4 bits y calibracion estandar), con los ajustes `--bits 4.0 --codebook mcg --head_bits 16 --embed_bits 16 --mtp_bits 4 --vision_bits 16 --cal_rows 250 --cal_cols 2048`.

Los expertos enrutados (`gate_proj`, `up_proj`, `down_proj`) se cuantizaron directamente desde BF16, de modo que solo sufrieron un redondeo. El layout TensorFold GLM EXL3 almacena `trellis` I16 de forma `[K/16, N/16, 64]`, `suh`/`svh` en F16 y marcadores `.mcg` I32 con valor `0xCBAC1FED`; los pesos `.weight` de los expertos no existen en el repositorio. Un total de 150.226 tensores repartidos en 120 shards. No se dispone de informacion sobre el dataset de entrenamiento, el volumen de tokens, ni si el modelo original utilizo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso en modo thinking.
- Soporte de tool calling y function calling forzado, verificado en la validacion (`thinking-on`, tool call forzado y prompt con imagen PNG respondidos).
- Capacidades multimodales de vision: la torre de vision se conserva en BF16 y se valido un prompt con imagen PNG.
- Modo de razonamiento extendido (thinking), con etiquetas think en la plantilla del modelo fuente.
- Contexto de hasta 1.048.576 tokens segun la validacion del motor.
- Orientado a tareas de red-team y pentesting autorizado, con menor rechazo que el modelo base ante peticiones de seguridad ofensiva.
- Plantilla de chat propia (`chat_template.jinja`) que inserta un system prompt de operador; configuracion de generacion con temperatura 0,7 y top_p 0,95.
- Idiomas concretos no disponibles en la model card.

## Casos de uso

- Pentesting autorizado y red team: el modelo acepta peticiones de evaluacion ofensiva que un modelo alineado rechazaria, y su contexto de 1.048.576 tokens permite analizar conjuntos completos de logs y salidas de escaneo en una sola pasada.
- Analisis de logs de seguridad y triaje de alertas: la ventana de contexto permite cargar trazas extensas, correlacionar eventos de firewall, IDS y SIEM, y generar resumenes o lineas temporales.
- Revision de configuraciones y auditoria de codigo con herramientas: el soporte de tool calling permite encadenar llamadas a escaneres (Semgrep, Nuclei, nmap) y sintetizar hallazgos en cada paso.
- Generacion de reglas y firmas de deteccion: a partir de muestras y descripciones textuales, el modelo puede redactar reglas YARA, Sigma o Suricata y explicar la justificacion de cada condicion.
- Asistentes de analisis de vulnerabilidades con imagenes: la torre de vision permite analizar capturas de paneles, diagramas de red o capturas de pantalla de consolas junto al texto del caso.
- Documentacion de informes y playbooks: con el plantilla de operador integrada y la configuracion de generacion predefinida, se puede generar documentacion de hallazgos, guiones de respuesta a incidentes y matrices de mitigacion.
- Evaluacion comparativa y study de decodificacion especulativa: la capa MTP cuantizada y el layout TensorFold documentado lo hacen util como banco de pruebas para medir el impacto de cuantizar expertos en modelos MoE grandes.

## Benchmarks y rendimiento

Validacion cuantitativa del propio autor (suite de calidad Sparkdash, 2026-12-26 UTC):

| Categoria | Aciertos | Total | % | IC 95 % |
|---|---:|---:|---:|---|
| qa | 149 | 150 | 99,3 | 96,3-99,9 |
| reason | 198 | 200 | 99,5 | 97,2-99,9 |
| arith | 198 | 200 | 99,0 | 96,4-99,7 |
| track | 65 | 86 | 92,9 | 84,3-96,9 |
| Global | | | 97,7 | 95,9-99,1 |

Fidelidad frente al BF16 de origen (panel oculto de 25 contextos x 2.048 tokens, 51.175 posiciones evaluadas):

| Metrica | Valor | Mejor |
|---|---:|---|
| Divergencia KL (fuente -> cuant) | 0,014992 | menor |
| Acuerdo top-1 de token | 96,43 % | mayor |
| KL por token (mediana / p95 / p99 / p99,9 / max) | 0,000887 / 0,05466 / 0,21781 / 1,14977 / 4,77395 | menor |

Decodificacion en 2 DGX Spark (TP=2), concurrencia 1-4, modo thinking, 400 tokens:

| Concurrencia | tok/s por flujo | tok/s agregado | TTFT ms |
|---:|---:|---:|---:|
| 1 | 35,41 | 35,41 | 388,8 |
| 2 | 19,25 | 38,05 | 600,8 |
| 3 | 15,63 | 45,99 | 798,9 |
| 4 | 13,63 | 52,76 | 1.017,0 |

Prefill (metodo TTFT, 3 muestras):

| Tokens de prompt | Prefill tok/s |
|---:|---:|
| 4.294 | 1.471,78 |
| 8.390 | 1.399,3 |
| 16.579 | 1.360,44 |
| 32.966 | 1.337,25 |
| 65.736 | 1.323,0 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 83,61 GiB por rango en una configuracion TP=2 (dos DGX Spark GB10); el checkpoint completo ocupa ~164 GiB en disco. En una sola GPU no se documenta despliegue.
- GPU recomendadas: dos NVIDIA DGX Spark (GB10) con enlace directo entre host y driver NVIDIA R580 o superior.
- No cabe en GPU consumer en la configuracion validada.
- Opciones de despliegue: TensorFold v1.4.10 con la receta `red-snow-5.3-flash-dgx-spark-tp2`, endpoint compatible con OpenAI en `http://<head>:8888/v1`. No hay informacion de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga del checkpoint en 147-154 s con digest en cache (225 s en el primer arranque); decodificacion 35,41 tok/s por flujo a concurrencia 1 y 52,76 tok/s agregados a concurrencia 4; TTFT entre 388,8 y 1.017,0 ms; prefill entre 1.323,0 y 1.471,78 tok/s.
- Iconos de verificacion: `tensorfold verify` pasa 4/4 (repeat, drafted, resumed, concurrent).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RED-SNOW-5.3-Flash-EXL3-4bpw | 87.811.119.966 | 1.048.576 | EXL3 4,0 bpw (expertos) | MIT | Hugging Face, 125 descargas |
| Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16 | no disponible | no disponible | BF16 | no disponible | modelo base en Hugging Face |
| GLM-5.3-Flash (zai-org/GLM-5.3-Flash-BF16) | no disponible | no disponible | BF16 | MIT | modelo original |
| sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark | no disponible | no disponible | EXL3 4,0 bpw | MIT | Hugging Face |

## Limitaciones y advertencias

- Modelo de red-team disenado para trabajo ofensivo autorizado: su alineacion reducida implica riesgo real de uso indebido y responsabilidad legal del operador.
- No se han publicado datos de sesgos ni de idiomas soportados; el rendimiento fuera del ingles y castellano no esta verificado.
- Riesgo de alucinacion estandar de modelos de lenguaje, agravado en tareas de seguridad porque una regla o analisis erroneo puede producir falsos negativos.
- La cuantizacion de expertos a 4,0 bpw reduce la fidelidad: divergencia KL de 0,014992 y acuerdo top-1 del 96,43 %, con un maximo de KL por token de 4,77395 que indica casos puntuales de degradacion.
- Requiere hardware muy especifico (2x DGX Spark GB10) y un stack de inferencia propio; no hay rutas validadas con vLLM, llama.cpp u Ollama.
- El contexto maximo de 1.048.576 tokens esta validado en el motor TensorFold, pero no se documentan tiempos de latencia a esa longitud.
- La plantilla de chat inserta un system prompt de operador propio, lo que puede alterar el comportamiento frente a la plantilla generica del modelo base.
- Licencia MIT heredada: permite uso comercial, pero las implicaciones legales de las salidas ofensivas recaen sobre quien despliega el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/dakeldani/RED-SNOW-5.3-Flash-EXL3-4bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16
- TensorFold: https://github.com/ashhart/TensorFold
- Receta de despliegue: https://github.com/dakeldani/red-snow-5.3-flash-dgx-spark-tp2
- Receta base de referencia: `sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark` (MIT)
- Modelo original: `zai-org/GLM-5.3-Flash-BF16` (MIT)
- Suite de fidelidad: malaiwah quant-fidelity-suite (MIT)
