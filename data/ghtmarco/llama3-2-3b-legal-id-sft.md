# ghtmarco/llama3.2-3b-legal-id-sft

## Resumen

`ghtmarco/llama3.2-3b-legal-id-sft` es un ajuste fino (SFT) del modelo `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`, un Llama 3.2 de 3.000 millones de parametros en su version Instruct cuantizada a 4 bits. Lo desarrolla el usuario de Hugging Face ghtmarco y se publica bajo la libreria `transformers` con pesos en formato `safetensors`. El nombre del repositorio sugiere un ajuste orientado al dominio legal en indonesio ("legal-id"), aunque la model card no documenta el dataset ni el procedimiento de entrenamiento.

La relevancia practica de esta ficha es limitada: se trata de un experimento personal con cero descargas y cero likes en el momento de la consulta, sin licencia declarada, sin resultados de benchmarks y con una model card minima que no describe datos de entrenamiento, hiperparametros ni evaluacion. El modelo hereda la arquitectura y las capacidades del Llama 3.2 3B Instruct de Meta, pero cualquier afirmacion sobre su rendimiento especifico en tareas legales no esta respaldada por informacion publicada.

A efectos de evaluacion, debe tratarse como un checkpoint no verificado: util como base para experimentacion local con Unsloth y TRL, pero no apto para produccion sin una evaluacion propia y sin aclarar la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajustado con Unsloth y TRL |
| Parametros totales | 3.212.749.824 (3,21 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128 000 tokens segun su documentacion original) |
| Tipos de cuantizacion | no disponible (el modelo base es bnb-4bit; el repo pesa 6,4 GB, compatible con safetensors en fp16/bf16) |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | unsloth/Llama-3.2-3B-Instruct-bnb-4bit |
| Tamano del repositorio | 6,4 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) sobre `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`, que a su vez es la version Instruct de Llama 3.2 3B de Meta cuantizada a 4 bits mediante bitsandbytes. La arquitectura subyacente es un transformer decoder-only con atencion por grupos (GQA), la misma del Llama 3.2 3B, con 3.212.749.824 parametros totales.

El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica la model card, que menciona que el modelo "se entreno 2x mas rapido" con Unsloth. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni los hiperparametros del SFT. Tampoco se documenta si el ajuste se hizo sobre los pesos cuantizados a 4 bits o sobre el modelo en precision completa, ni si se aplico LoRA o un ajuste completo. El nombre del repositorio apunta a un dominio legal en indonesio, pero la model card no lo confirma ni lo detalla.

## Capacidades

- Generacion de texto conversacional, heredada del Llama 3.2 3B Instruct.
- Razonamiento y matematicas basicas a nivel de un modelo de 3B parametros.
- Generacion de codigo y soporte de tool calling, segun las capacidades del modelo base Instruct.
- Capacidades multilingues: los metadatos declaran unicamente `en`, aunque el nombre del repositorio sugiere uso en indonesio; no hay confirmacion documentada de soporte en indonesio.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en este ajuste.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla de lo que ofrece el modelo base.

## Casos de uso

- Experimentacion con SFT en dominio legal: el checkpoint sirve como punto de partida para reproducir o continuar un ajuste fino con Unsloth y TRL en un entorno local con una sola GPU consumer.
- Clasificacion o resumen de documentos legales en ingles: con 3B parametros y contexto largo heredado del modelo base, puede procesar contratos o clausulas y generar resumenes, siempre que se valide la calidad con datos propios.
- Prototipado de asistentes conversacionales: el formato Instruct permite mantener dialogos multi-turno para demos internas antes de decidir si se necesita un modelo mayor.
- Generacion de borradores de texto juridico en ingles: util como primer borrador en pipelines internos, con revision humana obligatoria por el riesgo de alucinacion.
- Evaluacion de tecnicas de cuantizacion y despliegue: al estar disponible en safetensors y derivar de un modelo bnb-4bit, sirve para comparar latencia y calidad entre cuantizaciones en llama.cpp, Ollama o vLLM.
- Base para fine-tuning adicional con datos propios: el checkpoint puede continuarse con LoRA sobre datasets legales especificos del usuario, aprovechando el pipeline de Unsloth.
- Investigacion sobre transferencia en idiomas de bajos recursos: el nombre del repositorio sugiere un intento de adaptar un modelo entrenado en ingles a indonesio, lo que puede interesar a quien estudie transferencia cross-lingue, aunque no hay evaluacion publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 6-7 GB en fp16 (3,21 B parametros x 2 bytes), unos 3,5-4 GB en cuantizacion 4 bits (Q4_K_M o similar) y unos 2,5-3 GB en Q3. El repositorio pesa 6,4 GB, coherente con pesos en fp16/bf16.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para fp16; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput. En cuantizacion 4 bits cabe en GPUs consumer de 6-8 GB como RTX 2060 6 GB o RTX 3050 8 GB.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 6 GB o mas en cuantizacion 4 bits; en fp16 requiere al menos 8 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), llama.cpp y Ollama tras convertir a GGUF, y vLLM para servir en produccion.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ghtmarco/llama3.2-3b-legal-id-sft | 3,21 B | no disponible (base: 128 000) | no disponible | Hugging Face, 0 descargas | SFT no verificado, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 000 | Llama 3.2 Community License | Hugging Face, ampliamente usado | Modelo base oficial, con evaluacion publicada |
| Qwen2.5-3B-Instruct | 3,09 B | 32 768 | Apache 2.0 | Hugging Face | Alternativa abierta con licencia permisiva |
| Gemma 2 2B Instruct | 2,6 B | 8 192 | Gemma Terms of Use | Hugging Face | Alternativa de Google, contexto mas corto |

La comparativa se limita a datos de los modelos base y alternativas conocidas; no hay datos de rendimiento del checkpoint ajustado para comparar.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor o verificar la licencia del modelo base (Llama 3.2 Community License) antes de cualquier despliegue.
- Sin benchmarks ni evaluacion publicada: no hay evidencia de que el ajuste mejore al modelo base en tareas legales o en indonesio.
- Riesgo de alucinacion: como todo modelo de 3B parametros, puede inventar citas legales, articulos o jurisprudencia; en dominio legal esto es especialmente peligroso y exige revision humana.
- Idiomas: los metadatos solo declaran ingles; el supuesto soporte en indonesio no esta confirmado y probablemente sea limitado.
- Contexto: no se documenta la longitud de contexto efectiva tras el ajuste; aunque el base soporta 128 000 tokens, el SFT podria haberla reducido o no haberla aprovechado.
- Model card minima: no se describen datos de entrenamiento, hiperparametros ni sesgos conocidos, lo que impide auditar el checkpoint.
- Cero descargas y cero likes: no hay senales de uso comunitario ni de validacion por terceros.
- Entrenado sobre pesos cuantizados a 4 bits: la calidad del ajuste puede diferir de un SFT sobre precision completa, y no se documenta el metodo.
- No apto para produccion sin evaluacion propia y sin aclarar la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/ghtmarco/llama3.2-3b-legal-id-sft
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
- Llama 3.2 (Meta): https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
