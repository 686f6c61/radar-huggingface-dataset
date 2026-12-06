# BlackwellBoy/Qwen4-35B-A3B-BE-Spark

## Resumen

Qwen4-35B-A3B-BE-Spark es una cuantizacion empaquetada del modelo Qwen4-35B-A3B-BE, una variante "uncensored" (sin alineamiento de rechazo) del Qwen4-35B-A3B original de Qwen, adaptada por BlackwellBoy para ejecutarse en una unica NVIDIA DGX Spark (GB10) mediante el motor de inferencia Basalt. El modelo base emplea una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, combinando capas DeltaNet (atencion lineal) con capas de atencion completa. Esta version concreta distribuye los pesos en un unico fichero `.basalt` de 45,9 GB con cuantizacion mixta (expertos enrutados NVFP4, expertos compartidos Q6_K, capas DeltaNet GPTQ Q4_K y capas de atencion completa GPTQ Q5_K).

La relevancia de esta ficha radica en que demuestra un pipeline de despliegue de un MoE de 35B en hardware de consumo profesional (128 GB de memoria unificada en un DGX Spark), con decodificacion especulativa integrada (DFlash2) y un rendimiento medido de 169-176 tok/s en codigo y 101-107 tok/s en prosa para un unico usuario. Incorpora ademas un modo de razonamiento ("thinking") que puede activarse o desactivarse.

Es importante senalar que "Blackwell Edition" es una denominacion propia del autor y no un lanzamiento oficial de NVIDIA ni de Qwen. El modelo es texto unicamente (vision desactivada en las pruebas del autor) y esta pensado para servir una sola conversacion de forma rapida; para multiples usuarios concurrentes el propio autor recomienda vLLM o Hibana con los pesos NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas DeltaNet (atencion lineal) + 10 capas de atencion completa |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | 262.144 tokens (max-context configurado en el servidor) |
| Tipos de cuantizacion | Mixta: expertos enrutados NVFP4, expertos compartidos Q6_K, DeltaNet GPTQ Q4_K, atencion completa GPTQ Q5_K; KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico empaquetado para el motor Basalt) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE hibrido que alterna 30 capas DeltaNet (un mecanismo de atencion lineal con estado recurrente) con 10 capas de atencion completa, lo que reduce el coste computacional y de memoria del contexto largo manteniendo capacidad de atencion global. Los parametros se reparten en expertos enrutados (top-k por token) y expertos compartidos siempre activos, de modo que solo ~3B parametros se activan por token pese a los 35B totales.

El proceso de construccion de esta version consta de cuatro etapas documentadas por el autor: (1) "uncensoring" mediante Heretic 2.1.0 con ARA, trial s6t149, que elimina el comportamiento de rechazo del modelo original; (2) cuantizacion de los expertos enrutados a NVFP4 con NVIDIA Model Optimizer, calibrada con datos propios; (3) cuantizacion GPTQ de las capas densas sobre las rejillas Q4_K/Q5_K usando estadisticas de las propias generaciones del modelo; y (4) integracion de un drafter de bloques DFlash2 de RadixArk empaquetado dentro del fichero para decodificacion especulativa. El calibrado con las respuestas del propio modelo es una decision tecnica destacable: el autor reporta KL 0.073 y 90,0% de coincidencia en el token top-1 frente a su referencia BF16, frente a KL 0.102 / 87,4% de un Q4_K convencional.

## Capacidades

- Generacion de texto en modo conversacional y en modo "thinking" (razonamiento explicito) activable o desactivable.
- Razonamiento matematico: el autor reporta 195/200 en GSM8K con thinking activado y decodificacion greedy.
- Razonamiento de conocimiento general: 161/200 en una muestra de 200 items de MMLU-Pro con thinking desactivado.
- Generacion de codigo: es el dominio donde el drafter especulativo rinde mejor (176 tok/s frente a 101 tok/s en prosa).
- Contexto largo: ventana configurada de 262.144 tokens, adecuada para documentos extensos y conversaciones multi-turno largas.
- Capacidad de vision: el modelo base la contempla, pero en esta build el autor la desactiva explicitamente (`"vision": "off"`) y no la prueba.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modo thinking es el unico indicio de razonamiento extendido.
- Multilingue: no disponible (no se declaran idiomas soportados).

## Casos de uso

- **Asistencia de programacion en local**: con 169-176 tok/s en generacion de codigo y contexto de 262k tokens, el modelo puede mantener sesiones de refactorizacion sobre repositorios grandes en una sola maquina DGX Spark, sin depender de la nube.
- **Analisis de documentos extensos**: la ventana de 262.144 tokens permite cargar informes, expedientes o bases de codigo completas y hacer preguntas sobre ellos en una unica pasada.
- **Razonamiento matematico y verificacion**: el rendimiento en GSM8K (195/200) lo hace util para tutoria, generacion de problemas resueltos y comprobacion de calculos paso a paso con thinking activado.
- **Prototipado de agentes sin restricciones de contenido**: al ser una variante "uncensored", encaja en entornos de investigacion sobre seguridad, red teaming y evaluacion de comportamientos donde el modelo base rechazaria peticiones.
- **Despliegue en hardware de borde o laboratorio**: un unico DGX Spark (128 GB de memoria unificada) sirve el modelo completo, lo que facilita escenarios con requisitos de privacidad o sin conectividad.
- **Generacion de contenido tecnico y prosa**: con 101-107 tok/s en prosa y calidad cercana a BF16 (KL 0.073), es viable para redaccion asistida y resumenes de documentacion tecnica.
- **Investigacion sobre cuantizacion**: el fichero y la receta publicada sirven como referencia reproducible para estudiar el impacto de NVFP4 + GPTQ mixto en un MoE hibrido.

## Benchmarks y rendimiento

Datos publicados por el autor para el fichero recomendado (`Qwen4-35B-A3B-BE-Spark-GPTQ-Q4K-QSA5-DFlash2.basalt`):

| Metrica | Valor |
|---|---|
| Velocidad, un usuario, codigo | 169-176 tok/s |
| Velocidad, un usuario, prosa | 101-107 tok/s |
| Velocidad, un usuario, chat | 115 tok/s |
| KL vs BF16 propio (wikitext-2, 32 chunks de 512 tokens, 8.160 posiciones) | 0,073 |
| Coincidencia token top-1 vs BF16 | 90,0% |
| GSM8K (thinking on, greedy) | 195/200 |
| MMLU-Pro (muestra de 200 items, greedy, thinking off) | 161/200 |

Condiciones de medida: una DGX Spark, un usuario, thinking desactivado salvo en GSM8K, respuestas de 400 tokens, prompt distinto en cada peticion (held-out, sin cache). La referencia BF16 se obtuvo con llama.cpp en CPU y la prueba con Basalt en la Spark con KV int8, por lo que el KL incluye redondeo entre motores. Comparativa interna del autor: un Q4_K convencional da KL 0,102 / 87,4% de coincidencia y es aproximadamente un 5% mas rapido.

## Requisitos de hardware

- **VRAM / memoria**: el fichero pesa 45,9 GB; el autor advierte que con `max-running` sin limitar Basalt dimensiona un pool de KV para 64 conversaciones a contexto completo (~195 GiB), mas que los 128 GB de la DGX Spark. Con `max-running: 8` y KV int8 cabe en los 128 GB de memoria unificada del GB10.
- **GPU recomendadas**: NVIDIA DGX Spark (GB10) es el objetivo de diseno. No se documenta soporte para otras GPU en esta build.
- **GPU de consumo**: no se indica compatibilidad con RTX 4090 u otras consumer; el formato `.basalt` y los kernels GB10 son especificos de la receta.
- **Despliegue**: motor Basalt (MIT) compilado con los parches 1-10 de la receta; el autor menciona vLLM o Hibana con los pesos NVFP4 como alternativa para multiples usuarios.
- **Latencia / throughput**: 169-176 tok/s en codigo, 101-107 tok/s en prosa, 115 tok/s en chat para un unico usuario; sin datos de throughput agregado multi-usuario.
- **Ajuste de host**: el autor recomienda `sudo sysctl -w vm.compaction_proactiveness=0` (reversible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BE-Spark (esta ficha) | 35B totales / 3B activos | 262.144 | `.basalt` mixto (NVFP4 + GPTQ) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-BE (base del autor) | 35B totales / 3B activos | no disponible | pesos sin cuantizar (BF16 de referencia) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (original de Qwen) | 35B totales / 3B activos | no disponible | safetensors | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- **Contenido sin filtro**: la variante ha sido "uncensored" con Heretic; puede generar contenido que el modelo original rechazaria. La responsabilidad de uso recae en el operador.
- **Alucinacion**: no se documentan evaluaciones de factualidad; como todo LLM, puede inventar datos, especialmente con thinking desactivado.
- **Solo texto**: la vision esta desactivada en esta build y no fue probada por el autor.
- **Un unico usuario**: Basalt esta disenado para servir una conversacion rapida; para concurrencia multi-usuario el autor remite a vLLM o Hibana.
- **Riesgo de OOM**: sin `max-running: 8`, el pool de KV a contexto completo (~195 GiB) excede los 128 GB del Spark.
- **Dependencia de parches**: requiere compilar Basalt con los parches 1-10 de la receta; no es un fichero portable a otros motores sin conversion.
- **Idiomas**: no se declaran idiomas soportados; el comportamiento multilingue no esta verificado.
- **Licencia**: Apache-2.0 permite uso comercial, pero el autor no ofrece garantias y la denominacion "Blackwell Edition" no implica respaldo de NVIDIA ni de Qwen.
- **Fecha del modelo**: el repositorio figura creado el 2026-12-06; verificar vigencia y estado del proyecto Basalt antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-Spark
- Modelo base (BlackwellBoy/Qwen4-35B-A3B-BE): https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE
- Receta de construccion y servicio: https://github.com/Blackwellboy/qwen4-be-spark
- Motor Basalt: https://github.com/jesdga95/basalt
- Heretic (uncensoring): https://github.com/p-e-w/heretic
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Qwen en Hugging Face: https://huggingface.co/Qwen
