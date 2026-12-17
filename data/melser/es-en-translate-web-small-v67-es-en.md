# melser/es-en-translate-web-small-v67-es-en

## Resumen

`melser/es-en-translate-web-small-v67-es-en` es un artefacto ONNX cuantizado en formato q8 pensado para traduccion espanol-ingles dentro del navegador mediante Transformers.js. Lo publica el usuario `melser` y deriva de un modelo Marian (familia encoder-decoder de traduccion neuronal de Helsinki-NLP), aunque el repositorio no incluye el checkpoint PyTorch original, sino una version optimizada para ejecucion web.

El modelo resuelve el caso de uso de traduccion automatica en cliente, sin servidor: los archivos `.onnx.gz` se descomprimen de forma transparente mediante un service worker del proyecto `nglmercer/es-en-translate`. Su relevancia practica radica en el despliegue ligero (repositorio de 0,2 GB) y en que evita enviar texto a infraestructura externa, lo que resulta util para privacidad y para aplicaciones web estaticas.

No se dispone de informacion sobre el numero exacto de parametros, la composicion del dataset de entrenamiento ni el proceso de cuantizacion mas alla de la etiqueta q8 indicada en el nombre del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traduccion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (ONNX cuantizado) |
| Idiomas soportados | espanol e ingles (direccion es-en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx.gz`, gzip sin perdida) |

## Arquitectura y entrenamiento

El artefacto se basa en la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal. El nombre del repositorio (`web-small-v67-es-en`) sugiere una variante "small" de la familia Marian, pero no se especifican el numero de capas, dimensiones ocultas ni cabezas de atencion.

El modelo se distribuye como pesos ONNX cuantizados a 8 bits (q8) y comprimidos con gzip. Segun la model card, los archivos `.onnx.gz` son copias gzip sin perdida que el service worker del proyecto `nglmercer/es-en-translate` descomprime de forma transparente en el navegador. La model card indica que los hashes de bytes ONNX y los resultados de verificacion se registran en `web-model.json`, pero no se detallan los datos de entrenamiento, el numero de tokens vistos ni si hubo tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Traduccion de texto de espanol a ingles (direccion unica es-en).
- Ejecucion en navegador mediante Transformers.js y ONNX Runtime Web.
- Inferencia en cliente sin dependencia de servidor, gracias a la descompresion transparente via service worker.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento (thinking) ni capacidades multimodales (vision, audio).
- Capacidad multilingue limitada al par espanol-ingles.

## Casos de uso

- Traduccion en linea dentro de una aplicacion web estatica: el modelo se carga en el navegador y traduce texto del usuario sin enviar datos a un backend, lo que reduce latencia de red y mejora la privacidad.
- Extension de navegador para traduccion de fragmentos de pagina: al ejecutarse en cliente con Transformers.js, puede integrarse en una extension que traduzca selecciones de texto espanol a ingles de forma local.
- Formularios y chats multilingues en cliente: util para interfaces donde un usuario hispanohablante escribe en espanol y el sistema necesita mostrar la version en ingles sin exponer el contenido a terceros.
- Prototipado rapido de pipelines de traduccion: al ser un artefacto ONNX ligero (0,2 GB), permite validar flujos de traduccion en entornos de desarrollo sin infraestructura GPU.
- Aplicaciones offline o de bajo ancho de banda: al poder cachearse en el navegador via service worker, funciona en escenarios con conectividad intermitente una vez descargado.
- Preprocesado de contenido para busqueda o indexacion: traduccion local de consultas o documentos espanoles a ingles antes de enviarlos a un motor de busqueda o indice en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo "small" cuantizado a q8 y ejecutarse en navegador, se espera un consumo de memoria del orden de cientos de MB, pero no se proporcionan cifras.
- GPU recomendadas: no disponible. El artefacto esta orientado a ejecucion en navegador (CPU o GPU via WebGPU/WebGL segun el runtime de ONNX), no a GPU de datacenter.
- Cabe en GPU consumer: si, en principio cualquier equipo capaz de ejecutar Transformers.js en navegador; no se especifican modelos concretos.
- Opciones de despliegue: Transformers.js en navegador con ONNX Runtime Web; el proyecto `nglmercer/es-en-translate` usa un service worker para descomprimir los `.onnx.gz`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| melser/es-en-translate-web-small-v67-es-en | no disponible | no disponible | Apache 2.0 | ONNX q8 (gzip) | Hugging Face |
| Helsinki-NLP/opus-mt-es-en | no disponible en la informacion | no disponible | no disponible en la informacion | PyTorch / safetensors | Hugging Face |
| Marian small es-en (variantes web) | no disponible | no disponible | no disponible | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a formato y licencia.

## Limitaciones y advertencias

- Direccion de traduccion unica (espanol a ingles); no soporta traduccion inversa.
- No es el checkpoint PyTorch original: es un artefacto de runtime web con pesos ONNX cuantizados a q8, por lo que puede haber perdida de calidad respecto al modelo completo.
- Los archivos estan comprimidos con gzip y requieren descompresion transparente via service worker; usarlos fuera del proyecto `nglmercer/es-en-translate` exige gestionar esa descompresion manualmente.
- No se documentan sesgos conocidos, pero al ser un modelo de traduccion entrenado con datos no especificados, pueden aparecer sesgos de genero, registro o terminologia.
- Riesgo de alucinacion en traduccion: como todo modelo neuronal de traduccion, puede producir omisiones, adiciones o traducciones incorrectas en textos largos o dominios especializados.
- No se especifica la longitud maxima de contexto ni el comportamiento con entradas largas.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene verificar el cumplimiento de las obligaciones de la licencia en el producto final.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un artefacto poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/melser/es-en-translate-web-small-v67-es-en
- Documentacion del runtime web: https://github.com/nglmercer/es-en-translate/blob/main/docs/web-runtime.md
