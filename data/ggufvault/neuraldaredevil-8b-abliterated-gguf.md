# ggufvault/NeuralDaredevil-8B-abliterated-GGUF

## Resumen
NeuralDaredevil-8B-abliterated-GGUF es la version cuantizada en formato GGUF del modelo mlabonne/NeuralDaredevil-8B-abliterated, un modelo de lenguaje de 8.030 millones de parametros basado en la arquitectura LlamaForCausalLM con una ventana de contexto de 8.192 tokens. La cuantizacion la realiza el usuario ggufvault mediante llama.cpp, ofreciendo los formatos estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M listos para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo subyacente es un ajuste fino de tipo "abliterated" (que elimina los mecanismos de rechazo del modelo original) entrenado sobre el dataset mlabonne/orpo-dpo-mix-40k, lo que le confiere un caracter conversacional y una mayor permisividad en las respuestas. Esta orientacion lo hace relevante para desarrolladores que necesitan un modelo local sin filtros restrictivos para investigacion, generacion creativa o escenarios donde los modelos alineados convencionales rechazan peticiones legitimas.

La ficha describe principalmente los archivos cuantizados publicados por ggufvault, aunque las capacidades y el rendimiento reflejan los del modelo base original. El repositorio ocupa 26,8 GB e incluye plantilla de chat Llama 3 embebida en el tokenizer, lista para usar con `--jinja`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.248 (8,03 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; el modelo base es de linaje Llama 3, predominantemente ingles) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura LlamaForCausalLM, un transformer decoder-only con atencion causal estandar, sin mecanismos de mezcla de expertos ni atencion lineal. El modelo base fue afinado por mlabonne a partir de Daredevil-8B-abliterated, y el ajuste final se realizo sobre el dataset mlabonne/orpo-dpo-mix-40k, una mezcla de datos de preferencia ORPO y DPO orientada a mejorar el comportamiento conversacional y la alineacion. La variante "abliterated" implica que se han neutralizado direcciones de activacion asociadas al rechazo, de modo que el modelo responde con menor probabilidad de negativa ante peticiones sensibles.

La cuantizacion GGUF se genero con llama.cpp mediante K-Quants estaticos. El corpus de calibracion empleado es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por Bartowski `calibration_datav5.txt`, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). Esta mezcla estratificada cubre chat multi-turno, function/tool calling, razonamiento matematico y codigo. La plantilla de chat Llama 3 esta embebida en el GGUF y es compatible con `--jinja`. Los valores por defecto de muestreo del modelo base son `temperature=0.6` y `top_p=0.9`.

## Capacidades
- Generacion de texto conversacional multi-turno en formato Llama 3.
- Razonamiento y resolucion de problemas matematicos (el modelo base reporta GSM8k de 71,8).
- Generacion y comprension de codigo, apoyada por el corpus de calibracion que incluye instrucciones de Python.
- Conocimiento general y razonamiento academico (MMLU 69,1 en el modelo base).
- Comportamiento "abliterated": menor tasa de rechazo ante peticiones que modelos alineados convencionales rechazan.
- Soporte de plantilla de chat Llama 3 con tokens de parada `<|eot_id|>` y `<|eom_id|>`.
- Compatibilidad con function/tool calling segun el formato de chat Llama 3 (aunque la model card no lo certifica explicitamente).
- Capacidades multilingues: no disponibles de forma declarada; el linaje Llama 3 sugiere predominio del ingles.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso
- Atencion al cliente automatizada: con 8.192 tokens de contexto, el modelo puede gestionar conversaciones multi-turno con historial extenso y respuestas conversacionales coherentes, desplegado en local con Ollama o llama.cpp.
- Generacion de codigo en local: su entrenamiento con instrucciones de Python y su tamano de 8B permiten asistencia de programacion en entornos sin acceso a la nube, integrable en editores mediante LM Studio o servidores llama.cpp.
- Razonamiento matematico asistido: el modelo base obtiene 71,8 en GSM8k, adecuado para resolver problemas aritmeticos y de sentido comun en aplicaciones educativas o de analisis.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin mecanismos de rechazo, util para analisis de sesgos y red-teaming controlado.
- Generacion creativa sin filtros: escritura de ficcion, guiones o contenido donde los modelos alineados rechazan temas sensibles, con la advertencia de revision humana obligatoria.
- Prototipado de agentes conversacionales: el formato de chat Llama 3 y la compatibilidad con `--jinja` facilitan la integracion en pipelines de agentes con tool calling.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (5,31 GB) y Q5_K_M (6,85 GB) permiten ejecutar el modelo en GPU consumer de 8-12 GB de VRAM.

## Benchmarks y rendimiento

Resultados reportados por el modelo base mlabonne/NeuralDaredevil-8B-abliterated (copiados en la model card del GGUF):

| Benchmark | Puntuacion |
|---|---:|
| AI2 Reasoning Challenge (25-shot, accuracy normalizada) | 69,28 |
| HellaSwag (10-shot, accuracy normalizada) | 85,05 |
| MMLU (5-shot, accuracy) | 69,1 |
| TruthfulQA (0-shot, mc2) | 60 |
| Winogrande (5-shot, accuracy) | 78,69 |
| GSM8k (5-shot, accuracy) | 71,8 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas GGUF en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM minima por cuantizacion (segun la model card): Q8_0 ~10,4 GB; Q6_K ~8,3 GB; Q5_K_M ~6,85 GB de archivo (minimo estimado en torno a 8 GB); Q4_K_M 5,31 GB de archivo (minimo estimado en torno a 6-7 GB).
- GPU recomendadas: A100, H100 o RTX 4090 para Q8_0 y Q6_K con maxima calidad; RTX 3090/4080 para Q5_K_M y Q4_K_M.
- Cabe en GPU consumer: si, en tarjetas de 8-12 GB con Q4_K_M y Q5_K_M; Q6_K y Q8_0 requieren 10-12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modelo base tambien es compatible con transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Existen cuantizaciones iMatrix/iQuants adicionales (IQ4_NL, IQ4_XS, IQ3_M, etc.) en el repositorio ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF para reducir aun mas el consumo de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8k | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NeuralDaredevil-8B-abliterated (GGUF) | 8,03 B | 8.192 | 69,1 | 71,8 | llama3 | GGUF, safetensors |
| Llama 3 8B Instruct | 8,03 B | 8.192 | ~68,4 | ~79,6 | llama3 | safetensors, GGUF |
| Mistral 7B Instruct v0.3 | 7,24 B | 32.768 | ~60,1 | ~52,2 | Apache 2.0 | safetensors, GGUF |
| Qwen2.5 7B Instruct | 7,62 B | 32.768 | ~74,2 | ~85,4 | Apache 2.0 | safetensors, GGUF |

Nota: los valores de los modelos comparativos son aproximados y provienen de sus respectivas model cards publicas; no se han verificado en la informacion proporcionada. La principal diferencia de NeuralDaredevil-8B-abliterated frente a Llama 3 8B Instruct es su caracter abliterated (menor rechazo) y un ajuste ORPO/DPO adicional, a costa de una ligera reduccion en GSM8k.

## Limitaciones y advertencias
- Sesgos conocidos: al ser un modelo abliterated, puede generar contenido que modelos alineados rechazan; no se han publicado evaluaciones de sesgo especificas en la informacion disponible.
- Riesgo de alucinacion: como todo modelo de 8B sin mecanismos de verificacion, puede inventar hechos, citas o codigo incorrecto; se recomienda validacion humana en produccion.
- Limitaciones de contexto: 8.192 tokens es un contexto moderado comparado con modelos actuales de 32K-128K; no apto para documentos muy largos sin tecnicas de recuperacion.
- Limitaciones de idioma: no se declara soporte multilingue; el modelo esta orientado al ingles y su rendimiento en castellano no esta verificado.
- Restricciones de licencia: la licencia llama3 impone condiciones de uso comercial (politica de uso aceptable de Llama 3) y requiere atribucion; revisar los terminos antes de uso comercial.
- Caveat de produccion: las cuantizaciones Q4_K_M y menores pueden degradar ligeramente el razonamiento y la fidelidad del codigo; para tareas criticas se recomienda Q6_K o Q8_0.
- El modelo no incluye salvaguardas de seguridad robustas por su naturaleza abliterated; no es adecuado para aplicaciones orientadas a usuarios finales sin filtros adicionales.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-GGUF
- Modelo base: https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated
- Lineaje upstream: https://huggingface.co/mlabonne/Daredevil-8B-abliterated
- Cuantizaciones iMatrix/iQuants: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/orpo-dpo-mix-40k
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-GGUF/resolve/main/NeuralDaredevil-8B-abliterated-Q4_K_M.gguf
