# AndrPixel/Ministral-3-8B-Instruct-2512-GGUF-mirror

## Resumen

Ministral-3-8B-Instruct-2512-GGUF-mirror es un espejo no oficial del fichero cuantizado `Ministral-3-8B-Instruct-2512-Q4_K_M.gguf` publicado originalmente por Mistral AI en el repositorio `mistralai/Ministral-3-8B-Instruct-2512-GGUF`. El modelo subyacente es Ministral 3 8B Instruct, un modelo de lenguaje de la familia Ministral de Mistral AI, ajustado para instrucciones y publicado bajo licencia Apache 2.0. El espejo lo mantiene el usuario AndrPixel y su unico proposito declarado es servir de copia byte a byte para pruebas de una aplicacion.

El repositorio no aporta informacion tecnica adicional sobre el entrenamiento, la arquitectura interna ni los datos de preentrenamiento del modelo original; se limita a replicar un unico fichero GGUF con cuantizacion Q4_K_M y a documentar su hash SHA-256 (`33e7a72cf5e6e2cfc2f2847075acc013d68bba023e35310cef86b5cf8fdca761`) para verificar la integridad respecto al original. Cualquier dato de arquitectura, contexto o rendimiento debe consultarse en la publicacion oficial de Mistral AI, no en este espejo.

El modelo subyacente cuenta con 8.489.553.920 parametros segun los metadatos del repositorio, lo que lo situa en la gama de 8B, un tamano habitual para despliegue en una sola GPU de consumo o de centro de datos de gama media. Su relevancia practica radica en que el formato GGUF permite ejecucion local con llama.cpp y Ollama, y en que la licencia Apache 2.0 facilita el uso comercial sin las restricciones de otras licencias de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Mistral AI; el espejo no documenta la arquitectura) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido en el espejo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El espejo no proporciona informacion sobre la arquitectura del modelo subyacente (tipo de transformer, atencion, normalizacion, etc.), ni sobre el volumen de tokens de entrenamiento, la composicion del dataset o las fases de alineacion (RLHF, DPO u otras). La model card del espejo se limita a declarar que se trata de una copia inalterada del fichero Q4_K_M del repositorio oficial de Mistral AI en la revision `0102285ad796bd99af90f58de616092e5630e970`.

La unica innovacion tecnica verificable en este repositorio es la trazabilidad: se publica el hash SHA-256 del fichero para que cualquiera pueda comprobar que la copia coincide byte a byte con el original. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia en la documentacion disponible.

## Capacidades

- Generacion de texto conversacional: el modelo esta ajustado para instrucciones ("Instruct") y etiquetado como "conversational" en los metadatos del repositorio.
- Razonamiento y respuesta a instrucciones: esperable en un modelo Instruct de la familia Ministral, aunque el espejo no detalla capacidades concretas.
- Generacion de codigo y matematicas: no documentado en la informacion disponible.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentado en la informacion disponible.
- Capacidades especiales (modo thinking, vision, audio): no documentado en la informacion disponible.

## Casos de uso

- Ejecucion local en estaciones de trabajo: al ser un GGUF Q4_K_M de aproximadamente 5,2 GB, puede cargarse con llama.cpp u Ollama en equipos con GPU de consumo, lo que permite probar el modelo sin depender de servicios en la nube.
- Verificacion de integridad en pipelines de MLOps: el hash SHA-256 publicado permite validar que el fichero descargado coincide con el original de Mistral AI antes de desplegarlo en produccion.
- Desarrollo de asistentes conversacionales autoalojados: el modelo esta ajustado para instrucciones y puede integrarse en aplicaciones de chat que requieran privacidad de datos al no enviar las conversaciones a terceros.
- Pruebas de aplicaciones cliente de inferencia: la model card indica que el espejo sirve para testear la aplicacion "Moy server s II" (servidor de IA), por lo que es util como fixture de pruebas de integracion de clientes GGUF.
- Prototipado rapido de funcionalidades de IA generativa: con un unico fichero y licencia Apache 2.0, un equipo puede incorporar generacion de texto a un prototipo sin gestionar conversiones de formato.
- Evaluacion comparativa de cuantizaciones: al disponer del Q4_K_M exacto del autor original, sirve como referencia para medir calidad y latencia frente a otras cuantizaciones del mismo modelo.
- Despliegue en entornos con conectividad limitada: al estar el fichero replicado en un repositorio independiente, se puede usar como fuente alternativa si el repositorio oficial no es accesible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El espejo no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, y no se debe asumir ningun resultado sin consultar la publicacion oficial de Mistral AI.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,2 GB solo para los pesos en Q4_K_M; con cache KV y overhead del runtime, el consumo real suele situarse entre 6 y 8 GB dependiendo de la longitud de contexto configurada.
- GPU recomendadas: una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 de 24 GB pueden alojar el modelo con holgura; en centro de datos, una A100 o H100 permiten mayor contexto y throughput.
- Compatibilidad con GPU de consumo: si, el fichero Q4_K_M esta pensado para caber en GPUs de consumo de 8 GB o mas, aunque el margen depende del contexto.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; para mayor throughput en servidor se puede convertir a otros formatos o usar el modelo original en safetensors con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ministral-3-8B-Instruct-2512 (este espejo) | 8,49 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Copia no oficial, byte a byte del original |
| Ministral-3-8B-Instruct-2512 (original de Mistral AI) | 8,49 B | no disponible | Apache 2.0 | safetensors y GGUF | Publicacion oficial, fuente de referencia |
| Otros modelos abiertos de ~8B | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al original y a este espejo porque la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio es un espejo no oficial: no lo mantiene Mistral AI y no debe citarse como publicacion del desarrollador del modelo.
- Solo contiene un fichero (Q4_K_M): no hay otras cuantizaciones, safetensors ni ficheros de tokenizer en este repositorio.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo subyacente; deben consultarse en la model card oficial de Mistral AI.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar que el fichero `LICENSE` del original en la revision indicada sigue vigente y aplicable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia de uso y validacion por parte de la comunidad.
- No se ofrecen garantias de actualizacion: si el original cambia de revision, este espejo puede quedar desactualizado.
- Para produccion se recomienda descargar el modelo desde el repositorio oficial de Mistral AI y verificar el hash SHA-256 contra el publicado aqui.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/AndrPixel/Ministral-3-8B-Instruct-2512-GGUF-mirror
- Repositorio original (GGUF): https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-GGUF
- Revision referenciada del original: `0102285ad796bd99af90f58de616092e5630e970`
- Hash SHA-256 del fichero replicado: `33e7a72cf5e6e2cfc2f2847075acc013d68bba023e35310cef86b5cf8fdca761`
