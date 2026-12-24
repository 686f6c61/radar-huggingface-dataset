# bitlifter/Qwen4-35B-A3B-Uncensored-RTX4080Super-Recipe

## Resumen
Esta ficha documenta una receta de despliegue, no un modelo nuevo: el repositorio `bitlifter/Qwen4-35B-A3B-Uncensored-RTX4080Super-Recipe` publica una configuracion probada y reproducible para servir los pesos GGUF `Qwen4-35B-A3B-Uncensored` (cuantizacion Q4_K_M) en una unica GPU RTX 4080 Super de 16 GB, empleando el motor de inferencia Strata (y su fork de JetBrains Hardware, version 0.1.77).

El modelo base es un Qwen4 de 35.000 millones de parametros totales con arquitectura Mixture-of-Experts (A3B implica unos 3.000 millones de parametros activos por token), afinado y "desbloqueado" por `OpenUncensored`, con una ventana de contexto declarada de 1M de tokens y entrada de vision segun la documentacion de la receta. La aportacion del repositorio es la configuracion concreta: un unico slot de 524.288 tokens (`--parallel 1`), cache de expertos de 6.144 MiB y decodificacion especulativa DFlash2 con spec 6.

Es relevante ahora porque demuestra que un MoE de 35B en Q4_K_M puede correr integramente en VRAM de consumo con decodificacion superior a 120 tok/s incluso a ~505K tokens de profundidad de contexto, algo que las publicaciones habituales de esta combinacion modelo/tarjeta no alcanzan. El repositorio de Hugging Face es solo un espejo del README: no contiene paquetes de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (derivada de Qwen4); detalles completos no disponibles |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | A3B, aproximadamente 3B por token |
| Longitud de contexto | 1M tokens nominales del modelo; 524.288 tokens en la configuracion de produccion (`--parallel 1`) |
| Tipos de cuantizacion | Q4_K_M (GGUF) para la receta |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repositorio espejo sin pesos: tamano 0.0 GB) |

## Arquitectura y entrenamiento
El modelo sigue la familia Qwen4 en variante MoE de 35B con ~3B activos, lo que reduce el coste por token en inferencia frente a un denso de igual tamano. La variante `Uncensored` procede de un fine-tune de `OpenUncensored` sobre los pesos base; no se proporcionan detalles del dataset, numero de tokens de entrenamiento, composicion del corpus ni si hubo RLHF o DPO. Tampoco se especifica si el modelo incorpora modos de razonamiento con etiquetas think o attention lineal.

La parte tecnica destacable documentada pertenece a la receta de despliegue: decodificacion especulativa DFlash2 (profundidad 6), cache de expertos de 6.144 MiB, un unico slot de contexto de 524.288 tokens y rechazo explicito de peticiones que exceden la ventana (HTTP 400) en lugar de truncar. El motor usado es el fork de JetBrains Hardware de Strata 0.1.77. Se documentan tambien variantes descartadas en GRAVEYARD.md y un proceso de adopcion de cambios con A/B en el mismo motor y pruebas de soak de 3 h 10 min.

## Capacidades
- Generacion de texto y conversacion multi-turno con contexto extendido (hasta 524.288 tokens por slot en la configuracion de produccion).
- Razonamiento y matematicas: GSM8K-200 con 195/200 (97,5%) en la bateria de calidad del 18 de diciembre de 2026.
- Generacion de codigo: HumanEval pass@1 0.8293 como linea base generacional para los pesos Q4_K_M.
- Entrada de vision: la receta indica soporte de vision y pruebas de "vision gates" en el A/B del fork.
- Recuperacion en contexto largo: pruebas de retrieval a profundidades de ~74K, ~250K y ~505K tokens, todas superadas en la configuracion final.
- Tareas estructuradas: bateria estructurada 16/16 con 2,06 s por tarea.
- No se documenta soporte de tool calling, function calling ni comportamiento de agentes multi-paso; el modelo se consume desde un gateway de agente local, pero no se explicita que el modelo emita llamadas a herramientas.

## Casos de uso
- Asistente conversacional local con contexto muy largo: con un slot de 524.288 tokens, cabe un historial extenso o un corpus de documentos completo, con decodificacion de 121,2 ± 4,4 tok/s a ~505K tokens de profundidad.
- Generacion de codigo en local: con HumanEval pass@1 de 0.8293 sobre Q4_K_M y 201 tok/s de decodificacion en chat, es viable usarlo como autocompletado o en un bucle de edicion interactiva en una sola GPU de 16 GB.
- Analisis de documentos extensos con recuperacion: las pruebas de retrieval a 74K, 250K y 505K tokens confirman que la configuracion no degrada la recuperacion a profundidad, adecuado para resumen y preguntas sobre expedientes o informes largos.
- Razonamiento matematico en tareas de evaluacion: GSM8K-200 con 195/200 en la puerta de calidad del fork; sirve para validar cuantizaciones y motores con una referencia medible.
- Backend de un agente local: el autor indica que el gateway de un agente local (Hermes) es el principal consumidor del endpoint; con TTFT de 0,09-0,14 s en caliente y 183 tok/s sostenidos medianos en carga creativa durante 4 horas.
- Servicio multiusuario de baja concurrencia en hardware de consumo: un unico slot de 512K con rechazo HTTP 400 fuera de ventana evita truncados silenciosos, encajando en estaciones de trabajo individuales o entornos de investigacion con una 4080 Super.
- Evaluacion de motores de inferencia: la receta sirve como banco de pruebas reproducible para comparar Strata, su fork y cuantizaciones alternativas usando las cifras de BENCH.md como linea base.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Decodificacion en chat solo | 201,0 tok/s | Bateria del 21 de diciembre de 2026 con cache 6144; control con cache 5120: 187,5 tok/s |
| Prefill en frio | 5.789 tok/s a 24,5K; 5.699 tok/s a 124,3K | TTFT 4,22 s y 21,7 s respectivamente |
| Decodificacion a ~74K de contexto | 163,1 ± 8,4 tok/s | Control 5120: 148,9 ± 7,5 tok/s |
| Decodificacion a ~128K de contexto | 156,9 ± 11,1 tok/s | A/B del 18 de diciembre, relleno por etapas |
| Decodificacion a ~505K de contexto | 121,2 ± 4,4 tok/s | Retrieval superado a profundidad; doble relleno 2× ~505K tambien; control 5120: 121,4 ± 9,2 tok/s |
| Bateria estructurada | 16/16 a 2,06 s/tarea | Control 5120: 15/16 a 2,21 s |
| GSM8K-40 | 38/40 | Control 5120: 39/40 (banda de ruido de una pregunta) |
| GSM8K-200 | 195/200 (97,5%) | Puerta de adopcion del fork, 18 de diciembre; forma retirada 196/200 en la misma ventana |
| Soak sostenido | 78/78 ciclos, retrieval todo aprueba | 3 h 10 min, dos flujos concurrentes con rellenos hasta ~503K; cero OOM |
| Contexto y VRAM | 524.288 tokens, un slot; 15.840 MiB planos en servicio | Pico = media en 2.264 muestras; margen de 536 MiB de 16.376 MiB |
| Lineas base de capacidad | GSM8K 0.868; HumanEval pass@1 0.8293 | 5 de diciembre de 2026, pesos Q4_K_M |
| Medidas en invitado (agente local) | 183 tok/s medianos (rango 158-193), 4 h, 17 rondas, 34 muestras | Incluye ~2% de sobrecoste de auto-medicion |
| Medidas en invitado, texto muy predecible | 497 tok/s medianos, pico 516 | Aceptacion especulativa dependiente de la carga; no es comparable directamente |
| TTFT en invitado | 0,09-0,14 s en caliente; 1,75 s en frio | La primera ronda en frio decodifico a 157,9 tok/s |
| Comprobacion de profundidad en invitado | 198,9 tok/s en superficial; 171,4 a 74K; 172,4 a 250K | Prompts de texto variado |

## Requisitos de hardware
- VRAM estimada: 15.840 MiB en servicio (pico igual a la media en el soak), con 536 MiB de margen sobre los 16.376 MiB disponibles en la RTX 4080 Super de 16 GB.
- GPU recomendada: una RTX 4080 Super de 16 GB como referencia medida. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, especificamente en la RTX 4080 Super de 16 GB; no se aportan datos para tarjetas de menor VRAM.
- Opciones de despliegue: motores Strata y el fork de JetBrains Hardware 0.1.77, con configuracion `--parallel 1` y cache de expertos de 6.144 MiB. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 4,22 s para 24,5K tokens y 21,7 s para 124,3K en prefill en frio; decodificacion de 201 tok/s en chat, 163,1 tok/s a ~74K, 156,9 tok/s a ~128K y 121,2 tok/s a ~505K.
- Consumo sostenido: 78/78 ciclos sin OOM en 3 h 10 min con dos flujos concurrentes y rellenos hasta ~503K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (Q4_K_M) | 35B totales / ~3B activos | 1M nominales; 524.288 en la receta | GSM8K 195/200; HumanEval pass@1 0.8293; 201 tok/s en chat a Q4_K_M en 4080 Super | no disponible | GGUF via `OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF` |
| Qwen4 35B denso u otras variantes de la familia | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |
| Alternativas MoE de 30-40B (por ejemplo, familias tipo Mixtral o DeepSeek) | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos medidos para la variante documentada; la comparacion con alternativas queda limitada a los pesos base que nombra la propia receta.

## Limitaciones y advertencias
- El repositorio de Hugging Face es un espejo del README, sin configuraciones ni pesos (tamano 0.0 GB): no es directamente desplegable.
- No se declara licencia en la informacion disponible, por lo que el uso comercial no puede asumirse sin verificar los terminos del modelo base y del fine-tune en sus repositorios originales.
- El modelo es una variante "Uncensored": es esperable una menor resistencia a generar contenido sensible, con riesgo asociado en despliegues publicos.
- Riesgo de alucinacion no cuantificado en la documentacion; las metricas publicadas se centran en GSM8K, HumanEval y tareas estructuradas.
- La configuracion rechaza peticiones por encima de la ventana de 524.288 tokens con HTTP 400; los clientes deben gestionar ese error, no asumir truncado.
- Las cifras de 497 tok/s en texto muy predecible y las de 183 tok/s en invitado son dependientes de la carga y del instrumento, no comparables directamente con la bateria de referencia.
- Las mediciones en invitado incluyen un sobrecoste de auto-medicion estimado del ~2%.
- El rendimiento depende de la decodificacion especulativa DFlash2 (spec 6), cuyo acierto varia con el tipo de texto.
- El patron de despliegue es de un unico slot (`--parallel 1`), lo que impide atender dos peticiones long-context simultaneas en servicio.
- Las cifras Tier-1 de calidad muestran una banda de ruido de una pregunta en GSM8K-40 (38/40 frente a 39/40 en el control).
- No hay datos sobre sesgos, idiomas soportados ni comportamiento en lenguas distintas del ingles en la informacion proporcionada.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/bitlifter/Qwen4-35B-A3B-Uncensored-RTX4080Super-Recipe
- Modelo base (GGUF): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio de la receta en GitHub: https://github.com/bitlifter/qwen4-35b-a3b-uncensored-4080super-recipe
- Relato completo, Parte 1: https://github.com/bitlifter/qwen4-35b-a3b-uncensored-4080super-recipe/blob/main/blog/part-1.md
- Relato completo, Parte 2: https://github.com/bitlifter/qwen4-35b-a3b-uncensored-4080super-recipe/blob/main/blog/part-2.md
- Relato completo, Parte 3: https://github.com/bitlifter/qwen4-35b-a3b-uncensored-4080super-recipe/blob/main/blog/part-3.md
- Relato completo, Parte 4: https://github.com/bitlifter/qwen4-35b-a3b-uncensored-4080super-recipe/blob/main/blog/part-4.md
- Datos de bancos de pruebas: https://github.com/bitlifter/qwen4-35b-a3b-uncensored-4080super-recipe/blob/main/bench/BENCH.md
- Variantes descartadas: https://github.com/bitlifter/qwen4-35b-a3b-uncensored-4080super-recipe/blob/main/GRAVEYARD.md
- Procedencia y versiones fijadas: https://github.com/bitlifter/qwen4-35b-a3b-uncensored-4080super-recipe/blob/main/PROVENANCE.md
- Prompt de instalacion para agentes de IA: https://github.com/bitlifter/qwen4-35b-a3b-uncensored-4080super-recipe/blob/main/INSTALL-PROMPT.md
- Comprobacion previa: https://github.com/bitlifter/qwen4-35b-a3b-uncensored-4080super-recipe/tree/main/preflight
