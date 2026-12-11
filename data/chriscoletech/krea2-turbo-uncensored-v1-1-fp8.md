# ChrisColeTech/krea2-turbo-uncensored-v1.1-FP8

## Resumen

krea2-turbo-uncensored-v1.1-FP8 es un modelo de difusion para generacion y edicion de imagenes (pipeline image-to-image) publicado por el usuario ChrisColeTech en Hugging Face. Se construye como una fusion de LoRA (lora-merge) sobre el modelo base krea/Krea-2-Turbo, con el modelo conradlocke/krea2-identity-edit como referencia de identidad, y se distribuye en formato FP8 con empaquetado GGUF. El resultado es un checkpoint orientado a la edicion de imagenes preservando la identidad del sujeto, con un ajuste adicional que elimina los filtros de contenido (de ahi la etiqueta not-for-all-audiences).

El dato de parametros reportado en safetensors asciende a 12.820.073.036, lo que situa al modelo en la gama de los 12,8 mil millones de parametros, un tamano coherente con los modelos de difusion de alta resolucion actuales. El repositorio ocupa 98,9 GB, lo que refleja la presencia de multiples variantes de pesos (FP8 y GGUF) en lugar de un unico checkpoint. El modelo acumula 79 likes pero cero descargas en el momento de la consulta, un patron habitual en repositorios recien publicados o con acceso restringido por su contenido.

La relevancia de esta ficha es doble: por un lado, documenta un caso de fine-tuning comunitario sobre un modelo turbo de difusion; por otro, advierte de las implicaciones practicas de un modelo etiquetado como no apto para todas las audiencias y con licencia desconocida, lo que condiciona seriamente su uso en produccion. No se dispone de model card detallada ni de resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (pipeline image-to-image); arquitectura interna no disponible |
| Parametros totales | 12.820.073.036 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | FP8 y GGUF (variantes incluidas en el repo) |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | unknown |
| Formato de pesos | GGUF y FP8 (safetensors como origen de los parametros reportados) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base krea/Krea-2-Turbo en la informacion proporcionada. Por el pipeline declarado (image-to-image) y por el sufijo "turbo", cabe inferir un modelo de difusion optimizado para pocos pasos de inferencia, pero no se confirma el tipo de backbone (UNet, transformer de difusion o arquitectura hibrida), ni el espacio latente, ni el codificador de texto asociado.

El proceso de construccion del checkpoint se describe mediante las etiquetas del repositorio: se trata de una fusion de LoRA (lora-merge) sobre krea/Krea-2-Turbo, con conradlocke/krea2-identity-edit como modelo base secundario para la parte de edicion de identidad. El ajuste "uncensored" sugiere un entrenamiento adicional o una modificacion de pesos destinada a eliminar el filtrado de contenido, aunque no se documentan ni el dataset, ni el numero de pasos, ni la metodologia de alineacion (RLHF/DPO no aplica en modelos de imagen, pero tampoco se detalla si hubo filtrado de datos). No hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de imagenes a partir de un pipeline image-to-image, es decir, transformacion de una imagen de entrada en una salida editada.
- Edicion preservando la identidad del sujeto, gracias a la integracion del modelo conradlocke/krea2-identity-edit.
- Inferencia acelerada por el caracter "turbo" del modelo base, orientada a pocos pasos de muestreo (el numero exacto no esta disponible).
- Generacion sin filtros de contenido, segun la etiqueta not-for-all-audiences y el sufijo "uncensored".
- Soporte de cuantizacion FP8 y GGUF, lo que facilita su despliegue en hardware con memoria limitada.
- No se documentan capacidades de texto, codigo, matematicas, tool calling, agentes, vision multimodal ni audio.

## Casos de uso

- Edicion de retratos con preservacion de identidad: el modelo recibe una fotografia y aplica cambios de estilo o entorno manteniendo los rasgos faciales, gracias al merge con el modelo de identity-edit. Es adecuado para flujos de retoque fotografico controlado.
- Prototipado de variaciones de producto: a partir de una imagen base de un objeto, se generan versiones alternativas de acabado o iluminacion para revision interna antes de la produccion final.
- Restauracion y mejora de imagenes de archivo: el pipeline image-to-image permite limpiar ruido o recomponer zonas danadas de fotografias antiguas con un numero reducido de pasos.
- Generacion de material visual para investigación creativa: artistas e investigadores pueden explorar transformaciones de imagen sin las restricciones de contenido habituales, siempre que el uso se mantenga dentro del marco legal aplicable.
- Pruebas de robustez de filtros y moderacion: equipos de seguridad pueden emplear el modelo como caso de estudio para evaluar la eficacia de sus propios sistemas de moderacion de contenido.
- Despliegue local con cuantizacion GGUF: al incluir variantes GGUF y FP8, puede ejecutarse en estaciones de trabajo con GPU de consumo para experimentacion offline, sin depender de servicios en la nube.
- Evaluacion comparativa de merges LoRA: sirve como referencia para estudiar como afecta la fusion de un LoRA de identidad al comportamiento del modelo base en tareas de edicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 12,82 mil millones de parametros, un checkpoint en FP8 requiere del orden de 13 GB solo para los pesos; en FP16 serian unos 26 GB. A ello hay que sumar el codificador de texto, el VAE y los buffers de activacion, por lo que el consumo real es superior.
- GPU recomendadas: para FP8, tarjetas con 24 GB o mas (RTX 4090, L40S, A100 40 GB, H100). Para variantes GGUF con cuantizacion agresiva, podria ser viable en GPUs de 12-16 GB, aunque no se confirman los niveles de cuantizacion incluidos.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con FP8 o GGUF; en RTX 4080/4070 Ti (16 GB) solo con cuantizaciones GGUF mas reducidas, a validar.
- Opciones de despliegue: llama.cpp y otros runners compatibles con GGUF para las variantes empaquetadas; para FP8, frameworks de difusion que soporten el formato (no se especifica compatibilidad con vLLM, TGI ni Ollama, que no estan orientados a difusion).
- Latencia y throughput: no disponibles. El caracter turbo del modelo base sugiere un numero reducido de pasos, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krea2-turbo-uncensored-v1.1-FP8 | 12,82 mil millones | No aplica | No disponible | unknown | Hugging Face, 0 descargas |
| krea/Krea-2-Turbo (base) | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| conradlocke/krea2-identity-edit (base secundario) | No disponible | No aplica | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos base, por lo que la comparativa se limita a la relacion de dependencia entre ellos. No se identifican en la informacion proporcionada otras alternativas de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Licencia "unknown": no se concede permiso explicito de uso comercial ni de redistribucion; en la practica, el uso en produccion queda en un limbo legal.
- Etiqueta not-for-all-audiences y sufijo "uncensored": el modelo puede generar contenido no apto para todo publico; su uso exige controles de acceso y cumplimiento normativo.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede producir artefactos, deformaciones anatomicas o inconsistencias en la identidad del sujeto, especialmente con entradas de baja calidad.
- Sesgos conocidos: no documentados, pero los modelos de difusion suelen heredar sesgos de representacion de sus datos de entrenamiento.
- Ausencia de model card detallada: no hay informacion sobre datos de entrenamiento, composicion del dataset ni metodologia de filtrado.
- Cero descargas registradas: no hay evidencia de validacion por parte de la comunidad, lo que aumenta el riesgo de comportamiento inesperado.
- Tamano del repositorio de 98,9 GB: la descarga completa es costosa en almacenamiento y ancho de banda; conviene seleccionar solo la variante necesaria.
- Sin soporte de texto ni de herramientas: no es adecuado para tareas de lenguaje, codigo o agentes.
- Fecha de creacion y actualizacion poco habituales (2026): conviene verificar la integridad y procedencia de los pesos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChrisColeTech/krea2-turbo-uncensored-v1.1-FP8
- Modelo base principal: https://huggingface.co/krea/Krea-2-Turbo
- Modelo base secundario (identity-edit): https://huggingface.co/conradlocke/krea2-identity-edit
