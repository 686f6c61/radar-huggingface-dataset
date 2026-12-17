# eifirt/Lunkara

## Resumen
Lunkara es un modelo de lenguaje causal de tipo transformer derivado de Llama 3 (8B), publicado por el usuario eifirt en Hugging Face bajo la licencia Llama 3 Community License. Se presenta como un ajuste fino orientado a generacion de texto, seguimiento de instrucciones y flujos conversacionales, con etiquetas que declaran especializacion en codigo, clima y quimica, aunque la model card no documenta el proceso de entrenamiento ni datos cuantitativos al respecto.

El modelo declara como base principal a `meta-llama/Meta-Llama-3-8B` y menciona tambien a `meta-models/Muse-Spark-Open-816B-A42B`, una referencia que no corresponde a ningun modelo publico conocido y que resulta inconsistente con un ajuste sobre Llama 3 8B. Los datasets listados en las etiquetas (OpenHermes-2.5, JBB-Behaviors y un dataset de trazas de razonamiento) sugieren un entrenamiento de instrucciones y posiblemente de robustez frente a jailbreaks, pero no se aportan detalles de mezcla, numero de tokens ni metodologia.

Su relevancia actual es limitada: se trata de un modelo derivado de una arquitectura de 2024, con cero descargas y un unico "like" en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica verificable. La model card contiene ademas fragmentos de codigo y datos de ejemplo que parecen residuos de un proceso de subida incompleto, lo que reduce la confianza en su reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Llama 3) |
| Parametros totales | 8 000 millones (heredados de Llama 3 8B; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Llama 3 8B base soporta 8 192 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3 Community License Agreement |
| Formato de pesos | No disponible (se asume safetensors por el uso de `transformers`, sin confirmar) |

## Arquitectura y entrenamiento
La arquitectura declarada es la de Llama 3, un transformer causal decoder-only con atencion por grupos de consulta (GQA) y normalizacion RMSNorm, en su variante de 8 000 millones de parametros. El modelo se distribuye como un ajuste fino de `meta-llama/Meta-Llama-3-8B`, por lo que hereda la tokenizacion y la ventana de contexto nativa de dicha familia.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineamiento como RLHF, DPO o SFT supervisado. Las etiquetas de datasets (`teknium/OpenHermes-2.5`, `JailbreakBench/JBB-Behaviors` y `xtools-at/Claude-Haiku-5.5-High-Reasoning-TraceInversion-3000x`) apuntan a un entrenamiento de instrucciones con datos conversacionales y de robustez, pero la model card no confirma como se combinaron ni en que proporciones. Tampoco se describe ninguna innovacion tecnica como decodificacion especulativa, atencion lineal o modos de razonamiento.

La referencia a `meta-models/Muse-Spark-Open-816B-A42B` como segundo modelo base no es coherente con la arquitectura declarada y no aparece documentada en ninguna parte del repositorio, por lo que debe tratarse como un metadato no verificado.

## Capacidades
- Generacion de texto en ingles y seguimiento de instrucciones conversacionales, segun la model card.
- Razonamiento general y resolucion de tareas de dominio declaradas en las etiquetas: codigo, clima y quimica.
- Soporte de conversaciones multi-turno mediante el formato de chat de Llama 3, aunque no se documenta la plantilla exacta utilizada.
- Capacidad de mantener un "ancla" tematica en conversacion, segun los ejemplos de la model card que describen un metodo de continuidad; se trata de un comportamiento entrenado, no de una capacidad estandar de Llama 3.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas al ingles segun el campo `language`.

## Casos de uso
- Prototipado de asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno basicos usando la plantilla de chat de Llama 3, adecuado para pruebas internas antes de pasar a un modelo con benchmarks publicados.
- Generacion de codigo en entornos de desarrollo: las etiquetas declaran especializacion en codigo, por lo que podria usarse como asistente de autocompletado o explicacion de fragmentos en pipelines de revision, siempre con evaluacion previa.
- Educacion y divulgacion cientifica en quimica y clima: el modelo declara estas areas en sus etiquetas y podria emplearse para generar borradores explicativos, aunque requiere revision humana por el riesgo de alucinacion.
- Experimentos de investigacion sobre tecnicas de continuidad conversacional: los ejemplos de la model card describen un metodo de "ancla" tematica que puede servir como caso de estudio en investigacion sobre deriva de contexto.
- Evaluacion de robustez frente a jailbreaks: la inclusion de JBB-Behaviors en las etiquetas sugiere que el modelo puede usarse como sujeto de pruebas en estudios de seguridad de LLM.
- Generacion de texto creativo controlado: los ejemplos de la model card incluyen novelas de ciencia ficcion y guiones, por lo que puede emplearse en tareas de escritura asistida con instrucciones de sistema detalladas.
- Fine-tuning adicional como punto de partida: al ser un ajuste de Llama 3 8B, puede servir como base para nuevos ajustes en dominios especificos si se dispone de datos propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 16 GB para los 8 000 millones de parametros, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: en torno a 8-9 GB de VRAM; en 4 bits: aproximadamente 5-6 GB, siempre que se genere una version cuantizada, ya que el repositorio no publica archivos GGUF ni cuantizaciones listas.
- GPU recomendadas para FP16: NVIDIA A100 40 GB, H100 80 GB o L40S; para cuantizacion 4/8 bits: RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4080 (16 GB).
- Cabe en GPU de consumo en cuantizacion de 4 bits en tarjetas con 8 GB o mas, aunque no se ofrecen pesos cuantizados en el repositorio.
- Opciones de despliegue: `transformers` (segun el ejemplo de la model card), vLLM, TGI y llama.cpp/Ollama si se generan conversiones a GGUF; el repositorio no incluye archivos para estas ultimas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| Lunkara (eifirt) | 8B (heredado de Llama 3) | No disponible | Llama 3 Community License | No disponible | Hugging Face, 0 descargas |
| Meta Llama 3 8B Instruct | 8B | 8 192 tokens | Llama 3 Community License | Benchmarks publicados por Meta | Amplia, con cuantizaciones GGUF |
| Mistral 7B Instruct | 7,3B | 32 768 tokens | Apache 2.0 | Benchmarks publicados | Amplia, con cuantizaciones GGUF |
| Qwen2.5 7B Instruct | 7,6B | 131 072 tokens | Apache 2.0 | Benchmarks publicados | Amplia, con cuantizaciones GGUF |

Frente a estas alternativas, Lunkara no aporta contexto ampliado, benchmarks verificables ni cuantizaciones publicadas, y su licencia es mas restrictiva que la Apache 2.0 de Mistral y Qwen2.5.

## Limitaciones y advertencias
- Riesgo de alucinacion reconocido explicitamente por el autor en la model card; no se recomienda su uso en entornos de alto riesgo sin evaluacion previa.
- Sesgos conocidos: no documentados; al derivar de Llama 3 8B, hereda los sesgos del modelo base y de los datasets de instrucciones utilizados, sin analisis publicado.
- Limitacion idiomatica: solo ingles declarado, lo que lo hace inadecuado para produccion en castellano u otros idiomas.
- Restricciones de licencia: Llama 3 Community License Agreement impone condiciones de uso comercial, umbrales de usuarios mensuales y requisitos de atribucion; no es una licencia permisiva tipo Apache 2.0.
- Metadatos inconsistentes: la referencia a `meta-models/Muse-Spark-Open-816B-A42B` como modelo base no es verificable y contradice la arquitectura declarada.
- Model card incompleta: contiene fragmentos de codigo de subida (`api.upload_folder`) y datos de ejemplo mezclados con la documentacion, lo que sugiere un proceso de publicacion defectuoso.
- Ausencia de cuantizaciones y de plantilla de chat documentada, lo que complica el despliegue en produccion.
- Sin benchmarks ni evaluaciones independientes: no es posible comparar su rendimiento con el modelo base ni con alternativas.
- Adopcion practicamente nula (0 descargas, 1 like), sin senales de mantenimiento ni soporte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/eifirt/Lunkara
- Modelo base declarado: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset JailbreakBench/JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Dataset xtools-at/Claude-Haiku-5.5-High-Reasoning-TraceInversion-3000x: https://huggingface.co/datasets/xtools-at/Claude-Haiku-5.5-High-Reasoning-TraceInversion-3000x
- Licencia Llama 3: https://llama.meta.com/llama3/license/
