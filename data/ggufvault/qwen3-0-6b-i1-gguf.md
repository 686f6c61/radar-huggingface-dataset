# ggufvault/Qwen3-0.6B-i1-GGUF

## Resumen

Qwen3-0.6B-i1-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen3-0.6B, realizada por el usuario ggufvault mediante llama.cpp con el metodo IQ4_XS (cuantizacion no lineal compacta con proteccion de tensores de salida y embeddings en Q8_0). El modelo base pertenece a la familia Qwen3 de Alibaba, con arquitectura Qwen3ForCausalLM (transformer decoder-only) y 752 millones de parametros totales, una ventana de contexto maxima de 40.960 tokens.

El modelo original esta disenado para generacion de texto conversacional, razonamiento con modo thinking (etiquetas think en la plantilla ChatML) y llamadas a herramientas mediante function calling con formato XML `<tool_call>`. Esta version cuantizada reduce el peso a aproximadamente 0,6 GB, lo que permite ejecutarlo en CPU y en GPUs de consumo muy modestas, siendo adecuado para prototipado local, aplicaciones embebidas y pipelines donde el coste de inferencia debe ser minimo.

La relevancia de esta ficha radica en que combina un modelo pequeno y moderno con una cuantizacion calibrada sobre un corpus hibrido (chat, tool calling, codigo y chain-of-thought), lo que mejora la fidelidad respecto a cuantizaciones genericas de baja precision en un rango de parametros donde cada bit cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 751.632.384 (~752M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_XS (iMatrix, con Q8_0 en embeddings y tensores de salida) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3, con 752M de parametros y una ventana de contexto de 40.960 tokens. La plantilla de chat es ChatML con soporte de modo thinking (etiquetas think) y de function calling mediante bloques XML `<tool_call>`. Los tokens de parada son `<|im_end|>` y `<|im_start|>`. Los parametros de muestreo por defecto del config son temperature=0.6, top_p=0.95 y top_k=20.

La cuantizacion IQ4_XS se genero con llama.cpp usando el metodo iMatrix (imatrix) y una calibracion denominada bartowski_v6 Hybrid, compuesta por el corpus `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es una mezcla estratificada de chat multi-turno, llamadas a funciones, razonamiento matematico y codigo. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo thinking (razonamiento explicito mediante etiquetas think) heredado del modelo base Qwen3.
- Function calling / tool calling con formato XML `<tool_call>` y definiciones de herramientas en `<tools>`.
- Razonamiento multi-paso para agentes, segun la plantilla de chat con soporte de `multi_step_tool`.
- Generacion de codigo y resolucion de problemas matematicos (segun la calibracion del corpus, que incluye GSM8K y codigo Python).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.
- Compatibilidad con runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Asistente conversacional local en escritorio: el modelo puede gestionar conversaciones multi-turno con hasta 40.960 tokens de contexto en un portatil sin GPU dedicada, gracias a su tamano de ~0,6 GB en IQ4_XS y a la plantilla ChatML integrada.
- Agente de automatizacion con tool calling: la plantilla incluye el formato `<tool_call>` y el manejo de `multi_step_tool`, por lo que puede integrarse en un orquestador que invoque APIs externas (busqueda, calculo, acceso a ficheros) desde un entorno local o embebido.
- Generacion asistida de codigo en IDE o CLI: el modelo puede completar fragmentos y explicar codigo en Python y otros lenguajes; la calibracion con `python_code_instructions_18k_alpaca` favorece este dominio. Adecuado para autocompletado de bajo coste en entornos con recursos limitados.
- Clasificacion y extraccion de informacion en pipelines de datos: con 40K de contexto puede procesar documentos largos y extraer campos estructurados, ejecutandose en CPU mediante llama.cpp para procesamiento batch nocturno.
- Chatbot de soporte en dispositivos edge (Raspberry Pi, mini-PC, movil): al caber en memoria RAM reducida y no requerir GPU, es viable para asistentes offline con requisitos de privacidad estrictos.
- Prototipado rapido de aplicaciones LLM: sirve como modelo de desarrollo barato para validar prompts, plantillas ChatML y flujos de tool calling antes de migrar a modelos mayores de la misma familia Qwen3.
- Educacion y demostraciones de razonamiento: el modo thinking permite mostrar trazas de razonamiento en entornos docentes sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5-0,8 GB en IQ4_XS (peso del fichero ~0,6 GB mas overhead de contexto KV). Con contexto completo de 40.960 tokens, el KV cache anade varios cientos de MB adicionales segun la configuracion.
- GPU recomendadas: cualquier GPU con >=2 GB de VRAM (GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060, etc.). Tambien funciona en A100/H100 si se quiere servir en lote, aunque el modelo esta claramente sobredimensionado para esas GPUs.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna; tambien en CPU pura con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repo indica compatibilidad con `transformers` y `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-0.6B-i1-GGUF (este) | 752M | 40.960 | apache-2.0 | GGUF en HF |
| Qwen/Qwen3-0.6B (base) | 752M | 40.960 | apache-2.0 | safetensors en HF |
| ggufvault/Qwen3-0.6B-GGUF (K-quants) | 752M | 40.960 | apache-2.0 | GGUF en HF |
| Otros modelos ~0,5-1B (p. ej. familias Llama 3.2 1B, Gemma 3 1B) | no disponible en esta ficha | no disponible | no disponible | no disponible |

La comparativa con modelos de otras familias no se puede completar con datos verificados en la informacion proporcionada; se indica como no disponible.

## Limitaciones y advertencias

- Alucinacion: como todo modelo de 752M de parametros, la tasa de alucinacion es alta en tareas factuales y de conocimiento abierto; no es fiable como fuente de verdad.
- Sesgos: no se han documentado sesgos especificos en la informacion proporcionada; se recomienda evaluar en el dominio de aplicacion.
- Capacidad de razonamiento limitada por tamano: el modo thinking puede producir cadenas de razonamiento superficiales o erroneas en problemas complejos.
- Idiomas: la lista de idiomas soportados no esta disponible en la ficha; el modelo base Qwen3 es mayoritariamente multilingue, pero el rendimiento fuera de ingles y chino no esta verificado.
- Cuantizacion IQ4_XS: introduce perdida de calidad respecto al modelo en BF16; en un modelo tan pequeno, la degradacion puede ser perceptible en tareas sensibles.
- Licencia apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos de la licencia del modelo base Qwen3-0.6B antes de desplegar.
- Produccion: el modelo es adecuado para prototipos y tareas acotadas; para cargas criticas se recomienda validar con evaluaciones propias y considerar modelos mayores de la misma familia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Qwen3-0.6B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Version con K-quants estandar: https://huggingface.co/ggufvault/Qwen3-0.6B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
