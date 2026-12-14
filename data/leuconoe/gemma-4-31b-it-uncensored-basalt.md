# leuconoe/gemma-4-31B-it-uncensored-Basalt

## Resumen

gemma-4-31B-it-uncensored-Basalt es un fichero de modelo en formato Basalt (version 2) que empaqueta una version abliterada (sin rechazos) del modelo Gemma 4 31B instruction-tuned de Google, concretamente la variante publicada por TrevorJS. El autor del empaquetado, leuconoe, no entrena ni modifica los pesos mas alla de la conversion y cuantizacion: aplica FP8 E4M3 a las proyecciones de atencion, NVFP4 a las proyecciones del MLP, FP8 a las filas de la cabeza de salida y mantiene los embeddings en BF16.

El paquete incluye el modelo de texto, la torre de vision (`vision/mmproj`), el tokenizador, la plantilla de chat y el drafter asistente de Google (`google/gemma-4-31B-it-assistant`) para decodificacion especulativa. El resultado es un artefacto de 24,33 GiB pensado para ejecutarse con el motor Basalt, con un enfoque declarado de despliegue en una GPU de 32 GB.

Su relevancia es doble: por un lado, ofrece una via de ejecucion local de un modelo de 31B con vision y decodificacion especulativa en hardware de gama alta para consumidor o estaciones de trabajo; por otro, la naturaleza abliterada elimina los rechazos del modelo original, lo que cambia por completo el perfil de riesgo y las obligaciones de uso responsable respecto al Gemma 4 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (hereda la de Gemma 4 31B; no se detalla en la model card) |
| Parametros totales | 31B (segun la denominacion del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la model card solo menciona un intento fallido de configurar 2.048 tokens en una RTX 4090) |
| Tipos de cuantizacion | Atencion FP8 E4M3, MLP NVFP4, cabeza de salida FP8, embeddings BF16; KV cache FP8 en la configuracion de ejemplo |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt, version 2); tamano 24,33 GiB, SHA-256 `e868b608aa541f45cf7ead921c526635351e27a0662842fd4d6bd1efb0060670` |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B instruction-tuned, un transformer denso de Google con capacidad de vision (la torre `vision/mmproj` esta incluida en el paquete). Sobre esa base, TrevorJS aplico una tecnica de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones), y leuconoe realizo unicamente la conversion de pesos BF16 a cuantizaciones mixtas mediante el conversor de Basalt-Ada, con verificacion de SHA-256 contra el repositorio original.

La innovacion tecnica del paquete es la integracion del drafter asistente de Google para decodificacion especulativa dentro del mismo fichero, lo que permite acelerar la generacion sin un segundo artefacto separado. La cuantizacion es agresiva en el MLP (NVFP4, formato de 4 bits con escalas de bloque) y mas conservadora en atencion y cabeza de salida (FP8), una eleccion orientada a preservar calidad en las partes mas sensibles del modelo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo original.

## Capacidades

- Generacion de texto y razonamiento en modo instruct, heredados de Gemma 4 31B-it.
- Procesamiento de imagenes mediante la torre de vision incluida en el paquete.
- Decodificacion especulativa con el drafter asistente de Google, integrada en el mismo fichero.
- Modo de razonamiento configurable: la configuracion de ejemplo del motor fija `"reasoning-effort": "none"`, lo que sugiere que el motor admite niveles de esfuerzo de razonamiento.
- Respuestas sin rechazos por construccion (abliteration), incluyendo temas que el modelo original declinaria.
- Soporte de plantilla de chat propia incluida en el paquete.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar de forma controlada como cambia el comportamiento de un modelo abliterado frente al original en prompts sensibles, util para equipos que analizan tecnicas de eliminacion de rechazos.
- Generacion creativa sin restricciones de estilo: escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas que el modelo base filtraria, en entornos editoriales con revision humana.
- Procesamiento de documentos con imagenes: gracias a la torre de vision, se pueden extraer y resumir contenidos de capturas, diagramas o formularios en local, sin enviar datos a una API externa.
- Despliegue local en estacion de trabajo con GPU de 32 GB: el paquete esta dimensionado para unos 20,6 GiB de pesos en tarjeta, lo que permite ejecutar un modelo de 31B con vision en hardware de gama alta para consumidor o profesional.
- Prototipado rapido con decodificacion especulativa: el drafter incluido acelera la generacion en tareas de chat interactivo donde la latencia por token es critica.
- Analisis de contenido sensible en entornos cerrados: clasificacion o resumen de material que los modelos con rechazos bloquearian, siempre con supervision y dentro de un marco legal y etico definido por la organizacion.
- Evaluacion comparativa de cuantizaciones: el paquete permite medir el impacto de NVFP4 en MLP frente a FP8 en atencion sobre la calidad de salida, como referencia para decisiones de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos. Tampoco se reportan cifras de latencia o throughput; solo se indica que la generacion no se probo en una RTX 4090 por falta de memoria.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20,6 GiB de pesos en tarjeta segun la documentacion de Basalt, dimensionado para una GPU de 32 GB.
- En una RTX 4090 (24 GB) no funciona: con embeddings en RAM y KV en FP8, los pesos ocupan unos 22 GB y el motor rechaza incluso un contexto de 2.048 tokens (necesita 3.534 MiB y solo quedan 1.787 MiB libres).
- GPU recomendadas: tarjetas de 32 GB o mas, como A100 40 GB, H100, RTX A6000 o similares; la referencia del autor es una GPU de 32 GB.
- Sin soporte de reparto multi-GPU: la ruta de Gemma 4 en Basalt no permite dividir el modelo entre varias tarjetas.
- Opciones de despliegue: exclusivamente el motor Basalt (formato `.basalt` version 2); no es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa a otro formato.
- Latencia y throughput: no disponibles; no se realizaron pruebas de generacion segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / motor |
|---|---|---|---|---|---|
| gemma-4-31B-it-uncensored-Basalt | 31B | No disponible | FP8 + NVFP4 mixta | Apache-2.0 | `.basalt` / Basalt |
| google/gemma-4-31B-it (original) | 31B | No disponible | BF16 | Gemma (terminos de Google) | safetensors / varios |
| TrevorJS/gemma-4-31B-it-uncensored | 31B | No disponible | BF16 | Apache-2.0 segun la card | safetensors / varios |

La diferencia principal frente al original es la eliminacion de rechazos y la cuantizacion mixta que reduce el peso a 24,33 GiB. Frente al modelo de TrevorJS, este paquete anade el drafter especulativo, la torre de vision empaquetada y un formato optimizado para un unico motor, a costa de perder portabilidad.

## Limitaciones y advertencias

- Modelo abliterado: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido danino, ilegal o sexualmente explicito sin filtros. No es apto para aplicaciones de cara al publico sin capas de moderacion externas.
- La abliteration puede degradar capacidades generales y aumentar la tasa de alucinacion respecto al modelo original; no se han publicado evaluaciones que lo cuantifiquen.
- Compatibilidad limitada: solo se ejecuta con el motor Basalt; no hay pesos en safetensors, GGUF ni otros formatos en este repositorio.
- No cabe en GPUs de 24 GB y no admite reparto multi-GPU en la ruta de Gemma 4 de Basalt, lo que restringe el hardware utilizable.
- La generacion no fue probada por el autor en el hardware de referencia; el paquete carga y planifica, pero el rendimiento real en produccion esta sin verificar.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Aunque la licencia declarada es Apache-2.0, el modelo deriva de Gemma de Google; conviene revisar los terminos de uso de Gemma antes de un despliegue comercial, ya que la cadena de licencias no esta detallada en la card.
- Ausencia total de benchmarks: cualquier decision de produccion debe basarse en evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/leuconoe/gemma-4-31B-it-uncensored-Basalt
- Modelo base (uncensored): https://huggingface.co/TrevorJS/gemma-4-31B-it-uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Drafter asistente: https://huggingface.co/google/gemma-4-31B-it-assistant
- Motor Basalt: https://github.com/jesdga95/basalt
- Conversor Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
