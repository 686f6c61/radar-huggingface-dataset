# cs2764/GLM-5.3-Flash-Uncensored-oQ6e-mtp

## Resumen

GLM-5.3-Flash-Uncensored-oQ6e-mtp es una cuantizacion MLX de precision mixta en 6 bits (formato oQ6e) del modelo orcarouter/GLM-5.3-Flash-Uncensored-FP8, que a su vez deriva de zai-org/GLM-5.3-Flash de Z.ai. El modelo es un MoE vision-language de la familia GLM-5.3-Flash con alineamiento de seguridad eliminado (abliterated) por OrcaRouter; el repositorio de cs2764 solo realiza la cuantizacion con oMLX 0.8.9 para Apple Silicon.

La cuantizacion conserva la cabeza MTP (multi-token prediction) para decodificacion especulativa y la torre de vision, con precision por defecto de 6 bits affine (group size 64) y 8 bits affine en modulos seleccionados como embeddings y `lm_head`. El resultado ocupa 264,3 GB en 46 shards, lo que exige Macs con memoria unificada muy alta (Mac Studio de 512 GB o configuraciones equivalentes).

Su relevancia actual es acotada pero concreta: permite ejecutar en Apple Silicon una variante cuantizada de un MoE multimodal de gran tamano con decodificacion especulativa, orientada a investigacion en interpretabilidad, red-teaming y evaluacion de robustez. El autor advierte explicitamente de que esta build oQ6e no ha sido probada en carga ni evaluada con benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer vision-language con cabeza MTP (multi-token prediction); el tag `glm5_next` sugiere arquitectura de la familia GLM-5.next, sin detalle adicional |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE segun tags) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e: 6 bits affine con group size 64 por defecto, 8 bits affine en modulos seleccionados (embeddings, `lm_head`), calibrado con matriz de importancia |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | MLX en 46 shards, tamano total 264,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de zai-org/GLM-5.3-Flash: un MoE multimodal (pipeline `image-text-to-text`) con torre de vision y cabeza MTP, segun los tags `moe`, `mtp` y `vision-language`. La cuantizacion se realizo con oMLX 0.8.9 aplicando oQ6e calibrado con una matriz de importancia, manteniendo la cabeza MTP para decodificacion especulativa y la torre de vision intacta en el paquete.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineamiento del modelo original ni el metodo exacto de abliteracion empleado por OrcaRouter. La model card remite a la ficha del modelo fuente para esos detalles y advierte de que sus evaluaciones se midieron sobre los pesos FP8, no sobre esta cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Entrada multimodal de imagen y texto generando texto (`image-text-to-text`); los tags tambien mencionan `vision-language` y la card alude a entradas de video.
- Razonamiento multi-paso y conversacion multi-turno (tag `conversational`).
- Decodificacion especulativa mediante la cabeza MTP incluida, activable en los ajustes de oMLX.
- Ejecucion local en Apple Silicon via MLX/oMLX.
- Respuestas sin rechazos por alineamiento de seguridad (modelo abliterated), lo que habilita casos que otros modelos rechazan.

## Casos de uso

- Investigacion en interpretabilidad: analizar representaciones internas y activaciones de un MoE multimodal de gran tamano ejecutado localmente en Apple Silicon, aprovechando que la abliteracion reduce sesgos de respuesta hacia patrones seguros predefinidos.
- Red-teaming y evaluacion de robustez: generar intentos adversarios y evaluar como se comporta el sistema bajo condiciones controladas, con la cautela de que la build no ha sido load-tested.
- Experimentos de decodificacion especulativa: medir aceleracion y aceptacion de tokens usando la cabeza MTP en oMLX frente a decodificacion autoregresiva estandar.
- Prototipado multimodal en chino e ingles: tareas de descripcion de imagenes y conversacion visual en un entorno de laboratorio con hardware Apple de memoria unificada alta.
- Cuantizacion comparativa: estudiar el impacto de oQ6e frente a oQ4e (186 GB) en calidad y rendimiento, sirviendo como caso de estudio de calibracion con importancia.
- Generacion de contenido sin filtros en entornos cerrados de investigacion: casos editoriales o creativos que requieren ausencia de rechazos en temas sensibles, siempre con salvaguardas propias antes de exponer a usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que esta build oQ6e no ha sido load-tested ni evaluada con entradas de texto, imagen o video, y remite a las evaluaciones del modelo fuente (medidas sobre FP8).

## Requisitos de hardware

- Memoria: los pesos ocupan 264,3 GB en memoria unificada, mas el margen adicional para contexto; en la practica requiere Apple Silicon con 512 GB de memoria unificada (Mac Studio clase M3 Ultra) para dejar margen suficiente.
- No cabe en GPUs consumer tipo RTX 4090 (24 GB) ni en MacBook con 64-128 GB de memoria unificada.
- Despliegue: oMLX (libreria `mlx`); el autor proporciona el comando `hf download` y la carga desde el directorio de oMLX con opcion de MTP.
- Alternativa mas ligera: oQ4e (186 GB) del mismo autor, tambien fuera del alcance de equipos consumer.
- Latencia y throughput: no disponible; no hay mediciones publicadas y la build no ha sido probada en carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-oQ6e-mtp (este) | no disponible (MoE) | no disponible | no evaluado | MIT | HF, 264,3 GB, 46 shards |
| orcarouter/GLM-5.3-Flash-Uncensored-FP8 (fuente) | no disponible (MoE) | no disponible | evaluado en FP8 segun el autor | MIT (heredada) | HF, pesos FP8 |
| GLM-5.3-Flash (zai-org, original) | no disponible (MoE) | no disponible | no disponible | MIT | HF, con alineamiento |
| cs2764/GLM-5.3-Flash-Uncensored-oQ4e-mtp | no disponible (MoE) | no disponible | no evaluado | MIT | HF, 186 GB |

## Limitaciones y advertencias

- El modelo fuente ha eliminado sustancialmente la alineamiento de seguridad; puede satisfacer peticiones daninas, poco eticas o ilegales. Usar solo en investigacion legitima con salvaguardas propias.
- La build oQ6e no ha sido probada en carga ni evaluada; pueden existir problemas de integridad o comportamiento inesperado.
- Solo soporta ingles y chino; no hay garantia en otros idiomas.
- Riesgo de alucinacion no cuantificado; no hay benchmarks disponibles.
- Longitud de contexto no documentada; los requisitos de memoria adicional para contexto no son concretos.
- Requiere hardware Apple Silicon con 512 GB de memoria unificada; no es desplegable en GPUs consumer.
- La licencia MIT heredada permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/cs2764/GLM-5.3-Flash-Uncensored-oQ6e-mtp
- Modelo fuente (OrcaRouter FP8): https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-FP8
- Modelo original (Z.ai): https://huggingface.co/zai-org/GLM-5.3-Flash
- Build oQ4e del mismo autor: https://huggingface.co/cs2764/GLM-5.3-Flash-Uncensored-oQ4e-mtp
- Herramienta de cuantizacion oMLX: https://github.com/jundot/omlx
