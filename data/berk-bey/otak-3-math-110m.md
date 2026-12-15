# Berk-Bey/OTAK-3-Math-110M

## Resumen

OTAK-3-Math-110M es un modelo de lenguaje de tipo causal decoder-only desarrollado por Yusuf Berk Genç bajo el sello YBG13, especializado en problemas matemáticos y de geometría en turco. Con 109.529.856 parámetros totales, se basa en una arquitectura LlamaForCausalLM de 12 capas, 12 cabezas de atención y dimensión oculta de 768, con una ventana de contexto de 1024 tokens. Su rasgo diferencial es un tokenizador BPE byte-level entrenado desde cero específicamente para turco con 32.000 tokens de vocabulario, que según el autor reduce el consumo de tokens entre un 43 % y un 58 % frente a tokenizadores multilingües como los de Llama-3, Qwen 2.5, Mistral o TinyLlama.

El modelo fue preentrenado con 2.200 millones de tokens en turco (Wikipedia turca y FineWeb-2) sobre NVIDIA H100 SXM en bfloat16, con un coste declarado de 4,24 USD, y posteriormente ajustado con problemas matemáticos y de geometría de varios pasos. Su flujo de inferencia produce un plan numerado mediante etiquetas think y, a continuación, un bloque de código Python que realiza el cálculo exacto. Se distribuye en safetensors y en una cuantización GGUF Q8_0 de aproximadamente 113 MB, pensada para ejecución en CPU y dispositivos móviles sin conexión. Por su tamaño reducido y su enfoque idiomático, resulta relevante como ejemplo de modelo pequeño de dominio específico y bajo coste de entrenamiento, no como alternativa a modelos generalistas de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (decoder-only transformer, SwiGLU, RoPE) |
| Parametros totales | 109.529.856 (aproximadamente 110M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (aproximadamente 113 MB); safetensors en bfloat16 |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM con 12 capas, 12 cabezas de atención, `hidden_size=768`, activación SwiGLU y embeddings posicionales rotatorios (RoPE). El tokenizador es un Byte-Level BPE propio de 32.000 tokens entrenado desde cero para turco, con una ratio declarada de 1,50 tokens por palabra, frente a 2,65 de Qwen 2.5, 3,52 de TinyLlama, 3,56 de Mistral v0.3 y 3,59 de SmolLM2.

El preentrenamiento consumió 2.200 millones de tokens en turco procedentes de Wikipedia turca y FineWeb-2, ejecutado en una NVIDIA H100 SXM en bfloat16 con un coste total declarado de 4,24 USD. Tras el preentrenamiento se aplicó un ajuste fino con problemas matemáticos y de geometría turcos de múltiples pasos, orientado a que el modelo genere un plan breve con etiquetas think y un bloque de código Python para la resolución exacta. No se documentan en la información disponible detalles sobre RLHF, DPO ni sobre la composición exacta del conjunto de ajuste fino.

## Capacidades

- Generación de texto en turco con formato de chat basado en tokens especiales (`<|bos|>`, `<|system|>`, `<|user|>`, `<|assistant|>`, `<|eos|>`).
- Resolución de problemas matemáticos y de geometría de varios pasos mediante un plan numerado con etiquetas think seguido de código Python.
- Generación de código Python dentro de bloques delimitados, orientada al cálculo numérico.
- Respuesta a preguntas de tipo QA y RAG en turco, con un 96,4 % de acierto declarado en el benchmark interno de 500 preguntas.
- Purismo lingüístico en turco declarado del 99,2 % en el benchmark interno.
- Capacidad de ejecución local sin conexión en CPU y dispositivos móviles mediante GGUF Q8_0.
- No se documenta soporte de tool calling, function calling, razonamiento agéntico multi-paso, visión, audio ni modo de pensamiento extendido más allá del plan think descrito.

## Casos de uso

- Resolución asistida de ejercicios de matemáticas y geometría en turco: el modelo genera un plan breve y un bloque de Python que calcula el resultado, lo que permite integrarlo en tutores educativos o cuadernos interactivos para estudiantes turcoparlantes.
- Generación de scripts de cálculo en Python: dado un enunciado numérico en turco, produce código ejecutable que puede validarse en un entorno aislado antes de mostrar la respuesta al usuario.
- Procesamiento de formularios y facturas en turco con extracción de operaciones aritméticas: su tokenizador específico reduce el coste por documento en pipelines de OCR más LLM.
- Despliegue en dispositivos móviles o entornos sin conectividad: la cuantización Q8_0 de 113 MB permite ejecutar el modelo en CPU mediante llama.cpp para asistentes locales de cálculo.
- Filtrado y normalización de texto turco en pipelines de datos: su purismo lingüístico declarado del 99,2 % lo hace útil como generador de ejemplos sintéticos o como corrector de estilo en turco.
- Base para experimentación académica en modelos pequeños: sirve como punto de partida de bajo coste (4,24 USD de preentrenamiento) para estudiar tokenizadores específicos de idioma y ajuste fino en dominios concretos.
- Evaluación comparativa de tokenizadores: su ratio de 1,50 tokens por palabra permite medir el impacto de tokenizadores idiomáticos frente a multilingües en tareas de longitud de contexto fija.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark interno de 1.000 preguntas (500 GSM8K-TR y 500 de QA/RAG en turco no vistas):

| Modelo | Parametros | GSM8K-TR (500) | Turco QA/RAG (500) | Pureza turca | Velocidad (batch) |
|---|---:|---:|---:|---:|---:|
| OTAK-3 (familia) | 110M | 6,0 % | 96,4 % | 99,2 % | 968,8 tok/s |
| SmolLM2-Instruct | 135M | 4,0 % | 63,0 % | 95,8 % | 631,1 tok/s |
| Qwen 2.5-Instruct | 500M | 5,8 % | 34,6 % | 98,6 % | 615,2 tok/s |
| TinyLlama-Chat | 1,1B | 5,0 % | 51,2 % | 86,0 % | 779,7 tok/s |

Resultados de eficiencia del tokenizador (tokens por palabra):

| Modelo | Tokens / palabra | Ahorro de OTAK-3 |
|---|---:|---:|
| OTAK-3 (32k) | 1,50 | Referencia |
| Qwen 2.5 (0,5B–7B) | 2,65 | 43,4 % menos |
| TinyLlama (1,1B) | 3,52 | 57,4 % menos |
| Mistral v0.3 (7B) | 3,56 | 57,9 % menos |
| SmolLM2 (135M) | 3,59 | 58,2 % menos |

Evaluación declarada en el benchmark CETVEL de la Universidad Koç (`xnli_tr`, límite 200):

| Modelo | Resultado |
|---|---:|
| OTAK-3 Uranyum (110M) | 36,50 % |
| YTÜ COSMOS Turkish-GPT2 124M | 33,50 % |
| SmolLM2 135M | 32,00 % |

No se han publicado resultados de benchmarks independientes adicionales en la información disponible. Los datos anteriores proceden de la model card del autor y no han sido verificados de forma externa.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,22 GB para los pesos, más overhead de activaciones y KV cache para 1024 tokens; en la práctica cabe en cualquier GPU con 1 GB o más.
- VRAM estimada con GGUF Q8_0: aproximadamente 113 MB de pesos, ejecutable íntegramente en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs de gama baja como GTX 1650 o superiores, y en GPUs de datacenter (A100, H100) para entrenamiento o evaluación por lotes.
- Cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4090, etc.) con un uso de memoria mínimo.
- Opciones de despliegue: transformers (con `device_map="auto"`), llama-cpp-python con el archivo GGUF Q8_0, y potencialmente Ollama o TGI al ser compatible con el pipeline text-generation-inference y endpoints compatibles según los tags del repositorio.
- Latencia y throughput: el autor declara 968,8 tokens/s en modo batch para la familia OTAK-3 de 110M; no se especifican las condiciones exactas de hardware para esa medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-TR | QA/RAG turco | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| OTAK-3-Math-110M | 110M | 1024 | 6,0 % | 96,4 % | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| SmolLM2-Instruct | 135M | no disponible | 4,0 % | 63,0 % | no disponible | Hugging Face |
| Qwen 2.5-Instruct | 500M | no disponible | 5,8 % | 34,6 % | no disponible | Hugging Face |
| TinyLlama-Chat | 1,1B | no disponible | 5,0 % | 51,2 % | no disponible | Hugging Face |
| YTÜ COSMOS Turkish-GPT2 | 124M | no disponible | no disponible | 33,50 % (CETVEL) | no disponible | Hugging Face |

La comparativa se basa en los datos declarados por el autor en la model card. No se dispone de evaluaciones independientes que permitan contrastar estos resultados.

## Limitaciones y advertencias

- Modelo experimental de 110M de parámetros: el propio autor advierte de que no es alternativa a modelos grandes y de que puede cometer errores en preguntas factuales.
- El rendimiento en GSM8K-TR es bajo (6,0 %), por lo que no es fiable para resolución autónoma de problemas matemáticos sin verificación del código generado.
- Ventana de contexto limitada a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Soporte exclusivo de turco: no se documenta capacidad multilingüe.
- Riesgo de alucinación en preguntas factuales y en la generación de código Python, que debe ejecutarse en un entorno aislado.
- Los benchmarks proceden del propio autor y no han sido verificados externamente; deben interpretarse con cautela.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo se distribuye sin garantías y el autor no ofrece soporte.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se documentan sesgos específicos, pero un modelo entrenado únicamente con datos en turco puede reflejar los sesgos de Wikipedia turca y FineWeb-2.

## Enlaces

- Hugging Face: https://huggingface.co/Berk-Bey/OTAK-3-Math-110M
- Demo web: https://model.ybg13.com
- Sitio del desarrollador: https://ybg13.com
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos adicionales) en la información disponible.
