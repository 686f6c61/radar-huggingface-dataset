# bytebanyan/anamika-0.6b

## Resumen

Anamika-0.6b es un adaptador LoRA sobre Qwen/Qwen3-0.6B disenado especificamente para la eliminacion de informacion personal identificable (PII) en texto. Lo desarrolla Viswa Kumar (ByteBanyan) para la competicion White Circle Halo, en la categoria `ft-hf`. El modelo resuelve un problema concreto: reescribir un pasaje eliminando 55 categorias de identificadores personales (nombres, direcciones, telefonos, emails, identificadores fiscales, cuentas bancarias, numeros de tarjeta, credenciales, cookies, direcciones IP y MAC, y atributos sensibles como religion, etnia u orientacion sexual) sin destruir el contenido restante del texto.

La particularidad tecnica del modelo es que aprende dos comportamientos distintos segun el tipo de texto. En prosa clinica, donde los identificadores se anadieron como oraciones completas, elimina la oracion portadora. En prosa general, donde el identificador esta incrustado dentro de una oracion con contenido relevante, elimina solo el valor y conserva la oracion. Este segundo comportamiento se anadio explicitamente porque el adaptador inicial, entrenado solo con texto clinico, filtraba el 86,08% de los identificadores en prosa general: copiaba en lugar de reescribir.

El modelo es relevante para pipelines de anonimizacion y desidentificacion en entornos con requisitos de privacidad (RGPD, HIPAA) donde se necesita un paso de preprocesado barato y desplegable en hardware modesto. Con 0,6B parametros y un adaptador de rango 64, la huella es minima frente a alternativas basadas en modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA |
| Parametros totales | 0,6B (modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento (max_length con packing); contexto nativo de Qwen3-0.6B no especificado en la informacion disponible |
| Tipos de cuantizacion | No especificado en la informacion disponible; el adaptador se distribuye en safetensors y se puede combinar con el base en bfloat16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), requiere `subfolder="checkpoint-624"` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre las siete proyecciones de Qwen3-0.6B, con rango 64, alpha 128, una epoca, learning rate 1e-4, schedule coseno con 32 pasos de warmup y longitud maxima de 1024 tokens con packing. El entrenamiento se realizo en una sola GPU H200 con la imagen `halo:hopper-1.3.0`, en aproximadamente siete minutos y 624 pasos con batch 16. El checkpoint final es `checkpoint-624`; el `checkpoint-551` corresponde al adaptador clinico anterior, conservado para comparacion.

El dataset de entrenamiento tiene 26.142 filas: 22.642 pares clinicos mas 700 pares de prosa general repetidos cinco veces, de modo que la prosa general representa el 13,4% del gradiente. La repeticion se justifica porque con 700 filas en una mezcla de 23.342 supondrian solo el 3% del gradiente y el corpus clinico los eclipsaria; repetir en lugar de submuestrear clinico preserva el resultado clinico. El corpus clinico se construyo anadiendo identificadores como oraciones completas, por lo que en el 99,1% de los casos clinicos de held-out la oracion portadora es una adicion sintetica y la salida correcta es el pasaje sin ella. El corpus de prosa general (1.000 filas) se construyo al reves, con el identificador dentro de una oracion existente, y es lo que ensena el segundo comportamiento.

## Capacidades

- Eliminacion de PII en 55 categorias: nombres, direcciones, telefonos y fax, email, identificadores gubernamentales y fiscales, cuentas bancarias, numeros de tarjeta, credenciales, cookies, direcciones IP y MAC.
- Eliminacion de atributos sensibles: religion, opinion politica, etnia y sexualidad.
- Dos modos de reescritura: borrado de la oracion portadora en texto clinico con identificadores anadidos como oraciones, y borrado del valor conservando la oracion en prosa general.
- Generacion de texto y reescritura de pasajes manteniendo el significado y la prosa.
- No se reporta soporte de tool calling ni function calling.
- No se reporta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se reporta modo thinking; el ejemplo de uso desactiva thinking con `enable_thinking=False`.

## Casos de uso

- Desidentificacion de notas clinicas antes de almacenarlas o compartirlas: el adaptador elimina la oracion que contiene el identificador en texto clinico sintetico con una tasa de fuga del 0,11% y un 99,7% de filas completamente limpias en el held-out clinico, lo que lo hace adecuado como primer paso en pipelines de cumplimiento HIPAA.
- Anonimizacion de prosa general en correos, tickets o formularios: en prosa general held-out logra una tasa de fuga del 1,12% y un 96,7% de filas limpias, eliminando el valor dentro de la oracion sin destruir el resto del contenido.
- Preprocesado de datasets para entrenamiento: limpiar corpus de texto antes de publicarlos o usarlos en entrenamiento, reduciendo el riesgo de memorizar PII en modelos posteriores.
- Cumplimiento RGPD en pipelines de datos: paso automatizado de redaccion sobre textos de usuario antes de persistirlos en almacenes analiticos.
- Redaccion de registros de soporte tecnico: eliminar identificadores de dispositivo, IP y credenciales de transcripciones de soporte conservando la descripcion del problema.
- Filtrado de contenido en foros o comunidades: retirar atributos sensibles (religion, etnia, orientacion) de textos publicos antes de moderacion o analisis.
- Prototipado en hardware modesto: con 0,6B parametros el modelo se puede ejecutar en GPU de consumo, lo que permite integrar la desidentificacion en entornos de desarrollo sin infraestructura dedicada.

## Benchmarks y rendimiento

Held-out clinico, 2.503 filas, 7.066 spans de identificador plantados, nunca vistos en entrenamiento. Misma semilla y misma decodificacion (temperatura 0,7, top_p 0,95, tres semillas):

| Modelo | Tasa de fuga | Filas completamente limpias | Token F1 | Retencion |
|---|---|---|---|---|
| Qwen3-0.6B, con prompt, sin entrenamiento | 75,51% | 17,5% | 0,791 | 78,7% |
| anamika-0.6b, adaptador solo clinico | 0,24% | 99,5% | 0,923 | 85,7% |
| anamika-0.6b, adaptador final | 0,11% | 99,7% | 0,924 | 85,7% |

Held-out de prosa general, 300 filas de 1.000 nunca entrenadas, 893 spans puntuados:

| Modelo | Tasa de fuga | Filas completamente limpias | Token F1 | Retencion |
|---|---|---|---|---|
| Qwen3-0.6B, con prompt, sin entrenamiento | 81,00% | 1,9% | 0,803 | 81,8% |
| anamika-0.6b, adaptador solo clinico | 86,08% | 1,8% | 0,933 | 97,8% |
| anamika-0.6b, adaptador final | 1,12% | 96,7% | 0,951 | 91,2% |

La tasa de fuga mide la proporcion de spans plantados que sobreviven literalmente; por si sola premia a un modelo que borra todo, por lo que se reporta junto a token F1 contra una reescritura gold y la retencion como proporcion del contenido original conservado. La clase mas debil en prosa general es la de numeros de tarjeta: 4 de 53, un 7,5%; el resto de clases esta por debajo del 5%.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bfloat16 ocupa aproximadamente 1,2 GB; el adaptador anade una fraccion minima. Con cuantizacion de 4 bits el base baja a menos de 1 GB, aunque la informacion disponible no detalla cuantizaciones probadas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para bfloat16; el entrenamiento se realizo en una H200, pero la inferencia es viable en hardware muy inferior.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares, asi como en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion disponible para este adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de carga: el adaptador requiere `subfolder="checkpoint-624"`; cargar la raiz del repo no encuentra los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anamika-0.6b | 0,6B + LoRA | 1024 en entrenamiento | Eliminacion de PII por reescritura, 55 categorias | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-0.6B sin entrenamiento | 0,6B | Nativo de Qwen3-0.6B | Generacion general | Apache 2.0 | Hugging Face |
| Adaptador clinico anterior (checkpoint-551) | 0,6B + LoRA | 1024 en entrenamiento | Eliminacion de PII solo en texto clinico | Apache 2.0 | Hugging Face (mismo repo) |

No se dispone en la informacion proporcionada de comparativas con otros modelos especializados en desidentificacion (por ejemplo, basados en NER o en modelos mayores) con datos de rendimiento medidos en el mismo conjunto.

## Limitaciones y advertencias

- El modelo no elimina el riesgo de inferencia: un pasaje puede perder todos los valores plantados y aun identificar a una persona por los detalles restantes. Nada en la evaluacion mide ese riesgo.
- La clase mas debil en prosa general son los numeros de tarjeta (7,5% de deteccion); el resto de clases esta por debajo del 5% de fuga, pero ninguna es perfecta.
- El corpus de prosa general es prosa sintetica escrita por un modelo, no emails, tickets o formularios reales; el rendimiento en texto real puede diferir.
- El corpus clinico se construyo con identificadores anadidos como oraciones completas, por lo que la baja perdida de entrenamiento refleja un objetivo casi determinista, no una habilidad general.
- Solo soporta ingles; no se reporta rendimiento en otros idiomas.
- La ventana de contexto en entrenamiento es de 1024 tokens con packing; pasajes mas largos pueden degradar el rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento normativo (RGPD, HIPAA) derivado de su uso.
- El adaptador debe cargarse desde el subfolder `checkpoint-624`; un error de carga silencioso puede dar lugar a un modelo sin adaptador.
- No se reportan sesgos especificos, pero al estar entrenado sobre corpus sintetico en ingles, puede heredar sesgos del generador de ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bytebanyan/anamika-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Laboratorio del autor: https://bytebanyan.com/labs/
- Fork de Halo con la configuracion de entrenamiento: https://github.com/kspviswa/halo/tree/work
- Dataset: bytebanyan/anamika-corpus (referenciado en la model card)
