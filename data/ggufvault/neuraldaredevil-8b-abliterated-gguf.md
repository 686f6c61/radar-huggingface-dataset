# ggufvault/NeuralDaredevil-8B-abliterated-GGUF

## Resumen

NeuralDaredevil-8B-abliterated-GGUF es la version cuantizada en formato GGUF del modelo mlabonne/NeuralDaredevil-8B-abliterated, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de 8.030 millones de parametros con arquitectura LlamaForCausalLM, derivado de la linea Daredevil-8B-abliterated y ajustado mediante tecnicas de abliteration (eliminacion de direcciones de rechazo en los pesos) y entrenamiento DPO sobre el dataset mlabonne/orpo-dpo-mix-40k.

El modelo resuelve el problema de desplegar localmente un modelo conversacional de 8B con ventana de contexto de 8.192 tokens en hardware de consumo, ofreciendo cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp y compatibles con Ollama, LM Studio, Jan, Open WebUI y el propio llama.cpp.

Su relevancia ahora radica en que permite ejecutar un modelo de 8B con calidad cercana a BF16 en GPUs consumer (la variante Q4_K_M ocupa 5,31 GB) y en que el proceso de abliteration elimina la capa de rechazo del modelo base, lo que lo hace atractivo para aplicaciones que requieren respuestas sin filtros editoriales, siempre bajo la licencia llama3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.248 (8,03B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico via llama.cpp); IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio separado i1-GGUF |
| Idiomas soportados | No disponible |
| Licencia | llama3 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM, un transformer decoder-only de 8.030 millones de parametros con ventana de contexto maxima de 8.192 tokens. El modelo base mlabonne/NeuralDaredevil-8B-abliterated se obtuvo a partir de mlabonne/Daredevil-8B-abliterated mediante abliteration, una tecnica que identifica y elimina las direcciones de activacion asociadas al rechazo, y posteriormente se ajusto con DPO sobre el dataset mlabonne/orpo-dpo-mix-40k. No se dispone de informacion sobre el numero total de tokens de preentrenamiento ni sobre la composicion completa del dataset original.

La cuantizacion se realizo con llama.cpp mediante K-Quant estatico, usando el corpus de calibracion bartowski_v6 (GGUFVault v6 Hybrid, que combina chat multi-turno, tool calling, chain-of-thought matemático y codigo). La composicion del corpus incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). El chat template es el de Llama 3 (389 caracteres, compatible con --jinja) y los parametros de muestreo por defecto son temperature=0.6 y top_p=0.9.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 8.192 tokens.
- Razonamiento y matematicas: el modelo base reporta 71,8 en GSM8k (5-shot), lo que indica capacidad para problemas aritmeticos de varios pasos.
- Generacion de codigo: el corpus de calibracion incluye instrucciones de codigo Python, y el modelo base mantiene capacidades de programacion.
- Conocimiento general: MMLU de 69,1 (5-shot) en el modelo base.
- Razonamiento de sentido comun: HellaSwag de 85,05 (10-shot) y Winogrande de 78,69 (5-shot).
- Tool calling / function calling: el corpus de calibracion incluye datos de tool calling, aunque no hay evaluacion formal publicada.
- Capacidades multilingues: no disponibles; el modelo card no documenta idiomas soportados.
- Modo sin filtros: la abliteration elimina las direcciones de rechazo, por lo que el modelo responde a solicitudes que el modelo base rechazaria.
- No soporta vision, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional local sin censura: desplegado con Ollama o LM Studio, el modelo gestiona conversaciones multi-turno de hasta 8.192 tokens en una GPU consumer, util para prototipos de chat que requieren respuestas sin rechazos editoriales.
- Generacion de codigo en entornos de desarrollo: integrado via llama.cpp en un plugin de editor, el modelo produce fragmentos de codigo Python y otros lenguajes, con la ventaja de ejecutarse en hardware local sin coste de API.
- Razonamiento matematico asistido: con GSM8k de 71,8 en el modelo base, puede resolver problemas aritmeticos de varios pasos en aplicaciones educativas o de automatizacion de calculos.
- Evaluacion de seguridad y red teaming: la abliteration permite estudiar el comportamiento de un modelo sin capa de rechazo, util para investigadores que analizan sesgos y riesgos de modelos abiertos.
- Prototipado de agentes con tool calling: el corpus de calibracion incluye datos de function calling, por lo que el modelo puede integrarse en flujos de agente sencillos con llamadas a herramientas, aunque no hay benchmarks formales de esta capacidad.
- Clasificacion y extraccion de informacion: con 8K de contexto, el modelo puede procesar documentos de hasta aproximadamente 6.000 palabras para tareas de resumen, extraccion de entidades o clasificacion de texto en local.
- Fine-tuning adicional: al estar en GGUF y derivar de un modelo abierto bajo licencia llama3, sirve como base para ajustes ligeros con LoRA en entornos con recursos limitados.

## Benchmarks y rendimiento

Los benchmarks reportados corresponden al modelo base mlabonne/NeuralDaredevil-8B-abliterated (no al GGUF cuantizado, aunque el autor indica que la cuantizacion Q8_0 es practicamente indistinguible de BF16):

| Benchmark | Metrica | Puntuacion |
|---|---|---|
| AI2 Reasoning Challenge (25-shot) | normalized accuracy | 69,28 |
| HellaSwag (10-shot) | normalized accuracy | 85,05 |
| MMLU (5-shot) | accuracy | 69,1 |
| TruthfulQA (0-shot) | mc2 | 60 |
| Winogrande (5-shot) | accuracy | 78,69 |
| GSM8k (5-shot) | accuracy | 71,8 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas Q4_K_M, Q5_K_M ni Q6_K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun el modelo card):
  - Q8_0: 8,54 GB de archivo, ~10,4 GB minimos de RAM/VRAM.
  - Q6_K: 6,85 GB de archivo, ~8,3 GB minimos.
  - Q5_K_M: ~6,4 GB de archivo (tamano exacto no disponible en el extracto), ~7,8 GB estimados.
  - Q4_K_M: 5,31 GB de archivo, ~6,5 GB estimados; recomendado por el autor como mejor equilibrio calidad/velocidad/memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs consumer de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070); Q6_K requiere 8-10 GB (RTX 3080, RTX 4070); Q8_0 requiere 12 GB o mas (RTX 3060 12GB, RTX 4070 Ti, RTX 4080, RTX 4090) o GPUs de datacenter como A100/H100.
- Cabe en GPU consumer: si, en todas las cuantizaciones indicadas segun la VRAM disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien es compatible con endpoints (tag endpoints_compatible) y con la libreria transformers para el modelo original.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NeuralDaredevil-8B-abliterated-GGUF (este) | 8,03B | 8.192 | llama3 | GGUF en Hugging Face, 1.606 descargas | Version cuantizada del modelo abliterated con DPO |
| mlabonne/NeuralDaredevil-8B-abliterated | 8,03B | 8.192 | llama3 | Pesos completos en Hugging Face | Modelo base sin cuantizar, mismo rendimiento |
| mlabonne/Daredevil-8B-abliterated | 8B | no disponible | llama3 | Pesos completos en Hugging Face | Linea upstream, sin el ajuste DPO |
| Meta Llama 3 8B Instruct | 8B | 8.192 | llama3 | Pesos completos y GGUF disponibles | Modelo original con filtros de seguridad; este modelo deriva de la familia Llama 3 |

No se dispone de comparativas con otros modelos abliterated de 8B en la informacion proporcionada; las alternativas de la misma categoria (Llama 3 8B, Mistral 7B, Qwen 2.5 7B) no tienen datos de rendimiento en este documento.

## Limitaciones y advertencias

- Sesgos conocidos: la abliteration elimina las direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido ofensivo, peligroso o no alineado; no hay evaluacion de sesgos publicada.
- Riesgo de alucinacion: como todo modelo de 8B, puede inventar hechos; el modelo base obtiene 60 en TruthfulQA (mc2), lo que indica margen de mejora en veracidad.
- Limitaciones de contexto: ventana maxima de 8.192 tokens, inferior a modelos actuales de 32K-128K; no apto para documentos extensos sin fragmentacion.
- Idioma: no se documentan idiomas soportados; el modelo card esta en ingles y el entrenamiento se realizo principalmente con datos en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: licencia llama3, que impone condiciones de uso comercial (politica de uso aceptable de Meta); es necesario revisar los terminos antes de uso en produccion.
- Caveat de produccion: la cuantizacion K-Quant introduce perdida de calidad frente a BF16; el autor recomienda Q4_K_M como equilibrio pero Q8_0 para maxima fidelidad. No hay benchmarks de las versiones cuantizadas, por lo que la degradacion real no esta medida.
- Tool calling y agentes: sin evaluacion formal publicada; el soporte es inferido del corpus de calibracion, no verificado.
- El repositorio tiene 0 likes y 1.606 descargas, lo que indica baja adopcion y poca validacion comunitaria.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-GGUF
- Modelo base: https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated
- Linea upstream: https://huggingface.co/mlabonne/Daredevil-8B-abliterated
- Repositorio de cuantizaciones i1-GGUF: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo recomendado Q4_K_M: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-GGUF/resolve/main/NeuralDaredevil-8B-abliterated-Q4_K_M.gguf
