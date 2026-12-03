# InYourDreamz/HY-MT1.5-1.8B-Q4_0-GGUF

## Resumen

HY-MT1.5 1.8B Q4_0 GGUF es una cuantización de 4 bits del modelo de traducción automática HY-MT1.5 1.8B desarrollado por Tencent, publicada por el usuario InYourDreamz. El modelo original es un transformer denso de 1.791.080.448 parámetros (aproximadamente 1,8 mil millones) especializado en traducción multilingüe, distribuido originalmente en formatos Q4_K_M, Q6_K y Q8_0. Esta variante concreta se ha re-cuantizado a Q4_0 porque es el tipo de pesos para el que están optimizados los kernels OpenCL de Adreno y el backend NPU Hexagon de llama.cpp, lo que permite ejecutar el modelo en teléfonos móviles.

La relevancia de esta ficha radica en dos factores. Primero, ofrece una alternativa de despliegue en dispositivos de gama móvil con un modelo de traducción de calidad, algo poco habitual en el ecosistema open source. Segundo, la licencia Tencent HY Community License Agreement impone restricciones territoriales severas: excluye explícitamente la Unión Europea, el Reino Unido y Corea del Sur, lo que condiciona por completo su uso comercial en España.

El repositorio tiene 1,1 GB de tamaño, 236 descargas y ningún like en el momento de la consulta. El archivo GGUF pesa 1.076.850.624 bytes y se generó con `llama-quantize --allow-requantize` a partir del Q8_0 oficial de Tencent (revisión 265b2e615a7dc9b06c435dc878829ad99a512ba2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se detalla variante en la informacion disponible) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (esta variante); el modelo base ofrece Q4_K_M, Q6_K y Q8_0 |
| Idiomas soportados | no disponible (modelo de traduccion multilingue, lista concreta no publicada) |
| Licencia | tencent-hy-community (Tencent HY Community License Agreement) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un transformer denso de 1,8 mil millones de parametros orientado a traduccion automatica. No se especifican el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea alguna innovacion como atencion lineal o decodificacion especulativa. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La unica informacion tecnica concreta sobre el proceso de esta variante es el comando de re-cuantizacion: `llama-quantize --allow-requantize HY-MT1.5-1.8B-Q8_0.gguf HY-MT1.5-1.8B-Q4_0.gguf Q4_0`, ejecutado sobre el Q8_0 oficial de Tencent. El resultado es un archivo de 1.076.850.624 bytes con sha256 `b9eece15a1dd8012ca1feb2995bdaf2ba191fa174e708f47848614f3b33a7d33`. El prompt format, el sampling y el resto de parametros de inferencia se mantienen identicos a los de la model card de Tencent.

## Capacidades

- Traduccion automatica entre idiomas: es la funcion principal del modelo, segun el pipeline `translation` declarado.
- Generacion de texto conversacional: el tag `conversational` indica que soporta dialogos multi-turno.
- Inferencia en llama.cpp: compatible con el runtime de referencia y con los backends OpenCL de Adreno y NPU Hexagon.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con APIs de inferencia estandar.
- Ejecucion en dispositivos moviles: el objetivo declarado de la cuantizacion Q4_0 es correr en telefonos.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion en aplicaciones moviles sin conexion: el modelo cabe en 1,1 GB y esta cuantizado para kernels Adreno y Hexagon, por lo que puede integrarse en apps Android que traduzcan texto localmente sin enviar datos a la nube.
- Traduccion de documentacion tecnica en pipelines de CI: al ser GGUF y compatible con llama.cpp, puede invocarse desde scripts para traducir ficheros de documentacion o cadenas de internacionalizacion antes de un despliegue.
- Traduccion de conversaciones en tiempo real en entornos con latencia critica: un modelo de 1,8B en Q4_0 ofrece tiempos de respuesta bajos en hardware modesto, adecuado para subtitulado o chat traducido.
- Prototipado rapido de funciones de traduccion: los desarrolladores pueden validar flujos de traduccion con este modelo antes de migrar a una version mayor o a un servicio gestionado.
- Traduccion en dispositivos de borde (edge computing): escenarios con requisitos de privacidad donde el texto no puede salir del dispositivo, como dispositivos IoT con capacidad de computo limitada.
- Traduccion de contenido generado por usuarios en foros o apps de mensajeria: el modelo puede procesar mensajes individuales y devolver traducciones en el mismo flujo conversacional, gracias al tag `conversational`.
- Investigacion sobre cuantizacion: util como referencia para estudiar la degradacion de calidad de Q4_0 frente a Q8_0 en tareas de traduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para los pesos en Q4_0, mas overhead de contexto y buffers de llama.cpp (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: no se especifican. El modelo esta pensado para GPUs integradas Adreno en moviles y para la NPU Hexagon de Qualcomm.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de memoria libre; tambien en CPU.
- Opciones de despliegue: llama.cpp (runtime de referencia), con backends OpenCL para Adreno y Hexagon NPU. No se confirma soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HY-MT1.5 1.8B Q4_0 (esta ficha) | 1,79B | no disponible | GGUF Q4_0 | tencent-hy-community (excluye UE, UK y Corea del Sur) | Hugging Face, 236 descargas |
| tencent/HY-MT1.5-1.8B-GGUF (original) | 1,79B | no disponible | GGUF Q4_K_M, Q6_K, Q8_0 | tencent-hy-community | Hugging Face, oficial de Tencent |
| Alternativas de traduccion de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Restriccion territorial de licencia: la Tencent HY Community License Agreement excluye explicitamente la Union Europea, el Reino Unido y Corea del Sur. El uso o la redistribucion del archivo en esos territorios esta prohibido, lo que inhabilita su uso comercial en Espana.
- Politica de uso aceptable: el uso debe cumplir la Acceptable Use Policy incluida en la licencia de Tencent.
- Cuantizacion agresiva: Q4_0 es una cuantizacion de 4 bits con degradacion de calidad tipicamente superior a Q4_K_M o Q8_0; no se han publicado evaluaciones de la perdida de calidad en traduccion.
- Modelo re-cuantizado por un tercero: el archivo no lo publica Tencent, sino el usuario InYourDreamz, por lo que no cuenta con el respaldo directo del desarrollador original.
- Idiomas no documentados: la lista concreta de idiomas soportados no esta disponible, lo que impide garantizar la cobertura de una combinacion linguistica concreta.
- Longitud de contexto desconocida: no se especifica la ventana de contexto, lo que limita la planificacion de cargas con documentos largos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad en traduccion para esta variante cuantizada.
- Sin soporte confirmado de tool calling ni agentes: no se documentan estas capacidades, por lo que no deberian asumirse en produccion.
- Sin likes ni validacion de la comunidad: el repositorio no cuenta con respaldo social que permita inferir calidad.

## Enlaces

- Repositorio de esta variante: https://huggingface.co/InYourDreamz/HY-MT1.5-1.8B-Q4_0-GGUF
- Modelo base oficial: https://huggingface.co/tencent/HY-MT1.5-1.8B-GGUF
- Licencia: https://huggingface.co/InYourDreamz/HY-MT1.5-1.8B-Q4_0-GGUF/blob/main/License.txt
- Aviso NOTICE: https://huggingface.co/InYourDreamz/HY-MT1.5-1.8B-Q4_0-GGUF/blob/main/NOTICE
- llama.cpp: https://github.com/ggml-org/llama.cpp
