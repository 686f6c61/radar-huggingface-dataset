# bulletshimeji/Qwen4-35B-A3B-Uncensored-oQ8e-mtp

## Resumen

El repositorio `bulletshimeji/Qwen4-35B-A3B-Uncensored-oQ8e-mtp` es una publicación alojada en Hugging Face por el usuario `bulletshimeji`. Por el nombre se deduce que se trata de una variante del modelo Qwen4 con 35 mil millones de parámetros totales y 3 mil millones de parámetros activos (nomenclatura A3B, típica de arquitecturas Mixture of Experts), sometida a un proceso de "uncensoring" (eliminación o relajación de los filtros de alineamiento) y cuantizada en un formato etiquetado como oQ8e, presumiblemente una cuantización de 8 bits.

La información pública disponible en el momento de redactar esta ficha es prácticamente nula: la model card no aporta descripción, no declara licencia, no especifica idiomas, no incluye pipeline y el repositorio registra cero descargas y un único "like". La fecha de creación indicada (diciembre de 2026) resulta anómala y sugiere que los metadatos pueden no ser fiables o corresponder a un entorno de pruebas.

Por todo ello, esta ficha recoge únicamente lo que puede inferirse del identificador del repositorio y marca explícitamente como "no disponible" cualquier dato que no esté confirmado. No debe considerarse una evaluación funcional del modelo, sino un punto de partida para quien quiera inspeccionar el repositorio directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere Mixture of Experts, familia Qwen) |
| Parametros totales | 35B (inferido del identificador) |
| Parametros activos | 3B (inferido del sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8 bits, segun el identificador); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el sufijo oQ8e sugiere cuantizacion, posiblemente GGUF u otro formato de pesos cuantizados) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens procesados, la composicion del dataset ni las tecnicas de alineamiento empleadas (RLHF, DPO u otras). El identificador "A3B" es coherente con una arquitectura Mixture of Experts de activacion dispersa, en la que solo una fraccion de los parametros totales se activa por token, lo que reduciria el coste computacional de inferencia respecto a un modelo denso de 35B. El sufijo "mtp" podria corresponder a multi-token prediction, una tecnica de decodificacion especulativa, pero no hay confirmacion en la informacion proporcionada.

El termino "Uncensored" indica que el autor ha aplicado algun proceso de fine-tuning o ablacion para reducir los rechazos y filtros de seguridad del modelo base. No se especifica la metodologia, el dataset utilizado ni el grado de modificacion respecto al modelo original.

## Capacidades

- Generacion de texto: capacidad esperable por tratarse de un modelo de lenguaje, aunque no verificada.
- Razonamiento y matematicas: no confirmado.
- Generacion de codigo: no confirmado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.
- Comportamiento sin filtros: el sufijo "Uncensored" sugiere menor tasa de rechazos, aunque no se documenta el alcance.

## Casos de uso

Dada la ausencia de documentacion, los casos de uso son hipoteticos y deben validarse experimentalmente antes de cualquier despliegue:

- Investigacion sobre alineamiento y seguridad: comparar el comportamiento del modelo "uncensored" frente al modelo base para estudiar como afecta la eliminacion de filtros a la tasa de rechazos y a la calidad de las respuestas.
- Evaluacion de cuantizacion en MoE: analizar como afecta una cuantizacion de 8 bits a la calidad de un modelo con 3B de parametros activos en tareas de razonamiento.
- Prototipado local: si el formato de pesos es compatible con llama.cpp u Ollama, podria emplearse en entornos de desarrollo con recursos limitados gracias a su activacion dispersa.
- Generacion de texto creativo sin restricciones: escenarios donde se requiera baja tasa de rechazos, siempre que se cumplan los requisitos legales y eticos aplicables.
- Fine-tuning posterior: servir como base para ajustes especificos en dominios donde el modelo original resulta demasiado restrictivo.
- Benchmarking de variantes comunitarias: medir la degradacion o mejora respecto al Qwen4 original en tareas estandar (MMLU, HumanEval, GSM8K) si se dispone de la infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Como referencia orientativa, un modelo MoE de 35B totales con cuantizacion de 8 bits requeriria en torno a 35-40 GB de VRAM si se cargan todos los pesos, aunque la activacion de solo 3B por token reduce el coste computacional por token.
- GPU recomendadas: no disponible. Por tamano, cabria esperar A100 80GB, H100 o configuraciones multi-GPU en consumer (por ejemplo, dos RTX 4090 de 24 GB).
- Compatibilidad con GPU consumer: incierta; probablemente requiere cuantizaciones mas agresivas (4 bits) para caber en una unica GPU de 24 GB.
- Opciones de despliegue: no confirmadas; si el formato es GGUF, seria compatible con llama.cpp y Ollama; si es safetensors, con vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bulletshimeji/Qwen4-35B-A3B-Uncensored-oQ8e-mtp | 35B (inferido) | 3B (inferido) | no disponible | no disponible | Repositorio con 0 descargas |
| Qwen original (familia Qwen) | variable | variable | no disponible | no disponible | Ampliamente disponible |
| Otras variantes MoE comunitarias | variable | variable | no disponible | variable | variable |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Ausencia total de model card: no hay descripcion, licencia, idiomas ni instrucciones de uso.
- Licencia no declarada: el uso comercial es juridicamente incierto y podria infringir la licencia del modelo base Qwen.
- Riesgo elevado de alucinacion y comportamiento impredecible al no documentarse el proceso de entrenamiento ni de "uncensoring".
- El etiquetado "Uncensored" implica posible generacion de contenido danino, sesgado o ilegal sin las salvaguardas habituales; requiere moderacion externa en produccion.
- Metadatos sospechosos: la fecha de creacion (2026) y el escaso historial del repositorio sugieren que el modelo no ha sido validado por la comunidad.
- Sin garantias de calidad: cero descargas y ningun benchmark publicado.
- Posible incompatibilidad de formato: el sufijo oQ8e no corresponde a un estandar ampliamente reconocido, lo que puede complicar el despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bulletshimeji/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
