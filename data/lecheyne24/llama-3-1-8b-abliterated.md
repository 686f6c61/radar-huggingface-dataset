# lecheyne24/llama-3.1-8b-abliterated

## Resumen

llama-3.1-8b-abliterated es una variante del modelo Meta Llama 3.1 8B Instruct a la que se le ha aplicado la tecnica de "abliteration", un procedimiento de edicion de pesos que elimina la direccion de rechazo (refusal direction) aprendida durante el alineamiento. El resultado es un modelo que, en teoria, responde a practicamente cualquier peticion sin las negativas tipicas de un modelo alineado. Lo publica el usuario lecheyne24 en Hugging Face como espejo del modelo base de Unsloth y lo distribuye unicamente en formato GGUF cuantizado a Q4_K_M.

El modelo conserva la arquitectura original de Llama 3.1 8B: un transformer decoder-only denso de 8.030.261.312 parametros, con 32 capas, atencion por GQA y una ventana de contexto nativa de 128.000 tokens. No se anaden parametros ni se modifica la tokenizacion; el cambio se limita a una proyeccion de rango 1 que preserva la norma aplicada sobre las matrices `o_proj` y `down_proj` en todas las capas.

Es relevante en el contexto de la investigacion sobre alineamiento y seguridad: permite estudiar hasta que punto el comportamiento de rechazo es una direccion lineal separable en el espacio de activaciones, y sirve como base para experimentos de red-teaming, evaluacion de sesgos y comparativas entre modelos alineados y no alineados. Su utilidad practica en produccion es limitada por la falta de documentacion, la licencia no declarada y el bajo numero de descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1), 32 capas, GQA |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repo) |
| Idiomas soportados | no disponible (el modelo base soporta 8 idiomas oficiales) |
| Licencia | no disponible |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct sin modificaciones estructurales: transformer decoder-only con 32 capas, atencion con grouped-query attention (8 cabezas KV frente a 32 cabezas de query), RoPE y normalizacion RMSNorm. El modelo base fue entrenado por Meta con aproximadamente 15 billones de tokens y posteriormente alineado mediante SFT y RLHF con DPO. Sobre esa base, el autor aplica "abliteration": calcula la direccion media de rechazo a partir de las activaciones en respuestas daninas y la proyecta fuera de las matrices de pesos `o_proj` (salida de atencion) y `down_proj` (segunda proyeccion del MLP) en todas las capas. La tecnica descrita es una biproyeccion de rango 1 que preserva la norma de los pesos, de modo que la magnitud de las activaciones se mantiene y solo se elimina la componente direccional asociada al rechazo.

No se documenta el numero de tokens adicionales de entrenamiento (el procedimiento de abliteration no requiere entrenamiento supervisado, solo calculo de direcciones y edicion de pesos), ni el dataset usado para estimar la direccion de rechazo, ni el valor concreto de alpha (la model card lo deja como "alpha ?"). Tampoco se especifican los detalles del pipeline de cuantizacion mas alla de Q4_K_M.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Llama 3.1 8B Instruct.
- Razonamiento basico y respuesta a instrucciones sin las negativas de rechazo del modelo alineado.
- Generacion de codigo y matematicas a nivel de un modelo de 8B (sin benchmarks publicados para esta variante).
- Soporte de tool calling y function calling heredado del formato de Llama 3.1 Instruct.
- Capacidad de seguir plantillas de chat con etiquetas especiales de Llama 3.1.
- Multilingue segun el modelo base (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), aunque no se documenta el estado de estas capacidades tras la abliteration.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre alineamiento: comparar las activaciones y respuestas de esta variante con las del Llama 3.1 8B Instruct original para medir cuanto del comportamiento de rechazo es una direccion lineal separable.
- Red-teaming y evaluacion de seguridad: usar el modelo como generador adversarial controlado para probar clasificadores de contenido, filtros de moderacion y sistemas de deteccion de prompts daninos.
- Analisis de sesgos: estudiar si la eliminacion de la direccion de rechazo altera la distribucion de respuestas en temas sensibles (politica, religion, salud) respecto al modelo base.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o dialogos que requieran contenido adulto o controvertido, en un entorno local y controlado.
- Experimentos academicos de edicion de pesos: reproducir la tecnica de abliteration sobre otras capas o matrices y comparar resultados con esta implementacion.
- Despliegue local en hardware de consumo: al estar en GGUF Q4_K_M (aproximadamente 4,9 GB), cabe en GPUs de 8 GB de VRAM y permite experimentar con llama.cpp u Ollama sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, y el autor no reporta comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada: unos 5 GB para el GGUF Q4_K_M (tamano del repo 9,8 GB, que incluye varias copias o ficheros auxiliares); en FP16 el modelo completo requeriria aproximadamente 16 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10G, L4 o superiores para cuantizaciones mayores; A100/H100 solo si se busca throughput alto o contexto largo.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 8 GB o mas; para contexto de 128.000 tokens se necesita mucha mas memoria por la cache KV.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; tambien vLLM o TGI si se convierte a safetensors (no incluido en el repo).
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| lecheyne24/llama-3.1-8b-abliterated | 8,03 B | 128k | no disponible | GGUF Q4_K_M | Abliterated, sin benchmarks |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128k | Llama 3.1 Community License | safetensors, GGUF | Modelo base alineado, con benchmarks publicos |
| huihui-ai/Llama-3.1-8B-Instruct-abliterated | 8,03 B | 128k | Llama 3.1 Community License | safetensors, GGUF | Abliteration alternativa, mas documentada |
| mlabonne/Llama-3.1-8B-Instruct-abliterated | 8,03 B | 128k | Llama 3.1 Community License | safetensors, GGUF | Variante de referencia en la comunidad |

## Limitaciones y advertencias

- La abliteration elimina el rechazo de forma indiscriminada: el modelo puede generar contenido danino, ilegal o sexualmente explicito sin filtro, lo que lo hace inadecuado para aplicaciones de cara al publico sin moderacion externa.
- No hay evaluacion de seguridad ni de calidad publicada; se desconoce cuanto degrada la abliteration las capacidades de razonamiento, codigo o matematicas respecto al modelo base.
- La licencia no esta declarada en la model card, lo que genera incertidumbre legal sobre el uso comercial; ademas, al derivar de Llama 3.1, deberia heredar la Llama 3.1 Community License y sus restricciones (incluida la clausula de nombre y la politica de uso aceptable).
- Riesgo elevado de alucinacion, como en cualquier modelo de 8B, agravado por la falta de benchmarks que permitan calibrar su fiabilidad.
- Solo se distribuye en Q4_K_M; no hay pesos en safetensors ni otras cuantizaciones, lo que limita el fine-tuning y el despliegue en vLLM/TGI sin conversion previa.
- El repositorio tiene 30 descargas y 0 likes, sin mantenimiento documentado; la model card es extremadamente escueta y contiene campos sin resolver ("alpha ?", "gauntlet ?/8").
- El soporte multilingue no esta verificado tras la edicion de pesos; el comportamiento en espanol puede diferir del modelo base.
- La fecha de creacion del repositorio (2026) y la ausencia de informacion sobre el autor dificultan verificar la procedencia y la integridad de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/lecheyne24/llama-3.1-8b-abliterated
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Espejo de Unsloth citado: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct
- Paper de Llama 3.1 (Meta): https://arxiv.org/abs/2407.21783
- Referencia sobre abliteration (blog de Maxime Labonne): https://mlabonne.github.io/blog/posts/2024-06-04_Fine_tuning_LLMs_with_DPO.html
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
