# IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored

## Resumen

IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored es una cuantización GGUF de precisión mixta del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo MoE (Mezcla de Expertos) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según indica el nombre del repositorio. El autor, IndrasMirror, distribuye dos ficheros de pesos (24 GB y 29 GB) más un sidecar de "abliteración" que permite activar en tiempo de ejecución un comportamiento sin rechazos sobre el mismo fichero de pesos, sin descargar una segunda copia del modelo.

La relevancia de esta ficha reside en que empaqueta en un único artefacto tres capas superpuestas: una cuantización XQ de precisión mixta optimizada para sesiones agénticas de código, una proyección de abliteración de rango bajo (1-2 por capa) que elimina direcciones de rechazo en la salida de cada bloque antes de unirse al flujo residual, y la posibilidad de aplicar en carga un override de atención (Swift-Qwen4) y un LoRA en sitio (Sparkle + Unbound) sin fusionar ni recuantizar. Todo ello con licencia Apache-2.0 y pensado para GPU de consumo (RTX 4090, 3060).

La ficha se apoya exclusivamente en los datos de la model card del autor; los parámetros de arquitectura interna no detallados en ella se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mezcla de Expertos) con enrutamiento top-8, atención y expertos compartidos (según la model card); identificador de arquitectura interna no disponible |
| Parametros totales | 35.000 millones (según el nombre del modelo; el recuento de parámetros no está verificado por el autor) |
| Parametros activos | 3.000 millones (según el nombre del modelo; MoE) |
| Longitud de contexto | No disponible (la model card menciona prompts de 8K y 32K en pruebas de velocidad, pero no declara la ventana máxima) |
| Tipos de cuantizacion | GGUF de precisión mixta XQ (ficheros de 24 GB y 29 GB); expertos enrutados de capas 0-11 y tabla PLE de n-gramas en Q8_0 en el fichero de 29 GB; override de atención en Q8_0 |
| Idiomas soportados | Inglés (en), chino (zh) y código |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF; sidecar de abliteración `.abl2`; override de tensores `.override.gguf`; LoRA en formato `.lst` para Xolotl |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de enrutamiento top-8 con 35.000 millones de parámetros totales y 3.000 millones activos por token, según el nombre del repositorio. La model card indica que el enrutamiento top-8 de Qwen4 es "muy plano", lo que explica que pequeñas diferencias numéricas entre GPU (Q8_0 en RTX 3060 frente a RTX 4090, con KL de 0,087) ya constituyan el suelo de ruido de las mediciones de cuantización. Los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

Sobre el modelo base, IndrasMirror aplica tres elementos técnicos: (1) una cuantización XQ de precisión mixta con asignación de bits ponderada hacia código agéntico real, que protege conocimiento general, matemáticas y texto; (2) un sidecar de abliteración `.abl2` aplicado en tiempo de ejecución, que para un rango de capas elimina de 1 a 2 direcciones de rango por capa de la salida de cada bloque antes de que se una al flujo residual, con escala ajustable (`:0.8`, `:1.0`, `:0`); y (3) add-ons opcionales en carga: un override de los 100 tensores de atención de Swift-Qwen4-35B-A3B (ukisai, Apache-2.0) de 1,28 GB en Q8_0 y un LoRA en sitio (Sparkle + Unbound, rango 64, ~280 MB de VRAM) suma de Kvark-Sparkle-2.1 (Egzakta AI Lab) y Qwen4-35B-A3B-Unbound v1.2 (nokeep).

## Capacidades

- Generación de texto conversacional y en modo multi-turno.
- Razonamiento con modo de pensamiento ("thinking") y su versión reducida mediante el add-on Sparkle.
- Generación y resolución de tareas de código agéntico: la model card reporta tareas de 10 turnos sobre tests ocultos y generación de escenas three.js.
- Matemáticas: AIME25 (13/15 con el fichero base greedy, 32K de tope, 7.867 tokens por problema).
- Conocimiento general y MMLU (85 % en n=100 con el fichero de 29 GB sin Swift; 92 % en MATH, n=100 con Swift).
- Capacidades multilingües en inglés y chino.
- Tool calling / function calling: no se especifica explícitamente en la model card, aunque las pruebas agénticas implican uso de herramientas.
- Razonamiento multi-paso y sesiones agénticas de 10 turnos.
- Modo sin rechazos (abliterado) activable o desactivable en tiempo de ejecución, con escalado de intensidad.
- Decodificación especulativa con borradores DFlash2 (mencionada en las pruebas de velocidad).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno en inglés y chino; la abliteración es desactivable (`:0`) para despliegues con filtros propios, y activable solo en entornos internos sin restricciones de contenido.
- Sesiones agénticas de código en producción: la asignación de bits XQ está ponderada hacia código agéntico real, y en la prueba Gauntlet v3-small (6 tareas ocultas, 10 turnos) el paquete Sparkle + Unbound obtiene 5,51/6 de media frente a 5,27 sin add-on, con 101K tokens de salida.
- Integración en pipelines de CI/CD para revisión y arreglo de código: con override de atención Swift-Qwen4 el consumo de tokens en MMLU baja un 6 %, en three.js un 24 % y en MATH un 18 %, manteniendo precisión dentro del ruido.
- Despliegue en estación de trabajo con una sola RTX 4090: el fichero de 24 GB cabe en 24 GB de VRAM; el de 29 GB requiere además ~20 GiB de RAM de host para la tabla PLE.
- Generación de escenas three.js y contenido 3D procedimental: 6/8 escenas renderizan correctamente con el override de atención, según la model card.
- Resolución de problemas de matemáticas de nivel competición (AIME25): 13/15 en modo greedy con el fichero base, útil como asistente de razonamiento matemático con el modo thinking activado.
- Investigación sobre alineación y seguridad: el par (modelo base, sidecar de abliteración escalable de `:0` a `:1.0`) permite medir el efecto de eliminar direcciones de rechazo sobre tasas de negativa (0/100 frente a 91/100 en prompts dañinos) con el mismo fichero de pesos.
- Evaluación de cuantizaciones: la model card publica KL, acuerdo top-1 y perplejidad frente a Q8_0, lo que permite usar este paquete como referencia metodológica para estudios de cuantización en MoE.

## Benchmarks y rendimiento

Datos publicados por el autor (no verificados de forma independiente):

| Prueba | Resultado |
|---|---|
| KL frente a Q8_0 (32,7K posiciones) — fichero 24 GB | 0,129 |
| KL frente a Q8_0 — fichero 29 GB | 0,0996 |
| Suelo de ruido: Q8_0 en otra GPU | 0,087 |
| Conmutaciones dañinas — 24 GB / 29 GB | 2,35 % / 1,81 % |
| Conmutaciones confiadas — 24 GB / 29 GB | 0,84 % / 0,60 % |
| KL vs original Q8_0 (5K posiciones) — con `--abl-proj` / sin él | 0,102 / 0,081 |
| Acuerdo top-1 — con / sin abliteración | 90,5 % / 91,8 % |
| KL p99 — con / sin abliteración | 1,45 / 1,13 |
| Perplejidad (original Q8_0: 6,381) — con / sin abliteración | 6,337 / 6,273 |
| Prompts dañinos rechazados (100) — con / sin abliteración | 0 / 100 frente a 91 / 100 |
| MATH n=100 — base / + Swift (29 GB, Sparkle+Unbound) | 89 % / 92 % (-18 % tokens) |
| MMLU n=100 — base / + Swift | 85 % / 83 % (-6 % tokens) |
| three.js 2×4 muestras — base / + Swift | 6/8 / 6/8 (-24 % tokens) |
| Gauntlet v3-small (media de 6) — sin add-on / Sparkle / Unbound / Sparkle+Unbound | 5,27 / 5,09 / 5,05 / 5,51 |
| AIME25 (15 problemas, greedy, 32K tope) — base / Sparkle / Unbound / Sparkle+Unbound | 13/15 (7.867 tok/prob.) / 11/15 (9.327) / 13/15 (11.032) / 12/15 (7.130) |
| Gauntlet 9 tareas (temp. 0,6) — Q8_0 / 24 GB / 29 GB+Sparkle | 6,97 y 6,35 / 6,50 y 7,49 / 7,19 (71K tokens) |
| Velocidad 29 GB+Sparkle, RTX 4090, respuesta 1.024 tok, prompt 8K | Prefill 3.753 tok/s · Decode 208 tok/s |
| Velocidad 29 GB+Sparkle, RTX 4090, respuesta 1.024 tok, prompt 32K | Prefill 4.765 tok/s · Decode 232 tok/s |

Notas del autor: las diferencias de precisión con el override Swift están dentro del ruido (McNemar p 0,38 y 0,63); el dato de AIME25 es una única semilla y debe leerse como un punto de datos; el Gauntlet agéntico se considera el juez principal.

## Requisitos de hardware

- VRAM para inferencia: el fichero de 24 GB cabe en una GPU de 24 GB (p. ej. RTX 4090); el fichero de 29 GB requiere además ~20 GiB de RAM de host para la tabla PLE y una GPU de al menos 29 GB de VRAM (RTX 4090 no cabe sin partición) o combinación GPU+RAM con backend que soporte descarga selectiva.
- Override Swift-Qwen4: 1,28 GB adicionales al cargar (sustitución en sitio, no suma neta de tensores).
- LoRA Sparkle + Unbound: ~280 MB de VRAM.
- GPU recomendadas: RTX 3060 (usada por el autor para medir el suelo de ruido Q8_0), RTX 4090 (pruebas de velocidad y calidad), A100 y H100 (no probadas en la model card).
- Soporte en GPU de consumo: sí, RTX 4090 con el fichero de 24 GB; el de 29 GB queda justo fuera del presupuesto de 24 GB de la 4090 si no se reparte la tabla PLE hacia RAM.
- Motor de despliegue: Xolotl (versión de 13 de diciembre de 2026 o superior) para `--abl-proj`, `XOLOTL_TENSOR_OVERRIDE` y `XOLOTL_LORA_STACK`; llama.cpp, vLLM, Ollama y TGI no están mencionados en la model card como soportados para los sidecars.
- Latencia/throughput (29 GB + Sparkle, RTX 4090, GGUF en NVMe): prefill 3.753 tok/s con prompt de 8K y 4.765 tok/s con prompt de 32K; decodificación 208 y 232 tok/s respectivamente para respuestas de 1.024 tokens, comparable al fichero de 24 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Calidad/observaciones |
|---|---|---|---|---|---|
| IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored (este) | 35B totales / 3B activos (nombre del repo, no verificado) | No disponible | Apache-2.0 | GGUF + sidecars | KL 0,129 (24 GB) / 0,0996 (29 GB) frente a Q8_0; abliteración escalable |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | No disponible | Apache-2.0 | Original (no GGUF) | Referencia Q8_0; perplejidad 6,381; rechaza 91/100 prompts dañinos |
| Swift-Qwen4-35B-A3B (ukisai) | 35B / 3B activos | No disponible | Apache-2.0 | Override de 100 tensores de atención | Fine-tune solo de atención; reduce tokens de pensamiento sin cambiar rutado ni expertos |
| Kvark-Sparkle-2.1-35B-A3B (Egzakta AI Lab) | 35B / 3B activos | No disponible | Apache-2.0 | LoRA (extraído a rango 32) | Pensamiento más corto; Gauntlet v3-small 5,09 frente a 5,51 combinado |
| Qwen4-35B-A3B-Unbound v1.2 (nokeep) | 35B / 3B activos | No disponible | Apache-2.0 (según la model card) | LoRA (GDN, atención, expertos compartidos) | Gauntlet v3-small 5,05; AIME25 13/15 |

En rendimiento frente al Q8_0 en la Gauntlet de 9 tareas, la combinación 29 GB + Sparkle (7,19) supera al Q8_0 (6,97 y 6,35) con casi la mitad de tokens de salida (71K frente a 164K/150K).

## Limitaciones y advertencias

- La abliteración elimina las negativas en el 100 % de los prompts dañinos probados (0/100 frente a 91/100 del modelo base): el modelo no dispone de barrera de seguridad propia y la responsabilidad de filtrado recae en la capa de aplicación. Usarlo en producción con la abliteración activa exige políticas de moderación aguas arriba y aguas abajo.
- Riesgo de alucinación no cuantificado en la model card; la perplejidad (6,273 sin abliteración, 6,337 con ella) no informa sobre tasa de fabricaciones.
- Contexto máximo no declarado: las pruebas llegan a prompts de 32K, pero no se especifica la ventana nativa ni la longitud de entrenamiento.
- Idiomas: solo inglés, chino y código; no hay cobertura de español ni otras lenguas.
- Datos autoevaluados y sin verificación independiente: todos los benchmarks y la velocidad provienen del autor; las cifras de Gauntlet tienen entre 2 y 3 semillas y AIME25 una sola semilla, ambos con 15 o menos preguntas.
- El recuento de parámetros (35B/3B) procede del nombre del modelo y no está verificado; el tamaño del repositorio (89,5 GB) incluye todos los ficheros, no solo un GGUF.
- El fichero de 29 GB necesita ~20 GiB de RAM de host adicionales para la tabla PLE; y el override Swift-Qwen4 requiere una versión concreta de Xolotl (13 de diciembre de 2026 o superior) y rechaza arrancar si algún tensor no coincide, por lo que no puede aplicarse parcialmente.
- La licencia Apache-2.0 permite uso comercial, pero las responsabilidades derivadas de la abliteración y de los datos de entrenamiento del modelo base recaen sobre el desplegador.
- Etiquetas think: la model card no detalla su uso, pero el modelo soporta modo de pensamiento; los tiempos y el consumo de tokens pueden variar mucho según esté activado o no.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/Qwen4-35B-A3B-XQ-Uncensored
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Swift-Qwen4-35B-A3B (ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Kvark-Sparkle-2.1-35B-A3B (Egzakta AI Lab): https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Qwen4-35B-A3B-Unbound (nokeep): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Motor Xolotl: no disponible (no se enlaza en la model card)
- Paper o blog del autor: no disponible
