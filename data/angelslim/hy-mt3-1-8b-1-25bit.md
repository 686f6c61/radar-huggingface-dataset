# AngelSlim/Hy-MT3-1.8B-1.25bit

## Resumen

Hy-MT3-1.8B-1.25bit es una version cuantizada a 1,25 bits de un modelo de la familia Hy-MT3 con 1.800 millones de parametros, publicada por el usuario AngelSlim en Hugging Face bajo licencia Apache 2.0. El nombre del repositorio indica que se trata de un modelo derivado (no un entrenamiento desde cero) en el que se ha aplicado una cuantizacion extremadamente agresiva para reducir el peso en disco y la huella de memoria a una fraccion minima del modelo original.

La model card publicada no contiene descripcion tecnica, datos de entrenamiento ni resultados de evaluacion: unicamente la declaracion de licencia Apache 2.0. Por tanto, todos los detalles sobre arquitectura, proceso de cuantizacion y rendimiento deben considerarse no disponibles a partir de la informacion proporcionada, y cualquier uso en produccion requeriria validar el comportamiento real del checkpoint.

El interes de esta ficha radica en documentar de forma honesta que existe un checkpoint de 1,8B cuantizado a 1,25 bits, pero que la ausencia de documentacion impide recomendarlo sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.800 millones (segun el nombre del repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1,25 bits (segun el nombre del repositorio); no se detalla el esquema |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo original Hy-MT3 ni sobre el procedimiento de cuantizacion aplicado para obtener la version de 1,25 bits. El nombre del repositorio sugiere un modelo base de 1,8B parametros sometido a una cuantizacion sub-2-bit, pero no se especifica si se trata de cuantizacion post-entrenamiento (GPTQ, AWQ, bitsandbytes u otra), ni de un esquema con codebooks, ni de pesos empaquetados en un formato concreto.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta seccion queda como no disponible.

## Capacidades

- Generacion de texto: no confirmada por la documentacion; depende del modelo base Hy-MT3, cuyas capacidades no se detallan.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas no esta informado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion experimental de cuantizacion extrema: el checkpoint permite estudiar la degradacion de calidad de un modelo de 1,8B al comprimirlo a 1,25 bits, comparando sus salidas con el modelo original en tareas controladas.
- Investigacion sobre limites de compresion: util como referencia academica para medir hasta que punto un transformer de 1,8B mantiene coherencia linguistica bajo cuantizacion sub-2-bit.
- Despliegue en entornos con memoria muy limitada: si el checkpoint funciona, su huella de memoria seria compatible con dispositivos de borde o CPU, aunque no hay datos que confirmen el rendimiento.
- Pruebas de pipelines de inferencia: puede emplearse como caso de prueba para validar que un runtime (llama.cpp, vLLM u otro) carga correctamente pesos de 1,25 bits.
- Prototipado interno no critico: para experimentos donde la precision no es requisito y se prioriza el consumo minimo de recursos.
- Comparativas de cuantizacion en benchmarks propios: serviria como punto de la curva bits-calidad al evaluar la familia Hy-MT3 en distintos niveles de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; a 1,25 bits, 1,8B parametros ocuparian teoricamente unos 0,28 GB en pesos, pero el overhead de runtime (KV cache, buffers, de-cuantizacion) puede elevar el consumo real muy por encima de esa cifra.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) deberia poder cargar los pesos, pero no hay datos de compatibilidad confirmados.
- Cabe en consumer GPU: previsiblemente si, aunque no confirmado.
- Opciones de despliegue: no disponible; no se indica si el formato de pesos es compatible con llama.cpp, vLLM, TGI, Ollama u otros.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy-MT3-1.8B-1.25bit (AngelSlim) | 1,8B | no disponible | Apache 2.0 | Hugging Face |
| Modelo base Hy-MT3-1.8B | 1,8B | no disponible | no disponible | no confirmado en la informacion |
| Otras cuantizaciones de 1,8B (p. ej. 4 bits) | 1,8B | no disponible | variable | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no incluye ninguna descripcion tecnica, por lo que no es posible verificar que el checkpoint cargue o genere texto coherente.
- La cuantizacion a 1,25 bits es extremadamente agresiva y previsiblemente degrada de forma severa la calidad respecto al modelo original; no hay evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion: no evaluado; en modelos con cuantizacion sub-2-bit suele aumentar.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no documenta si el modelo base tiene condiciones adicionales que puedan afectar a la obra derivada.
- El repositorio tiene 0 descargas y 1 like, lo que indica ausencia de validacion por parte de la comunidad.
- Para produccion se recomienda evaluar el checkpoint en las tareas objetivo antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-1.25bit
