# GAshurov/Nanofiction-250M

## Resumen

Nanofiction-250M es un modelo de generacion de texto de tipo decoder-only con 254 millones de parametros, desarrollado por el usuario GAshurov y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un transformer de arquitectura estilo GPT-2, entrenado desde inicializacion aleatoria sobre el conjunto de datos PG-19, un corpus de libros de dominio publico del Proyecto Gutenberg.

El modelo cuenta con 16 capas, 16 cabezas de atencion, embeddings de tokens y de salida compartidos (tied) y una ventana de contexto de 1.024 tokens. El entrenamiento proceso aproximadamente 2.600 millones de tokens en 5.000 pasos de optimizacion. Su proposito principal es la generacion de texto y la completacion de prompts, orientado a experimentacion con modelos pequenos de lenguaje y a tareas de narrativa breve.

Es relevante como ejemplo de modelo compacto entrenado desde cero sobre un corpus especifico de libros, lo que permite estudiar el comportamiento de transformers pequenos en generacion literaria y servir como base para fine-tuning o para pruebas de inferencia en hardware muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 |
| Parametros totales | 254 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | no disponible (entrenado sobre PG-19, corpus mayoritariamente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint PyTorch) |

## Arquitectura y entrenamiento

Nanofiction-250M es un transformer decoder-only de 16 capas y 16 cabezas de atencion, con embeddings de tokens y de salida compartidos y una longitud de contexto de 1.024 tokens. La arquitectura sigue el diseno clasico de GPT-2, sin innovaciones documentadas como atencion lineal, mezcla de expertos o decodificacion especulativa.

El modelo se entreno desde inicializacion aleatoria sobre PG-19, un corpus de libros de dominio publico del Proyecto Gutenberg. El entrenamiento proceso aproximadamente 2.600 millones de tokens distribuidos en 5.000 pasos de optimizacion. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto y completacion de prompts en modo no interactivo o interactivo.
- Generacion de narrativa breve y continuacion de texto literario, dado el corpus de entrenamiento basado en libros.
- Inferencia local mediante la implementacion PyTorch incluida en el repositorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking mode), vision ni audio.
- Capacidades multilingues no documentadas; el corpus de entrenamiento es mayoritariamente en ingles.

## Casos de uso

- Completacion de prompts narrativos: el modelo puede continuar frases o parrafos iniciales en tareas de escritura creativa breve, aprovechando su entrenamiento sobre libros de dominio publico y su ventana de 1.024 tokens.
- Experimentacion academica con transformers pequenos: sirve como referencia reproducible para estudiar el comportamiento de modelos de ~250M parametros entrenados desde cero sobre un corpus literario concreto.
- Base para fine-tuning: por su tamano reducido y licencia Apache 2.0, puede adaptarse con ajuste fino a dominios especificos o estilos de escritura en entornos con recursos limitados.
- Pruebas de inferencia en hardware de consumo: al caber en GPU de gama media y en CPU, es adecuado para validar pipelines de generacion de texto en local antes de escalar a modelos mayores.
- Generacion de texto en entornos educativos: permite ilustrar el funcionamiento de un decoder-only transformer y sus limitaciones (repeticion, incoherencia) en demostraciones practicas.
- Prototipado de interfaces de autocompletado: puede integrarse en prototipos de editores o herramientas de escritura asistida donde la latencia y el coste de computo sean criticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en precision FP32 (254M parametros x 4 bytes), alrededor de 0,5 GB en FP16/BF16. La cuantizacion a 8 bits o 4 bits reduciria el requisito por debajo de 0,5 GB, aunque no se documentan variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; cabe en GPUs de consumo como GTX 1650, RTX 3050, RTX 3060, RTX 4060 o superiores. Tambien es viable en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU de consumo moderna.
- Opciones de despliegue: la model card solo documenta la implementacion PyTorch incluida en el repositorio (`Inference.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanofiction-250M | 254M | 1.024 tokens | Apache 2.0 | Hugging Face (GAshurov/Nanofiction-250M) |
| GPT-2 (124M / 355M) | 124M / 355M | 1.024 tokens | MIT (segun publicacion original de OpenAI) | Hugging Face (openai-community/gpt2) |
| GPT-Neo 125M | 125M | 2.048 tokens | MIT | Hugging Face (EleutherAI/gpt-neo-125M) |
| Pythia 160M | 160M | 2.048 tokens | Apache 2.0 | Hugging Face (EleutherAI/pythia-160m) |

La comparativa se basa en modelos de tamano y arquitectura similares; no se dispone de datos de rendimiento comparativo para Nanofiction-250M.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede producir salidas inexactas, repetitivas o inapropiadas.
- La ventana de contexto de 1.024 tokens limita la generacion de narrativas largas y el mantenimiento de coherencia en conversaciones extensas.
- El entrenamiento sobre PG-19 (libros de dominio publico en ingles) implica sesgos propios del corpus y un soporte multilingue no documentado.
- Riesgo de alucinacion y de generacion de contenido factualmente incorrecto, especialmente fuera del dominio literario.
- No se documenta ningun proceso de alineacion (RLHF, DPO) ni filtrado de seguridad, por lo que la salida puede contener contenido inapropiado.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias sobre calidad ni idoneidad para produccion.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/GAshurov/Nanofiction-250M
- Repositorio de atribucion y avisos upstream mencionado en la model card: ATTRIBUTION.md (dentro del repositorio de Hugging Face)
