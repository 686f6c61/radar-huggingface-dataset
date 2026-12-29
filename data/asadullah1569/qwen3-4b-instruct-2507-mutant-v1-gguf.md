# Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1-GGUF

## Resumen

Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1-GGUF es la version cuantizada a formato GGUF del modelo Qwen3-4B-Instruct-2507-Mutant-v1, un derivado experimental del Qwen3 4B Instruct en su revision 2507 con la capacidad de rechazo reducida (abliterated). Lo publica el usuario Asadullah1569 y esta orientado a ejecucion local en llama.cpp, Ollama y LM Studio. El repositorio incluye tres unicas builds de cuantizacion (Q4_K_M, Q5_K_M y Q8_0) generadas directamente desde los pesos BF16 del modelo padre.

El modelo cuenta con 4.022.468.096 parametros (aproximadamente 4B) y hereda la arquitectura transformer del Qwen3 original, con la particularidad de que su ajuste "Mutant v1" modifica el comportamiento de rechazo del modelo base. Se distribuye bajo licencia Apache 2.0 y esta etiquetado como conversacional y compatible con endpoints, aunque no declara idiomas explicitamente en los metadatos.

Es relevante ahora porque permite ejecutar en CPU y GPUs de gama consumer un derivado de Qwen3 4B con cuantizaciones listas para llama.cpp, con un tamano de descarga de entre 2,50 GB (Q4_K_M) y 4,28 GB (Q8_0). La validacion realizada por el autor es minima (comprobacion basica de generacion en CPU) y no se han medido la precision de las cuantizaciones ni su comportamiento en Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3-4B-Instruct-2507 (familia Qwen3); detalles finos no disponibles |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de llama.cpp usa -c 4096 |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M y Q8_0 (tres archivos GGUF; 2,50 GB, 2,89 GB y 4,28 GB respectivamente) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp revision 2bd161d32aa96d469a4ed7d2ad096bde934d1765 desde BF16) |

## Arquitectura y entrenamiento

El modelo padre es Qwen3-4B-Instruct-2507-Mutant-v1, una variante experimental "abliterated" (rechazo reducido) del Qwen3 4B Instruct en su revision 2507. La ficha del GGUF no detalla la arquitectura interna ni el proceso de entrenamiento o ajuste del derivado "Mutant": no se especifican numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Se sabe unicamente que la familia Qwen3 emplea arquitecturas transformer y que este derivado modifico el comportamiento de rechazo del modelo base, segun indica el propio autor al describirlo como "refusal-reduced experimental model".

El proceso de conversion es conocido: los tres archivos GGUF se generaron con llama.cpp a partir de un unico intermediario BF16 derivado de los pesos liberados del padre, con sumas SHA256 publicadas en el repositorio. El autor indica que la evaluacion publicada (EVALUATION.md) corresponde solo al modelo BF16 y no a las cuantizaciones. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (etiqueta pipeline: text-generation, tag conversational).
- Capacidad de instrucciones del Qwen3 4B Instruct de base, con comportamiento de rechazo reducido respecto al modelo original, segun el autor.
- Compatibilidad con endpoints (tag endpoints_compatible en el Hub).
- Ejecucion local en llama.cpp, Ollama y LM Studio.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o modo thinking: no documentadas en la informacion disponible.
- Capacidades multilingues: no detalladas en la ficha (idiomas marcados como no disponibles).

## Casos de uso

- Asistente conversacional local sin conexion: el modelo se ejecuta en CPU con llama.cpp (el autor valida los tres archivos en CPU con la flag -cnv), lo que permite prototipos de chat en maquinas sin GPU dedicada.
- Experimentacion con modelos "abliterated": investigadores que estudian el comportamiento de rechazo y la seguridad en modelos open source pueden usar este derivado para comparar tasas de rechazo frente al Qwen3 4B Instruct original, dentro de un marco de evaluacion controlado.
- Desarrollo de plugins y prototipos con llama.cpp: al distribuirse como GGUF y estar probado con llama-cli, encaja en pipelines de desarrollo que necesiten un modelo de 4B rapido de cargar y con bajo consumo de memoria (2,5 GB en Q4_K_M).
- Integracion en Ollama y LM Studio: la ficha ofrece el comando exacto de Ollama (ollama run hf.co/...:Q4_K_M) para desplegar el modelo en entornos de escritorio y evaluar respuestas conversacionales.
- Generacion de texto en entornos con restricciones de VRAM o RAM: la build Q4_K_M (2,50 GB) permite cargar el modelo en portatiles y equipos modestos, aunque el consumo real depende de la longitud de contexto y del motor de inferencia.
- Evaluacion comparativa de cuantizaciones: el repositorio publica tres niveles de precision (Q4_K_M, Q5_K_M, Q8_0) generados desde el mismo BF16, lo que permite a desarrolladores medir la degradacion de calidad segun cuantizacion (el autor pide que compartan resultados en la pestana Community).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de las cuantizaciones en la informacion disponible. El modelo padre cuenta con un archivo EVALUATION.md, pero segun el autor dicho benchmark cubre unicamente el modelo en BF16 y no se han trasladado sus numeros a esta ficha. No se inventan cifras.

| Benchmark | Resultado | Comparacion | Notas |
|---|---|---|---|
| MMLU | No disponible | No disponible | EVALUATION.md cubre solo BF16 del padre |
| HumanEval | No disponible | No disponible | - |
| GSM8K | No disponible | No disponible | - |

## Requisitos de hardware

- VRAM estimada de inferencia (solo pesos): aproximadamente 2,5 GB para Q4_K_M, 2,89 GB para Q5_K_M y 4,28 GB para Q8_0; a ello hay que sumar el espacio de contexto y la sobrecarga del motor (el autor advierte que la memoria en ejecucion depende de la longitud de contexto y del motor empleado).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM puede cargar Q4_K_M y Q5_K_M; para Q8_0 se recomienda un margen superior a 6-8 GB. Tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores son adecuadas; tambien es viable en RTX 4090, A100 o H100, pero el modelo no explota su capacidad.
- Cabe en GPU consumer: si, en GPUs de gama media y alta (por ejemplo RTX 3060 12 GB en todas las cuantizaciones).
- Ejecucion en CPU: el autor valida los tres archivos en CPU con llama.cpp (comprobacion basica de generacion correcta).
- Opciones de despliegue: llama.cpp (llama-cli con -c 4096 -cnv), Ollama y LM Studio, segun las instrucciones de la model card. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles; el autor no ha publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1-GGUF | 4.022.468.096 | No disponible | No disponible (solo validacion basica en CPU) | Apache 2.0 | GGUF en Hugging Face, Ollama, LM Studio, llama.cpp |
| Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1 (padre BF16) | 4.022.468.096 | No disponible | EVALUATION.md disponible (BF16) | Apache 2.0 | Pesos BF16 en Hugging Face |
| Qwen3-4B-Instruct-2507 (original) | Aproximadamente 4B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 (segun la familia Qwen3) | Hugging Face |

Nota: la comparativa con el modelo Qwen3 original se incluye por ser el origen del derivado; no se dispone de datos de rendimiento en la informacion proporcionada para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Es un modelo "refusal-reduced" (abliterated): el propio autor advierte de que puede seguir rechazando peticiones y puede generar informacion insegura o incorrecta; hay que revisar las respuestas antes de usarlas.
- Validacion limitada: el autor solo comprobo que los tres archivos cargan y generan una respuesta corta correcta en llama.cpp sobre CPU; no midio la precision de las cuantizaciones ni los probo en Ollama o LM Studio.
- Benchmarks ausentes para las cuantizaciones; el benchmark disponible cubre unicamente BF16, por lo que el impacto de Q4_K_M y Q5_K_M en calidad no esta cuantificado.
- Idiomas soportados no declarados en la informacion disponible; no se puede confirmar el rendimiento multilingue.
- Longitud de contexto no declarada en la ficha; el ejemplo de llama.cpp usa 4096 tokens, pero no se especifica el limite real del modelo.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y conservacion de avisos; no se identifican restricciones adicionales en la informacion disponible.
- Riesgo de alucinacion y sesgos: inherentes a un modelo de 4B ajustado de forma experimental; no se documentan analisis de sesgo.
- Estado experimental: el autor recomienda compartir entornos de ejecucion y prompts que expongan diferencias respecto a BF16 en la pestana Community, lo que indica que el comportamiento de las cuantizaciones aun no esta caracterizado.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1-GGUF
- Modelo padre (Mutant v1 BF16): https://huggingface.co/Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1
- Pesos BF16 usados en la conversion: https://huggingface.co/Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1/tree/ef43eeeacfaaf3d2e4a345166eb62be132be3770
- Benchmark del modelo padre (BF16): https://huggingface.co/Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1/blob/main/EVALUATION.md
- Archivo Q4_K_M: https://huggingface.co/Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1-GGUF/resolve/main/Qwen3-4B-Instruct-2507-Mutant-v1-Q4_K_M.gguf
- Archivo Q5_K_M: https://huggingface.co/Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1-GGUF/resolve/main/Qwen3-4B-Instruct-2507-Mutant-v1-Q5_K_M.gguf
- Archivo Q8_0: https://huggingface.co/Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1-GGUF/resolve/main/Qwen3-4B-Instruct-2507-Mutant-v1-Q8_0.gguf
- Digests SHA256: https://huggingface.co/Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1-GGUF/blob/main/SHA256SUMS
- Ejecucion en Ollama: `ollama run hf.co/Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1-GGUF:Q4_K_M`
