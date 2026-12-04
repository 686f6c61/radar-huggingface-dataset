# digisolutionsapps/zikrhub-recitation-tilawa

## Resumen

ZikrHub recitation tilawa es un espejo (mirror) no modificado de los archivos del modelo ligero de verificacion de recitacion del Coran que utiliza la aplicacion Tilawa. Lo publica la organizacion digisolutionsapps para que su aplicacion ZikrHub pueda descargar los pesos y ejecutar la comprobacion de recitacion en el propio dispositivo movil, sin enviar audio a ningun servidor. No es un modelo de lenguaje generativo: es un componente de inferencia ONNX orientado a una tarea concreta de verificacion de recitacion.

El repositorio contiene dos ficheros: un modelo ONNX int8 de unos 24,6 MB (`models/spliced-clean-lite/1-int8/model.onnx`) y un fichero JSON de referencia de aproximadamente 4,7 MB (`reference/ref-v2.json`). El autor declara que son copias byte a byte de los ficheros publicados en el registro de Tilawa (tilawa.dev), con hashes SHA-256 verificables, y que no han sido modificados.

Su relevancia es acotada pero clara: demuestra un patron de distribucion de modelos de audio en el borde (on-device) mediante ONNX cuantizado a int8, con licencia CC BY 4.0, pensado para aplicaciones moviles que necesitan privacidad total del audio del usuario. No hay informacion publica sobre arquitectura interna, datos de entrenamiento ni rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX de verificacion de recitacion; no se detalla la topologia) |
| Parametros totales | no disponible (el fichero int8 ocupa 24.650.054 bytes) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (variante `1-int8`); no se listan otras |
| Idiomas soportados | no disponible (la tarea es recitacion del Coran en arabe, no declarado explicitamente en la model card) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`model.onnx`) mas fichero JSON de referencia (`ref-v2.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. La model card unicamente identifica la variante como `spliced-clean-lite` en su version int8, lo que sugiere un modelo compacto optimizado para inferencia en dispositivo. El fichero de referencia `ref-v2.json` (4.749.281 bytes) acompana al modelo ONNX y presumiblemente contiene los datos de referencia contra los que se compara la recitacion, aunque su estructura no se documenta.

Tampoco se detallan los datos de entrenamiento, el numero de tokens o muestras, ni si hubo tecnicas de ajuste como RLHF o DPO. El autor indica que los ficheros son copias sin modificar del proyecto Tilawa (github.com/yazinsai/tilawa) y que los tamanos y hashes coinciden con el registro de `@tilawa/core`. Cualquier detalle adicional sobre el entrenamiento deberia consultarse en el repositorio original de Tilawa, no en esta ficha.

## Capacidades

- Verificacion de recitacion del Coran: el modelo esta disenado para comprobar la recitacion del usuario, presumiblemente comparando audio con una referencia.
- Ejecucion en dispositivo: el motor de Tilawa se ejecuta en el telefono; segun la model card, ningun audio sale del dispositivo.
- Inferencia ONNX: el formato permite despliegue multiplataforma mediante runtime ONNX.
- Modelo ligero: el fichero int8 de 24,6 MB es adecuado para almacenamiento y ejecucion en moviles.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de razonamiento.
- No se documentan capacidades multilingues mas alla de la tarea de recitacion.

## Casos de uso

- Aplicacion movil de verificacion de recitacion: ZikrHub descarga los dos ficheros tras pedir permiso al usuario y ejecuta el motor Tilawa en el telefono, de modo que el audio de la recitacion nunca abandona el dispositivo.
- Aprendizaje de recitacion con privacidad: estudiantes que practican tilawa pueden recibir retroalimentacion local sin subir grabaciones a servidores externos.
- Distribucion offline: al tratarse de ficheros pequenos (unos 29 MB en total), la aplicacion puede funcionar sin conexion tras la descarga inicial.
- Integracion en apps de terceros: la licencia CC BY 4.0 permite reutilizar los ficheros en otras aplicaciones con atribucion, usando el mismo patron de descarga y ejecucion local.
- Verificacion de integridad en pipelines de distribucion: los hashes SHA-256 publicados permiten comprobar que los ficheros descargados coinciden con el registro de `@tilawa/core`.
- Prototipado con ONNX Runtime: desarrolladores que quieran evaluar el motor de Tilawa en escritorio o Android pueden cargar el modelo ONNX y el JSON de referencia sin depender del servicio tilawa.dev.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX int8 de 24,6 MB, la huella de memoria es muy reducida, pero no se documenta.
- GPU recomendadas: no disponible; el caso de uso declarado es ejecucion en telefono, no en GPU de servidor.
- GPU de consumo: no se documenta compatibilidad, aunque el tamano del fichero sugiere que podria ejecutarse en hardware muy modesto.
- Opciones de despliegue: ONNX Runtime (formato nativo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de verificacion de recitacion del Coran en formato ONNX con los que establecer una comparacion de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasa de alucinacion ni limitaciones de contexto o idioma; al no ser un modelo generativo, el riesgo de alucinacion de texto no aplica, pero si el de falsos positivos o negativos en la verificacion de recitacion, que no se cuantifican.
- Es un espejo no oficial: el autor declara copias byte a byte, pero la responsabilidad del mantenimiento y las actualizaciones recae en el proyecto Tilawa original.
- La licencia CC BY 4.0 exige atribucion a Tilawa (github.com/yazinsai/tilawa) en cualquier uso o redistribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano declarado es 0.0 GB pese a contener ficheros de decenas de MB; conviene verificar los hashes antes de usarlo en produccion.
- No hay informacion sobre el pipeline, los idiomas ni la arquitectura, lo que dificulta evaluar su idoneidad para usos distintos de la verificacion de recitacion.
- La fecha de creacion indicada (2026-11-30) es posterior a la fecha actual, lo que puede indicar un error en los metadatos del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/digisolutionsapps/zikrhub-recitation-tilawa
- Repositorio original de Tilawa: https://github.com/yazinsai/tilawa
- Servicio de origen de los ficheros: https://tilawa.dev/v1/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
