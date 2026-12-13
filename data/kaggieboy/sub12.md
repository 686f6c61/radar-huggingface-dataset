# Kaggieboy/sub12

## Resumen

sub12 es un modelo de lenguaje derivado de Qwen/Qwen3.5-4B, publicado por el usuario Kaggieboy en Hugging Face bajo licencia Apache 2.0. Se trata de un artefacto de cuantizacion en formato FP8 (8 bits en coma flotante) del modelo base de Qwen, con 4.659.865.088 parametros totales segun los metadatos de safetensors y un repositorio de 5,7 GB. La etiqueta de arquitectura que declara el autor es `qwen3_5`, lo que lo situa en la familia Qwen 3.5.

El modelo no aporta informacion propia sobre su proceso de entrenamiento, datos utilizados, capacidades o evaluacion: la model card se limita a la licencia, el modelo base y el nombre. Por tanto, cualquier caracteristica funcional debe atribuirse al modelo Qwen/Qwen3.5-4B del que deriva, no a un entrenamiento o ajuste especifico documentado por el autor de sub12.

Su relevancia practica es limitada y de naturaleza tecnica: sirve como distribucion cuantizada a FP8 de un modelo de ~4,66 mil millones de parametros, lo que puede interesar a quien quiera desplegar el modelo base con menor huella de memoria en GPUs con soporte de FP8. No hay evidencia de fine-tuning, RLHF adicional ni modificacion de pesos mas alla de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, segun etiqueta del autor; detalles no disponibles) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La unica informacion verificable es que sub12 es una cuantizacion FP8 de Qwen/Qwen3.5-4B, con arquitectura etiquetada como `qwen3_5` y pesos en safetensors. El recuento de parametros (4.659.865.088) corresponde al modelo cuantizado tal como figura en los metadatos del repositorio, no a un modelo nuevo entrenado desde cero.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO u otras fases de alineamiento, ni sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modos de razonamiento). Toda esa informacion, si existe, corresponderia a la model card del modelo base Qwen/Qwen3.5-4B, que no se ha proporcionado en esta ficha. El autor de sub12 no documenta ningun ajuste adicional.

## Capacidades

- Generacion de texto: capacidad heredada del modelo base Qwen/Qwen3.5-4B; no documentada de forma especifica para sub12.
- Razonamiento y matematicas: no disponible en la informacion proporcionada.
- Generacion de codigo: no disponible en la informacion proporcionada.
- Vision: no disponible; no se declara ninguna modalidad distinta de texto.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta cumplimentado.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue de referencia del modelo base en FP8: usar sub12 como sustituto directo de Qwen/Qwen3.5-4B cuando se necesite reducir el uso de memoria en GPUs con soporte nativo de FP8, manteniendo la licencia Apache 2.0.
- Evaluacion comparativa de cuantizacion: medir la degradacion de calidad frente al modelo base en tareas de generacion, ya que el autor no publica ninguna evaluacion propia.
- Prototipado rapido en local: cargar los pesos safetensors en un entorno de investigacion para experimentar con un modelo de ~4,66 mil millones de parametros sin depender de servicios externos.
- Base para fine-tuning posterior: al ser Apache 2.0 y estar en safetensors, puede servir como punto de partida para ajustes supervisados, aunque la cuantizacion FP8 puede complicar el entrenamiento y requerir de-cuantizacion previa.
- Pipelines internos de procesamiento de texto: integrar el modelo en tareas de resumen, clasificacion o extraccion siempre que se valide su calidad, dado que no hay benchmarks publicados.
- Estudio de artefactos de la comunidad: analizar como se distribuyen cuantizaciones no oficiales de modelos Qwen y que metadatos acompanan a esos repositorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 4,7 GB solo para pesos (4.659.865.088 parametros a 1 byte por parametro), mas overhead de activaciones y cache KV; en la practica, contar con 6-8 GB como minimo.
- GPU con soporte FP8 nativo: H100, H200, L40S, L4 y arquitecturas Ada/Hopper en general; en Blackwell (B200) tambien estaria soportado.
- GPUs consumer: las RTX 40xx (Ada) incluyen soporte FP8 en hardware; una RTX 4090 con 24 GB puede alojar el modelo con holgura. En GPUs sin FP8 nativo (por ejemplo, RTX 30xx o A100) el modelo puede cargarse pero la cuantizacion se emulara o convertira, con menor eficiencia.
- Opciones de despliegue: vLLM y TGI son las opciones mas directas para FP8 en GPUs Hopper/Ada; llama.cpp y Ollama no consumen FP8 de forma nativa y requeririan conversion a GGUF. No hay informacion del autor sobre compatibilidad concreta.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sub12 (este modelo) | 4.659.865.088 | no disponible | FP8 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | ~4B (segun nombre) | no disponible | pesos originales | no disponible en esta ficha | Hugging Face (modelo base) |
| Otras cuantizaciones comunitarias de Qwen 3.5 4B | ~4B | no disponible | GGUF, AWQ, GPTQ, FP8 | segun autor | Hugging Face |

La comparacion se limita a la relacion con el modelo base y con otras cuantizaciones de la misma familia, ya que no se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La model card no documenta el proceso de cuantizacion: se desconoce la calibracion, el esquema exacto (por tensor, por canal) y el impacto esperado en calidad.
- No hay benchmarks ni evaluaciones publicadas; no se puede afirmar que el rendimiento sea equivalente al del modelo base.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado con un minuto de diferencia: no hay evidencia de uso ni validacion por parte de la comunidad.
- El campo de idiomas no esta cumplimentado; el soporte multilingue real es desconocido.
- Riesgo de alucinacion y sesgos: heredados del modelo base, no evaluados ni documentados para esta version.
- Aunque la licencia declarada es Apache 2.0, conviene verificar que el modelo base Qwen/Qwen3.5-4B permita la redistribucion en estos terminos antes de usarlo en produccion.
- El formato FP8 limita el hardware compatible y complica el fine-tuning directo; para entrenamiento habria que convertir los pesos.
- No se especifica la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kaggieboy/sub12
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
