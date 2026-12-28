# cultureyes-stack/Operator-4B

## Resumen

Operator-4B es un modelo de generacion de texto de aproximadamente 4.000 millones de parametros (3.643.529.216 parametros segun los metadatos del Hub de Hugging Face) publicado por el usuario cultureyes-stack bajo el identificador `cultureyes-stack/Operator-4B`. El modelo utiliza una arquitectura personalizada denominada `hajeri_operator`, registrada con `custom_code`, lo que implica que su carga requiere codigo remoto y no funciona con una instalacion estandar de transformers sin confiar en el codigo del repositorio. Esta etiquetado como conversacional y declara soporte para arabe e ingles.

Se distribuye en formato safetensors con un tamano de repositorio de 18,4 GB, lo que apunta a pesos en precision de 16 bits o superior, y su acceso es restringido (gated): es necesario aceptar las condiciones del repositorio en Hugging Face antes de poder descargarlo. La relevancia practica del modelo es limitada: tiene 4 descargas y 0 likes, no incluye informacion sobre longitud de contexto, datos de entrenamiento ni benchmarks, y su licencia CC BY-NC 4.0 prohibe explicitamente el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | personalizada (`hajeri_operator`), cargada via `custom_code` en transformers |
| Parametros totales | 3.643.529.216 (aproximadamente 3,6 mil millones) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; el repo ocupa 18,4 GB) |
| Idiomas soportados | arabe (`ar`) e ingles (`en`), segun los tags del repositorio |
| Licencia | cc-by-nc-4.0 (Creative Commons Attribution-NonCommercial 4.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo declara la arquitectura `hajeri_operator`, un tipo no estandar que no corresponde a ninguna implementacion conocida de la libreria transformers y que se distribuye con codigo personalizado (`custom_code`). Los metadatos del Hub no detallan si se trata de un transformer denso, un modelo de mezcla de expertos, una arquitectura hibrida o un diseno propietario; tampoco se especifican el numero de capas, la dimension del estado oculto, el mecanismo de atencion ni la longitud de contexto maxima.

No hay informacion disponible sobre el corpus de entrenamiento: no se indica el numero de tokens, la composicion del dataset, si hubo ajuste por instrucciones (SFT), RLHF o DPO, ni si el modelo fue entrenado desde cero o derivado de otro. El tag `endpoints_compatible` sugiere que el autor pretende que sea desplegable en Hugging Face Inference Endpoints, aunque con codigo personalizado esa compatibilidad depende de que el entorno de ejecucion acepte `trust_remote_code`. El repositorio se creo el 9 de noviembre de 2026 y se actualizo el 23 de diciembre de 2026.

## Capacidades

- Generacion de texto en formato conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte declarado de dos idiomas: arabe e ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.
- No se documentan capacidades de generacion de codigo ni de matematicas.
- Cualquier capacidad adicional debe verificarse empíricamente: la model card no aporta descripcion funcional.

## Casos de uso

- Prototipado de chat conversacional en arabe e ingles: el modelo puede integrarse mediante la API de transformers con `trust_remote_code=True` para experimentar con generacion de respuestas en ambos idiomas, siempre en entornos de investigacion no comerciales.
- Evaluacion comparativa de arquitecturas personalizadas: util para investigadores que quieran inspeccionar el codigo de `hajeri_operator` y analizar como se comporta un modelo de 3,6 mil millones de parametros con un diseno no estandar frente a transformers convencionales.
- Experimentos academicos de generacion de texto en arabe: dado el soporte declarado de arabe, puede emplearse en trabajos de investigacion sobre procesamiento de lengua arabe, con la advertencia de que no hay benchmarks que respalden su calidad.
- Banco de pruebas de despliegue con codigo remoto: sirve para validar pipelines de Inference Endpoints o de servidores locales que deban cargar modelos con `custom_code` y pesos safetensors de 18,4 GB.
- Fines educativos: como ejemplo practico de publicacion de un modelo con arquitectura propia en el Hub, incluyendo gestion de acceso restringido y licencia no comercial.
- No se recomienda su uso en produccion, atencion al cliente, generacion de codigo ni cualquier aplicacion comercial: la licencia CC BY-NC 4.0 lo prohibe y no existe evidencia publicada de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 7,3 GB en fp16 (3,64 mil millones de parametros x 2 bytes), aunque el repositorio completo ocupa 18,4 GB, lo que sugiere la presencia de ficheros adicionales (posibles pesos en otras precisiones u optimizador). En fp16 se necesitan al menos 8-10 GB de VRAM contando cache KV; en cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 3-4 GB, aunque no se publican versiones cuantizadas.
- GPU recomendadas: no hay datos del autor. Por tamano, una RTX 4090 (24 GB) o una A100/H100 permiten cargar el modelo en fp16 con holgura; una RTX 3090 o 4080 (16-24 GB) tambien seria suficiente en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en fp16, y en tarjetas de 8 GB si se cuantiza a 8 bits o 4 bits, siempre que la arquitectura personalizada sea compatible con las herramientas de cuantizacion.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via natural; vLLM, llama.cpp, Ollama y TGI no estan confirmados para una arquitectura `hajeri_operator` personalizada y probablemente requieran portar el codigo. El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cultureyes-stack/Operator-4B | 3,64 B | no disponible | arabe, ingles | CC BY-NC 4.0 | gated, 4 descargas |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer comparativas rigurosas con alternativas de la misma categoria: no hay benchmarks ni especificaciones de arquitectura publicadas de Operator-4B, y no se han proporcionado modelos de referencia en la informacion disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa del titular.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Requiere `trust_remote_code=True`: el codigo de `hajeri_operator` se ejecuta localmente, con el riesgo de seguridad que ello implica; conviene auditar el codigo antes de cargarlo.
- Sin benchmarks publicados: no hay evidencia de calidad en generacion, razonamiento, codigo ni matematicas.
- Sin informacion sobre datos de entrenamiento: se desconocen sesgos, composicion del corpus y posibles contaminaciones.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas.
- Solo dos idiomas declarados (arabe e ingles); el rendimiento real en cada uno no esta verificado.
- Riesgo de alucinacion no evaluado: al no haber evaluaciones publicadas, no puede asumirse fiabilidad en produccion.
- Muy baja adopcion (4 descargas, 0 likes): no hay comunidad que haya reportado problemas o validado el funcionamiento.
- La compatibilidad con herramientas estandar (vLLM, llama.cpp, Ollama) no esta garantizada por el uso de una arquitectura personalizada.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/cultureyes-stack/Operator-4B)
