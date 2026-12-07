# mradermacher/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct-GGUF

## Resumen

Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct es un modelo de lenguaje de tipo Mixture of Experts (MoE) especializado en generacion de codigo y ciberseguridad, desarrollado por MubitLabs. Este repositorio concreto, publicado por mradermacher, contiene las cuantizaciones estaticas en formato GGUF del modelo original, lo que permite su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo parte de una base Qwen4 de 35B de parametros totales con aproximadamente 3B activos por token (de ahi el sufijo A3B), sometida a un proceso de reduccion de expertos conocido como REAP al 50 por ciento, que recorta el numero de expertos del MoE a la mitad. El resultado es un modelo de 39.401.452.672 parametros totales en safetensors que conserva la capacidad de razonamiento y generacion de codigo, pero con un coste de inferencia reducido respecto al modelo original.

La relevancia de esta ficha radica en que combina tres factores poco habituales: una arquitectura MoE eficiente, un enfoque de dominio especifico en seguridad del codigo y una licencia Apache 2.0 permisiva. El repositorio GGUF incluye cuantizaciones desde Q2_K hasta Q8_0, ademas de los ficheros mmproj para capacidades multimodales, lo que lo hace accesible tanto en GPU de consumo como en servidores de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, derivada de Qwen4 con reduccion REAP al 50 por ciento |
| Parametros totales | 39.401.452.672 |
| Parametros activos | aproximadamente 3B (indicado por el sufijo A3B); no disponible el dato exacto tras REAP |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con atencion de tipo transformer, construida sobre la familia Qwen4. La variante A3B indica que, de los aproximadamente 35B de parametros del modelo original, solo unos 3B se activan por token durante la inferencia, lo que reduce el coste computacional manteniendo una capacidad de representacion elevada. Sobre esta base se aplico la tecnica REAP (Reduction of Experts via Activation Pruning u operacion equivalente), que reduce el numero de expertos en un 50 por ciento, dando lugar a un modelo mas compacto en terminos de parametros totales sin degradar drasticamente el rendimiento.

La especializacion en codigo y ciberseguridad (CodeSec) sugiere un ajuste fino supervisado sobre datasets de codigo y seguridad, aunque la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta si el proceso REAP se acompano de una fase de recuperacion o destilacion posterior. El repositorio incluye ficheros mmproj, lo que indica que el modelo base conserva capacidades multimodales (vision) heredadas de Qwen4, aunque no se especifica el alcance de dichas capacidades tras el proceso de reduccion.

## Capacidades

- Generacion de texto y razonamiento general en ingles.
- Generacion y comprension de codigo en multiples lenguajes de programacion, con especial enfasis en seguridad del codigo.
- Deteccion y analisis de vulnerabilidades, patrones inseguros y malas practicas de seguridad, derivado del ajuste CodeSec.
- Capacidades multimodales (vision) segun los ficheros mmproj incluidos, aunque no se detalla su alcance.
- Soporte de conversacion multi-turno (tag conversational en el repositorio).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de codigo automatizada en pipelines de CI/CD: el modelo puede analizar pull requests y senalar patrones inseguros o vulnerabilidades antes del merge, aprovechando su especializacion CodeSec y su licencia permisiva para integrarse en herramientas internas.
- Asistente de desarrollo en el IDE: con cuantizaciones Q4_K_S o Q5_K_M de 25 a 30 GB, puede desplegarse en estaciones de trabajo con GPU de 24 a 48 GB para autocompletado y explicacion de codigo con contexto de repositorio.
- Analisis de seguridad de dependencias y fragmentos de codigo: el modelo puede clasificar si un snippet introduce riesgos (inyeccion SQL, desbordamientos, uso inseguro de criptografia) y proponer una version corregida.
- Generacion de pruebas unitarias y casos de fuzzing: a partir de una funcion, el modelo puede producir tests que cubran entradas maliciosas o limites, util en equipos de QA y seguridad.
- Formacion y concienciacion en seguridad: el modelo puede explicar vulnerabilidades concretas y generar ejemplos didacticos de codigo vulnerable frente a codigo seguro para cursos internos.
- Despliegue en entornos con hardware modesto: gracias a las cuantizaciones GGUF (desde Q2_K de 19,5 GB) y a la arquitectura MoE con 3B activos, es viable ejecutarlo en una sola GPU de consumo de 24 GB con llama.cpp u Ollama, algo inviable con modelos densos de 35B.
- Procesamiento de documentacion tecnica con imagenes: los ficheros mmproj permiten incorporar diagramas de arquitectura o capturas de errores en el analisis, si el caso de uso requiere vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,5 GB para Q2_K, 25,6 GB para Q4_K_S, 42,3 GB para Q8_0, y alrededor de 70 GB para la version f16. Los ficheros mmproj anaden 0,7 a 1,0 GB si se usa vision.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_S con offload parcial o Q2_K completo; A100 40 GB o 80 GB para Q5_K_M y Q8_0; H100 para despliegues de alta concurrencia con f16 o Q8_0.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q2_K o Q4_K_S, y en GPUs de 16 GB solo con cuantizaciones muy agresivas y offload a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; para el modelo base en safetensors, vLLM o TGI con soporte MoE.
- Latencia y throughput estimados: no disponibles. La arquitectura MoE con aproximadamente 3B activos deberia ofrecer un throughput notablemente superior al de un modelo denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct | 39,4B | ~3B | no disponible | Apache 2.0 | GGUF, safetensors |
| Qwen4-35B-A3B (base) | ~35B | ~3B | no disponible | segun Qwen4 | safetensors |
| Modelos densos de ~30-35B (p. ej. familia Qwen de 32B) | ~32B | 32B | no disponible | variable | safetensors, GGUF |

La ventaja principal frente al Qwen4 base es la reduccion de expertos, que disminuye el tamano total y el coste de memoria, a cambio de una posible perdida de calidad que no se cuantifica en la informacion disponible. Frente a modelos densos de 32B, la arquitectura MoE con 3B activos ofrece un coste de inferencia mucho menor por token, aunque requiere mas VRAM total para alojar todos los expertos. No se dispone de datos de benchmarks que permitan comparar calidad de forma objetiva.

## Limitaciones y advertencias

- Solo se declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- La reduccion REAP al 50 por ciento puede degradar capacidades respecto al modelo original; no se aportan evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en afirmaciones sobre vulnerabilidades o APIs concretas; conviene verificar el codigo generado.
- La especializacion en ciberseguridad no garantiza deteccion completa de vulnerabilidades; debe usarse como apoyo, no como sustituto de auditorias profesionales.
- No se documentan sesgos conocidos, pero al entrenarse principalmente en ingles puede reproducir sesgos de los corpus de codigo y seguridad de los que proviene.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener terminos adicionales que conviene revisar antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento real.
- No se dispone de informacion sobre la longitud de contexto, lo que impide planificar casos de uso con documentos largos.
- Las cuantizaciones Q2_K y Q3 sacrifican calidad de forma notable; para produccion se recomienda Q4_K_S o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct-GGUF
- Modelo base: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
