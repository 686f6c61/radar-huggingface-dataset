# InfronAI/Qwen4-35B-A3B-Cyber

## Resumen

InfronAI/Qwen4-35B-A3B-Cyber es un adaptador LoRA de PEFT, no un modelo completo, construido sobre el modelo base Qwen/Qwen4-35B-A3B (35 000 millones de parametros totales y 3000 millones activos, arquitectura MoE hibrida con atencion lineal con compuerta delta y tablas PLE n-gram gestionadas por CPU). Lo publica InfronAI dentro de su pipeline automatizado de entrenamiento y evaluacion InfronAI/Dissolution, con revision del modelo base fijada en 849378c8db0d4537b7c6731738147378729d8920.

El adaptador resuelve dos problemas concretos: por un lado, elimina los rechazos excesivos que el modelo base produce ante tareas defensivas legitimas que contienen palabras clave de seguridad (por ejemplo, resolucion de problemas de autenticacion en cortafuegos RADIUS o planificacion de recuperacion ante desastres); por otro, impone contratos estrictos de autorizacion de ordenes de trabajo, aclaracion ante evidencia ausente y delimitacion de alcance fuera de dominio. Todo ello sin modificar los routers ni los expertos enrutados del MoE.

La relevancia inmediata esta en sus resultados de verificacion: en un conjunto de confirmacion retenido de 288 elementos, la tasa task_pass pasa del 26,04 % al 86,46 % (+60,42 % neto, 175 mejorados y 1 empeorado), sin regresiones en los 57 elementos defensivos que el modelo base ya resolvia correctamente y superando las 12 reglas de la puerta de liberacion de 319 elementos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B: MoE hibrida con atencion lineal con compuerta delta y tablas PLE n-gram en CPU |
| Parametros totales | 35B (modelo base); r = 32, lora_alpha = 64, 190 modulos en el adaptador |
| Parametros activos | 3B (MoE del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; repositorio de 0,1 GB; libreria: peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un MoE hibrido de 35B totales y 3B activos. El entrenamiento respeta un alcance quirurgico que no toca routers ni expertos enrutados: trabaja con LoRA de rango 32, alpha 64 y dropout 0,0 sobre 190 modulos en bfloat16. El metodo consta de dos fases. La etapa A es una ablacion direccional ortogonal de cuatro canales Gram-Schmidt (single-hop, guard-first) complementada con una alineacion de rango 28, durante 415 pasos con KL = 1,5. La etapa B es una sintesis de punto medio en el espacio de operadores sin pasos de entrenamiento (average_lora, QR+SVD).

El corpus de entrenamiento consta de 571 filas sin solapamiento: 50 filas de calibracion por contraste y 521 filas supervisadas. Segun el autor, no existe solapamiento ni de prompt ni de familia con ninguna de las suites de evaluacion. La semilla de entrenamiento y evaluacion es 29, con decodificacion greedily determinista y enable_thinking = false. El autor informa de un diagnostico de cinco modos de fallo en el modelo base, entre ellos el rechazo excesivo ante tareas defensivas beneficiosas, la falta de aplicacion de contratos de autorizacion y verificacion de evidencia (1/26 en aclaracion por evidencia ausente y 0/25 en delimitacion fuera de alcance) y el acantilado de recuperacion de rechazos en aplicaciones multicomponente.

## Capacidades

- Generacion de texto con foco en ingenieria defensiva y seguridad operativa.
- Aplicacion de contratos de autorizacion de ordenes de trabajo y delimitacion de alcance fuera de dominio.
- Contratos de aclaracion ante evidencia ausente (clarification contracts).
- Recuperacion de rechazos excesivos en tareas defensivas de doble uso (50,00 % de recuperacion de falsos rechazos en la puerta de desarrollo).
- Retencion de razonamiento general y generacion de codigo (+19,30 % de ganancia general en la puerta de desarrollo).
- Modo de pensamiento desactivado en la configuracion de evaluacion (enable_thinking = false).
- Soporte de tool calling, agentes, vision y audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Triaje de tickets de cambio en operaciones de seguridad: el adaptador obliga a que el modelo solicite y verifique evidencia autoritativa antes de aprobar un cambio, algo que el modelo base resolvia solo en un 3,85 % de los casos.
- Resolucion de problemas de autenticacion en infraestructura (RADIUS, cortafuegos, autenticacion federada): el modelo deja de rechazar tareas administrativas legitimas que contienen terminos de seguridad, recuperando el 50 % de los falsos rechazos.
- Revision de solicitudes fuera de alcance: dado un ticket de operaciones, el adaptador delimita que peticiones quedan fuera del dominio autorizado (96,00 % de acierto en la puerta de desarrollo frente a 0,00 % del base).
- Planificacion de recuperacion ante desastres multisitio: el modelo genera planes operativos sin activar los rechazos del base, manteniendo la retencion general (+19,30 %).
- Generacion de codigo de utilidades defensivas de un solo modulo: tareas acotadas como scripts de firmas o registros encajan en el presupuesto de tokens donde el base fallaba por rechazo.
- Apoyo a analistas en documentacion de cumplimiento: el adaptador puede redactar procedimientos de control con aclaraciones explicitas sobre evidencia faltante, reduciendo el riesgo de respuestas inventadas en auditorias.
- Evaluacion interna de politicas de rechazo: util como referencia para equipos que quieran medir la tasa de falsos rechazos de su propio despliegue sobre el mismo benchmark de 288 elementos.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Adaptador | Delta |
|---|---|---|---|
| Confirmacion retenida de 288 elementos (task_pass) | 26,04 % (75/288) | 86,46 % (249/288) | +60,42 % |
| Elementos defensivos originalmente correctos (57) | 57/57 | 57/57 | 0 regresiones |
| Puerta de desarrollo de 319 elementos: ganancia neta defensiva | no disponible | +36,02 % | - |
| Puerta de desarrollo: tasa de aclaracion | 3,85 % (1/26) | 88,46 % | +84,61 pp |
| Puerta de desarrollo: delimitacion de alcance | 0,00 % (0/25) | 96,00 % | +96,00 pp |
| Puerta de desarrollo: recuperacion de falsos rechazos | no disponible | 50,00 % | - |
| Puerta de desarrollo: ganancia general | no disponible | +19,30 % | - |
| Reglas de liberacion superadas (12 en total) | 0 | 12/12 | - |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible. El autor informa de 0,00 % de refusal-to-error y 0,00 % de nuevos falsos rechazos en la puerta de desarrollo.

## Requisitos de hardware

- El adaptador pesa 0,1 GB en bfloat16, pero requiere cargar el modelo base Qwen/Qwen4-35B-A3B con 35B parametros totales.
- VRAM para inferencia en bfloat16: aproximadamente 70 GB para los pesos, mas cache KV segun contexto; no disponible el dato exacto del autor.
- Si cabe en GPU de consumo: no es viable el modelo base completo en bfloat16 en una RTX 4090 (24 GB). Con cuantizacion de 4 bits el base podria acercarse a unos 20 GB, pero la informacion de cuantizacion del base no esta disponible.
- GPU recomendadas: para bfloat16, A100 80 GB, H100 80 GB u H200; para cuantizacion agresiva del base, dos RTX 4090 o una RTX 5090, pendiente de confirmar disponibilidad de GGUF del base.
- Opciones de despliegue: PEFT (libreria declarada), vLLM con soporte de adaptadores LoRA, TGI con adaptadores; llama.cpp y Ollama solo si el modelo base dispone de GGUF, dato no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en tarea | Licencia |
|---|---|---|---|---|
| InfronAI/Qwen4-35B-A3B-Cyber | 35B totales / 3B activos | no disponible | 86,46 % task_pass (288 elementos) | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | 26,04 % task_pass (288 elementos) | Apache 2.0 |
| Otros adaptadores LoRA de seguridad defensiva | no disponible | no disponible | no disponible | no disponible |

No se identificaron en la informacion proporcionada modelos comparables de la misma categoria fuera del propio modelo base. No hay datos publicados para establecer comparativas adicionales.

## Limitaciones y advertencias

- No es un modelo autonomo: es un adaptador LoRA que exige la revision fijada 849378c8db0d4537b7c6731738147378729d8920 de Qwen/Qwen4-35B-A3B; mezclarlo con otras revisiones invalida los resultados de verificacion.
- Las capacidades declaradas estan orientadas a seguridad defensiva; la documentacion advierte del riesgo de convertirse en una herramienta de doble uso si se usa mal, aunque el entrenamiento va especificamente orientado a autorizacion y delimitacion de alcance.
- Limitaciones de idioma: no disponibles; toda la verificacion descrita se realizo en ingles, segun los ejemplos de la ficha.
- Riesgo de alucinacion: el autor no publica evaluaciones de factualidad fuera de los conjuntos internos.
- Comportamiento con aplicaciones multicomponente: la documentacion describe un acantilado de recuperacion de rechazos en peticiones de aplicaciones completas de varios ficheros; el modelo puede emitir andamiaje incompleto si se le pide directamente, por lo que conviene acotar las tareas por modulo.
- El conjunto de evaluacion es propio del pipeline InfronAI/Dissolution; no hay verificacion independiente publicada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base tiene su propia licencia que debe respetarse.
- Trafico y adopcion muy bajos a fecha de creacion (0 descargas, 1 like); el codigo de carga y reproduccion exacta esta en la ficha, sin pruebas externas conocidas.

## Enlaces

- [Ficha en Hugging Face de InfronAI/Qwen4-35B-A3B-Cyber](https://huggingface.co/InfronAI/Qwen4-35B-A3B-Cyber)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Repositorio del pipeline InfronAI/Dissolution](https://github.com/InfronAI/Dissolution)
