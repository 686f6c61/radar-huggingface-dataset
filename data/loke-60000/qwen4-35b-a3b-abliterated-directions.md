# Loke-60000/Qwen4-35B-A3B-abliterated-directions

## Resumen

Qwen4-35B-A3B-abliterated-directions es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Loke-60000 en Hugging Face. Se trata de una version "abliterated", es decir, un ajuste que elimina o atenua la capa de rechazo (refusal behaviour) del modelo original mediante tecnicas de abliteration, en este caso acompanada de "directions", lo que sugiere la publicacion de vectores de direccion asociados al proceso. El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura Mixture of Experts con 35 mil millones de parametros totales y 3 mil millones activos por token (de ahi el sufijo A3B).

El repositorio fue creado el 10 de diciembre de 2026 y, en el momento de la consulta, presenta 0 descargas y 0 likes, con un tamano de repo de 0.0 GB, lo que indica que los pesos no estan alojados en el repositorio o que el contenido aun no se ha subido. El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face antes de poder descargar. La licencia declarada es Apache 2.0.

La relevancia de esta ficha es limitada por la escasez de informacion publica: no hay model card detallada, no se especifican idiomas, pipeline ni resultados de benchmarks, y los pesos no parecen estar disponibles. Se documenta lo que consta y se marca explicitamente como "no disponible" todo aquello que no se puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) heredada de Qwen4-35B-A3B; detalles exactos no disponibles |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamano del repo 0.0 GB; pesos no presentes o no subidos) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts de 35B parametros totales y 3B activos por token. La variante publicada por Loke-60000 aplica abliteration, una tecnica de edicion de pesos que identifica la direccion en el espacio de activaciones asociada al comportamiento de rechazo y la proyecta fuera o la atenua, con el objetivo de reducir las negativas del modelo ante ciertas peticiones. El sufijo "directions" sugiere que el autor publica o documenta los vectores de direccion calculados durante el proceso, aunque no se detalla en la informacion disponible.

No consta informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos, ni si hubo fases de RLHF o DPO adicionales. Tampoco se especifican innovaciones tecnicas propias de esta variante mas alla del proceso de abliteration. El modelo base figura tambien como orcarouter/Qwen4-35B-A3B-abliterated, lo que indica que esta variante parte de una abliteration previa y anade el componente de "directions".

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B; sin verificacion independiente en esta variante.
- Codigo y matematicas: presumiblemente soportadas por el modelo base; no confirmadas en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidad especial: reduccion del comportamiento de rechazo mediante abliteration; posible publicacion de vectores de direccion.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteration afecta al comportamiento de rechazo y a la utilidad general, comparando con el modelo base original en tareas controladas.
- Analisis de vectores de direccion: si el autor publica las direcciones, se pueden usar para experimentos de interpretabilidad y edicion de activaciones en modelos MoE.
- Evaluacion de robustez de salvaguardas: util para medir hasta que punto las tecnicas de abliteration comprometen los filtros de seguridad en arquitecturas MoE de 35B.
- Generacion de texto sin restricciones en entornos de investigacion cerrados: para estudiar el comportamiento del modelo en dominios donde el modelo base rechaza responder, siempre con supervision y fines academicos.
- Comparativas de rendimiento base vs. abliterated: permite cuantificar la perdida o ganancia de calidad en benchmarks estandar tras la edicion de pesos.
- Reproduccion de pipelines de abliteration: el repositorio puede servir como referencia metodologica para replicar el proceso en otros modelos Qwen.

Advertencia: al tratarse de un modelo con acceso restringido y sin pesos aparentemente subidos (0.0 GB), estos casos de uso quedan condicionados a que el autor publique finalmente los artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; para un MoE de 35B totales y 3B activos, en cuantizacion de 4 bits se requeririan aproximadamente 18-22 GB solo para pesos, mas overhead de contexto y cache KV; en FP16, alrededor de 70 GB. Estas cifras son estimaciones basadas en el tamano declarado, no datos oficiales.
- GPU recomendadas: no disponibles de forma oficial; por tamano, una A100 80GB o H100 permitirian FP16; en consumer, una RTX 4090 (24 GB) podria ejecutar cuantizaciones de 4 bits si los pesos estuvieran disponibles.
- Cabe en consumer GPU: probablemente en RTX 4090 o superiores con cuantizacion agresiva, sujeto a disponibilidad de pesos.
- Opciones de despliegue: no disponibles; se desconocen formatos GGUF o soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-directions | 35B | 3B | no disponible | Apache 2.0 | Gated, repo 0.0 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible en esta ficha | Publico en Hugging Face |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B | 3B | no disponible | no disponible en esta ficha | Publico en Hugging Face |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- La abliteration elimina o reduce los filtros de rechazo, lo que puede generar contenido danino, sesgado o inapropiado; no es apto para produccion sin salvaguardas externas.
- Riesgo elevado de alucinacion y de respuestas no verificadas, agravado por la falta de benchmarks publicados.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; el uso comercial queda sujeto a la licencia Apache 2.0 del modelo base, pero la variante no documenta condiciones adicionales.
- El repositorio tiene 0.0 GB y 0 descargas: los pesos podrian no estar disponibles, lo que impide su uso real.
- No se declaran idiomas soportados ni longitud de contexto; no se puede garantizar comportamiento multilingue.
- El modelo base Qwen4-35B-A3B no esta verificado en esta ficha; cualquier capacidad atribuida es una extrapolacion.
- Uso recomendado exclusivamente en investigacion controlada y con supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/Loke-60000/Qwen4-35B-A3B-abliterated-directions
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante abliterated previa: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
