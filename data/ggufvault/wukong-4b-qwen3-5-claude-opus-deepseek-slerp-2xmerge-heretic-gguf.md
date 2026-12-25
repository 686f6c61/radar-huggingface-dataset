# ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-GGUF

## Resumen

Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic es un modelo multimodal de 4.660 millones de parametros publicado por xtools-at y cuantizado a GGUF por ggufvault. Se construye sobre la arquitectura Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`) mediante un merge SLERP 2x de pesos con trazas de razonamiento destiladas de modelos Claude Opus y DeepSeek, y una variante "heretic" sin censura aparente respecto a su linaje (Qwopus3.5-4B-Coder-UNCENSORED-heretic).

Su proposito practico es ofrecer inferencia local con capacidades de razonamiento, codigo, agentes y vision a un coste de hardware muy contenido: 4,3B parametros de pesos y ficheros GGUF de entre Q4_K_M y Q6_K pensados para llama.cpp, Ollama, LM Studio y Jan. La cuantizacion sirve los pesos en formatos K-Quant estaticos, con un corpus de calibracion hibrido orientado a chat, tool calling, CoT y codigo.

Es relevante ahora porque combina tres tendencias activas: merges de modelos especializados para inyectar trazas de razonamiento, cuantizaciones GGUF listas para consumo local y modelos multimodales pequenos con plantilla de chat ChatML compatible con modo "think". Conviene senalar que los terminos "Claude", "Opus" y "DeepSeek" del nombre hacen referencia a los datasets de destilacion, no a modelos oficiales de esos fabricantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 ForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 4,33B segun metadatos del Hub (4,66B segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repo i1 separado |
| Idiomas soportados | en, zh, es, ru, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (proyectores mmproj para vision) y pesos originales en safetensors en el repo base |

Datos adicionales: plantilla de chat ChatML (Qwen / thinking-ready) copiada del repo base (7.991 caracteres, compatible con `--jinja`), tamano del repositorio 10,4 GB, pipeline `image-text-to-text`, libreria `transformers`.

## Arquitectura y entrenamiento

El modelo parte de `xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic`, un merge por SLERP de dos variantes del linaje Qwen3.5-4B, con una linea ascendente adicional hacia `xtools-at/Qwopus3.5-4B-Coder-UNCENSORED-heretic`. La cuantizacion en este repositorio no entrena pesos: convierte los safetensors originales a GGUF mediante llama.cpp con cuantizaciones K-Quant estaticas y genera ficheros adicionales mmproj para la torre de vision.

En cuanto a los datos de entrenamiento del modelo base, los metadatos del autor listan tres datasets: `Jackrong/Claude-opus-4.6-TraceInversion-9000x`, `Jackrong/Claude-opus-4.7-TraceInversion-5000x` y `lambda/hermes-agent-reasoning-traces`. Se trata de trazas de razonamiento invertidas y trazas de agente con function calling, lo que explica las etiquetas `reasoning`, `coding` y `agent`. No se documentan en la informacion disponible el numero exacto de tokens de entrenamiento, la proporcion de etapas SFT frente a RLHF o DPO, ni innovaciones tecnicas concretas de atencion/decode.

La calibracion usada por ggufvault es propia: corpus "bartowski_v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus busca preservar el comportamiento de tool calling, matemticas y codigo tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional multilingue: en, zh, es, ru y ja.
- Razonamiento en modo thinking: la plantilla ChatML es "thinking-ready" (etiquetas think heredadas del esquema Qwen).
- Generacion de codigo, con especializacion visible en la linea ascendente Coder.
- Tool calling / function calling y trazas de agente multi-paso (el dataset `hermes-agent-reasoning-traces` apunta en esa direccion).
- Vision por imagen: pipeline `image-text-to-text`, soporte de `mmproj` en GGUF y etiquetas `vision`/`multimodal`.
- Matemticas y razonamiento cadena de pensamiento (el corpus de calibracion incluye GSM8K).
- Descensurado declarado ("heretic"/"UNCENSORED" en el linaje), es decir, con menor rechazo a peticiones sensibles que el modelo original.
- Compatible con runtimes de inferencia local via GGUF: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.

## Casos de uso

- Asistente local de programacion en escritorio: con Q4_K_M cabe en una GPU de consumo de 8 GB y ofrece respuestas de codigo con modo thinking, util como copiloto de IDE sin conexion a la nube.
- Agente de herramientas en local: gracias al entrenamiento sobre trazas de agente y function calling, puede encadenar llamadas (consulta de archivos, ejecucion de comandos, APIs locales) sin exponer datos fuera del equipo.
- Analisis de imagenes con descripcion y extraccion: su torre de vision permite OCR ligero, descripcion de capturas o resumen de diagramas tecnicos como paso previo a un flujo de texto.
- Atencion al cliente o clasificacion de tickets en castellano: es uno de los cinco idiomas oficiales del modelo y el tamano permite multiples instancias en una sola GPU.
- Traduccion y generacion de documentacion tecnica en entornos mixtos en/zh/ja/es/ru: por ejemplo, generacion de changelogs o manuales a partir de codigo y notas.
- Prototipado de razonamiento cadena de pensamiento en investigacion: util como modelo de referencia pequeno para comparar trazas destiladas de Claude/DeepSeek frente a modelos no destilados.
- Implementacion de chat con imagenes en Ollama o LM Studio: al estar en GGUF con mmproj, se puede desplegar en un portatil o un Raspberry Pi 5 con suficiente RAM para demos de multimodalidad.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del modelo base (valores pre-cuantizacion) y comparan este Wukong con otros derivados de Qwen3.5-4B. La model card estaba truncada en la captura proporcionada; se muestran a continuacion los resultados completos disponibles en la informacion suministrada.

| Tarea (metrica) | DeepSeek-V4-Pro-Qwen3.5-4B | Qwopus3.5-4B-Coder | Qwen3.5-4B-DeepThought-STEM | Wukong-4B (este modelo) |
|---|---|---|---|---|
| ARC-Easy (acc_norm) | 0.7567 | 0.7508 | **0.7778** | 0.7525 |
| ARC-Challenge (acc_norm) | 0.5350 | 0.5367 | 0.5478 | **0.5512** |
| GSM8K (exact_match) | **0.7756** | 0.7384 | (dato truncado) | (dato truncado) |

No hay benchmarks publicados especificos tras la cuantizacion GGUF. No obstante, el autor indica que la calibracion se diseno para preservar tool calling, codigo y CoT.

## Requisitos de hardware

- VRAM aproximada para inferencia segun cuantizacion (4,33B-4,66B parametros):
  - Q8_0: ~4,6-5,0 GB de pesos + cache KV; en la practica unos 6-8 GB en total.
  - Q6_K: ~3,8-4,0 GB de pesos; ~5-7 GB en total.
  - Q5_K_M: ~3,2-3,4 GB de pesos; ~4-6 GB en total.
  - Q4_K_M: ~2,6-2,8 GB de pesos; ~3,5-5 GB en total.
- GPU recomendadas: RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090, A/H series para produccion con batching alto.
- Encaje en GPU de consumo: si; Q4_K_M entra en cualquier GPU de 6-8 GB; Q6_K y Q5_K_M en 8-12 GB con margen; Q8_0 requiere 8-12 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio, Jan, Open WebUI; tambien `transformers` para el repo base con safetensors.
- Latencia y throughput estimados: no disponibles. Como referencia orientativa, un modelo de 4B en Q4_K_M en una RTX 4090 suele alcanzar decenas de tokens por segundo, pero no se proporcionan mediciones en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Modularidad / nota |
|---|---|---|---|---|---|
| Wukong-4B (este) | 4,33-4,66B | no disponible | apache-2.0 | GGUF (Q4-Q8, i1) | vision + tool calling + thinking; heretic |
| Qwen3.5-4B base (variantes oficiales de la familia) | ~4B | no disponible en esta ficha | Apache 2.0 (familia Qwen) | safetensors, derivados GGUF | modelo oficial con safety tuning |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | ~4B | no disponible | no indicada en la info | safetensors | mejor ARC-Easy/GSM8K en la tabla |
| xtools-at/Qwen3.5-4B-DeepThought-STEM | ~4B | no disponible | no indicada en la info | safetensors | mejor ARC-Easy; orientado a STEM |

No se han identificado en la informacion suministrada modelos comparables de terceros fuera de la familia Qwen3.5-4B; los valores de contexto y demas caracteristicas de las alternativas figuran como "no disponible".

## Limitaciones y advertencias

- Alucinacion: es un modelo de ~4B parametros; la model card no documenta tasas de alucinacion y su uso en tareas facturadas requiere verificacion.
- Sesgos: al tratarse de un merge heretic y un curacion de datasets opaca, puede presentar sesgos de estilo o contenido no auditados.
- Seguridad: el descriptor "heretic"/"UNCENSORED" implica menor rechazo en contenido sensible; no es apropiado exponerlo sin filtros en produccion abierta.
- Contexto: no se ha publicado la longitud de ventana soportada; conviene verificarla antes de escenarios con historicos largos o documentos extensos.
- Idioma: los cinco idiomas soportados son en, zh, es, ru y ja; no hay evidencia de calidad para otros idiomas pese a que el checkpoint Qwen3.5 pueda ser multilingue mas amplio.
- Licencia: apache-2.0, pero el repo solo declara la licencia del artefacto GGUF; deben revisarse tambien las condiciones del modelo base y los datasets usados en el merge antes de uso comercial intensivo.
- Cuantizacion: las metricas GGUF no estan verificadas por terceros; los benchmarks mostrados son del modelo base antes de cuantizar.
- Nombre: "Claude/Opus/DeepSeek" son etiquetas de linaje/destilacion, no implica filiacion ni soporte oficial de Anthropic o DeepSeek.
- Enrutamiento de think: el modelo usa etiquetas think heredadas de Qwen; algunos runtimes pueden no parsearlas y exponer el razonamiento en la salida final.

## Enlaces

- Repositorio GGUF principal: https://huggingface.co/ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-GGUF
- Variante i1 (iQuants): https://huggingface.co/ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Modelo base del merge: https://huggingface.co/xtools-at/Qwopus3.5-4B-Coder-UNCENSORED-heretic
- Comparativa DeepSeek-V4-Pro-Qwen3.5-4B: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Comparativa Qwopus3.5-4B-Coder: https://huggingface.co/Jackrong/Qwopus3.5-4B-Coder
- Comparativa Qwen3.5-4B-DeepThought-STEM: https://huggingface.co/xtools-at/Qwen3.5-4B-DeepThought-STEM
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil ggufvault: https://huggingface.co/ggufvault
