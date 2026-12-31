# ggufvault/Qwen3.5-9B-abliterated-GGUF

## Resumen

Qwen3.5-9B-abliterated-GGUF es la version cuantizada en formato GGUF del modelo lukey03/Qwen3.5-9B-abliterated, una variante "abliterated" (sin las capas de rechazo del modelo original) del Qwen3.5-9B de Qwen. El repositorio lo publica ggufvault y ofrece pesos listos para su uso en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo tiene 8,95 mil millones de parametros y una ventana de contexto de 262.144 tokens, lo que lo hace adecuado para tareas conversacionales, generacion de codigo y razonamiento de cadena larga en entornos locales.

La relevancia actual de esta ficha radica en que combina un modelo de la familia Qwen3.5 con cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) que permiten ejecutarlo en hardware de consumo, manteniendo una ventana de contexto muy amplia. La variante abliterated elimina los mecanismos de rechazo del modelo base, lo que resulta de interes para investigacion sobre alineacion, red teaming y generacion de contenido sin filtros, aunque implica riesgos evidentes para uso en produccion.

El repositorio se actualizo por ultima vez el 29 de diciembre de 2026 y acumula 2.978 descargas. La licencia declarada es Apache 2.0. No se dispone de informacion sobre benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text) |
| Parametros totales | 8,95 mil millones (8.953.803.264) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForCausalLM, un transformer causal decoder-only de la familia Qwen3.5. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La variante abliterated se obtiene eliminando las direcciones de rechazo del modelo original, lo que modifica su comportamiento en dominios sensibles sin reentrenar desde cero.

La cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid), compuesto por la mezcla de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se usaron 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). El template de chat es ChatML (Qwen / Thinking-Ready), copiado del modelo base, con 7.756 caracteres y compatible con `--jinja`. Los tokens de parada son `<|im_end|>` y `<|im_start|>`. La plantilla incluye soporte para imagenes y video a nivel de formato (etiquetas vision), aunque el modelo se declara como text-generation.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y modo "thinking" (etiquetas think) segun el template ChatML Thinking-Ready.
- Generacion de codigo, con calibracion especifica en instrucciones de Python.
- Razonamiento matematico y chain-of-thought (calibracion con GSM8K).
- Soporte de tool calling / function calling mediante el formato `<tool_call>` del template ChatML.
- Capacidad de agentes y razonamiento multi-paso, gracias a la ventana de contexto extendida.
- Soporte multilingue limitado al ingles segun los metadatos del modelo.
- Comportamiento "uncensored" / abliterated: ausencia de rechazos en dominios sensibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana, manteniendo el hilo de la conversacion en sesiones extensas sin perder informacion previa.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar o completar codigo Python, aprovechando su calibracion en instrucciones de codigo.
- Agentes autonomos y razonamiento multi-paso: la combinacion de tool calling y contexto extendido permite construir agentes que planifican, llaman a funciones y mantienen estado a lo largo de tareas largas.
- Investigacion sobre alineacion y red teaming: al ser una variante abliterated, es util para estudiar el comportamiento del modelo sin filtros de rechazo y evaluar riesgos de seguridad.
- Asistente local de documentacion tecnica: desplegado con Ollama o LM Studio, puede responder preguntas sobre bases de codigo extensas aprovechando la ventana de contexto.
- Generacion de contenido sin restricciones en entornos controlados: para experimentacion creativa o investigacion donde se requiere evitar los rechazos del modelo base.
- Razonamiento matematico asistido: con calibracion en GSM8K, puede resolver problemas paso a paso en modo thinking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,5 GB en Q8_0, 7,2 GB en Q6_K, 6,2 GB en Q5_K_M y 5,2 GB en Q4_K_M (estimaciones segun el tamano de los pesos; el repo ocupa 30,9 GB en total por incluir todas las cuantizaciones).
- GPU recomendadas: A100, H100 o RTX 4090 para Q8_0 con contexto completo; RTX 3090/4080 para Q6_K y Q5_K_M.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cualquier cuantizacion; en RTX 3060 (12 GB) con Q4_K_M o Q5_K_M para contextos moderados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B-abliterated-GGUF (este) | 8,95B | 262.144 | Apache 2.0 | GGUF, transformers |
| Qwen/Qwen3.5-9B | 8,95B | 262.144 | Apache 2.0 | HF (modelo original) |
| lukey03/Qwen3.5-9B-abliterated | 8,95B | 262.144 | Apache 2.0 | HF (base sin cuantizar) |
| ggufvault/Qwen3.5-9B-abliterated-i1-GGUF | 8,95B | 262.144 | Apache 2.0 | GGUF iQuant |

El modelo se diferencia de Qwen3.5-9B original por la eliminacion de rechazos (abliterated) y de la version sin cuantizar por ofrecer pesos GGUF listos para llama.cpp. La variante i1-GGUF ofrece cuantizaciones iQuant alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser abliterated, puede amplificar sesgos del modelo base al eliminar mecanismos de rechazo.
- Riesgo de alucinacion: presente como en cualquier modelo de 9B; la ventana de contexto larga no elimina este riesgo.
- Limitaciones de contexto o idioma: solo ingles declarado; el contexto de 262.144 tokens puede degradar la calidad en el extremo superior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza abliterated puede incumplir politicas de uso responsable en productos orientados al publico.
- Caveats para produccion: la ausencia de filtros de rechazo implica que el modelo puede generar contenido inapropiado; se recomienda supervision y moderacion adicional. No hay benchmarks publicados que permitan estimar su rendimiento frente al modelo base. La calibracion de cuantizacion se realizo con un corpus mixto de 20.480 tokens, lo que puede afectar la fidelidad en dominios no representados.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/lukey03/Qwen3.5-9B-abliterated
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante iQuant: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
