# alea-institute/alea-dory-2p5b-phase0-sw64k

## Resumen

ALEA Dory 2.49B es una vista previa de investigación de un modelo de lenguaje recurrente publicada por el instituto alea-institute en Hugging Face. Deriva del modelo de 1.16B del mismo proyecto, expandido en el paso 21.000, y se ha entrenado sobre el currículum "SW64K Phase 0" con un tokenizador SW64K propietario y un tamaño de lote global de 262.144 tokens. El checkpoint publicado corresponde al paso 12.000, tras 3.144.470.985 posiciones de entrada procesadas.

El modelo tiene 2.493.976.576 parámetros (aproximadamente 2,49 mil millones) y, por sus etiquetas, se distribuye para generación de texto y uso conversacional a través de la librería Transformers. Su interés principal es arquitectónico: emplea una arquitectura recurrente ("Dory") con bloques intermedios compartidos que se recorren dos veces por pasada, una variante de peso-compartido orientada a reducir parámetros no recurrentes manteniendo capacidad efectiva. Es relevante ahora porque ilustra la tendencia de arquitecturas recurrentes con compartición de bloques como alternativa eficiente en memoria al transformer denso.

La información pública del modelo es muy limitada: no se publica licencia, ni lista de idiomas, ni resultados de benchmarks, ni la composición detallada del dataset de entrenamiento. El repositorio ocupa 129,7 GB, un tamaño desproporcionado respecto al número de parámetros, lo que sugiere presencia de múltiples checkpoints o estados de entrenamiento en el mismo repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente tipo Dory con bloques intermedios compartidos (2 pasadas por los bloques compartidos) |
| Parametros totales | 2.493.976.576 (≈2,49B) |
| Parametros activos | No disponible (no es un modelo MoE declarado) |
| Longitud de contexto | No disponible (tokenizador SW64K; sin ventana declarada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (cargable con Transformers, `trust_remote_code=False`) |

Datos de entrenamiento declarados: checkpoint step-012000, 3.144.470.985 posiciones de entrada, lote global de 262.144 tokens, currículum "SW64K Phase 0" barajado, expandido desde el modelo de 1.16B en el paso 21.000.

## Arquitectura y entrenamiento

La arquitectura es recurrente y propia del proyecto ("Dory"), soportada de forma nativa por Transformers sin necesidad de código remoto (`trust_remote_code=False`). La innovación destacable es la reutilización de un conjunto de bloques intermedios compartidos: el checkpoint efectúa dos pasadas por esos bloques compartidos, lo que aumenta la profundidad efectiva de la red sin multiplicar el número de parámetros. El modelo parte de un pre-entrenamiento más pequeño (1.16B, paso 21.000) y se expande a ~2,49B antes de continuar el entrenamiento sobre el currículum SW64K Phase 0 con el tokenizador SW64K.

No se detalla en la model card el número de tokens totales de entrenamiento, la composición del dataset, ni si se aplicaron fases de ajuste fino supervisado, RLHF o DPO. Tampoco se especifica si el modelo emplea atención completa, atención lineal u otro mecanismo de contexto, aunque la naturaleza recurrente apunta a estados recurrentes para la propagación de información. Toda la configuración de entrenamiento y el manifiesto de datos están referidos al fichero `training_progress.json` del repositorio, no incluido en la información disponible.

## Capacidades

- Generación de texto autoregresiva, según la pipeline declarada (`text-generation`).
- Uso conversacional, por la etiqueta `conversational`.
- Compatible con endpoints de inferencia (`endpoints_compatible`) y con la librería Transformers.
- Tokenización específica mediante el tokenizador SW64K (vocabulario propio del proyecto).
- Razonamiento, código, matemáticas, tool calling, agentes o visión: no disponibles; no se documentan en la model card.
- Capacidades multilingües: no disponibles; no se declara lista de idiomas.

## Casos de uso

- Evaluación de arquitecturas recurrentes con bloques compartidos: el modelo permite a investigadores reproducir y analizar el efecto de las dos pasadas por bloques intermedios frente a transformers densos de tamaño similar, cargando directamente el checkpoint con Transformers (`trust_remote_code=False`).
- Pruebas de concepto de generación de texto en laboratorio: es un checkpoint de vista previa de investigación adecuado para experimentos de generación, prompting y medición de perplejidad sobre datasets propios antes de decidir si escalar el proyecto.
- Análisis del tokenizador SW64K: el modelo sirve para estudiar el comportamiento de un vocabulario propietario frente a tokenizadores estándar (BPE tipo Llama o GPT), evaluando compresión y calidad de generación.
- Investigación de estabilidad en entrenamiento por currículum: el par de checkpoints (expansión desde 1.16B y paso 12.000 del currículum Phase 0) permite trazar curvas de pérdida y estudiar la transición de fases.
- Uso como base para experimentos de fine-tuning supervisado (SFT): sus ~2,49B de parámetros son manejables para LoRA o QLoRA en una sola GPU de gama alta o incluso consumer, siempre que la licencia se aclare antes de uso comercial.
- Referencia en benchmarks internos de inferencia recurrente: al no tener datos de benchmarks publicados, el modelo es útil como sujeto de evaluación comparada en entornos privados de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto, ni comparativa con modelos similares.

## Requisitos de hardware

- VRAM estimada en inferencia (sin datos de cuantización publicados, estimación propia a partir de los 2,49B de parámetros son ~5 GB en bf16/fp16; ~2,5-3 GB en int8; ~1,5-2 GB en int4, más overhead de estados recurrentes y KV/caché, no disponible).
- GPU recomendadas: una GPU con ≥16 GB permitiría bf16 con margen; RTX 4090 (24 GB), L40S o A100 40/80 GB son holgadas para inferencia en precisión completa. En consumer, una RTX 3080/4070 con 12 GB o superior podría cargar bf16; 8 GB requeriría cuantización.
- Cabe en GPU consumer: sí, en modelos con 12 GB o más en bf16, o con 8 GB usando cuantización (no se ofrecen cuantizaciones oficiales).
- Opciones de despliegue: Transformers (vía `pipeline("text-generation")`), endpoints de Hugging Face (`endpoints_compatible`). Compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada y sería dudosa al tratarse de una arquitectura recurrente propia.
- Latencia y throughput: no disponibles. El paso de dos pasadas por bloques compartidos y los estados recurrentes pueden afectar el throughput frente a un transformer denso equivalente; no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de benchmarks ni especificaciones suficientes para comparar de forma rigurosa. Comparativa orientativa a continuación:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ALEA Dory 2.49B (este modelo) | 2,49B | No disponible | No disponible | Hugging Face, vista previa |
| Modelo recurrente genérico (~2-3B) | ~2-3B | Variable | Depende del autor | No disponible como referencia concreta |
| Transformer abierto de ~2-3B (p. ej., familia Qwen/Llama de tamaño similar) | ~2-3B | 8k-128k según modelo | Variable (Apache/MIT/otras) | Amplia en Hugging Face |

La comparación directa no es posible porque el modelo no publica resultados de evaluación ni contexto máximo, y otros modelos recurrentes comparables de la misma familia no están identificados en la información disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se autoriza explícitamente ni el uso comercial ni el no comercial; prohibido asumir permisos sin consultar al autor.
- Es una vista previa de investigación ("research preview"): su calidad de generación no está documentada y no debe considerarse lista para producción.
- Sin resultados de benchmarks: no existe evidencia publicada de rendimiento en razonamiento, código o matemáticas.
- Idiomas no declarados: se desconoce el soporte multilingüe y el comportamiento fuera del idioma de pre-entrenamiento.
- Riesgo de alucinación no evaluado: no hay métricas de factualidad ni de tasa de alucinación.
- Arquitectura no convencional (recurrente con bloques compartidos): puede presentar problemas de compatibilidad con motores de inferencia optimizados y herramientas de cuantización estándar.
- Tokenizador propietario SW64K: la compatibilidad con pipelines diseñados para vocabularios estándar requiere adaptación.
- Tamaño del repositorio de 129,7 GB para 2,49B parámetros sugiere múltiples artefactos de entrenamiento; conviene verificar qué ficheros se descargan.
- No se documentan limitaciones de sesgo, ni de seguridad, ni de longevidad de contexto (la recurrencia puede degradar la calidad en secuencias largas; no hay datos).

## Enlaces

- Hugging Face (modelo): https://huggingface.co/alea-institute/alea-dory-2p5b-phase0-sw64k
- Hugging Face (organización): https://huggingface.co/alea-institute
- Fichero de manifiesto citado en la model card: `training_progress.json` dentro del repositorio (no verificado en la información disponible)
- Resultados de búsqueda web sobre "alea": dominios no relacionados con el modelo (aleaoffice.com, mathalea.fr, aleaonline.com, alea.com); no se han encontrado recursos técnicos, papers, blogs ni demos del proyecto en la búsqueda disponible.
- Licencia: no disponible
