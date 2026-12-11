# johnlockejrr/Cyber-Frost-35B-MLfix-v3.1-Basalt

## Resumen

Cyber-Frost-35B-MLfix-v3.1-Basalt es un empaquetado de inferencia del modelo Cyber-Frost-35B, un modelo de lenguaje y vision de arquitectura Mixture of Experts (MoE) construido sobre la base Qwen4-35B-A3B, especializado en ciberseguridad y con soporte multilingue ampliado. Lo publica el usuario johnlockejrr en Hugging Face, partiendo del modelo original de Blackfrost-AI y aplicando una correccion multilingue mediante la fusion de un adaptador LoRA de rango 37 sobre la capa de salida.

El modelo se distribuye como un unico fichero autocontenido de 34,4 GB (32,0 GiB) en formato propietario Basalt, pensado para el motor de inferencia local Basalt sobre GPUs NVIDIA Blackwell (sm_120). Incluye pesos, tokenizador, protocolo de chat, torre de vision y dos drafters de decodificacion especulativa (el MTP propio del modelo y el DFlash 2 de Blackfrost). La ventana de contexto alcanza hasta 1.048.576 tokens, con un valor por defecto de 8.192.

Su relevancia actual radica en tres factores: la cuantizacion agresiva en NVFP4 para los expertos que permite ejecutar un modelo de 35B en una sola tarjeta Blackwell de 32 GB (o de 16 GB con desbordamiento a RAM del sistema), el soporte multimodal imagen-video-texto, y la correccion multilingue que reduce fugas de caracteres chinos y mezclas de alfabetos en mas de 60 idiomas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen4-35B-A3B, con torre de vision |
| Parametros totales | 35B (aproximado, segun denominacion del modelo) |
| Parametros activos | 3B (aproximado, segun denominacion A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (por defecto 8.192 via `--max-context`) |
| Tipos de cuantizacion | Expertos NVFP4 (least squares), proyecciones densas int8, cabeza de salida int8, filas de hiperconexion FP8, tabla n-gram IQ4_NL, drafter cuantizado (Q8_0 y BF16) |
| Idiomas soportados | en, ko, ja, zh, de, fr, es, pt, it, nl, pl, ru, uk, el, ar, he, th, vi (18 declarados; la correccion multilingue cubre mas de 60) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (fichero unico `.basalt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts derivada de Qwen4-35B-A3B, con aproximadamente 35B parametros totales y 3B activos por token. Incorpora una torre de vision que procesa imagenes de hasta 16.384 tokens fusionados y video de hasta 12.288 tokens por defecto (ampliable a 262.144 mediante `--video-max-tokens`). El pipeline declarado es image-text-to-text.

El empaquetado parte del modelo BF16 Blackfrost-AI/Cyber-Frost-35B, que ya incluia la actualizacion oficial de pesos MTP de Qwen4 del 7 de diciembre de 2026 (31 tensores `mtp.*` sustituidos por los pesos MTP mas rapidos de Alibaba). Sobre esa base se fusiono el adaptador LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.1 (rango 37, alpha 37, escala 1.0) unicamente en `lm_head.weight`, reescribiendo solo el shard que contiene esa matriz. Posteriormente se convirtio con la receta Qwen4 de Basalt en cuatro pasos: expertos NVFP4, densas int8, cabeza int8 con hiperconexion FP8 y drafter DFlash 2, finalizando con `--one-copy`.

La innovacion tecnica principal es la decodificacion especulativa con verificacion: el drafter DFlash 2 genera bloques de 8 tokens (7 nuevos por pasada) a partir de las capas 19, 23, 27, 31 y 35 del modelo objetivo, y los tokens redactados se verifican, de modo que la salida greedy es identica bit a bit con o sin drafting. En una tarjeta se usa DFlash 2 por defecto; en multi-tarjeta se usa el drafter MTP.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento configurable (`reasoning_effort: xhigh` recomendado por el release original).
- Comprension de imagenes y video (image-text-to-text), con hasta 16.384 tokens fusionados por imagen y 12.288 por video por defecto.
- Capacidades multilingues en 18 idiomas declarados y correccion de fugas de guion y alfabeto en mas de 60 idiomas gracias al adaptador Multilingual Fix v3.1.
- Supresion de caracteres Hanzi no deseados en idiomas no chinos, mezclas de alfabetos y terminos en ingles no justificados, preservando prestamos linguisticos intencionales.
- Bloqueo de tokens de glifo roto (U+FFFD) en la deteccion cirilica.
- Especializacion declarada en ciberseguridad (tag `cybersecurity`).
- Decodificacion especulativa con verificacion para acelerar la generacion sin alterar la salida.
- Compatibilidad con API compatible con OpenAI y Anthropic a traves del motor Basalt.
- Soporte de hasta 64 peticiones concurrentes en el servidor Basalt.
- No se documenta explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Analisis de seguridad y triaje de incidentes: el modelo puede procesar informes extensos y trazas de red gracias a su ventana de contexto de hasta 1.048.576 tokens, resumiendo y clasificando hallazgos en un solo paso sin truncar el material de entrada.
- Revision de codigo y deteccion de vulnerabilidades: su especializacion en ciberseguridad y el soporte de contexto largo permiten analizar repositorios completos o parches de seguridad y senalar patrones de riesgo.
- Procesamiento de documentacion tecnica multilingue: con 18 idiomas declarados y la correccion de fugas de guion, es adecuado para traducir o resumir manuales de seguridad en aleman, ruso, japones o arabe sin contaminacion de caracteres de otros alfabetos.
- Analisis de capturas de pantalla y video para forense digital: la torre de vision permite interpretar imagenes de interfaces, paneles de administracion o grabaciones de video de hasta 262.144 tokens para documentar evidencias.
- Asistente local de ciberseguridad en estaciones de trabajo: al caber en una tarjeta Blackwell de 16 GB con desbordamiento de expertos a RAM, permite desplegar un asistente sensible a datos que no deben salir de la red corporativa.
- Generacion de informes de cumplimiento y auditoria: el contexto largo y el modo de razonamiento permiten consolidar normativas, registros y evidencias en un unico documento estructurado.
- Atencion al cliente tecnica multilingue: el modelo puede gestionar conversaciones multi-turno con contexto largo y en varios idiomas, manteniendo coherencia de guion en entornos con mezcla de idiomas.

## Benchmarks y rendimiento

La model card incluye unicamente mediciones del adaptador Multilingual Fix sobre el modelo base stock `Qwen4-35B-A3B-UD-IQ3_S` en llama.cpp, no sobre Cyber-Frost ni sobre este empaquetado Basalt. Se reproducen como referencia del efecto del adaptador, no como rendimiento de este modelo.

| Medida | Stock UD-IQ3_S | + Multilingual Fix |
|---|---:|---:|
| Fugas de ingles en aleman por 1.000 palabras (v3.0) | 1.79 | 0.64 |
| Otras fugas de ingles en latinas de la UE (v3.0) | 5/13 | 0/14 |
| Palabras sueltas en ingles en cirilico (v3.1) | 69 | 4 |
| Empalmes de alfabetos mixtos (v3.1 cirilico/griego) | 6 | 1 |
| Terminos en ingles justificados en prompts dificiles DE/FR | — | 38/38 |
| Fugas de Hanzi en thai, tradicional taiwanes, coreano, japones y griego | altas | 0 en esos conjuntos |
| Todos los 24 grupos asiaticos, Hanzi | 48/271 | 0/269 |
| MMLU (300) | no disponible | no disponible |

No se han publicado resultados de benchmarks de rendimiento general (MMLU, HumanEval, GSM8K) del modelo Cyber-Frost-35B ni de este empaquetado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 34,4 GB (32,0 GiB). En una tarjeta Blackwell de 32 GB caben todos los expertos en VRAM; en una de 16 GB los expertos que no caben permanecen en RAM del sistema.
- GPU recomendadas: tarjetas NVIDIA Blackwell (sm_120), tanto de 32 GB como de 16 GB. No se documenta soporte para arquitecturas anteriores (Ampere, Hopper) en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas Blackwell de 16 GB o 32 GB, con la salvedad del desbordamiento a RAM en las de 16 GB.
- Opciones de despliegue: exclusivamente el motor Basalt 0.7.0 o superior. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Se documenta soporte de hasta 64 peticiones concurrentes y la decodificacion especulativa con DFlash 2 (bloques de 8, 7 tokens nuevos por pasada) como mecanismo de aceleracion, pero sin cifras de rendimiento.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de sus alternativas directas en la informacion proporcionada. La comparacion se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-MLfix-v3.1-Basalt | 35B totales / 3B activos (MoE) | 1.048.576 | Apache 2.0 | Basalt (unico) | Hugging Face, 101 descargas |
| Blackfrost-AI/Cyber-Frost-35B (base) | 35B totales / 3B activos (MoE) | no disponible | no disponible | BF16 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base original) | 35B totales / 3B activos (MoE) | no disponible | no disponible | safetensors | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (adaptador) | rango 37 sobre lm_head | no aplica | no disponible | PEFT | Hugging Face |

No se dispone de datos de benchmarks comparativos que permitan contrastar el rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Dependencia exclusiva del motor Basalt 0.7.0 o superior y de GPUs NVIDIA Blackwell (sm_120); no es portable a otros runtimes ni a GPUs de generaciones anteriores segun la informacion disponible.
- El formato Basalt es propietario y unico; no hay pesos en safetensors ni GGUF en este repositorio, lo que limita la reutilizacion fuera del ecosistema Basalt.
- El modelo base es una modificacion no oficial de Qwen4; la calidad y las garantias del modelo original pueden no preservarse.
- La correccion multilingue se aplica solo sobre `lm_head.weight`; no corrige sesgos o deficiencias en otras capas del modelo.
- Los benchmarks del adaptador se midieron sobre un modelo stock distinto (UD-IQ3_S en llama.cpp), no sobre este empaquetado, por lo que el efecto real de la correccion en este fichero no esta verificado.
- El modelo esta especializado en ciberseguridad; su uso en dominios ajenos puede producir respuestas menos fiables.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador tienen terminos propios que no se detallan en la informacion disponible; conviene verificar las licencias de los modelos de origen antes de un despliegue en produccion.
- El valor por defecto de contexto es 8.192 tokens; usar la ventana completa de 1.048.576 requiere configuracion explicita y probablemente mayor consumo de memoria KV (mitigable con `--kv int8`).
- El repositorio tiene solo 101 descargas y 4 likes, lo que indica poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Cyber-Frost-35B-MLfix-v3.1-Basalt
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Drafter DFlash 2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Adaptador Multilingual Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Discusion del adaptador (credito a @AVTamara): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
- Articulo del adaptador: https://lost.plus/qwen4-lora?lang=en
- Motor Basalt: https://github.com/jesdga95/basalt
- Receta de conversion Qwen4 (referencia interna del repo Basalt): `docs/model-file/qwen4-35b-a3b.md`
