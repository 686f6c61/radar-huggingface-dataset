# inferencerlabs/Ergo-MLX-Q3i

## Resumen

Ergo-MLX-Q3i es una cuantización dinámica en formato MLX del modelo Ergo, desarrollado originalmente por Amazon-FMR y redistribuido por inferencerlabs. Se trata de un build que comprime los pesos en BF16 del modelo base hasta una media de 3 bits por parámetro, manteniendo las capas sensibles en mayor precisión para preservar el rendimiento en tareas de código dentro de un presupuesto de memoria de 512 GiB. El resultado es un artefacto orientado a ejecución local en hardware Apple Silicon de gama alta, concretamente el M3 Ultra.

El modelo está etiquetado como text-generation y conversational, con soporte únicamente para inglés, y se distribuye en la librería MLX con pesos en safetensors. Incorpora un modo de razonamiento (thinking) que puede activarse o desactivarse, y la model card menciona un motor opcional denominado DSpark que acelera la decodificación en tareas de programación. El repositorio ocupa 524,3 GB, lo que refleja tanto el tamaño del modelo subyacente como la naturaleza de la cuantización mixta.

La relevancia de esta ficha radica en que permite ejecutar un modelo de gran escala en un único equipo de sobremesa con memoria unificada de 512 GiB, algo imposible con los pesos en BF16. No obstante, la información pública es muy limitada: no se detallan parámetros totales, longitud de contexto, composición del dataset ni resultados de benchmarks propios del modelo Ergo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Amazon-FMR/Ergo; transformer presumible, no confirmado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion dinamica mixta, media de ~3 bits por parametro (capas sensibles a mayor precision); variantes Q4, Q4i, Q5, Q6, Q8 y Base en la tabla de referencia |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo base Amazon-FMR/Ergo en la informacion proporcionada. La model card no describe si se trata de un transformer denso, un Mixture of Experts o una arquitectura hibrida, ni detalla el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion: se parte del modelo en BF16 y se aplica una cuantizacion dinamica mediante una version modificada de MLX, con un promedio de 3 bits por parametro y capas sensibles preservadas en mayor precision. La model card indica que las cifras de calidad de cuantizacion mostradas corresponden a la conversion de GLM 5.1, no a Ergo, por limitaciones de memoria y tiempo del sistema. La tabla compara variantes Q4, Q4i, Q5, Q6 y Q8 frente al modelo base en perplejidad, precision de tokens y divergencia perdida, siendo Q4i la que mejor equilibrio muestra (perplejidad 1,21, precision 97,70 %, divergencia 10,65 %). Se menciona tambien un motor opcional DSpark que acelera la inferencia en codigo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modo de razonamiento (thinking) activable y desactivable, segun las capturas de la model card.
- Generacion de codigo, con rendimiento destacado cuando se activa DSpark (17 tokens/s frente a 13 tokens/s en el benchmark de 500 tokens).
- Ejecucion local en Apple Silicon mediante MLX.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del modo thinking.
- No se documenta capacidad de vision, audio ni multimodalidad.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Asistencia de programacion en local: el modelo puede generar y completar codigo en un equipo M3 Ultra con 512 GiB de memoria unificada, sin depender de la nube ni de GPUs dedicadas, lo que encaja en entornos con requisitos estrictos de privacidad del codigo.
- Prototipado de agentes conversacionales en ingles: al soportar conversaciones multi-turno y un modo thinking, sirve para validar flujos de dialogo antes de desplegar en produccion, aunque no se documente tool calling.
- Investigacion sobre cuantizacion extrema: el artefacto es util para estudiar el impacto de una cuantizacion media de 3 bits con capas sensibles en mayor precision sobre la calidad del modelo, comparando las variantes Q4i, Q5, Q6 y Q8.
- Generacion de documentacion tecnica: tareas de redaccion y resumen en ingles donde la latencia no es critica y se prioriza mantener los datos en local.
- Experimentacion con decodificacion acelerada: permite medir el efecto de DSpark en throughput sobre hardware Apple, con cifras de referencia de 13 a 17 tokens/s en 500 tokens.
- Educacion y demos: ejecutar un modelo de gran escala en un solo equipo para demostraciones de razonamiento con thinking activado, utiles en docencia o charlas tecnicas.
- Evaluacion comparativa de formatos: servir como referencia MLX frente a otras cuantizaciones del mismo modelo base en estudios de rendimiento y perplejidad.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar del modelo Ergo (MMLU, HumanEval, GSM8K, etc.). Lo que si incluye son metricas de calidad de cuantizacion, aunque advierte que proceden de la conversion de GLM 5.1, no de Ergo:

| Cuantizacion (bpw) | Perplejidad | Precision de tokens | Divergencia perdida |
|---|---|---|---|
| Q4 | 1,35937 | 89,75 % | 28,98 % |
| Q4i | 1,21093 | 97,70 % | 10,65 % |
| Q5 | 1,24218 | 94,60 % | 17,55 % |
| Q6 | 1,21875 | 96,85 % | 16,03 % |
| Q8 | 1,21875 | 97,65 % | 9,92 % |
| Base | 1,20312 | 100,0 % | 0,000 % |

Rendimiento de inferencia declarado en M3 Ultra:

| Configuracion | Throughput | Memoria |
|---|---|---|
| 500 tokens | ~13 tokens/s | ~437 GiB |
| 500 tokens con DSpark (codigo) | ~17 tokens/s | ~439 GiB |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Memoria: la model card reporta un uso de ~437 GiB en inferencia normal y ~439 GiB con DSpark, dentro de un presupuesto de 512 GiB.
- Hardware validado: Apple M3 Ultra con memoria unificada de 512 GiB.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en GPUs de datacenter convencionales (A100 80 GB, H100 80 GB) en esta cuantizacion.
- Despliegue: libreria MLX (repositorio ml-explore/mlx) y la aplicacion Inferencer v2.5.8, con la que fue probado.
- Throughput estimado: ~13 tokens/s en generacion de 500 tokens; ~17 tokens/s en codigo con DSpark activado.
- No se dispone de datos de latencia para otras configuraciones de hardware.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria. El modelo base Amazon-FMR/Ergo no tiene parametros, contexto ni benchmarks publicados en la informacion proporcionada, y las unicas alternativas documentadas son las propias variantes de cuantizacion del mismo artefacto (Q4, Q4i, Q5, Q6, Q8 y Base), comparadas en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo-MLX-Q3i | no disponible | no disponible | no disponible | Hugging Face (inferencerlabs) |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta disponible, por lo que no puede confirmarse si se permite el uso comercial; es imprescindible verificar los terminos del modelo base Amazon-FMR/Ergo antes de cualquier despliegue productivo.
- Solo soporta ingles; no se declaran capacidades multilingues.
- La cuantizacion media de 3 bits puede degradar la calidad frente al modelo en BF16, especialmente en tareas distintas del codigo; las metricas de calidad publicadas no corresponden a Ergo, sino a GLM 5.1.
- No se documentan parametros, contexto ni datos de entrenamiento, lo que dificulta evaluar riesgos de sesgo y alucinacion.
- El requisito de ~437 GiB de memoria limita su uso a hardware Apple Silicon de gama muy alta; no es desplegable en GPUs convencionales.
- La model card incluye un descargo de responsabilidad del redistribuidor: no es el creador del modelo y no se hace responsable de inexactitudes o danos derivados de su uso.
- El rendimiento declarado (13-17 tokens/s) es bajo para cargas interactivas exigentes y corresponde a un unico benchmark de 500 tokens.
- No se documenta soporte de tool calling, function calling ni agentes, lo que restringe su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inferencerlabs/Ergo-MLX-Q3i
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Videos de demostracion: https://youtube.com/xcreate
- Aplicacion Inferencer: https://inferencer.com
- Repositorio MLX: https://github.com/ml-explore/mlx
