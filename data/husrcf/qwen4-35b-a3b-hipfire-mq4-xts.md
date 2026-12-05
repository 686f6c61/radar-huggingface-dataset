# HUSRCF/Qwen4-35B-A3B-hipfire-mq4-xts

## Resumen

Qwen4-35B-A3B-hipfire-mq4-xts es una cuantización comunitaria del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. Esta conversión, publicada por el usuario HUSRCF, adapta el checkpoint BF16 original al formato HFQM propietario del motor de inferencia Hipfire, empleando una receta de cuantización mixta denominada GPTQ3. El resultado es un único fichero de 42,74 GB que omite la torre de visión del modelo original y queda restringido a generación de texto.

La relevancia de esta ficha radica en que documenta un artefacto de cuantización de bajo nivel, no un modelo entrenado desde cero: el peso de la innovación recae en la receta de calibración GPTQ3 aplicada sobre los expertos enrutados del MoE. Con 8.411 de los 10.240 expertos resueltos mediante calibración GPTQ3 y el resto mediante redondeo simétrico, el build busca reducir el coste de memoria del modelo original manteniendo una precisión razonable en los pesos.

Conviene subrayar que el contenedor HFQM no es un checkpoint de Transformers y que el autor no reclama ninguna cualificación de rendimiento ni de calidad para este artefacto. Por tanto, cualquier evaluación de capacidades debe remitirse al modelo base Qwen4-35B-A3B, no a esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (segun nomenclatura del modelo base; no verificado en la informacion disponible) |
| Parametros activos | A3B, aproximadamente 3B activos por token (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos enrutados en 4 bits simetrico (MQ4G256V2 para gate/up, MQ4G128V2 para down); embeddings y lm_head en Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | HFQM (fichero único `qwen4-35b-a3b-gptq3.hfq`), no compatible con Transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 10.240 expertos enrutados en total. Esta conversión no entrena el modelo: parte del checkpoint BF16 distribuido vía ModelScope y aplica una cuantización de precisión mixta. Los expertos enrutados usan cuantización simétrica de 4 bits con dos variantes de agrupación (MQ4G256V2 para las proyecciones gate/up y MQ4G128V2 para down). De los 10.240 expertos, 8.411 fueron resueltos con la calibración GPTQ3 de Hipfire y los 1.829 restantes mediante redondeo simétrico al vecino (round-to-nearest). El fichero incluye los 128 shards PLE y los pesos de embedding y lm_head en Q8.

La innovación técnica de este artefacto es la propia receta GPTQ3, que es un nombre de receta y no un ancho de bits de peso, aplicada selectivamente sobre la mayoría de expertos. El autor declara explícitamente que no se reclama ninguna cualificación de rendimiento en tiempo de ejecución ni de calidad para este build, y que se trata de una construcción comunitaria de precisión mixta, no de una release XTS oficial de Hipfire. No se dispone de datos sobre el volumen de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto: es la única modalidad soportada, ya que la conversión omite la torre de visión del modelo original.
- Razonamiento y matemáticas: heredadas del modelo base Qwen4-35B-A3B, si bien no se han cualificado en este artefacto.
- Generación de código: presumiblemente presente en el modelo base, sin verificación en esta conversión.
- Tool calling / function calling: no documentado para esta conversión.
- Soporte de agentes y razonamiento multi-paso: no documentado para esta conversión.
- Capacidades multilingües: no disponibles; el campo de idiomas de la model card está vacío.
- Capacidades especiales (modo thinking, visión, audio): la visión queda explícitamente excluida; el resto no se detalla.

## Casos de uso

- Investigación en cuantización de MoE: el artefacto sirve para estudiar el impacto de la calibración GPTQ3 selectiva sobre expertos enrutados, comparando la calidad frente al checkpoint BF16 original en tareas de texto.
- Despliegue en entornos con memoria limitada: al reducir los expertos a 4 bits y mantener embeddings y lm_head en Q8, el fichero de 42,74 GB permite servir un MoE de 35B en hardware donde el BF16 no cabría, siempre que se use el runtime Hipfire.
- Evaluación de motores de inferencia alternativos: útil para equipos que comparan Hipfire con vLLM, llama.cpp o TGI en términos de compatibilidad y latencia sobre modelos MoE cuantizados.
- Generación de texto por lotes en pipelines internos: al ser un modelo solo de texto, encaja en tareas de procesamiento de documentos y resumen donde no se requiere visión.
- Reproducibilidad de artefactos: el SHA-256 del fichero y de la instantánea de origen permiten verificar la integridad del build en auditorías de cadena de suministro de modelos.
- Base para futuras recalibraciones: los 1.829 expertos resueltos por redondeo simple son candidatos naturales para una segunda pasada de calibración GPTQ3 en trabajos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que no se reclama ninguna cualificación de rendimiento ni de calidad para este artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 42,74 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, más el overhead de activaciones y caché KV.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, previsiblemente A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- ¿Cabe en GPU de consumo? No de forma holgada: 42,74 GB supera la VRAM de una RTX 4090 (24 GB) y de una RTX 5090 (32 GB) en una sola unidad; requeriría offload a CPU o reparto entre varias GPU.
- Opciones de despliegue: exclusivamente el runtime Hipfire, dado que el contenedor HFQM no es un checkpoint de Transformers y no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hipfire-mq4-xts (este) | 35B MoE, ~3B activos | no disponible | HFQM 4 bits mixto | Apache-2.0 | Hugging Face, runtime Hipfire |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE, ~3B activos | no disponible | BF16 safetensors | Apache-2.0 | Hugging Face, ModelScope |
| Otras cuantizaciones comunitarias de Qwen4-35B-A3B | 35B MoE | no disponible | GGUF, AWQ, GPTQ (segun build) | Apache-2.0 (heredada) | Hugging Face |

La comparativa con alternativas de la misma categoría (por ejemplo, otras cuantizaciones GGUF o AWQ del mismo modelo base) no puede completarse con datos de rendimiento porque no se han publicado benchmarks para este artefacto ni se dispone de cifras de los comparadores en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de visión ha sido eliminada, por lo que no reproduce las capacidades multimodales del modelo original.
- Sin cualificación de calidad: el autor no reclama ningún rendimiento ni calidad para este artefacto; no debe asumirse paridad con el checkpoint BF16.
- Cuantización parcial: 1.829 de los 10.240 expertos se resolvieron por redondeo simple en lugar de calibración GPTQ3, lo que puede introducir degradación desigual entre expertos.
- Incompatibilidad de runtime: el contenedor HFQM no es un checkpoint de Transformers y solo funciona con Hipfire; no es desplegable en vLLM, llama.cpp, Ollama ni TGI.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no evaluado en esta conversión.
- Sesgos: no documentados para el modelo base en la información disponible.
- Idiomas: el campo de idiomas está vacío; no hay garantía documentada de cobertura multilingüe.
- Licencia: Apache-2.0 permite uso comercial, pero al ser una derivación comunitaria conviene verificar la licencia del checkpoint BF16 de origen y las condiciones del runtime Hipfire.
- Build no oficial: se trata de una construcción comunitaria de precisión mixta, no de una release XTS oficial de Hipfire; para producción conviene validar el SHA-256 del fichero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HUSRCF/Qwen4-35B-A3B-hipfire-mq4-xts
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Hipfire: https://github.com/warpfront/hipfire
- Documentación de la receta GPTQ3: https://github.com/warpfront/hipfire/blob/5f2ab0fda4602f787c36085cf5b25170964cb556/docs/QWEN4-GPTQ3.md
- Revisión del cuantizador: https://github.com/warpfront/hipfire/tree/5f2ab0fda4602f787c36085cf5b25170964cb556
