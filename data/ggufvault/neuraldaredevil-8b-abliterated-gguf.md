# ggufvault/NeuralDaredevil-8B-abliterated-GGUF

## Resumen

NeuralDaredevil-8B-abliterated-GGUF es un repositorio de versiones cuantizadas en formato GGUF del modelo mlabonne/NeuralDaredevil-8B-abliterated, publicado por ggufvault. Se trata de un modelo de lenguaje de 8.030 millones de parametros, basado en la arquitectura LlamaForCausalLM, pensado para despliegue local en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio o Jan. El repositorio ofrece conversiones estaticas K-Quant en cuatro niveles: Q8_0, Q6_K, Q5_K_M y Q4_K_M.

El modelo hereda la afinacion conversacional y de razonamiento del linaje Daredevil-8B, con ajuste adicional mediante DPO sobre el dataset mlabonne/orpo-dpo-mix-40k. La variante "abliterated" indica que se ha aplicado una eliminacion o atenuacion de las capas de rechazo, lo que reduce las negativas del modelo a responder sobre temas sensibles. La ventana de contexto maxima es de 8.192 tokens y la licencia es llama3, por lo que el uso comercial esta sujeto a los terminos de la licencia Llama 3.

Su relevancia actual radica en que permite ejecutar un modelo de 8B con calidad cercana a la version BF16 en GPUs de consumo (a partir de 8 a 10 GB de RAM/VRAM segun cuantizacion), y en que el repositorio incluye una calibracion hibrida (chat, tool calling, codigo y cadena de pensamiento) para preservar capacidades multi-dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.248 (~8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant) |
| Idiomas soportados | no disponible |
| Licencia | llama3 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM, un transformer decoder-only con 8.030 millones de parametros y una ventana de contexto de 8.192 tokens. La plantilla de chat es la de Llama 3, con tokens de parada `<|eot_id|>` y `<|eom_id|>`, y el repositorio incluye la plantilla Jinja2 embebida en el GGUF (`--jinja` compatible). Los valores de muestreo por defecto del modelo fuente son temperatura 0,6 y top_p 0,9.

El modelo base mlabonne/NeuralDaredevil-8B-abliterated deriva de mlabonne/Daredevil-8B-abliterated y fue ajustado con DPO sobre el dataset mlabonne/orpo-dpo-mix-40k. La conversion a GGUF se realizo con llama.cpp mediante cuantizacion estatica K-Quant sin recalibracion propia del cuantizador, usando un corpus de calibracion hibrido `bartowski_v6` compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibracion). Existe ademas un repositorio separado con cuantizaciones ponderadas iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, etc.): ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno con la plantilla de chat de Llama 3.
- Razonamiento y matematicas de cadena de pensamiento (el corpus de calibracion incluye GSM8K).
- Generacion de codigo (el corpus incluye instrucciones de codigo Python de Alpaca).
- Tool calling / function calling, reforzado en la mezcla de calibracion hibrida.
- Uso como agente conversacional en flujos multi-paso, limitado por el contexto de 8.192 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- La variante abliterated reduce los rechazos del modelo fuente, permitiendo respuestas sobre contenido que el modelo original declinaria.

## Casos de uso

- Asistente local de escritorio: el modelo puede ejecutarse con Ollama o LM Studio en un portatil con 8 a 10 GB de memoria, gestionando conversaciones multi-turno con un contexto de 8.192 tokens y sin envio de datos a la nube.
- Generacion de codigo en pipelines locales: la version Q5_K_M o Q6_K conserva la calidad de codigo del modelo fuente y permite autocompletado y explicacion de fragmentos sobre un corpus de codigo Python.
- Atencion al cliente prompt-driven: con la plantilla Llama 3 y soporte de tool calling, puede integrarse en flujos que consultan APIs o bases de datos, aunque su ventana de 8.192 tokens limita sesiones largas.
- Razonamiento matematico asistido: el modelo fue calibrado con ejemplos de GSM8K, por lo que es adecuado para resolver problemas de aritmetica con cadena de pensamiento en entornos educativos o de prototipado.
- Prototipado de agentes en LLM: su soporte de function calling y plantilla --jinja permite usarlo como motor local en frameworks de agentes durante desarrollo y pruebas sin coste de API.
- Evaluacion de seguridad y red-teaming: al ser una variante abliterated, resulta util para estudios de robustez y comportamiento ante prompts adversarios en entornos controlados.
- Fine-tuning posterior en local: las cuantizaciones Q8_0 y Q6_K sirven de referencia rapida, mientras que el modelo base en safetensors puede usarse para LoRA sobre 8B.

## Benchmarks y rendimiento

Los unicos datos disponibles corresponden al modelo base upstream, no medidos sobre las cuantizaciones del repositorio.

| Benchmark | Ambito | Score |
|---|---|---|
| AI2 Reasoning Challenge (25-shot) | normalized accuracy | 69,28 |
| HellaSwag (10-shot) | normalized accuracy | 85,05 |
| MMLU (5-shot) | accuracy | 69,1 |
| TruthfulQA (0-shot) | mc2 | 60 |
| Winogrande (5-shot) | accuracy | 78,69 |
| GSM8k (5-shot) | accuracy | 71,8 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas Q8_0, Q6_K, Q5_K_M y Q4_K_M en la informacion disponible.

## Requisitos de hardware

- Q8_0: fichero de 8,54 GB; minimo aproximado de 10,4 GB de RAM o VRAM. Calidad practicamente indistinguible de BF16.
- Q6_K: fichero de 6,85 GB; minimo aproximado de 8,3 GB de RAM o VRAM. Recomendado por el autor del repositorio por su equilibrio entre calidad y memoria.
- Q5_K_M: fichero de 6,0 GB (tamano exacto no disponible); cabe en GPUs de 8 GB.
- Q4_K_M: fichero de 5,31 GB; opcion recomendada para descarga rapida y para GPUs de 6 a 8 GB.
- GPUs de consumo: cabe en RTX 4080, RTX 4090, RTX 3090 y en GPUs de 8 GB como RTX 3060 Ti o RTX 4060 Ti usando Q4_K_M o Q5_K_M. Las cuantizaciones Q6_K y Q8_0 encajan comodamente en GPUs de 12 a 24 GB.
- GPUs de datacenter: A100, H100 y L40S soportan sin problemas cualquiera de las cuantizaciones, aunque el modelo es pequeno para aprovecharlas por completo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y endpoints compatibles con Transformers (etiqueta `endpoints_compatible`). Las cuantizaciones i-quant (IQ4_NL, IQ4_XS, IQ3_M) estan en un repositorio separado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NeuralDaredevil-8B-abliterated-GGUF (este) | 8,03B | 8.192 | llama3 | Cuantizaciones GGUF oficiales; MMLU 69,1, GSM8k 71,8; variante abliterated |
| mlabonne/NeuralDaredevil-8B-abliterated | 8,03B | 8.192 | llama3 | Modelo base sin cuantizar; mismo rendimiento, requiere safetensors |
| ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF | 8,03B | 8.192 | llama3 | Cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) para menor uso de memoria |
| Llama 3.1 8B Instruct | 8,03B | 128.000 | llama3.1 | Contexto mucho mayor y licencia mas permisiva, pero sin abliteration y con otro dataset de ajuste |

## Limitaciones y advertencias

- La variante abliterated elimina o reduce las capas de rechazo, por lo que puede generar contenido sensible o inapropiado sin salvaguardas; no es recomendable exponerla directamente al publico sin filtros externos.
- La informacion de idiomas no esta disponible; el modelo hereda el comportamiento del linaje Llama 3, predominantemente en ingles.
- La longitud de contexto de 8.192 tokens es reducida frente a modelos actuales, lo que limita tareas de documentos largos o agentes con historial extenso.
- La licencia llama3 impone restricciones al uso comercial, incluidas condiciones para empresas con mas de 700 millones de usuarios mensuales.
- Las cuantizaciones K-Quant pueden introducir perdida de precision en tareas de razonamiento y codigo, especialmente en Q4_K_M frente a Q6_K o Q8_0.
- Los benchmarks reportados proceden del modelo base y no de las versiones GGUF; el rendimiento real en cada cuantizacion puede diferir.
- Riesgo de alucinacion inherente a un modelo de 8B, acentuado en tareas abiertas o fuera del dominio de calibracion (chat, tool calling, codigo y matematicas).
- El repositorio no incluye informacion sobre sesgos demograficos ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-GGUF
- Fichero Q4_K_M recomendado: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-GGUF/resolve/main/NeuralDaredevil-8B-abliterated-Q4_K_M.gguf
- Modelo base: https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated
- Linea upstream: https://huggingface.co/mlabonne/Daredevil-8B-abliterated
- Repositorio de i-quants: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Dataset de ajuste DPO: https://huggingface.co/datasets/mlabonne/orpo-dpo-mix-40k
- llama.cpp: https://github.com/ggml-org/llama.cpp
