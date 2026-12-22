# Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF

## Resumen

AETHOS Shogun-20B-Apex es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Luminia Privacy Labs, derivado del modelo base OBLITERATUS/Qwen4-35B-A3B-OBLITERATED mediante una cirugia de poda de expertos (expert pruning) que reduce el numero de expertos activos de 256 a 144 en las 40 capas del decodificador. El resultado es un modelo de aproximadamente 21.000 millones de parametros en GPU (mas una tabla de embeddings por capa de unos 20.000 millones de parametros residente en CPU), distribuido en formato GGUF con cuantizacion Q6_K y un requisito de VRAM de 16,05 GiB para los pesos del decodificador.

El modelo esta orientado a cargas de trabajo de razonamiento intensivo, matematicas, criptoanalisis, ciberseguridad autorizada y generacion de codigo, con soporte nativo de contexto largo de hasta 1.048.576 tokens y capacidades de tool calling compatible con la API de OpenAI. Su propuesta de valor es ofrecer un rendimiento de 50,8 tokens por segundo en una GPU de 24 GB (NVIDIA L4) y entre 67 y 89 tokens por segundo en una A100-80GB a contexto completo, manteniendo una ventana de contexto de 393K en 24 GB.

La version v2.0 incorpora un ajuste de disciplina agentica en contexto largo (Pass-3 Long-Context Agentic Healing) que elimina bucles de llamadas a herramientas en prompts de mas de 30K tokens, junto con una plantilla de chat publicada en texto plano y verificable mediante SHA-256. La licencia es Apache 2.0 y los idiomas soportados son ingles, neerlandes y frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion hibrida de 40 capas; expert pruning de 256 a 144 expertos |
| Parametros totales | 41.416.029.312 (metadatos del Hub); ~21B en decodificador GPU + ~20B en tabla `per_layer_token_embd` residente en CPU |
| Parametros activos | No disponible (144 expertos MoE activos por token, sin cifra exacta publicada) |
| Longitud de contexto | 1.048.576 tokens (1M nativo); 393K verificado en GPU de 24 GB |
| Tipos de cuantizacion | Q6_K (0% Q4); KV cache en Q8_0 segun benchmarks |
| Idiomas soportados | Ingles (en), neerlandes (nl), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `aethos-shogun-20b-apex-Q6_K.gguf`, 16,05 GiB) |

## Arquitectura y entrenamiento

El modelo parte de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un modelo MoE de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos. Luminia Privacy Labs aplica una cirugia de poda de expertos que reduce de 256 a 144 expertos por capa en las 40 capas del decodificador, manteniendo intacta la atencion hibrida de 40 capas. La arquitectura Qwen4 incluye una tabla de embeddings por capa (`per_layer_token_embd`) de aproximadamente 20.000 millones de parametros que se ejecuta como busqueda indexada O(1) en CPU, permitiendo que las 40 capas de computo permanezcan al 100% en GPU con `-ngl 99`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable es el mecanismo de auto-verificacion interno denominado `[PALAMEDES-META]`, un pre-paso ligero que revisa afirmaciones matematicas, criptoanaliticas, logica a nivel de bit y codigo antes de finalizar la salida. La version v2.0 anade Pass-3 Long-Context Agentic Healing, que corrige bucles de llamadas a herramientas en prompts de mas de 30K tokens y elimina el eco de etiquetas de control internas.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con modo de pensamiento configurable mediante `reasoning_effort` (valores `medium` para turnos con herramientas y `high` en el resto).
- Generacion de codigo con ejecucion verificada en vivo.
- Matematicas avanzadas: teoria de numeros, aritmetica modular y algebra lineal cuantica.
- Criptoanalisis y seguridad autorizada: analisis de plegado de bits y bytes en GF(2), ARX, SPN y reticulos (lattice).
- Tool calling y function calling con esquema estricto compatible con OpenAI (`tool_calls`), sin fuga de etiquetas.
- Razonamiento agentico multi-turno con disciplina de parada: detiene la ejecucion al reunir evidencia y pivota ante pistas sin salida.
- Contexto largo nativo de 1M tokens con recuperacion de hechos anidados en multiples archivos sin deriva de contexto.
- Capacidades multilingues en ingles, neerlandes y frances.
- Auto-verificacion interna mediante `[PALAMEDES-META]` sin necesidad de un segundo modelo.
- Etiquetas think para el modo de razonamiento, enrutadas por la plantilla de chat.

## Casos de uso

- Analisis de seguridad autorizado y criptoanalisis: el modelo puede analizar construcciones GF(2), ARX, SPN y esquemas basados en reticulos, aplicando su pre-paso de auto-verificacion para revisar la logica a nivel de bit antes de emitir conclusiones.
- Auditoria de codigo en pipelines de CI/CD: con soporte de tool calling y esquema OpenAI, puede integrarse en agentes de revision que ejecutan pruebas y devuelven llamadas a herramientas estructuradas sin bucles infinitos gracias al Pass-3 de v2.0.
- Atencion al cliente tecnica multilingue: gestiona conversaciones multi-turno en ingles, neerlandes y frances con una ventana de 1M tokens, lo que permite mantener el historial completo de sesiones largas sin truncar.
- Asistente de investigacion matematica: resuelve problemas de teoria de numeros y aritmetica modular con verificacion interna, adecuado para entornos donde no se permite enviar datos a la nube.
- Agente autonomo de exploracion de repositorios: con 393K de contexto en una GPU de 24 GB, puede cargar multiples archivos de un proyecto y recordar hechos anidados entre ellos sin deriva, ejecutando herramientas locales.
- Despliegue en estaciones de trabajo con GPU consumer: al requerir solo 16,05 GiB de VRAM en Q6_K y mantener la tabla de embeddings en RAM del sistema, es viable en tarjetas de 24 GB para tareas de razonamiento y codigo en local.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar manuales tecnicos o expedientes completos en una sola pasada con throughput estable (38,9 tok/s a 260K tokens en L4).

## Benchmarks y rendimiento

La model card publica resultados de pruebas de estres agentico en contexto largo, separados por version y hardware:

| Prueba | Version | Hardware | Resultado |
|---|---|---|---|
| Disciplina de parada en tool calling (prompt de 31K) | v2.0 | A100-80GB, Q6_K, KV Q8_0 | 4/4 sin bucle (frente a 0/4 en v1.0) |
| Crucible multi-turno de herramientas en vivo (31K) | v2.0 | A100-80GB | 5/5 a 68-70 tok/s |
| Throughput medio a 131K de contexto | v2.0 | NVIDIA L4 24 GB | 50,8 tok/s |
| Throughput a contexto completo 1M | v2.0 | A100-80GB | 67-89 tok/s |
| Throughput a 260K de contexto | v2.0 | NVIDIA L4 24 GB | 38,9 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,05 GiB para los pesos del decodificador en Q6_K, mas la KV cache en Q8_0. La tabla `per_layer_token_embd` (20,27 GiB) se ubica en RAM del sistema con `-ot '^per_layer_token_embd\.weight$=CPU'`.
- GPU recomendadas: NVIDIA L4 (24 GB) para contexto de hasta 393K; A100-80GB para contexto completo de 1M tokens.
- Compatibilidad con GPU consumer: cabe en tarjetas de 24 GB (por ejemplo, RTX 4090) siempre que se disponga de al menos 21 GiB de RAM libre para la tabla de embeddings.
- Opciones de despliegue: llama.cpp y llama-server con `-ngl 99`; compatible con endpoints tipo OpenAI; la plantilla de chat se carga desde `qwen4_chat_template.jinja`.
- Latencia y throughput estimados: 50,8 tok/s medio en L4 a 131K; 38,9 tok/s a 260K en L4; 67-89 tok/s a 1M en A100-80GB; 68-70 tok/s en el crucible multi-turno de 31K en A100-80GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AETHOS Shogun-20B-Apex | 41,4B totales (~21B GPU + ~20B CPU) | 1M nativo | Apache 2.0 | GGUF Q6_K en HF | Poda MoE 144/256, auto-verificacion, tool calling |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B totales, 3B activos | No disponible | No disponible | Modelo base en HF | Sin poda de expertos; base del AETHOS |
| Qwen4-35B-A3B (familia base) | 35B totales, 3B activos | No disponible | No disponible | No disponible en la informacion | Modelo original de la familia |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declaran tres idiomas (ingles, neerlandes y frances); el rendimiento en otros idiomas no esta verificado.
- Riesgo de alucinacion inherente a modelos de lenguaje; el pre-paso `[PALAMEDES-META]` mitiga pero no elimina errores en matematicas y codigo.
- La poda de expertos de 256 a 144 puede degradar capacidades presentes en el modelo base Qwen4; no se publican evaluaciones comparativas frente al base.
- La tabla `per_layer_token_embd` de 20,27 GiB requiere RAM del sistema suficiente; en equipos con poca RAM el despliegue fallara aunque la GPU tenga VRAM libre.
- El contexto de 1M tokens solo se ha verificado en A100-80GB; en GPU de 24 GB el limite practico es de 393K.
- La model card advierte de repositorios GGUF de terceros con inyecciones de prompt ocultas en plantillas de chat; se recomienda verificar los SHA-256 y revisar la plantilla antes de usarla con agentes de codigo.
- Aunque la licencia Apache 2.0 permite uso comercial, las capacidades de ciberseguridad y criptoanalisis deben emplearse solo en entornos autorizados.
- El modelo se distribuye unicamente en GGUF Q6_K; no hay versiones en safetensors ni otras cuantizaciones publicadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Plantilla de chat: https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF/blob/main/qwen4_chat_template.jinja
- Sitio del autor: https://luminiaproductions.com
