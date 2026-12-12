# AndrPixel/gemma-4-E4B-it-qat-q4_0-GGUF-mirror

## Resumen

Este repositorio no es un modelo original, sino un espejo (mirror) no oficial del archivo GGUF `gemma-4-E4B_q4_0-it.gguf`, publicado originalmente por Google en el repositorio `google/gemma-4-E4B-it-qat-q4_0-gguf`. El autor del espejo, AndrPixel, declara que la copia es byte a byte idéntica al original en la revisión `4b4a2c1d584be7264f87aac328a1bc739ce81b6c`, con SHA-256 coincidente. Por tanto, el modelo subyacente es Gemma 4 E4B en su variante instruida (it), cuantizada con QAT (quantization-aware training) a 4 bits en formato q4_0 y empaquetada como GGUF.

El modelo pertenece a la familia Gemma 4 de Google, en el tamaño E4B, con 7.463.013.674 parámetros totales según los datos de safetensors del repositorio. La licencia declarada es Apache 2.0. El espejo existe, según su propia model card, para probar una aplicación denominada «Mой сервер с ИИ» (mi servidor con IA), y se distribuye con un archivo `provenance.json` que documenta el origen.

La relevancia de este repositorio es limitada: al ser un mirror sin modificaciones, no aporta ninguna innovación técnica propia. Su interés práctico es servir como punto de descarga alternativo del GGUF cuantizado QAT de Gemma 4 E4B, presumiblemente para despliegue en local con llama.cpp u otros runners compatibles con GGUF. No hay descargas ni likes registrados, y no se dispone de información sobre idiomas soportados ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B de Google; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se confirma que sea MoE en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_0 (QAT), formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Gemma 4 E4B en la informacion proporcionada. El repositorio es un espejo de un archivo GGUF cuantizado con QAT a q4_0, lo que implica que el proceso de cuantizacion se realizo durante el entrenamiento (quantization-aware training) en lugar de como post-procesado, lo que habitualmente reduce la perdida de calidad respecto a la cuantizacion post-entrenamiento.

Tampoco se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset), la presencia de RLHF/DPO, ni innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion alternativa. El unico dato tecnico verificable es el tamano del archivo (5,2 GB) y el hash SHA-256 del GGUF original: `676c35070db6dbe52f93e9c864ee0fba4eddea94b9c875d9cb10daff453fbaee`.

## Capacidades

- Generacion de texto conversacional: el sufijo `-it` indica una variante instruida, orientada a seguir instrucciones y mantener dialogos multi-turno.
- Capacidades de razonamiento, codigo y matematicas: no disponibles de forma explicita en la informacion proporcionada, aunque son habituales en la familia Gemma; no se confirman en este repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas del repositorio esta vacio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta `endpoints_compatible`, lo que sugiere compatibilidad con infraestructura de inferencia gestionada.

## Casos de uso

- Despliegue local en equipos de desarrollo: al ser un GGUF q4_0 de 5,2 GB, puede cargarse con llama.cpp u Ollama en estaciones de trabajo con GPU de consumo, permitiendo pruebas de inferencia sin depender de servicios en la nube.
- Evaluacion de la cuantizacion QAT: util para comparar la calidad de un modelo cuantizado con QAT frente a cuantizaciones post-entrenamiento equivalentes en tareas de generacion y dialogo.
- Prototipado de asistentes conversacionales: la variante instruida permite construir chatbots de prueba con contexto multi-turno, aunque la longitud de contexto no esta documentada y debe verificarse antes de usarla en produccion.
- Pruebas de integracion de aplicaciones de servidor de IA: segun la model card, el espejo se publica para testear la aplicacion «Мой сервер с ИИ», por lo que es adecuado como artefacto de prueba en pipelines de integracion de dicha aplicacion.
- Entornos con requisitos de trazabilidad: la presencia de `provenance.json` y el hash SHA-256 documentado facilitan la verificacion de integridad del archivo descargado en entornos que exigen cadena de custodia del artefacto.
- Educacion y experimentacion: sirve como ejemplo practico de publicacion de espejos de modelos y de verificacion de integridad mediante hashes en flujos de trabajo de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF q4_0 ocupa 5,2 GB, por lo que se necesita al menos esa cantidad de memoria (GPU o RAM) para cargar los pesos; el consumo real sera superior por el contexto y las estructuras de inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, una GPU de consumo con 8 GB o mas de VRAM deberia poder alojar los pesos, pero no se confirma en la documentacion.
- Cabe en GPU de consumo: probablemente si en tarjetas con 8 GB o mas de VRAM, aunque no esta verificado en la informacion proporcionada.
- Opciones de despliegue: llama.cpp y Ollama son compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere tambien soporte en endpoints gestionados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| AndrPixel/gemma-4-E4B-it-qat-q4_0-GGUF-mirror | 7.463.013.674 | no disponible | q4_0 (QAT) | apache-2.0 | Espejo no oficial del GGUF de Google |
| google/gemma-4-E4B-it-qat-q4_0-gguf | no disponible en la informacion | no disponible | q4_0 (QAT) | apache-2.0 | Repositorio original de Google; misma licencia y artefacto |
| Otras variantes de Gemma 4 E4B | no disponible en la informacion | no disponible | no disponible | no disponible | No se dispone de datos para comparar |

La comparativa se limita al repositorio original y al espejo, ya que no se dispone de informacion sobre modelos alternativos de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un espejo no oficial: no es una publicacion del desarrollador original (Google); la autoria y los derechos corresponden al repositorio original.
- Aunque la licencia declarada es apache-2.0, conviene verificar la licencia en el repositorio original antes de uso comercial, ya que el espejo solo referencia el archivo `LICENSE` de la revision copiada.
- La model card esta parcialmente en ruso e ingles; no hay documentacion tecnica propia en castellano ni en otros idiomas.
- No se documentan sesgos conocidos, riesgo de alucinacion, limitaciones de contexto ni de idioma en la informacion proporcionada.
- El campo de idiomas del repositorio esta vacio, por lo que no se puede confirmar el soporte multilingue.
- Sin descargas ni likes registrados: no hay evidencia de uso en produccion ni de validacion por parte de la comunidad.
- La ausencia de benchmarks y de especificaciones de arquitectura impide evaluar su rendimiento frente a alternativas.
- El uso del modelo esta sujeto a las condiciones de la familia Gemma de Google; debe revisarse la documentacion oficial para restricciones de uso aceptable.

## Enlaces

- Repositorio del espejo: https://huggingface.co/AndrPixel/gemma-4-E4B-it-qat-q4_0-GGUF-mirror
- Repositorio original: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf
- Revision del original referenciada: `4b4a2c1d584be7264f87aac328a1bc739ce81b6c`
