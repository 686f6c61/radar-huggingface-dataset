# ggufvault/Qwen3-1.7B-GGUF

## Resumen

Qwen3-1.7B-GGUF es la version cuantizada en formato GGUF del modelo Qwen3-1.7B, publicado por el usuario ggufvault a partir del modelo base Qwen/Qwen3-1.7B de Alibaba. Se trata de un modelo de lenguaje causal de 2.031.739.904 parametros (aproximadamente 2,03 B) con arquitectura Qwen3ForCausalLM, disenado para generacion de texto conversacional y razonamiento, y distribuido en cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Qwen3 en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, con una ventana de contexto de 40.960 tokens y una plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think) y con llamadas a herramientas. El repositorio ocupa 5,0 GB e incluye la plantilla Jinja2 embebida en el tokenizer del GGUF, lista para usar con `--jinja`.

El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en productos derivados, aunque conviene verificar las condiciones del modelo base original antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, segun metadatos del repo) |
| Parametros totales | 2.031.739.904 (~2,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos via llama.cpp); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible en los metadatos del Hub; la model card no especifica lista de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien etiquetado como transformers en el Hub) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer causal autoregresivo de aproximadamente 2,03 B de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni sobre el uso de atencion lineal o decodificacion especulativa. La model card tampoco documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

Lo que si se documenta es el proceso de cuantizacion: los ficheros GGUF se generaron con llama.cpp mediante conversion K-Quant estatica, usando un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y chain-of-thought). La composicion declarada de ese corpus es `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es una mezcla estratificada multidominio para preservar calidad en conversacion multi-turno, llamadas a funciones, matematicas y codigo tras la cuantizacion.

La plantilla de chat es ChatML (Qwen / Thinking-Ready), copiada de Qwen/Qwen3-1.7B, con 4.168 caracteres y compatible con `--jinja`. Los tokens de parada/EOS son `<|im_end|>` y `<|im_start|>`. Los valores por defecto de muestreo del `generation_config.json` son temperature=0.6, top_p=0.95 y top_k=20.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento (thinking) mediante etiquetas think en el contenido del asistente, segun la plantilla Jinja2 embebida.
- Soporte de tool calling / function calling mediante bloques XML `<tool_call>` y `<tools>`, con argumentos en JSON.
- Soporte de multi-step tool use: la plantilla gestiona respuestas `<tool_response>` y encadena llamadas sucesivas.
- Razonamiento matematico y de codigo, segun el corpus de calibracion empleado (gsm8k y python_code_instructions).
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.
- Compatibilidad con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con hasta 40.960 tokens de contexto, lo que permite mantener historiales largos y documentos de referencia en un equipo de sobremesa con GPU de gama media o incluso CPU.
- Agente con llamadas a herramientas en local: gracias al soporte de tool calling con `<tool_call>` y `<tool_response>`, puede integrarse en flujos donde el modelo decide invocar funciones (busqueda, calculo, acceso a APIs) y encadenar varias llamadas antes de responder.
- Generacion y revision de codigo en entornos sin conexion: el corpus de calibracion incluye instrucciones de Python, por lo que el modelo es adecuado para autocompletado, explicacion y refactorizacion de fragmentos en IDE locales integrados via llama.cpp u Ollama.
- Razonamiento matematico asistido: el modo thinking permite obtener cadenas de razonamiento antes de la respuesta final, util para resolver problemas de aritmetica y algebra de nivel escolar en aplicaciones educativas.
- Prototipado rapido de chatbots en LM Studio o Jan: al estar en GGUF con plantilla ChatML embebida, se puede cargar directamente en interfaces graficas sin escribir codigo, lo que acelera pruebas de concepto.
- Backend de bajo coste para clasificacion y extraccion de informacion: con 2,03 B de parametros y cuantizacion Q4_K_M, puede ejecutarse en paralelo en una sola GPU para tareas de etiquetado, resumen o extraccion estructurada a gran volumen.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local con llama.cpp, los datos no salen de la maquina, lo que encaja en escenarios con datos sensibles donde no se permite enviar prompts a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos; unicamente describe el corpus de calibracion empleado para la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en Q4_K_M, 3,0 GB en Q5_K_M, 3,5 GB en Q6_K y 4,5 GB en Q8_0 (estimacion a partir de 2,03 B de parametros y el tamano del repo de 5,0 GB; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q6_K/Q8_0; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles, aunque el modelo esta claramente orientado a GPU de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM usando Q4_K_M; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; tambien es compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-GGUF (este) | ~2,03 B | 40.960 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizacion estatica K-Quant con calibracion bartowski_v6 |
| Qwen/Qwen3-1.7B (base) | ~2,03 B | 40.960 | Apache 2.0 | safetensors (transformers) | Modelo original sin cuantizar; requiere GPU con mas VRAM |
| ggufvault/Qwen3-1.7B-i1-GGUF | ~2,03 B | 40.960 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Variante con iMatrix iQuants para menor huella de memoria |
| Qwen/Qwen3-1.7B-Base | ~2,03 B | 40.960 | Apache 2.0 | safetensors | Modelo base previo al ajuste conversacional |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un modelo de 2,03 B entrenado por Alibaba, es previsible que herede sesgos del modelo base, pero no hay datos concretos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en modelos de este tamano el riesgo de alucinacion es relevante en tareas factuales y debe mitigarse con verificacion externa o RAG.
- Limitaciones de contexto o idioma: el contexto maximo es de 40.960 tokens, pero no se especifica la lista de idiomas soportados ni su calidad por idioma; el castellano no esta confirmado como idioma de alto rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar igualmente la licencia del modelo base Qwen/Qwen3-1.7B por si anade condiciones adicionales.
- Caveat de cuantizacion: las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision frente al modelo original; para tareas sensibles a exactitud (matematicas, codigo) se recomienda Q6_K o Q8_0.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni de estabilidad; se recomienda validar el modelo en el caso de uso concreto antes de desplegarlo.
- La model card no documenta el proceso de entrenamiento del modelo base ni resultados de benchmarks, lo que limita la evaluacion objetiva de su rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base previo: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Variante i1-GGUF (iQuants): https://huggingface.co/ggufvault/Qwen3-1.7B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
