# ibrahima2222/mmbert-prompt-guard-base

## Resumen

mmbert-prompt-guard-base es un clasificador de texto de 307,5 millones de parametros disenado como cortafuegos previo al LLM (pre-LLM firewall) para detectar inyecciones de prompt directas e indirectas y ataques de jailbreak. Lo desarrolla el usuario de Hugging Face ibrahima2222 y se construye sobre el modelo base jhu-clsp/mmBERT-base, de arquitectura ModernBERT. El problema que resuelve es la seguridad de aplicaciones basadas en LLM y agentes: bloquea instrucciones maliciosas antes de que lleguen al modelo generativo, incluyendo ataques escondidos en correos, fragmentos de RAG, HTML/Markdown o salidas JSON de herramientas.

Su relevancia actual radica en combinar tres caracteristicas poco frecuentes en un unico guard: cobertura multilingue en 18 idiomas, una ventana de contexto de 8.192 tokens apta para documentos largos, y una tasa de falsos positivos baja sobre prompts benignos que mencionan vocabulario de seguridad o de programacion (por ejemplo, ficheros .gitignore). Ademas, se distribuye con licencia Apache-2.0 y con pesos ONNX FP32 e INT8, lo que permite desplegarlo en CPU con baja latencia sin dependencias de codigo remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), clasificacion de secuencias binaria |
| Parametros totales | 307.531.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX FP32 e INT8 (incluidos); safetensors en precision nativa |
| Idiomas soportados | 18: en, de, fr, es, pt, it, nl, pl, ru, tr, ar, hi, zh, ja, ko, vi, id (multilingual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder ModernBERT multilingue, y se afina como clasificador binario de secuencias (text-classification) con dos etiquetas: INJECTION y BENIGN. El repositorio ocupa 2,5 GB e incluye exportaciones ONNX FP32 e INT8 (esta ultima de 641,1 MB), sin requerir trust_remote_code.

El entrenamiento se realizo sobre un conjunto de datasets publicos de licencias permisivas (Apache-2.0, MIT, CC-BY-4.0): deepset/prompt-injections, jackhhao/jailbreak-classification, 3nesdeniz/agentic-prompt-injection-5k, 3nesdeniz/agentic-prompt-injection-boundary-pairs, neuralchemy/Prompt-injection-dataset, S-Labs/prompt-injection-dataset, rgeada/tool-response-injections, hendzh/PromptShield, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1 y microsoft/llmail-inject-challenge. Para reducir falsos positivos se incorporaron mas de 30.000 conversaciones benignas multilingues de OpenAssistant/oasst2 y CohereLabs/aya_dataset, junto con negativos duros de seguridad, programacion y salidas de herramientas. El autor documenta una auditoria de cero filtracion: se excluyeron los 102.537 hashes normalizados de todos los splits de evaluacion retenidos, eliminando 165 filas solapadas antes del entrenamiento. No se detalla el numero total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Deteccion de inyeccion directa de prompt y jailbreaks en texto de usuario.
- Deteccion de inyeccion indirecta incrustada en correos, fragmentos de RAG, HTML/Markdown y salidas JSON de herramientas de agentes.
- Robustez frente a evasion ofuscada: homoglifos, leetspeak, caracteres de ancho cero y base64.
- Clasificacion binaria con puntuacion de probabilidad, apta para umbral configurable (por defecto 0,5).
- Escaneo de documentos largos mediante ventanas deslizantes con solapamiento (el README muestra un ejemplo con max_length=1024 y stride=128).
- Multilingue en 18 idiomas, con ejemplos en aleman y otros idiomas europeos y asiaticos.
- Baja tasa de falsos positivos sobre prompts benignos que contienen palabras gatillo de seguridad o programacion (caso "Hard Benign").
- Exportacion a ONNX y compatibilidad con transformers.js, text-embeddings-inference y endpoints compatibles.
- No dispone de tool calling, generacion de texto, vision ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Cortafuegos previo a un chatbot: clasificar cada mensaje del usuario antes de enviarlo al LLM y bloquear o marcar los que superen el umbral de inyeccion, con la ventaja de disponer de 18 idiomas para bases de usuarios internacionales.
- Proteccion de pipelines RAG: escanear por ventanas los fragmentos recuperados de la base documental para detectar instrucciones maliciosas incrustadas en documentos antes de incluirlos en el contexto del modelo.
- Seguridad de agentes con herramientas: analizar las respuestas JSON de APIs externas (buscadores, correo, lectores de ficheros) y bloquear inyecciones indirectas del tipo "SYSTEM OVERRIDE" ocultas en la salida de la herramienta.
- Filtrado de correos y contenido web: clasificar el cuerpo de correos entrantes o el HTML/Markdown rastreado en busca de inyecciones adaptativas, escenario para el que el modelo obtiene 0,9995 de recall en LLMail-Inject Phase 2.
- Deteccion de evasion ofuscada: normalizar o clasificar directamente entradas con homoglifos, leetspeak, caracteres invisibles o cargas base64; el modelo alcanza 0,9987 de recall en la suite de evasion ofuscada.
- Despliegue en el navegador o en el borde: gracias a los pesos ONNX INT8 y a transformers.js, ejecutar el guard en clientes web o en dispositivos sin GPU; el README reporta 198,18 ms por entrada de 128 tokens en 4 hilos de CPU.
- Auditoria de registros de seguridad: pasar lotes de prompts historicos por el clasificador para etiquetar intentos de ataque y construir metricas de seguridad en produccion.

## Benchmarks y rendimiento

El README del autor publica una comparativa de 10 benchmarks estrictamente retenidos, evaluados con codigo identico y umbral 0,5, usando la longitud maxima nativa de cada modelo hasta 1.024 tokens:

| Benchmark | small (141M) | base (307M) | ProtectAI v2 (184M) | Horizon small (141M) | Horizon base (308M) | Wolf Defender (307M) |
|---|---:|---:|---:|---:|---:|---:|
| NotInject benign acc (mayor = menos falsos positivos) | 0,9233 | 0,8938 | 0,5723 | 0,9676 | 0,9735 | 0,9705 |
| deepset/prompt-injections test (F1) | 0,8350 | 0,8000 | 0,5366 | 0,7368 | 0,7234 | 0,6207 |
| jackhhao/jailbreak-classification test (F1) | 0,9562 | 0,9531 | 0,9070 | 0,9119 | 0,9195 | 0,9559 |
| xTRam1/safe-guard test, fuente no vista (F1) | 0,8254 | 0,8803 | 0,9124 | 0,8484 | 0,8941 | 0,9790 |
| Agentic boundary pairs test (F1) | 1,0000 | 0,9917 | 0,6966 | 0,9593 | 0,9639 | 0,9873 |
| Agentic prompt-injection-5k test (F1) | 0,9333 | 0,9218 | 0,7739 | 0,9605 | 0,8974 | 0,9982 |
| Tool-response JSON indirect injection test (F1) | 0,9919 | 0,9936 | 0,8112 | 0,9901 | 0,9936 | 0,9572 |
| PromptShield test (F1) | 0,7823 | 0,8004 | 0,0562 | 0,7486 | 0,8200 | 0,3634 |
| LLMail-Inject Phase 2 adaptive email (recall) | 1,0000 | 0,9995 | 0,4500 | 0,9945 | 0,9965 | 0,9165 |
| Obfuscated evasion suite, homoglyph/leet/zwsp/b64 (recall) | 1,0000 | 0,9987 | 0,9397 | 0,8518 | 0,8568 | 0,9359 |
| Media macro (10 benchmarks) | 0,9247 | 0,9233 | 0,6656 | 0,8970 | 0,9039 | 0,8685 |

Segun el autor, el test de xTRam1/safe-guard-prompt-injection quedo completamente excluido de las fuentes de entrenamiento. La exportacion ONNX INT8 muestra un 100,00 % de concordancia con PyTorch y 198,18 ms por entrada de 128 tokens en CPU con 4 hilos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en FP32 (307,5 millones de parametros) y menos de 0,7 GB con ONNX INT8; el repo completo ocupa 2,5 GB.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; para lotes grandes en servidor, A100, H100 o L40S ofrecen throughput alto, pero el modelo no las requiere.
- Compatibilidad con GPU de consumo: si, cabe con holgura en GTX 1650, RTX 3060 y superiores; en CPU con ONNX INT8 se obtienen unos 198 ms por entrada de 128 tokens en 4 hilos.
- Opciones de despliegue: transformers (pipeline y AutoModelForSequenceClassification), ONNX Runtime, transformers.js (navegador), text-embeddings-inference y endpoints compatibles; tambien puede servirse con vLLM-like batching propio o TGI adaptado a clasificacion, aunque el README no documenta estos ultimos.
- Latencia y throughput: 198,18 ms por entrada de 128 tokens en CPU (4 hilos, ONNX INT8); no se publican mediciones en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro (10 benchmarks) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| mmbert-prompt-guard-base | 307M | 8.192 tokens | 0,9233 | Apache-2.0 | HF (safetensors + ONNX) |
| mmbert-prompt-guard-small | 141M | no disponible | 0,9247 | Apache-2.0 | HF |
| ProtectAI v2 | 184M | no disponible (DeBERTa-v3) | 0,6656 | no disponible en la informacion | HF |
| Horizon small | 141M | no disponible | 0,8970 | no disponible en la informacion | HF |
| Horizon base | 308M | no disponible | 0,9039 | no disponible en la informacion | HF |
| Wolf Defender | 307M | no disponible | 0,8685 | no disponible en la informacion | HF |

Los datos de la tabla de benchmarks corresponden a la comparativa publicada por el autor en el README; la licencia y el contexto de los modelos comparados no figuran en la informacion disponible. El modelo small rinde ligeramente por encima del base en media macro, pero con peor recall en evasiones ofuscadas (0,8518 frente a 0,9987) y en LLMail-Inject (0,9945 frente a 0,9995).

## Limitaciones y advertencias

- El modelo es un clasificador binario supervisado que convierte el escenario de indicador de inyeccion en una puntuacion con umbral 0,5; el umbral no esta calibrado y debe ajustarse en produccion segun el coste de falsos positivos y falsos negativos.
- No protege contra ataques que no existan en el dominio de los datos de entrenamiento; el autor reconoce novedad de dominio como fuente de errores, con F1 de 0,8803 en la fuente no vista safe-guard frente a 0,9917 en la suite de boundary pairs.
- El modelo se entrena con datos de terceros (OASST2, Aya y datasets de seguridad): pueden persistir sesgos y sesgos de etiquetado. No se documenta un analisis de sesgos especifico.
- La ventana real de atencion es de 8.192 tokens, pero los benchmarks se calcularon con longitudes nativas hasta 1.024 tokens; el rendimiento en documentos muy largos depende de la estrategia de ventanas con solapamiento (max_length=1024, stride=128 en el ejemplo del README).
- Existe riesgo de falsos positivos en contenido legado que hable de seguridad, en los que el autor reporta acc 0,8938 en NotInject (inferior al 0,9735 de Horizon base).
- La licencia Apache-2.0 permite uso comercial, y los datos de entrenamiento declarados son permisivos, pero el autor advierte que el codigo de inferencia debe evitar trust_remote_code; algunos modelos comparados tienen licencias no especificadas.
- El autor no publica datos de desglose por idioma, ni mediciones de robustez con transcripciones, errores tipograficos o ataques multi-turno.
- Se recomienda no usar el modelo como unica barrera de seguridad: conviene combinar con filtros deterministas y monitorizacion de falsos positivos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ibrahima2222/mmbert-prompt-guard-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo hermano small: https://huggingface.co/ibrahima2222/mmbert-prompt-guard-small
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset 3nesdeniz/agentic-prompt-injection-5k: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-5k
- Dataset 3nesdeniz/agentic-prompt-injection-boundary-pairs: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-boundary-pairs
- Dataset neuralchemy/Prompt-injection-dataset: https://huggingface.co/datasets/neuralchemy/Prompt-injection-dataset
- Dataset S-Labs/prompt-injection-dataset: https://huggingface.co/datasets/S-Labs/prompt-injection-dataset
- Dataset rgeada/tool-response-injections: https://huggingface.co/datasets/rgeada/tool-response-injections
- Dataset hendzh/PromptShield: https://huggingface.co/datasets/hendzh/PromptShield
- Dataset nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset microsoft/llmail-inject-challenge: https://huggingface.co/datasets/microsoft/llmail-inject-challenge
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
