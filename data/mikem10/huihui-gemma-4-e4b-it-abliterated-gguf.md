# MikeM10/Huihui-gemma-4-E4B-it-abliterated-GGUF

## Resumen

Huihui-gemma-4-E4B-it-abliterated-GGUF es una variante "abliterated" (sin rechazos, sin censura) del modelo google/gemma-4-E4B-it-qat-q4_0-unquantized, publicada por el usuario MikeM10 en Hugging Face. Se trata de un derivado comunitario del modelo Gemma 4 de Google en su variante E4B (4B de parametros efectivos) entrenada con QAT (quantization-aware training) en Q4_0 y posteriormente despojada de sus mecanismos de rechazo mediante la tecnica de abliteracion, que identifica y elimina las direcciones de activacion responsables de las negativas del modelo.

El modelo se distribuye en formato GGUF, lo que permite su ejecucion en llama.cpp y Ollama, e incluye un modelo draft MTP (multi-token prediction) para decodificacion especulativa. El pipeline declarado es any-to-any, lo que sugiere soporte multimodal, aunque la informacion disponible no detalla las modalidades concretas. La licencia declarada es Apache 2.0, con un enlace a la licencia de Gemma 4 de Google.

Su relevancia radica en que ofrece una alternativa sin filtros de seguridad para investigacion y entornos controlados, aunque con advertencias explicitas del autor sobre riesgos legales y eticos. El repo ocupa 21,4 GB y los metadatos del Hub indican 7.463.013.674 parametros en los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 E4B, con MTP para decodificacion especulativa) |
| Parametros totales | 7.463.013.674 (metadatos del Hub; variante E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de llama-cli con `-c 262144`) |
| Tipos de cuantizacion | GGUF Q4_K (ejemplo de uso); base entrenada con QAT Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF (y modelo draft MTP en bf16) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E4B-it-qat-q4_0-unquantized, una variante de Gemma 4 con 4B de parametros efectivos entrenada con quantization-aware training en Q4_0. Sobre ese modelo, el autor aplico abliteracion, una tecnica que localiza las direcciones de activacion asociadas a los rechazos y las proyecta fuera del espacio de activaciones, eliminando la tendencia del modelo a negarse a responder. El autor describe el proceso como una implementacion "cruda, proof-of-concept" para eliminar rechazos sin usar TransformerLens, basada en el repositorio remove-refusals-with-transformers.

La distribucion incluye un modelo draft MTP (multi-token prediction) en bf16 que permite decodificacion especulativa en llama.cpp mediante los parametros `--spec-type draft-mtp`, `--spec-draft-n-max 4` y `--spec-draft-model`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline conversational).
- Capacidades any-to-any segun el pipeline declarado, aunque las modalidades concretas no estan detalladas.
- Decodificacion especulativa mediante modelo draft MTP, con hasta 4 tokens draft por paso.
- Contexto extenso de hasta 262.144 tokens.
- Modelo "uncensored": sin filtros de rechazo, orientado a investigacion.
- Soporte de ejecucion en llama.cpp y Ollama.
- No se dispone de informacion sobre tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues especificas.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando sus respuestas con las del modelo base para analizar como la abliteracion afecta a la utilidad y a la seguridad.
- Evaluacion de tecnicas de abliteracion: sirve como caso de prueba para medir la eficacia y los efectos secundarios de eliminar direcciones de rechazo en modelos Gemma 4.
- Generacion de texto en entornos controlados de laboratorio: con contexto de 262.144 tokens, puede procesar documentos largos en pruebas internas donde no se requieran filtros de seguridad.
- Pruebas de decodificacion especulativa: el modelo draft MTP incluido permite experimentar con aceleracion de inferencia en llama.cpp y medir el impacto en throughput.
- Despliegue local en Ollama: mediante `ollama run huihui_ai/gemma-4-abliterated:E4B-qat` se puede ejecutar en maquinas locales para experimentacion.
- Analisis de sesgos y contenido sensible: util para investigadores que necesitan generar contenido que modelos censurados rechazan, siempre en entornos aislados y con revision manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el ejemplo usa Q4_K con `-ngl 99`, lo que sugiere que el modelo cuantizado cabe en GPU consumer de gama alta (el repo completo ocupa 21,4 GB, pero un archivo Q4_K individual seria sustancialmente menor).
- GPU recomendadas: no disponible; el ejemplo de compilacion usa `-DGGML_CUDA=ON`, por lo que se espera soporte CUDA.
- Cabe en GPU consumer: probablemente si, en tarjetas con suficiente VRAM para el archivo Q4_K, aunque no se especifica el tamano exacto del archivo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli, llama-server, llama-gguf-split) y Ollama.
- Latencia y throughput: no disponibles; la decodificacion especulativa con MTP (hasta 4 tokens draft) esta pensada para mejorar el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-gemma-4-E4B-it-abliterated-GGUF | 7.463.013.674 (metadatos Hub) | 262.144 | apache-2.0 | GGUF en Hugging Face y Ollama |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | no disponible | no disponible | Gemma 4 license | Hugging Face |
| huihui_ai/gemma-4-abliterated:E4B-qat | no disponible | no disponible | no disponible | Ollama |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Riesgo de salidas sensibles o controvertidas: el filtrado de seguridad se ha reducido significativamente, por lo que puede generar contenido inapropiado.
- No apto para todas las audiencias: las salidas pueden ser inapropiadas para entornos publicos, menores o aplicaciones con requisitos de seguridad elevados.
- Responsabilidad legal y etica: el usuario debe asegurarse de cumplir la legislacion local; el autor declina responsabilidad por las consecuencias.
- Uso recomendado solo para investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- Sin garantias de seguridad por defecto: el modelo no ha pasado optimizacion de seguridad rigurosa.
- La abliteracion es una implementacion proof-of-concept y puede degradar la calidad general del modelo.
- No hay informacion sobre idiomas soportados ni sobre el impacto de la abliteracion en capacidades concretas.
- La licencia Apache 2.0 declarada convive con un enlace a la licencia de Gemma 4, lo que puede generar ambiguedad sobre las condiciones reales de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MikeM10/Huihui-gemma-4-E4B-it-abliterated-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Ollama: https://github.com/ollama/ollama/releases/
- Variante en Ollama: https://ollama.com/huihui_ai/gemma-4-abliterated:E4B-qat
- llama.cpp: https://github.com/ggml-org/llama.cpp/releases/
- Ko-fi del autor: https://ko-fi.com/huihuiai
