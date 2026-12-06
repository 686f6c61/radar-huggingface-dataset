# llmguy342/numbat-200M

## Resumen

numbat-200M es un modelo de lenguaje publicado en Hugging Face por el usuario llmguy342 bajo el identificador `llmguy342/numbat-200M`. Se presenta como una version reducida del modelo "numbat-nano" (que el autor describe como de 14T parametros) rebajada a unos 200 millones de parametros manteniendo, segun sus propias palabras, la misma arquitectura. El repositorio incluye pesos en formato safetensors y requiere `custom_code`, lo que implica que la arquitectura no es una de las soportadas de forma nativa por `transformers` y necesita cargar codigo personalizado del propio repositorio.

La advertencia mas relevante de la model card es explicita: el modelo usa pesos completamente aleatorios y no ha sido entrenado. Es decir, no es un modelo funcional para generacion de texto, razonamiento ni ninguna otra tarea de inferencia util; se trata de un esqueleto arquitectonico o de un experimento de escalado de parametros. Ademas, el autor avisa de que parte de los ficheros del repositorio contienen datos del modelo original (evaluaciones y similares) y no pesos del modelo reducido.

Por tanto, esta ficha debe leerse como documentacion de un artefacto de investigacion sin capacidades operativas, no como la de un modelo listo para produccion. El tamano del repositorio (0,9 GB) es coherente con un checkpoint de ~200M de parametros en BF16 (unos 400 MB de pesos) mas ficheros auxiliares y datos del modelo original. No hay informacion publicada sobre licencia, idiomas, pipeline ni resultados de evaluacion del modelo reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con `custom_code` (no especificada en detalle; el autor indica que replica la de numbat-nano) |
| Parametros totales | ~200 millones (segun el nombre y la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), con `custom_code` para la carga |

## Arquitectura y entrenamiento

Segun la model card, numbat-200M replica la arquitectura de "numbat-nano", un modelo que el autor describe como de 14 billones (14T) de parametros, reducido a 200 millones conservando el mismo diseno. No se detalla en la informacion disponible si se trata de un transformer denso, un MoE, un modelo hibrido o cualquier otra variante; el unico dato tecnico concreto es el uso de BF16 para los pesos y la necesidad de cargar codigo personalizado (`custom_code`) desde el repositorio para instanciar el modelo.

No hubo entrenamiento. La model card afirma literalmente que los pesos son completamente aleatorios y que el autor no entreno el modelo. Por consiguiente, no existen datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO, SFT) ni innovaciones de decodificacion. El repositorio contiene ademas ficheros con datos del modelo numbat original (evaluaciones y similares), que no forman parte del checkpoint reducido y no deben interpretarse como resultados del modelo de 200M.

## Capacidades

- Generacion de texto: no disponible. Los pesos son aleatorios, por lo que la salida no tiene valor semantico.
- Razonamiento, codigo y matematicas: no disponible por la misma razon.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Uso como referencia arquitectonica: el unico uso defendible es inspeccionar la implementacion de la arquitectura mediante el `custom_code` del repositorio.

## Casos de uso

- Estudio de arquitecturas personalizadas: cargar el `custom_code` del repositorio para inspeccionar como se define la arquitectura de numbat-nano a escala reducida, sin esperar salidas coherentes.
- Pruebas de integracion de `custom_code` en `transformers`: verificar que el pipeline de carga con codigo remoto funciona antes de aplicar el mismo patron a un checkpoint entrenado.
- Benchmarking de infraestructura de carga: medir tiempos de carga y memoria ocupada por un checkpoint BF16 de ~200M de parametros en distintas GPUs.
- Base para inicializacion y entrenamiento propio: partir de la arquitectura y reentrenar desde cero o hacer fine-tuning sobre pesos aleatorios, asumiendo que el resultado dependera enteramente del nuevo entrenamiento.
- Docencia sobre el ciclo de vida de un modelo: ilustrar la diferencia entre un checkpoint publicado y un modelo entrenado, usando la propia advertencia de la model card como ejemplo.
- Analisis de repositorios de Hugging Face: estudiar el caso de repositorios que mezclan pesos y datos auxiliares (evaluaciones del modelo original) para disenar convenciones de publicacion mas limpias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que algunos ficheros contienen evaluaciones del modelo numbat original, pero no del modelo de 200M, y al tratarse de pesos aleatorios cualquier metrica de calidad carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB solo para los pesos en BF16 (~200M de parametros x 2 bytes); con overhead de activaciones y KV cache, del orden de 1 GB o menos para secuencias cortas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, con amplio margen, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: al requerir `custom_code`, la via natural es `transformers` con `trust_remote_code=True`; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, y sin entrenamiento no tiene sentido desplegarlo en produccion.
- Latencia y throughput: no disponibles; al no estar entrenado, no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables publicados por el mismo autor ni alternativas de ~200M de parametros con arquitectura identica y pesos aleatorios. Cualquier comparacion con modelos entrenados de tamano similar (por ejemplo, variantes pequenas de familias conocidas) seria enganosa, porque la diferencia fundamental no es de arquitectura sino de ausencia de entrenamiento.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no ha sido entrenado y no produce texto coherente; no debe usarse en ninguna aplicacion real.
- Riesgo de confusion: el repositorio mezcla pesos del modelo reducido con datos del modelo numbat original (evaluaciones, etc.), lo que puede llevar a atribuir al modelo de 200M resultados que no le corresponden.
- Licencia no disponible: sin licencia explicita, no hay autorizacion clara para uso comercial ni para redistribucion; conviene contactar con el autor antes de cualquier uso.
- Idiomas no declarados: no hay informacion sobre cobertura linguistica.
- Contexto no declarado: se desconoce la longitud maxima de secuencia soportada por la arquitectura.
- Dependencia de `custom_code`: la carga requiere ejecutar codigo remoto del repositorio (`trust_remote_code=True`), lo que implica riesgos de seguridad y de compatibilidad con versiones futuras de `transformers`.
- Sesgos y alucinacion: no aplicables en el sentido habitual, ya que no hay conocimiento aprendido; la salida es esencialmente ruido.
- Caveat de produccion: no desplegar bajo ninguna circunstancia; tratar el artefacto como material de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llmguy342/numbat-200M
