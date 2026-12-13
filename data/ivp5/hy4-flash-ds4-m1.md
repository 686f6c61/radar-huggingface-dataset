# ivp5/Hy4-flash-ds4-m1

## Resumen

Hy4-flash-ds4-m1 es una conversión no oficial del modelo Tencent Hy4-flash, empaquetada en formato GGUF y optimizada para ejecutarse en Apple Silicon, concretamente en un Apple M1 Max con 64 GB de memoria unificada. La publica el usuario ivp5 como vista previa de pruebas ("tester preview") y se apoya en el runner Metal alojado en el repositorio ds4-m1 de GitHub. No es un modelo nuevo entrenado desde cero, sino una reempaquetación con cambios de layout y cuantización sobre los pesos originales de Tencent y el GGUF intermedio de AngelSlim.

El paquete no es autocontenido: el repositorio aporta un primer shard convertido, dos listas de proyecciones y una máscara de tokens (unos 47,3 GB), mientras que el segundo shard debe descargarse sin modificar desde AngelSlim (unos 63,4 GB). En total, cinco ficheros que suman aproximadamente 110,7 GB en disco. El runner lee en streaming las capas enrutadas (expertos) bajo demanda, mantiene residentes los pesos densos y gestiona una caché de bancos de expertos de hasta 18 GiB.

La relevancia es acotada: se trata de una conversión experimental orientada a validar la inferencia de un modelo grande de tipo Mixture-of-Experts en hardware de consumo de Apple, con un contexto por defecto de 4.096 tokens en modo streaming (ampliable a 32.768 tokens en configuración residente). No hay métricas de benchmarks publicadas y el autor advierte explícitamente de que no se reclama paridad con la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la estructura de capas enrutadas descrita en la model card; no se detalla el numero de capas ni de expertos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens por defecto en modo streaming (incluida la respuesta); 32.768 tokens en configuracion residente con `DS4_M1_STREAM_LAYERS=0` |
| Tipos de cuantizacion | Mezcla de kernels de 4 bits y 8 bits seleccionados por dos listas de proyecciones; el segundo shard de AngelSlim es IQ2_AH |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-1.0 (licencia "other" en Hugging Face, con enlace a LICENSE y mencion a la seccion 10) |
| Formato de pesos | GGUF (con shards, listas de proyecciones y mascara de tokens para el verificador de draft) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo original; se limita a indicar que Tencent produjo el modelo base y que AngelSlim genero el GGUF de origen. La conversion de ivp5 modifica el layout y la cuantizacion de 443 proyecciones densas, y emplea dos listas para seleccionar kernels de 4 y 8 bits. El segundo shard se usa sin modificar.

El aspecto tecnico mas destacable es el motor de inferencia: el launcher hace streaming de todas las capas enrutadas por defecto, lee los expertos seleccionados bajo demanda, solapa trabajo independiente con lecturas de almacenamiento y reutiliza slots entre capas. Los pesos densos permanecen residentes. El worker fusiona la proyeccion down y la suma ponderada en lotes elegibles. La caché admite hasta 18 GiB de bancos de expertos adicionales, redondeados a la memoria disponible en el arranque, y puede rechazar la admision. Existe ademas una mascara de tokens que acompana al verificador de draft (decodificacion especulativa). No se especifican tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y respuestas a instrucciones en formato de un objeto JSON por linea, con reutilizacion de un unico worker para peticiones repetidas.
- Razonamiento de varios pasos y edicion de codigo: la model card describe un intercambio de dos turnos con herramienta reproducido en un M1 Max de 64 GB.
- Soporte de tool calling: el modo batch acepta una respuesta de herramienta y el chequeo de instalacion incluye IDs de tokens de la respuesta de la herramienta.
- Comparacion exacta de resultados de tests suministrados: una peticion puede devolver los nombres coincidentes sin generar tokens ni ejecutar tests.
- Reparacion de codigo mediante `--repair` a traves de la interfaz de peticion unica.
- Generacion de codigo Python propuesta, con revision y ejecucion a cargo del usuario.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible (la model card no menciona etiquetas think).

## Casos de uso

- Reparacion de bugs en codigo Python: se guarda un test que falla y los tests que pasan, se pide un cambio con `--repair`, se inspecciona el diff y se ejecutan ambos conjuntos de forma aislada. Solo se cuenta la reparacion si corrige el fallo y preserva los casos que funcionaban.
- Validacion de reglas de negocio sobre historiales: el autor probo dos reglas de reserva opuestas sobre 157.781 historiales cada una, con la reparacion correspondiente, para comprobar el comportamiento del modelo en una familia de tareas.
- Procesamiento por lotes de peticiones cortas: enviando varios objetos JSON por linea con stdin abierto se reutiliza el worker y se reduce el coste de arranque en prompts repetidos.
- Clasificacion y comparacion de resultados de tests en CI: la peticion de comparacion exacta devuelve los nombres coincidentes sin generar tokens, util para verificar salidas esperadas frente a observadas.
- Asistencia a la depuracion de registros de incidentes: la model card incluye una secuencia de prueba con un registro de incidentes, adecuada para resumir y razonar sobre trazas.
- Ordenacion y transformacion de datos estructurados: el ejemplo de la model card ordena listas de numeros devolviendo JSON, util para tareas de normalizacion dentro de un pipeline.
- Evaluacion local de modelos grandes en hardware Apple: sirve para medir latencia y viabilidad de un MoE con streaming de expertos en un M1 Max antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye mediciones de latencia comparando dos builds experimentales con el mismo presupuesto de memoria en un M1 Max de 64 GB:

| Secuencia de peticiones | Primera, fija / compartida | Dos siguientes, fija / compartida |
|---|---:|---:|
| Ordenacion | 14,99 / 21,49 s | 8,74 / 2,83 s |
| Registro de incidentes | 21,17 / 19,89 s | 9,36 / 1,56 s |

Ambos builds usan solapamiento y reduccion fusionada. La compilacion de Metal puede dominar el arranque y la primera compilacion puede tardar varios segundos.

## Requisitos de hardware

- Memoria: el paquete completo ocupa unos 110,7 GB en disco (47,3 GB del repositorio mas 63,4 GB del segundo shard de AngelSlim), que debe permanecer en disco.
- Hardware de referencia: Apple M1 Max con 64 GB de memoria unificada; el autor no garantiza funcionamiento en otros equipos.
- Caché de expertos: hasta 18 GiB adicionales de bancos de expertos, redondeados a la memoria disponible al arrancar; el worker puede rechazar la admision.
- Contexto: 4.096 tokens por defecto en streaming; se puede solicitar la configuracion residente de 32.768 tokens con `DS4_M1_STREAM_LAYERS=0`, a costa de mas memoria para expertos residentes.
- Ajustes: `DS4_M1_EXPERT_CACHE_MIB=0` mantiene solo el banco de trabajo; `DS4_M1_STREAM_LAYERS=1` a `41` limita el streaming a las primeras capas enrutadas consecutivas.
- Despliegue: exclusivamente mediante el runner Metal del repositorio ds4-m1 en el commit `252ae1187596d3acd04024d89f8fbb0285dfbb35`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Concurrencia: se debe mantener un unico worker activo a la vez.
- GPU recomendadas, VRAM para tarjetas y throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-ds4-m1 (ivp5) | no disponible | 4.096 / 32.768 tokens | GGUF con runner Metal propio | tencent-hy-1.0 | Repo de Hugging Face, 0 descargas |
| tencent/Hy4-flash | no disponible | no disponible | no disponible | tencent-hy-1.0 | Modelo base oficial de Tencent |
| AngelSlim/Hy4-flash-GGUF | no disponible | no disponible | GGUF (IQ2_AH entre otros) | no disponible | GGUF de origen usado como segundo shard |

No se dispone de datos de rendimiento comparables entre estas variantes ni de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion experimental ("tester preview") sin garantia de paridad con la nube; el autor lo indica de forma explicita.
- El modelo puede repetir contenido, detenerse antes de tiempo o generar codigo inseguro; cualquier cambio debe inspeccionarse y probarse de forma aislada.
- Dependencia estricta de un runner y un commit concretos del repositorio; no funciona con herramientas de inferencia estandar.
- El segundo shard debe descargarse aparte y permanecer en disco; el paquete no es autocontenido.
- Contexto por defecto limitado a 4.096 tokens en modo streaming.
- Idiomas soportados y sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Licencia tencent-hy-1.0 con condiciones especificas (incluida la seccion 10); es necesario revisar LICENSE y NOTICE antes de cualquier uso comercial.
- El runner tiene sus propias licencias, distintas de las del modelo.
- Solo se ha validado en un M1 Max de 64 GB; otro hardware o peticiones pueden dar resultados distintos.
- La comparacion de resultados de tests no ejecuta los tests ni arranca el worker; es una comprobacion de coincidencia, no una validacion funcional.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ivp5/Hy4-flash-ds4-m1
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- GGUF de origen: https://huggingface.co/AngelSlim/Hy4-flash-GGUF
- Segundo shard concreto: https://huggingface.co/AngelSlim/Hy4-flash-GGUF/blob/c50d4dd30be42f2b91138e5731de0e2f32ad56b2/Hy4-flash-IQ2_AH-00002-of-00002.gguf
- Repositorio del runner: https://github.com/ivp5/ds4-m1
- Instrucciones de compilacion para Mac: https://github.com/ivp5/ds4-m1/blob/252ae1187596d3acd04024d89f8fbb0285dfbb35/HY4.md
- Fichero release.json: https://huggingface.co/ivp5/Hy4-flash-ds4-m1/blob/main/release.json
- Aviso legal del modelo: https://huggingface.co/ivp5/Hy4-flash-ds4-m1/blob/main/NOTICE
- Licencia Tencent Hy: https://huggingface.co/ivp5/Hy4-flash-ds4-m1/blob/main/LICENSE
