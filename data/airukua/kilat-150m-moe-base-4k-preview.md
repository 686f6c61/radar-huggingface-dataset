# AiRukua/kilat-150m-moe-base-4k-preview

## Resumen

Kilat 2.0 150M MoE Base 4K Preview es un modelo de lenguaje de tipo base desarrollado por AiRukua, un proyecto independiente que publica checkpoints experimentales bajo licencia Apache 2.0. Se trata de un modelo pequeno (154,6 millones de parametros totales, unos 66,5 millones activos por token) construido sobre la arquitectura propietaria Kilat v2.0 Macro-Synergy, que combina atencion lineal con decaimiento exponencial global, atencion latente al estilo MLA (Multi-head Latent Attention) y un mezclador de expertos DeepSeekMoE con enrutamiento top-2 mas un experto compartido.

Este checkpoint concreto es la segunda etapa (Stage 2 Mid-Training Preview) de una familia que arranco con un modelo base entrenado con 100.000 millones de tokens de FineWeb-Edu. En esta fase se amplia la ventana de contexto de 2.048 a 4.096 tokens, se expande el vocabulario de 50.257 a 58.496 tokens con 8.239 fusiones BPE nuevas orientadas a indonesio y codigo, y se anaden aproximadamente 10.490 millones de tokens de ciencia, matematicas, Python e indonesio.

Su relevancia es doble: por un lado, explora arquitecturas sub-cuadraticas hibridas en un regimen de parametros muy reducido, lo que permite experimentar con atencion lineal y MoE en hardware de consumo; por otro, incorpora un enfasis explicito en indonesio, un idioma poco representado en modelos abiertos de este tamano. Es un checkpoint de investigacion, no un modelo afinado para instrucciones ni para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kilat v2.0 Macro-Synergy: transformer hibrido con 12 capas (6 de atencion lineal con decaimiento global exponencial + 6 de atencion latente MLA), mezcla de expertos DeepSeekMoE con SwiGLU |
| Parametros totales | 154.630.212 (aproximadamente 154,6 M) |
| Parametros activos | Aproximadamente 66,5 M por token |
| Longitud de contexto | 4.096 tokens (ampliado desde 2.048 en la etapa anterior) |
| Tipos de cuantizacion | No disponible (el repo solo contiene pesos en safetensors; no se publican versiones GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) e indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, requiere `trust_remote_code=True`) |

Otros hiperparametros relevantes: `d_model = 384`, 6 cabezas de atencion con `d_head = 64`, dimension latente MLA de 96 (ratio de compresion 4x del estado KV), dimension RoPE desacoplada de 32 con `rope_base = 100.000`, 8 expertos enrutados con top-2 mas 1 compartido, y embeddings atados (`lm_head` ligado a `wte`). El vocabulario final es de 58.496 tokens.

## Arquitectura y entrenamiento

La arquitectura Kilat v2.0 combina dos mecanismos de atencion en capas alternas. Las capas de atencion lineal con decaimiento global aplican un factor de decaimiento exponencial sobre el estado recurrente, lo que reduce el coste de computo a escala sub-cuadratica respecto a la longitud de secuencia. Las capas MLA comprimen el estado clave-valor en una representacion latente de 96 dimensiones (frente a las 384 de `d_model`), lo que reduce el coste de memoria del KV cache durante la generacion. La capa de mezcla de expertos sigue el esquema DeepSeekMoE: 8 expertos enrutados con activacion top-2 y un experto compartido siempre activo, con enrutamiento sin bias.

El entrenamiento se organiza en etapas. La etapa 1 entreno el modelo base con 100.000 millones de tokens de FineWeb-Edu (checkpoint `AiRukua/Kilat2.0-150M-MoE-Base`, paso 190.735). La etapa 2, que corresponde a este checkpoint, parte de esos pesos, inyecta las 8.239 fusiones BPE nuevas inicializando los embeddings mediante media de subpalabras, y entrena 20.000 pasos a 524.288 tokens por paso (aproximadamente 10.490 millones de tokens) con una mezcla de datos: 30% FineWeb-Edu (sample-10BT) como replay de ciencia y texto general, 22% FineWeb-2 en indonesio latino, 8% Wikipedia en indonesio, 22% FineMath-4plus para matematicas y 18% CodeParrot-clean para Python. El scheduler es WSDLR con `lr = 1.0e-4`, 400 pasos de warmup, 8.000 de cooldown, `weight_decay = 0.05` y entrenamiento en BF16. La telemetria final reportada es `loss = 1.9700` y `ppl = 7.17`.

No se documenta en la informacion disponible si hubo RLHF, DPO ni ninguna fase de alineacion; se trata de un checkpoint base sin ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en ingles e indonesio, con enfasis en texto educativo y cientifico.
- Razonamiento matematico basico, reforzado por la mezcla de FineMath-4plus durante la etapa 2.
- Generacion de codigo Python, gracias al 18% de CodeParrot-clean en el entrenamiento y a la expansion de vocabulario orientada a codigo.
- Continuacion de texto y modelado de lenguaje puro: no es un modelo de chat ni de instrucciones.
- Capacidad multilingue limitada a ingles e indonesio; no se declaran otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision, audio ni ninguna modalidad adicional.
- Ventana de contexto de 4.096 tokens, adecuada para documentos cortos y fragmentos de codigo, no para contextos largos.

## Casos de uso

- Investigacion en arquitecturas sub-cuadraticas: el modelo sirve como banco de pruebas a pequena escala para medir el comportamiento de la atencion lineal con decaimiento global y MLA frente a atencion cuadratica clasica, con un coste de entrenamiento e inferencia muy bajo.
- Generacion de texto educativo en indonesio: continuacion de articulos de ciencia o divulgacion en bahasa Indonesia, aprovechando el 30% de datos indonesios (FineWeb-2 y Wikipedia) de la etapa 2.
- Completado de codigo Python en entornos con recursos limitados: el modelo puede autocompletar funciones y fragmentos, aunque su tamano lo hace adecuado para prototipos y no para asistencia de codigo en produccion.
- Experimentos de destilacion o inicializacion: al ser un modelo base pequeno con vocabulario ampliado, puede servir como punto de partida para fine-tuning supervisado en tareas concretas o como alumno en destilacion desde modelos mayores.
- Evaluacion de tecnicas de expansion de vocabulario: el checkpoint documenta la inyeccion de fusiones BPE y la inicializacion por media de subpalabras, lo que lo convierte en una referencia practica para estudiar este procedimiento.
- Pruebas de inferencia en hardware de consumo: con 154,6 M de parametros totales y 66,5 M activos, cabe en GPUs de gama baja y en CPU, lo que permite validar pipelines de transformers con `trust_remote_code` sin infraestructura dedicada.
- Generacion de texto sintetico para aumento de datos en indonesio o en dominios cientificos, siempre con revision humana dada la calidad limitada esperable en este tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona como trabajo futuro la evaluacion con `lm-evaluation-harness` contra el checkpoint de la etapa 1, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra tarea. El unico dato de rendimiento reportado es la telemetria de entrenamiento: `loss = 1.9700` y `ppl = 7.17` al paso 20.000.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,31 GB solo para pesos (154,6 M de parametros a 2 bytes), mas overhead de activaciones y KV cache; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- En FP32: aproximadamente 0,62 GB de pesos, tambien trivial para cualquier GPU moderna.
- GPU recomendadas: cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso CPU para inferencia por lotes pequenos; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos diez anos, y tambien en iGPU con memoria unificada suficiente.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada oficialmente). No se publican pesos GGUF, por lo que llama.cpp y Ollama no son utilizables sin conversion previa. vLLM y TGI no estan documentados para esta arquitectura con codigo personalizado.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano, se espera una latencia muy baja en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|---|
| Kilat 2.0 150M MoE Base 4K Preview | 154,6 M | 66,5 M | 4.096 | Apache 2.0 | en, id | Hibrido lineal + MLA + DeepSeekMoE; checkpoint base |
| SmolLM2-135M | 135 M | 135 M (denso) | 8.192 | Apache 2.0 | en (principalmente) | Transformer denso, con version instruct; sin indonesio declarado |
| Qwen2.5-0.5B | 494 M | 494 M (denso) | 32.768 | Apache 2.0 | multilingue amplio | Mayor capacidad pero 3x mas parametros; incluye version instruct |
| Pythia-160M | 160 M | 160 M (denso) | 2.048 | Apache 2.0 | en | Referencia academica densa; sin MoE ni atencion lineal |

La comparativa se basa en caracteristicas publicas de estos modelos; no se dispone de resultados de benchmarks del modelo Kilat para comparar rendimiento real. Frente a alternativas densas del mismo orden, Kilat destaca por su arquitectura hibrida y su soporte de indonesio, pero carece de version instruct y de ecosistema de cuantizaciones.

## Limitaciones y advertencias

- Es un checkpoint base sin alineacion: no sigue instrucciones, no mantiene formato de chat y puede generar contenido incoherente o inapropiado si se usa como asistente.
- Riesgo alto de alucinacion: con 66,5 M de parametros activos, la capacidad de almacenar conocimiento factual es muy limitada; no debe usarse como fuente de hechos.
- Sesgos: los datos de entrenamiento (FineWeb-Edu, FineWeb-2, Wikipedia, FineMath, CodeParrot) arrastran sesgos de genero, culturales y de representacion; el enfasis en indonesio latino excluye otras variedades y alfabetos.
- Limitacion de contexto: 4.096 tokens es una ventana corta para documentos largos o conversaciones multi-turno extensas.
- Limitacion idiomatica: solo se declaran ingles e indonesio; el rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera pobre.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de desplegarlo en entornos sensibles.
- No hay cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni integracion documentada con vLLM, TGI o llama.cpp, lo que limita las opciones de despliegue en produccion.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo base sin garantias de calidad, cualquier uso en produccion exigiria fine-tuning, evaluacion y filtros de seguridad propios.
- El modelo se publica como "preview" y con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiRukua/kilat-150m-moe-base-4k-preview
- Checkpoint de la etapa 1 (100B FineWeb-Edu Base): https://huggingface.co/AiRukua/Kilat2.0-150M-MoE-Base
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset CodeParrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Dataset Wikipedia (indonesio): https://huggingface.co/datasets/wikimedia/wikipedia
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales del modelo.
