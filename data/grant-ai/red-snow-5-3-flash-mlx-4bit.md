# grant-ai/RED-SNOW-5.3-FLASH-MLX-4bit

## Resumen

RED-SNOW-5.3-FLASH-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo RED-SNOW-5.3-FLASH-BF16, un fine-tune de seguridad ofensiva construido por Blackfrost-AI sobre la familia GLM-5.3-Flash de zai-org. El modelo esta pensado para ejecutarse en Apple Silicon y esta afinado para contextos agenticos largos en modo de razonamiento maximo. Su proposito declarado es el trabajo de seguridad ofensiva autorizado, con una persona de operador ofensivo y una reduccion deliberada de rechazos falsos en temas de seguridad.

Tecnicamente es un transformer denso de 45 bloques de decoder mas un bloque MTP (multi-token prediction), con 321.323 millones de parametros totales y una ventana de contexto configurada de 262.144 tokens, validada en servicio hasta 40.960. La build emplea precision mixta oQ4e y destilacion capa por capa (DWQ) contra los pesos BF16 originales, lo que reduce la divergencia respecto a BF16 un 53% frente a una conversion uniforme de 4 bits estandar. Incluye torre de vision y cabecera MTP redestilada.

La relevancia de esta ficha radica en dos factores: por un lado, es un ejemplo poco comun de cuantizacion de muy alta calidad documentada con metricas de fidelidad (KL, acuerdo de token superior, perplejidad) y con una puerta de calidad estricta que el propio autor declara como fallida en un conjunto de seguridad; por otro, su tamano de descarga (~173 GiB en 33 shards) la situa en el terreno de estaciones de trabajo de gama muy alta, no de portatiles convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia `glm5_next`), 45 bloques de decoder + 1 bloque MTP, con torre de vision |
| Parametros totales | 321.323.031.390 (321,3 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion proporcionada) |
| Longitud de contexto | 262.144 configurados; validado en servicio hasta 40.960 |
| Tipos de cuantizacion | 4 bits, precision mixta oQ4e + DWQ capa por capa; formato MLX |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 33 shards, ~173 GiB de descarga (185,9 GB), 3.057 tensores |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia GLM-5.3-Flash (`glm5_next`) y consta de 45 bloques de decoder mas un bloque de prediccion multi-token (MTP), con una torre de vision integrada que habilita la modalidad image-text-to-text. La cadena de linaje es: zai-org/GLM-5.3-Flash-BF16, despues el fine-tune de seguridad ofensiva Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16, y finalmente esta build cuantizada. La model card no detalla la composicion del dataset de preentrenamiento del modelo original ni el volumen de tokens utilizados, ni confirma si hubo RLHF o DPO; esa informacion no esta disponible.

La innovacion tecnica de esta release es el proceso de cuantizacion: se aplica primero precision mixta oQ4e y despues destilacion DWQ (weight distillation) capa por capa contra los pesos BF16 completos, sobre datos de contexto largo emparejados con la carga de trabajo real. Segun el autor, esto reduce el KL por token de 0,0608 a 0,0284 y eleva el acuerdo con el token superior de BF16 del 90,39% al 93,75%, a costa de aproximadamente un 9% de velocidad de decodificacion. La cabecera MTP fue redestilada y produce 2,25 tokens borrador por paso frente a 1,99 de la cabecera original (+12,7%). La build requiere TensorFold 0.6.5 (texto + MTP) u oMLX (texto + vision + MTP); el motor nativo de TensorFold 1.0 no lee builds de precision mixta.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens configurados).
- Razonamiento en modo de pensamiento maximo ("max thinking"), orientado a tareas agenticas prolongadas.
- Generacion de codigo y trabajo sobre conversaciones de agentes de programacion reales.
- Capacidades de vision mediante torre de vision incluida y funcional (modalidad image-text-to-text).
- Prediccion multi-token (MTP) para decodificacion especulativa acelerada.
- Contenido especializado en seguridad ofensiva y defensiva: red team, analisis de vulnerabilidades, generacion de comandos y codigo de seguridad.
- Reduccion deliberada de rechazos falsos en temas de seguridad (modelo abliterated).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Red teaming autorizado: el modelo puede generar hipotesis de ataque, comandos y codigo de explotacion en entornos de laboratorio aislados, gracias a su persona de operador ofensivo y a la reduccion de rechazos falsos en temas de seguridad.
- Analisis de documentacion de seguridad: con contextos de hasta 40.960 tokens validados en servicio, puede procesar manuales, informes y politicas locales para responder preguntas defensivas; conviene tener en cuenta la regresion medida en el conjunto de evaluacion de seguridad defensiva.
- Agentes de codigo de larga duracion: sus 262.144 tokens de contexto configurados y el modo de pensamiento maximo permiten mantener conversaciones agenticas de decenas de miles de tokens, como las 15 conversaciones reales de agente de programacion usadas en su evaluacion.
- Asistencia en auditorias de configuracion: puede revisar ficheros de configuracion y documentacion extensos y proponer cambios, ejecutandose siempre en un entorno aislado y con aprobacion humana externa.
- Prototipado local en Apple Silicon: con TensorFold u oMLX sobre un Mac Studio de memoria unificada alta, permite desplegar un modelo de 321 mil millones de parametros sin GPU dedicada, a 48,2 tok/s en decodificacion en caliente con contexto agentico de ~23k.
- Investigacion sobre cuantizacion: la build sirve como caso de estudio reproducible de DWQ y precision mixta, con metricas de KL, acuerdo y perplejidad publicadas frente a una conversion uniforme de 4 bits.
- Generacion de material formativo en ciberseguridad: puede redactar escenarios, ejercicios y explicaciones tecnicas para formacion interna, revisando siempre las salidas por riesgo de fabricacion.

## Benchmarks y rendimiento

| Metrica | Esta release | 4 bits uniforme (RTN g64) | BF16 |
|---|---|---|---|
| KL por token a BF16 (texto general, 32k tokens reservados) | 0,0284 | 0,0608 | — |
| KL p99 | 0,359 | 0,593 | — |
| Acuerdo con el token superior de BF16 | 93,75% | 90,39% | — |
| Perplejidad (NLL) en texto reservado | 1,4239 | 1,4468 | 1,4206 |
| KL por token de respuesta en contexto agentico largo | 0,0128 | no disponible | — |
| Decodificacion en caliente, prompt agentico ~23k, temp 1, max thinking, TensorFold | 48,2 tok/s | 53,3 tok/s | — |
| Decodificacion de respuesta corta (thinking off, 64 tokens) | 71,8 tok/s codigo greedy; 44,8 chat; 56,0 / 46,5 con muestreo | — | — |
| Tokens borrador MTP por paso | 2,25 | — | 1,99 (cabecera original) |

Desglose del KL de respuesta por longitud de contexto en la carga agentica: 0-4k 0,0084; 4-8k 0,0120; 8-16k 0,0156; 16k+ 0,0119. En el conjunto de evaluacion de seguridad defensiva, el KL de respuesta es 0,01360 frente a 0,01330 de la misma build antes de DWQ, un cambio emparejado de +0,00030 (IC 95%: +0,00006 a +0,00048), concentrado en la banda de 8-16k. El veredicto de la puerta estricta de fidelidad es `FAIL` segun la regla del autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa ~173 GiB de descarga en 33 shards; se necesita un equipo con al menos esa cantidad de memoria disponible, mas margen para el contexto y el runtime. Las mediciones se hicieron en un Mac Studio M3 Ultra de 256 GB.
- GPU recomendadas: Apple Silicon de gama muy alta (M3 Ultra con 256 GB de memoria unificada es la referencia medida). No hay datos de despliegue en A100, H100 ni RTX 4090 en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; por tamano, no es viable en tarjetas consumer convencionales de 24 GB ni en configuraciones multi-GPU estandar sin datos adicionales.
- Opciones de despliegue: TensorFold 0.6.5 (texto + MTP) y oMLX (texto + vision + MTP). El motor nativo de TensorFold 1.0 no lee builds de precision mixta. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: 48,2 tok/s en decodificacion en caliente con prompt agentico de ~23k y max thinking; 71,8 tok/s en codigo greedy con respuestas de 64 tokens; 44,8 tok/s en chat; 56,0 y 46,5 tok/s con muestreo. La build uniforme de 4 bits decodifica aproximadamente un 9% mas rapido porque mueve menos bytes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| RED-SNOW-5.3-FLASH-MLX-4bit (esta release) | 321,3 mil millones | 262.144 configurados; 40.960 validados | MLX 4 bits oQ4e + DWQ / MIT | KL 0,0284 a BF16; 48,2 tok/s en caliente |
| RED-SNOW-5.3-FLASH-BF16 (modelo base) | 321,3 mil millones | no disponible | BF16 / MIT | Referencia de fidelidad; sin cuantizar |
| Conversion uniforme 4 bits (RTN g64) del mismo modelo | 321,3 mil millones | no disponible | 4 bits uniforme | KL 0,0608; 53,3 tok/s; 185,9 GB |
| GLM-5.3-Flash-BF16 (origen) | no disponible | no disponible | BF16 | Modelo original de zai-org, sin fine-tune de seguridad |

No se dispone de datos de benchmarks estandar que permitan comparar rendimiento de tareas con modelos de otros autores; la comparativa se limita a las variantes del mismo linaje documentadas en la model card.

## Limitaciones y advertencias

- El autor declara explicitamente que la puerta estricta de fidelidad es `FAIL`: la build mejora la fidelidad generica, empata en la agentica y empeora de forma medible en el conjunto de seguridad defensiva (+0,00030 de KL, IC 95% por encima de cero).
- El modelo es un fine-tune abliterated con persona de operador ofensivo; reduce rechazos en temas de seguridad por diseno y no constituye un control de seguridad, un servicio de autorizacion, un sandbox ni un motor de politicas.
- Riesgo de alucinacion y de fabricacion de hallazgos, codigo y comandos: la model card advierte que las salidas pueden ser erroneas o inventadas y deben revisarse y ejecutarse solo en entornos aislados y autorizados.
- Uso prohibido para cualquier actividad ilegal en cualquier jurisdiccion, incluido acceso sin permiso, despliegue de malware, robo de credenciales o datos y perturbacion de servicios.
- La autorizacion, el alcance, las credenciales, el acceso a red y la aprobacion humana deben imponerse fuera del modelo.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Restricciones de licencia: licencia MIT, lo que permite uso comercial segun los terminos de dicha licencia, pero los terminos de uso previsto del modelo base se heredan.
- Requiere runtimes especificos (TensorFold 0.6.5 u oMLX); TensorFold 1.0 no es compatible con builds de precision mixta.
- El tamano (~173 GiB) limita el despliegue a equipos con memoria unificada o VRAM muy alta; no hay datos de latencia en GPU dedicada.
- Sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grant-ai/RED-SNOW-5.3-FLASH-MLX-4bit
- Modelo base (fine-tune de seguridad ofensiva): https://huggingface.co/Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16
- Modelo original de la familia: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Runtime TensorFold: https://github.com/ashhart/TensorFold
- Licencia: https://huggingface.co/grant-ai/RED-SNOW-5.3-FLASH-MLX-4bit/blob/main/LICENSE
