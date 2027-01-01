# mulbio/genomic-jepa-base

## Resumen

`mulbio/genomic-jepa-base` es un checkpoint preentrenado de GenomicJEPA publicado por mulbio, el proyecto de modelo del mundo biomédico multimodal de código abierto que integra imagen médica 2D/3D, secuenciación de genoma completo, registros clínicos estructurados longitudinales y notas clínicas en una representación compartida de paciente en tiempo continuo. Este checkpoint corresponde a la etapa 1 del pipeline (genómica) y su función es la extracción de características (feature-extraction) sobre secuencias genómicas.

A diferencia de los modelos de lenguaje, es un modelo pequeño y especializado: 529.154 parámetros en 190 tensores, con `depth` 2, `embed_dim` 64, `ntv3_dim` 16, `predictor_depth` 1 y un vocabulario de 512 tokens. Sigue el paradigma JEPA (Joint Embedding Predictive Architecture), orientado a aprender representaciones predictivas en el espacio latente en lugar de reconstruir la entrada.

Su relevancia radica en que ofrece un componente reutilizable y ligero para pipelines de investigación genómica y benchmarking metodológico, distribuido en safetensors y con licencia Apache 2.0, lo que facilita su integración en experimentos sin dependencias de serialización insegura (cero pickle). El modelo está entrenado sobre la cohorte 1000 Genomes 30x High-Coverage GRCh38 según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GenomicJEPA (familia JEPA, extraccion de caracteristicas) |
| Parametros totales | 529.154 (190 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32 al 100%) |
| Idiomas soportados | no disponible (modelo genomico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32, 100%) |

## Arquitectura y entrenamiento

GenomicJEPA es la rama genómica del proyecto mulbio (versión 0.1.8, commit `55028ae`). La configuración publicada indica `depth` 2, `embed_dim` 64, `ntv3_dim` 16, `num_global_set_tokens` 4, `num_window_set_queries` 4, `predictor_depth` 1 y `vocab_size` 512. La presencia de tokens de conjunto globales y consultas de ventana sugiere un esquema de agregación por ventanas y tokens globales, típico de los modelos JEPA que predicen representaciones de regiones enmascaradas a partir de contexto.

El entrenamiento se realizó sobre la cohorte 1000 Genomes 30x High-Coverage con genoma de referencia GRCh38. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO (poco habituales en modelos de representación genómica). Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Extracción de características (feature-extraction) sobre secuencias genómicas en formato compatible con el pipeline de mulbio.
- Generación de embeddings de ventana y tokens globales de conjunto para representar regiones genómicas.
- Integración como etapa 1 (`genomics`) dentro del modelo del mundo biomédico multimodal de mulbio, que combina imagen médica, genómica, EHR y notas clínicas.
- Uso como modelo de representación para tareas aguas abajo de investigación (clasificación, búsqueda de similitud, benchmarking metodológico).
- Ejecución en CPU según el ejemplo de la model card (`load_pretrained(..., device="cpu")`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Extracción de embeddings genómicos para investigación: cargar el checkpoint con `mulbio.hub.load_pretrained` y obtener representaciones de regiones genómicas para alimentar clasificadores o análisis de similitud en estudios de asociación.
- Benchmarking metodológico de arquitecturas JEPA: servir como línea base reproducible (529.154 parámetros, configuración pública) para comparar variantes de arquitectura en experimentos de representación genómica.
- Prototipado de pipelines biomédicos multimodales: usar la etapa genómica de mulbio junto con las etapas de imagen y EHR para construir experimentos de integración de modalidades en un espacio de paciente compartido.
- Investigación académica sobre 1000 Genomes: emplear el modelo preentrenado sobre GRCh38 30x High-Coverage para explorar representaciones de variantes y regiones en cohortes de referencia.
- Validación de infraestructura de despliegue: por su tamaño (529.154 parámetros, float32), es adecuado para probar flujos de carga, serialización safetensors y reproducibilidad en entornos de CI sin requisitos de GPU.
- Educación y formación en modelos predictivos en espacio latente: ejemplo didáctico y ligero de JEPA aplicado a genómica, ejecutable en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32 (529.154 parámetros, ~2,1 MB de pesos en float32); el cuello de botella será el tamaño de los lotes de entrada, no los pesos.
- GPU recomendadas: no disponible; el modelo está pensado para ejecutarse en CPU (`device="cpu"` en el ejemplo oficial). Cualquier GPU consumer (por ejemplo, RTX 4090) es sobrada si se requiere aceleración.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: librería `mulbio` (carga vía `mulbio.hub.load_pretrained`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mulbio/genomic-jepa-base | 529.154 | no disponible | feature-extraction genomica | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (JEPA genómico o representaciones genómicas de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigación y benchmarking metodológico; no está aprobado para diagnóstico clínico según la propia model card.
- Modelo muy pequeño (529.154 parámetros, `embed_dim` 64, `depth` 2): su capacidad de representación es limitada y no debe esperarse un rendimiento competitivo con modelos genómicos de mayor escala.
- No se documentan sesgos conocidos ni evaluación de robustez frente a poblaciones no representadas en 1000 Genomes.
- No se documenta la longitud de contexto ni el esquema exacto de tokenización (vocabulario de 512), lo que limita la reproducibilidad sin consultar el código de mulbio.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de interpretaciones erróneas de los embeddings si se usan sin validación aguas abajo.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, pero la model card restringe el uso previsto a investigación; conviene revisar ambos aspectos antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2027-01-01, por lo que no existe validación comunitaria ni evidencia de uso en producción.
- No contiene datos de participantes: solo pesos y metadatos de configuración saneados, en safetensors sin pickle.

## Enlaces

- Hugging Face: https://huggingface.co/mulbio/genomic-jepa-base
- Repositorio del proyecto mulbio: https://github.com/mleming/mulbio
