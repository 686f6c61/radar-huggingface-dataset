# BAAI/VerdiWM

## Resumen

VerdiWM es un modelo publicado en Hugging Face por el Beijing Academy of Artificial Intelligence (BAAI), el mismo laboratorio responsable de familias como BGE o Emu. La model card disponible es practicamente vacia: solo declara la licencia Apache 2.0 y la region de publicacion, sin descripcion, sin arquitectura declarada y sin pipeline asignado. El identificador "WM" sugiere un modelo orientado a world models (modelos del mundo), una linea de investigacion habitual en BAAI, pero esta interpretacion no puede confirmarse con la informacion disponible.

El repositorio se creo y actualizo el mismo dia (10 de diciembre de 2026) y no registra descargas ni interacciones, lo que indica una publicacion reciente o un artefacto de investigacion sin promocion. No hay pesos documentados, no hay ficha de uso y no hay resultados de evaluacion publicados.

Por tanto, esta ficha recoge lo unico verificable (autor, licencia, identificador y fecha) y marca explicitamente como "no disponible" todo aquello que la model card no documenta. Cualquier dato de arquitectura, tamano o rendimiento debe considerarse pendiente de confirmacion por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. No consta si se trata de un transformer denso, un modelo de mezcla de expertos (MoE), un modelo de espacio de estados (SSM) o una arquitectura hibrida. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

El unico metadato estructural disponible es la licencia Apache 2.0, que permite uso comercial y modificacion con atribucion, y la etiqueta de region "us" en los tags del repositorio.

## Capacidades

- No hay descripcion de capacidades en la model card.
- No consta soporte de generacion de texto, razonamiento, codigo, matematicas o vision.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta capacidad multilingue declarada.
- No consta modo de razonamiento extendido ni etiquetas think.
- No consta soporte de audio, video u otras modalidades.

## Casos de uso

No es posible recomendar casos de uso concretos sin documentacion tecnica que acredite las capacidades del modelo. A continuacion se indican escenarios que requeririan validacion previa por parte del equipo que evalue el artefacto:

- Evaluacion interna de modelos del mundo: solo si se confirma que VerdiWM implementa un world model para simulacion de entornos; requeriria acceso a los pesos y a la documentacion de entrenamiento.
- Investigacion comparativa de arquitecturas de BAAI: util como referencia dentro del ecosistema del laboratorio, previa verificacion de que los pesos son descargables y funcionales.
- Fine-tuning experimental: la licencia Apache 2.0 lo permitiria, pero sin datos de arquitectura ni formato de pesos no es posible planificar el proceso.
- Despliegue en produccion: no recomendable sin benchmarks, sin ficha de limitaciones y sin confirmacion del formato de pesos.
- Integracion en pipelines de inferencia (vLLM, TGI, llama.cpp): no verificable sin conocer la arquitectura y el formato.
- Uso comercial: legalmente habilitado por Apache 2.0, pero tecnicamente inviable sin documentacion de capacidades y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del numero de parametros, que no consta).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No es posible establecer una comparativa fiable sin conocer la categoria, el tamano y las capacidades del modelo. La siguiente tabla recoge la comparacion con alternativas solo a nivel de metadatos verificables:

| Modelo | Autor | Parametros | Contexto | Licencia | Documentacion |
|---|---|---|---|---|---|
| VerdiWM | BAAI | no disponible | no disponible | Apache 2.0 | model card vacia |
| Alternativa comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero la ausencia de informacion no implica ausencia de sesgo.
- Riesgo de alucinacion: no evaluable sin datos de entrenamiento ni benchmarks.
- Limitaciones de contexto e idioma: no disponibles.
- La licencia Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no incluye garantias.
- El repositorio no registra descargas ni interacciones, lo que sugiere que los pesos podrian no estar subidos o no ser funcionales; conviene verificar la presencia de archivos antes de cualquier integracion.
- No hay pipeline asignado en Hugging Face, por lo que la carga automatica mediante `transformers` no esta garantizada.
- Para produccion se recomienda exigir al autor documentacion de arquitectura, formato de pesos y evaluacion antes de adoptar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BAAI/VerdiWM
- Organizacion BAAI en Hugging Face: https://huggingface.co/BAAI
- No se han encontrado papers, blogs, repositorios ni demos asociados en la informacion disponible.
