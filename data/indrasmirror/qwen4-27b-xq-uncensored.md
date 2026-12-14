# IndrasMirror/Qwen4-27B-XQ-Uncensored

## Resumen

Qwen4-27B-XQ-Uncensored es un repositorio reservado por el usuario IndrasMirror en Hugging Face para alojar, en el futuro, una version "abliterated" (con la direccion de rechazo eliminada de los pesos) del modelo Qwen4-27B de Alibaba, publicada en el formato de cuantizacion mixta propietario XQ. En el momento de redactar esta ficha (actualizacion del repositorio el 3 de diciembre de 2026) el repositorio no contiene ningun archivo de pesos ni es apto para inferencia: se trata unicamente de una reserva de nombre y de una declaracion de intenciones tecnicas.

El modelo base, Qwen4-27B, tampoco ha sido publicado por Alibaba segun la propia model card. Lo unico confirmado es que el 3 de diciembre de 2026 se fusiono en transformers el codigo de la familia Qwen 4 (PR #51678), que incluye una variante densa y una variante de mezcla de expertos (Qwen4-MoE), ambas construidas sobre la arquitectura de Qwen3.8-Flash-Next: Gated DeltaNet en tres de cada cuatro capas, atencion dispersa "indexed" en cada cuarta capa y hyper-connections de cuatro flujos.

La relevancia de esta ficha es, por tanto, documental y de seguimiento: permite identificar que el repositorio no es utilizable hoy, entender que se publicara cuando exista el modelo base y advertir sobre los riesgos de confundirlo con un modelo operativo. Cualquier dato de arquitectura, tamano o rendimiento del modelo final es, a dia de hoy, no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el modelo final; el codigo Qwen 4 fusionado en transformers describe Gated DeltaNet en 3 de cada 4 capas, atencion dispersa "indexed" en cada cuarta capa y hyper-connections de cuatro flujos |
| Parametros totales | 27B nominales segun el nombre del repositorio; no confirmado por Alibaba |
| Parametros activos | No disponible (la variante MoE es un modelo distinto, Qwen4-MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF de precision mixta en formato XQ, con varios niveles de tamano (escala desde un nivel casi sin perdida hasta niveles para GPU de consumo) |
| Idiomas soportados | Ingles, chino y codigo |
| Licencia | Pendiente de la licencia upstream de Qwen4; las modificaciones se publicarian bajo Indras Mirror XQ License v1.0 (gratuita por debajo de 1.000.000 AUD de ingresos anuales agregados) |
| Formato de pesos | GGUF (formato XQ); no hay archivos publicados |

## Arquitectura y entrenamiento

No hay informacion sobre el entrenamiento del modelo final porque el modelo base no ha sido liberado. La model card indica que la arquitectura de la familia Qwen 4 se basa en la de Qwen3.8-Flash-Next, con Gated DeltaNet en tres de cada cuatro capas, atencion dispersa "indexed" en cada cuarta capa y hyper-connections de cuatro flujos. El motor Xolotl de Indras Mirror ya ejecuta esa arquitectura y el conversor para las variantes densa y MoE esta escrito y probado sobre checkpoints pequenos de sustitucion, segun la documentacion del repositorio.

El proceso previsto por el autor consiste en aplicar una edicion de eliminacion de la direccion de rechazo sobre los pesos en precision completa antes de cuantizar, generar una escala de tamanos XQ y publicar como referencia un GGUF abliterated de alta precision sin editar, de modo que cada archivo XQ pueda medirse frente a esa referencia. No se especifican tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion adicionales (RLHF, DPO) para el modelo base.

## Capacidades

- Generacion de texto: capacidad prevista por el pipeline declarado (text-generation), no verificable sin pesos.
- Razonamiento y codigo: el tag de idioma incluye "code", lo que sugiere soporte de generacion de codigo, aunque no hay datos que lo confirmen.
- Multilingue: ingles y chino declarados en los metadatos del repositorio.
- Modo sin censura: la edicion abliterated busca eliminar la direccion de rechazo de los pesos, lo que en principio reduce las negativas del modelo a responder peticiones, con las implicaciones de seguridad que ello conlleva.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible; la model card menciona que se copiarian sin cambios los archivos auxiliares o proyector que incluya la release oficial, lo que deja abierta la posibilidad de componentes multimodales sin confirmarlos.

## Casos de uso

- Evaluacion de tecnicas de abliteration: investigadores de seguridad y alineacion pueden usar la version XQ para estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo frente a la referencia sin editar, comparando divergencias por tamano de cuantizacion. Requiere esperar a la publicacion de los pesos.
- Despliegue en GPU de consumo: la escala de tamanos XQ esta pensada para elegir el archivo segun el hardware disponible, de modo que un usuario con una GPU de gama media pueda ejecutar una version reducida del modelo en local mediante llama.cpp u Ollama.
- Investigacion sobre cuantizacion mixta: el formato XQ y su documentacion por archivo (tamano y divergencia respecto a la referencia) permiten estudiar el compromiso entre precision y calidad en modelos de 27B.
- Generacion de codigo en local: si el modelo base conserva las capacidades de codigo de la familia Qwen, una version XQ de alta precision podria integrarse en entornos de desarrollo sin conexion, aunque hoy no es posible verificarlo.
- Procesamiento de texto en ingles y chino: util para pipelines bilingues que requieran ejecucion local y sin dependencia de APIs externas, una vez existan los pesos.
- Pruebas de integracion del motor Xolotl: desarrolladores del ecosistema Indras Mirror pueden validar el conversor y el runtime con los checkpoints de sustitucion antes de la llegada del modelo real, tal como indica la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye ninguna metrica de MMLU, HumanEval, GSM8K ni similares, y el modelo base Qwen4-27B tampoco ha sido liberado, por lo que no existen numeros que reportar.

## Requisitos de hardware

- VRAM estimada: no disponible. Dependera del tamano final de cada archivo XQ; para un modelo denso de 27B, las estimaciones habituales en GGUF van de aproximadamente 16-18 GB en cuantizacion de 4-5 bits hasta 50 GB o mas en precision casi completa, pero estos valores son orientativos y no estan confirmados por el autor.
- GPU recomendadas: no disponible. La model card menciona "consumer-gpu" como tag, lo que sugiere que al menos un nivel de la escala XQ estara pensado para GPU de consumo.
- Cabe en GPU de consumo: previsiblemente si en los niveles bajos de la escala XQ, segun el tag del repositorio, aunque sin confirmacion.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el motor Xolotl de Indras Mirror soporta la arquitectura Qwen 4 segun su documentacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No existen pesos publicados de Qwen4-27B ni de esta variante, y la model card no ofrece comparaciones con alternativas. Cualquier comparacion con modelos de 27B de otras familias seria especulativa y no se incluye.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible descargar, ejecutar ni evaluar el modelo. Cualquier uso en produccion es hoy inviable.
- El modelo base Qwen4-27B no ha sido publicado por Alibaba; los 27B del nombre son una denominacion del repositorio, no un dato confirmado.
- La licencia esta pendiente: no se concede ninguna licencia sobre los archivos, y la licencia final dependera de la release oficial de Qwen4-27B. La clausula de ingresos de la XQ License v1.0 (1.000.000 AUD) limita el uso comercial gratuito por encima de ese umbral.
- La edicion abliterated elimina la direccion de rechazo, lo que puede aumentar la probabilidad de generar contenido danino, sesgado o inexacto sin las salvaguardas habituales; no es adecuada para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: desconocido, al no haber pesos ni evaluaciones.
- Cobertura idiomatica limitada a ingles y chino (y codigo); el castellano no esta declarado.
- La fecha de disponibilidad es incierta y depende de terceros (Alibaba); el repositorio lleva sin actualizar desde el 3 de diciembre de 2026.
- Existen otros repositorios "Qwen4" en el Hub sin pesos detras, segun advierte la propia model card; conviene verificar siempre la presencia de archivos antes de integrar cualquier referencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IndrasMirror/Qwen4-27B-XQ-Uncensored
- Seccion de licencia del repositorio: https://huggingface.co/IndrasMirror/Qwen4-27B-XQ-Uncensored#licence
- Pull request de transformers con el codigo de Qwen 4: https://github.com/huggingface/transformers/pull/51678
- Motor Xolotl de Indras Mirror: https://github.com/Indras-Mirror/Xolotl
- Documentacion del conversor Qwen 4 en Xolotl: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/QWEN4.md
