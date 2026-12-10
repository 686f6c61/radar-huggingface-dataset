# lyber-ai/Hy4-flash-UNCENSORED-MXFP4

## Resumen

Hy4-flash-UNCENSORED-MXFP4 es una cuantizacion en formato MXFP4 (8 bits, compressed-tensors) del modelo Tencent Hy4-flash-FP8, publicada por el usuario lyber-ai. El modelo base pertenece a la familia Hunyuan Hy4 de Tencent, un transformer de tipo mezcla de expertos (MoE) orientado a generacion de texto, razonamiento, tool calling y vision. Esta version concreta elimina los filtros de seguridad del modelo original (de ahi la etiqueta "UNCENSORED") y reduce el peso de los pesos a MXFP4 para facilitar su despliegue.

El modelo cuenta con 145.671.496.102 parametros totales segun los safetensors del repositorio, con un tamano de repo de 306,1 GB. Soporta siete idiomas (ingles, chino, espanol, frances, japones, coreano y ruso) y esta disenado para conversacion, razonamiento multi-paso y uso de herramientas, ademas de capacidades de vision segun los tags de la model card.

Su relevancia actual radica en que ofrece una alternativa cuantizada de un modelo frontier de Tencent con capacidades de agente y vision, aunque con dos caveats importantes: el acceso esta restringido (gated) en Hugging Face y la licencia es la Tencent Hunyuan, que impone condiciones especificas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), familia Hunyuan Hy4 |
| Parametros totales | 145.671.496.102 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (8 bits, compressed-tensors) |
| Idiomas soportados | en, zh, es, fr, ja, ko, ru |
| Licencia | tencent-hunyuan (other) |
| Formato de pesos | safetensors, compressed-tensors |
| Modelo base | tencent/Hy4-flash-FP8 |
| Tamano del repositorio | 306,1 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo base Hy4-flash-FP8 es un transformer de tipo mezcla de expertos (MoE) desarrollado por Tencent dentro de la familia Hunyuan Hy4. La informacion disponible no detalla el numero de expertos, la proporcion de parametros activos por token ni la composicion exacta del dataset de entrenamiento. Tampoco se especifica si se emplearon tecnicas de RLHF, DPO u otras fases de alineacion en el modelo original.

Esta version concreta aplica cuantizacion MXFP4 (formato de punto flotante de 4 bits con escala de bloque, empaquetado mediante compressed-tensors) sobre los pesos FP8 del modelo base. La cuantizacion reduce el peso del repositorio hasta 306,1 GB, aunque el numero de parametros declarado (145.671 millones) corresponde al modelo sin cuantizar. La etiqueta "UNCENSORED" indica que se han eliminado o atenuado los mecanismos de rechazo y filtrado del modelo original, un proceso del que no se documentan detalles tecnicos ni metodologia.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento multi-paso (la model card menciona capacidades de reasoning).
- Tool calling y function calling.
- Capacidades de vision segun los tags del repositorio.
- Soporte multilingue en siete idiomas: ingles, chino, espanol, frances, japones, coreano y ruso.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Modo sin censura: el modelo no aplica los filtros de rechazo del original, lo que amplia el rango de respuestas pero elimina las salvaguardas de seguridad.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo sin filtros frente al original, comparando tasas de rechazo y tipos de respuesta en dominios sensibles.
- Generacion de codigo en pipelines internos: el soporte de tool calling permite integrarlo en flujos de CI/CD para autocompletar, revisar o transformar codigo, siempre en entornos controlados.
- Atencion al cliente automatizada en varios idiomas: los siete idiomas soportados permiten desplegar un unico modelo para conversaciones multi-turno en mercados europeos y asiaticos.
- Analisis de documentos con vision: la capacidad multimodal permite extraer informacion de imagenes y documentos escaneados en flujos de digitalizacion.
- Agentes autonomos de investigacion: el razonamiento multi-paso y el tool calling lo hacen adecuado para tareas que requieren encadenar busquedas, llamadas a APIs y sintesis de resultados.
- Generacion de contenido creativo sin restricciones de tematica: util en entornos editoriales o de ficcion donde los filtros del modelo original limitan la produccion.
- Prototipado rapido de asistentes especializados: la cuantizacion MXFP4 reduce los requisitos de memoria frente al modelo FP8, facilitando pruebas en infraestructura mas modestia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 145.671 millones de parametros en MXFP4 (aproximadamente 4 bits por parametro), el peso ronda los 73 GB, por lo que se necesita al menos 80 GB de VRAM solo para los pesos, mas overhead de KV cache y activaciones.
- GPU recomendadas: H100 80 GB (una o varias), A100 80 GB, o configuraciones multi-GPU con GPUs de 48 GB o mas.
- No cabe en GPUs de consumo convencionales (RTX 4090 24 GB, RTX 3090 24 GB) sin tecnicas de offloading a CPU o disco, que degradarian severamente la latencia.
- Opciones de despliegue: vLLM y TGI para servido en produccion; llama.cpp y Ollama no soportan de forma nativa el formato compressed-tensors MXFP4 de este repositorio, por lo que requeririan conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| Hy4-flash-UNCENSORED-MXFP4 (este) | 145.671 M | no disponible | tencent-hunyuan | Gated |
| tencent/Hy4-flash-FP8 (base) | no disponible | no disponible | tencent-hunyuan | Segun repositorio original |
| Otros modelos MoE de ~140B | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Ausencia de filtros de seguridad: al ser una version "UNCENSORED", el modelo puede generar contenido danino, ilegal o eticamente problematico sin rechazo. No es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion falsa con apariencia de veracidad, especialmente en dominios especializados.
- Licencia Tencent Hunyuan: impone condiciones especificas para uso comercial que deben revisarse antes de cualquier despliegue productivo; no es una licencia open source permisiva.
- Acceso restringido: el repositorio es gated, por lo que es necesario aceptar condiciones en Hugging Face para descargar los pesos.
- Cuantizacion MXFP4: la perdida de precision frente al modelo FP8 original puede degradar el rendimiento en tareas de razonamiento complejo o matematicas; no se documentan evaluaciones comparativas.
- Soporte limitado de herramientas: el formato compressed-tensors MXFP4 no es compatible de forma nativa con todos los runners (llama.cpp, Ollama), lo que restringe las opciones de despliegue.
- Idiomas: aunque soporta siete idiomas, no se detalla el rendimiento relativo por idioma; el espanol podria tener menor calidad que el ingles o el chino.
- Sin datos de contexto ni de parametros activos: la ausencia de estas especificaciones impide dimensionar con precision los requisitos de memoria para contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lyber-ai/Hy4-flash-UNCENSORED-MXFP4
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Organizacion Tencent en Hugging Face: https://huggingface.co/tencent
