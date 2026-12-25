# ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-GGUF es la distribucion cuantizada en formato GGUF del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un modelo de 1,78 mil millones de parametros derivado por destilacion de DeepSeek-R1 sobre la base Qwen2 (arquitectura Qwen2ForCausalLM). El paquete lo publica ggufvault, un tercero especializado en conversion de modelos a GGUF con llama.cpp para su uso en entornos locales.

El valor de este repositorio reside en que permite ejecutar el modelo en CPU o en GPU de consumo con cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M), manteniendo una ventana de contexto de 131.072 tokens y la plantilla de chat ChatML con soporte de modo razonamiento, heredada del modelo base. Esto lo hace apto para asistentes conversacionales locales, prototipado de agentes y ejecucion offline en entornos sin acceso a API.

Es relevante ahora porque los modelos destilados de razonamiento en la gama de 1-2 B ofrecen un equilibrio poco comun entre huella de memoria muy reducida (el repo ocupa 6,2 GB en total al incluir todas las cuantizaciones) y capacidad de razonamiento por pasos, y este repositorio facilita su despliegue inmediato con Ollama, llama.cpp o LM Studio sin necesidad de infraestructura GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only denso) |
| Parametros totales | 1,78 B (1.777.088.000 segun metadatos del Hub) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); variantes IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible (el modelo base es multilingue con enfasis en ingles y chino, pero la info del repositorio no detalla la lista) |
| Licencia | MIT |
| Formato de pesos | GGUF (generado con llama.cpp); libreria declarada: transformers |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con la arquitectura Qwen2ForCausalLM, de 1,78 B de parametros y contexto maximo de 131.072 tokens. No se trata de un MoE: no hay parametros activos diferenciados. El modelo original proviene de la destilacion de DeepSeek-R1, es decir, el modelo Qwen2-1.5B fue afina­do usando generaciones del modelo razonador DeepSeek-R1. El repositorio en cuestion no entrena el modelo: solo aplica conversion a GGUF con un corpus de calibracion propio.

La calibracion para las cuantizaciones K-quants usa el corpus "bartowski_v6" descrito como GGUFVault v6 Hybrid, con mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico encadenado y codigo. La composicion declarada del dataset es: Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La plantilla de chat es ChatML (Qwen / Thinking-Ready) copiada del modelo base, de 2.090 caracteres y compatible con `--jinja` de llama.cpp. Los valores por defecto de muestreo del `generation_config.json` original son temperature=0,6 y top_p=0,95.

## Capacidades

- Generacion de texto conversacional en formato ChatML, compatible con el modo de razonamiento paso a paso heredado de la distilacion de DeepSeek-R1 (el modelo emite cadenas de razonamiento; en la plantilla se usan etiquetas think).
- Razonamiento matematico y de dominio cientifico, reforzado por el corpus de destilacion (GSM8K, MATH-500 en las benchmarks del modelo base).
- Generacion de codigo y resolucion de problemas de programacion (datos de Python y Alpaca en la calibracion).
- Soporte de agentes y razonamiento multi-paso mediante cadenas de pensamiento antes de la respuesta final.
- Posible uso de function/tool calling (el corpus de calibracion incluye datos de tool calling), aunque no se documenta de forma explicita en el repositorio; debe validarse en produccion.
- Contexto largo de hasta 131.072 tokens, util para conversaciones extensas o documentos largos.
- Ejecucion local en CPU y GPU de consumo gracias a las cuantizaciones K-quants.

## Casos de uso

- Asistentes conversacionales offline: el modelo puede atender conversaciones multi-turno con contexto de hasta 131.072 tokens en un portatil, ejecutado mediante Ollama o llama.cpp sin conexion a internet.
- Prototipado de agentes: su capacidades de razonamiento multi-paso permiten construir pipelines de "pensar y actuar" en local, ideales para experimentar con planificacion antes de desplegar modelos mayores.
- Razonamiento matematico asistido en educacion: el modo de razonamiento explicita los pasos intermedios, lo que resulta didactico para explicar problemas de algebra y estadistica a estudiantes.
- Generacion y revision de codigo en el editor: con Q5_K_M o Q6_K, el modelo cabe en una GPU de 8 GB y puede usarse en plugins de autocompletado o correccion de codigo sin envio de datos a terceros.
- Clasificacion y resumen de documentos largos: con la ventana de 131.072 tokens, permite resumir articulos extensos o informes tecnicos en una sola pasada, en entornos con requisitos de privacidad.
- Pruebas de integracion continua (CI): desplegado con llama.cpp server, permite ejecutar evaluaciones de regresion de prompts y de capacidades de razonamiento en cada build sin coste de API.
- Chat de atencion al cliente en dispositivos locales: en escenarios de retail o教育 con requisitos de privacidad, el modelo gestiona respuestas multi-turno manteniendo el contexto sin salir del dispositivo.

## Benchmarks y rendimiento

El repositorio reproduce las tablas del modelo base (DeepSeek-R1-Distill-Qwen-1.5B), no resultados propios del GGUF. Las figuras del modelo base (pre-cuantizacion) no estan desglosadas por modelo 1.5B en la model card; la tabla incluye comparaciones de las variantes DeepSeek-R1 y modelos de frontera. Se muestran a continuacion como referencia del modelo base, no de la version cuantizada:

| Benchmark | GPT-4o 0513 | OpenAI o1-mini | DeepSeek-R1 |
|---|---|---|---|
| AIME 2024 (pass@1) | 9.3 | 63.6 | 79.8 |
| AIME 2024 (cons@64) | 13.4 | no disponible | no disponible |
| MATH-500 (pass@1) | 74.6 | 90.0 | 97.3 |
| GPQA Diamond (pass@1) | 49.9 | 60.0 | 71.5 |
| LiveCodeBench (pass@1) | 34.2 | 53.8 | 65.9 |
| Codeforces (rating) | 759 | 1820 | 2029 |

Advertencia: estas cifras corresponden a DeepSeek-R1 (671 B), no al modelo destilado de 1,5 B. La model card no publica la tabla completa de resultados específicos del 1.5B en la información disponible; las tablas reproducidas incluyen las columnas GPT-4o, o1-mini, DeepSeek V3 y DeepSeek R1, pero no una columna del distilado 1.5B.

## Requisitos de hardware

- VRAM estimada en inferencia: 1,9-2,0 GB con Q8_0 (1,78 B x ~1 byte/parametro + overhead), ~1,6 GB con Q6_K, ~1,5 GB con Q5_K_M y ~1,3 GB con Q4_K_M (estimación basada en el tamaño de parametros y el agrupamiento tipico de las K-quants; el repositorio no publica tamaños por archivo).
- GPU recomendadas: cualquier GPU de consumo moderna puede ejecutarlo; RTX 3060/4060 (8 GB), RTX 4090 (24 GB) permite tener varias cuantizaciones cargadas o serving concurrente. Para serving de multiples peticiones, una A10G o L4 (24 GB) es mas que suficiente.
- Cabe en GPU de consumo y en CPU: si, incluso en una GPU de 4-6 GB con Q4_K_M; tambien puede ejecutarse en CPU (por ejemplo en portatiles) con llama.cpp y sus backends AVX2/NEON.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI segun la model card; tambien es posible servirlo con `llama-server` para API OpenAI-compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen de la cuantizacion, CPU/GPU y backend. El modelo de 1,78 B suele generar decenas de tokens por segundo en GPU de consumo y decenas de tokens por segundo en CPU modernas, pero se trata de una estimacion sin sus datos específicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B (esta repo, GGUF) | 1,78 B | 131.072 | MIT | Hugging Face (GGUF) | Cuantizado K-quants, usable en llama.cpp/Ollama/LM Studio |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (original) | 1,78 B | 131.072 | MIT | Hugging Face (safetensors) | Version sin cuantizar, requiere GPU o transformers |
| DeepSeek-R1 (7B / 671B) | 7 B / 671 B | 131.072 | MIT | Hugging Face | Mayor rendimiento pero requiere varios GB de VRAM (7B) o cluster (671B) |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768-128.000 | Apache 2.0 | Hugging Face | Alternativa sin destilacion R1; contexto y rendimiento de razonamiento distintos |
| Llama-3.2-1B-Instruct | 1,2 B | 131.072 | Llama 3.2 Community License | Hugging Face | Restricciones de licencia para uso comercial distinto a MIT |

El repositorio i1-GGUF (`ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF`) contiene cuantizaciones iQuants (IQ4_NL, IQ4_XS, IQ3_M), que son una alternativa mas agresiva en tamaño al K-quant de este repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información, pero el modelo hereda los sesgos del modelo base Qwen2 y de DeepSeek-R1; conviene validar en dominios sensibles.
- Riesgo de alucinacion: inherente a los LLM de 1-2 B; su tamaño puede aumentar la probabilidad de errores factuales y de cálculos erroneos si no se aplican tecnicas de verificacion.
- Limitaciones de contexto o idioma: no se documenta la lista exacta de idiomas; aunque el modelo base es multilingue, en 1,5 B los idiomas distintos de ingles y chino pueden degradarse frente a modelos mayores. La longitud efectiva del contexto de 131K no implica que el modelo aproveche igual todo el rango tras la cuantizacion.
- Restricciones de licencia: licencia MIT permite uso comercial, modificacion y redistribucion con atribucion y sin garantias; debe revisarse la licencia del modelo base (MIT) y las condiciones de los datos de calibracion (bartowski, OpenHermes, GSM8K, Alpaca) al publicar derivados.
- Caveat de produccion: las cuantizaciones K-quants introducen perdida de precision, especialmente en Q4_K_M, que puede degradar tareas de razonamiento y codigo; se recomienda validar Q8_0 o Q6_K para tareas criticas.
- La plantilla de chat debe usarse en formato ChatML con extension Jinja para que el modo de razonamiento (etiquetas think) y el formato de turnos sean correctos; de lo contrario las respuestas pueden ser incoherentes.
- Los valores de temperature=0,6 y top_p=0,95 son los recomendados por el modelo base; no se garantiza el rendimiento con otros valores.
- Al ser un repo de tercero (ggufvault), conviene comparar los ficheros GGUF con el original para detectar posibles anomalias de versionado o metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Modelo base (Hugging Face): https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Variante iQuants (GGUF): https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Qwen2 (modelo base arquitectonico): no disponible en los datos proporcionados
- Paper / blog de DeepSeek-R1: no disponible en los datos proporcionados
