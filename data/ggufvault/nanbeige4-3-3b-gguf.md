# ggufvault/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la versión cuantizada en formato GGUF del modelo Nanbeige4.3-3B, desarrollado por Nanbeige y empaquetado por ggufvault para su despliegue local con llama.cpp, Ollama, LM Studio y otros runtimes compatibles. El modelo base es un transformer causal de 4,17 mil millones de parámetros con una ventana de contexto máxima de 524.288 tokens, orientado a generación de texto, conversación multi-turno y uso como agente con soporte de tool calling.

La relevancia de esta ficha radica en que ofrece una alternativa ligera y de licencia permisiva (Apache 2.0) para tareas de razonamiento, código y agentes en entornos con recursos limitados. Al estar cuantizado en K-Quants estáticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M), permite ejecutar el modelo en GPUs de consumo y en CPU con llama.cpp, manteniendo un contexto excepcionalmente largo para su tamaño.

El repositorio incluye la plantilla de chat ChatML heredada del modelo base, con soporte para etiquetas think y un formato XML/JSON para llamadas a herramientas, lo que facilita su integración en pipelines de agentes y asistentes conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer causal, custom_code) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); iQuants disponibles en repo separado |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura NanbeigeForCausalLM, un transformer causal con código personalizado (custom_code) que requiere confiar en código remoto al cargarse con transformers. La ventana de contexto alcanza los 524.288 tokens, lo que lo sitúa entre los modelos de su tamaño con mayor capacidad de contexto. El modelo base es Nanbeige/Nanbeige4.3-3B, cuya línea de ascendencia es Nanbeige/Nanbeige4.2-3B.

La cuantización se realizó con llama.cpp mediante K-Quants estáticos. El corpus de calibración utilizado es bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se emplearon 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibración) con el objetivo de cubrir chat multi-turno, tool calling, razonamiento matemático y código. Los parámetros de muestreo por defecto del modelo base son temperature=0,6, top_p=0,95 y top_k=20. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla ChatML.
- Razonamiento y modo thinking (etiquetas think) heredado del modelo base.
- Soporte de tool calling / function calling con formato XML o JSON dentro de etiquetas tool_call.
- Uso como agente con razonamiento multi-paso, según la plantilla de sistema para llamadas a funciones.
- Capacidades multilingües limitadas a inglés y chino.
- Generación de código y matemáticas (el corpus de calibración incluye GSM8K y código Python).
- No dispone de capacidades multimodales: la propia plantilla advierte de que no puede procesar imagen, vídeo ni audio.

## Casos de uso

- Asistente conversacional local: el modelo gestiona diálogos multi-turno con hasta 524.288 tokens de contexto, adecuado para chat de atención al cliente o asistentes personales en equipos sin GPU dedicada usando Q4_K_M.
- Agente con herramientas en producción: la plantilla ChatML con soporte XML/JSON para tool calling permite integrar el modelo en flujos de automatización que invocan APIs externas, bases de datos o funciones internas.
- Generación de código en pipelines de CI/CD: con Q8_0 o Q6_K puede ejecutarse en GPUs de consumo para autocompletar, revisar o documentar código, aprovechando el contexto largo para incluir varios ficheros.
- Razonamiento matemático y resolución de problemas: el modo thinking y el entrenamiento con GSM8K lo hacen útil para tutoría o verificación de cálculos en entornos educativos.
- Procesamiento de documentos largos: la ventana de 512K tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de conocimiento extensas sin fragmentación.
- Despliegue en edge o portátil: las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de 4-6 GB o incluso en CPU con llama.cpp, ideal para prototipos y demos offline.
- Chat bilingüe inglés-chino: útil para equipos que necesitan soporte conversacional en ambos idiomas sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye la etiqueta eval-results, pero no se proporcionan tablas con métricas concretas (MMLU, HumanEval, GSM8K, etc.) en la model card ni en los metadatos.

## Requisitos de hardware

- VRAM estimada para inferencia (4,17B parámetros): Q8_0 ~4,5-5 GB; Q6_K ~3,5-4 GB; Q5_K_M ~3-3,5 GB; Q4_K_M ~2,5-3 GB (más overhead de contexto KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para contextos muy largos; en GPUs de 6-8 GB funcionan Q4_K_M y Q5_K_M con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores con cuantizaciones Q4_K_M o Q5_K_M; también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo es compatible con endpoints y con transformers (custom_code).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF | 4,17B | 524.288 | Apache 2.0 | GGUF en HF | Cuantizaciones K-Quants estáticas |
| Qwen2.5-3B | ~3B | 32.768 (128K en variantes) | Apache 2.0 | GGUF, safetensors | Contexto menor, ecosistema maduro |
| Llama-3.2-3B | ~3,2B | 128.000 | Llama 3.2 Community | GGUF, safetensors | Licencia restrictiva para algunos usos |
| Phi-3-mini (3,8B) | ~3,8B | 128.000 | MIT | GGUF, safetensors | Buen rendimiento en razonamiento |

La principal ventaja de Nanbeige4.3-3B frente a alternativas de tamaño similar es su ventana de contexto de 524.288 tokens, muy superior a la de Qwen2.5-3B, Llama-3.2-3B o Phi-3-mini. No obstante, no se dispone de benchmarks comparativos publicados en la información disponible para contrastar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al estar entrenado principalmente en inglés y chino, el rendimiento en castellano puede ser inferior.
- Riesgo de alucinación: como todo modelo generativo de 4B, puede inventar hechos; conviene validar en aplicaciones críticas.
- Limitaciones de contexto o idioma: solo inglés y chino; el contexto de 512K puede degradar la calidad en los extremos si no se gestiona el KV cache.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base usa custom_code, por lo que es necesario confiar en código remoto al cargarlo con transformers.
- Caveats para producción: la plantilla de chat requiere --jinja en llama.cpp; el formato de tool calling es XML/JSON y debe respetarse; no soporta entrada multimodal (imagen, audio, vídeo).
- El repositorio es una cuantización de terceros (ggufvault), no el modelo oficial de Nanbeige; para producción conviene verificar la integridad de los pesos y la versión del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Versión anterior del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Repositorio de iQuants: https://huggingface.co/ggufvault/Nanbeige4.3-3B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
