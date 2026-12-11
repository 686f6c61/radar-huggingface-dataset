# aicodeking2/PanDesign-1

## Resumen

PanDesign-1 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos. Lo desarrolla el usuario aicodeking2 y esta disenado especificamente para generar documentos HTML autocontenidos de interfaz: paginas web completas, pantallas de aplicacion movil y componentes de UI. El adaptador anade 84.664.320 parametros entrenables (r=64, alpha=128) unicamente sobre la torre de texto.

El modelo resuelve un problema concreto: dado un modo (WEB_PAGE, MOBILE_APP_SCREEN o COMPONENT) y un brief corto, produce primero un plan de diseno breve como razonamiento y despues un unico documento HTML terminado. Esta pensado para alimentar el servicio pandesign-1 de bambooed.ai desde el 11 de diciembre de 2026. La version anterior (v3) exigia un contrato de salida mucho mas largo (bloque de justificacion, especificacion JSON, maquina de estados); la v4 lo elimina y simplifica la interfaz a una linea MODE: seguida del brief.

Es relevante para desarrolladores que necesiten generar interfaces a partir de descripciones en lenguaje natural con un modelo de pesos abiertos y despliegue local, sin depender de APIs cerradas. Al ser un adaptador sobre un MoE de 3B activos, el coste de inferencia es relativamente bajo para el tamano nominal del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B en el modelo base; adaptador LoRA de 84.664.320 parametros entrenables |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | 20.480 tokens en despliegue vLLM; entrenamiento limitado a 16.384 tokens por fila |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | mit-attribution-panda (categoria "other") |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rank / alpha LoRA | r=64, alpha=128 |
| Tamano del repo | 0,7 GB |
| Modos de generacion | WEB_PAGE, MOBILE_APP_SCREEN, COMPONENT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos. Solo se entrena la torre de texto mediante LoRA; los expertos enrutados, el router, los embeddings, `lm_head` y la torre de vision permanecen congelados. El nombre interno del adaptador es `design-v4b-sft-lora`.

El entrenamiento es exclusivamente SFT (supervised fine-tuning), partiendo del modelo base y no de la version v3. El dataset consta de 634 filas: 82 disenos de la galeria de tryjuice.ai (usados con permiso), 92 componentes de Uiverse (MIT) y 460 filas generadas por varios modelos profesor. Se descartaron 74 filas que superaban el limite de 16.384 tokens, quedando 560 filas efectivas. Se entrenaron 2 epocas, aproximadamente 2,4 millones de tokens y 70 pasos de optimizador, con learning rate 1e-4 coseno, en una unica ejecucion sobre 4x B200 de 18 minutos. Cada fila es un chat v4 con el system prompt del autor, una linea `MODE: X` mas el brief, un plan corto como `reasoning_content` y el HTML como `content`. El modelo se entreno y evaluo con thinking activado (`reasoning_effort: "high"`, `preserve_thinking: true`).

## Capacidades

- Generacion de paginas web completas y responsivas (diseno validado a 1440 px de escritorio y 390 px de movil).
- Generacion de pantallas de aplicacion movil a 390x844 con barra de estado y areas seguras, sin marco de dispositivo.
- Generacion de componentes de UI pulidos en contexto realista, con hasta 3 variantes o estados.
- Razonamiento de diseno previo: emite un plan corto como `reasoning_content` antes del HTML final.
- Salida en un unico documento HTML autocontenido.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el flujo es de un solo turno.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: thinking mode (etiquetas think gestionadas por el parser `qwen4` de vLLM); modo refinado de 2 turnos y el modo "Designer Mind" de v3 no fueron entrenados en v4.

## Casos de uso

- Prototipado rapido de landing pages: con `MODE: WEB_PAGE` y un brief de secciones, el modelo devuelve una pagina responsiva completa lista para renderizar, util para validar conceptos con clientes en minutos.
- Generacion de pantallas moviles en fase de diseno: con `MODE: MOBILE_APP_SCREEN` produce una pantalla nativa a 390x844 con barra de estado, adecuada para maquetas de alta fidelidad previas al desarrollo.
- Biblioteca de componentes de diseno: con `MODE: COMPONENT` genera componentes con hasta 3 variantes o estados, aprovechable para poblar un design system interno con ejemplos funcionales.
- Automatizacion de propuestas para agencias: el modelo produce HTML autocontenido a partir de un brief textual, lo que permite generar multiples propuestas de maqueta por cliente desde un pipeline por lotes.
- Generacion de paginas de marketing o precios: el brief de ejemplo de la model card (pagina de precios de suscripcion de panaderia, tres niveles) ilustra el caso de paginas comerciales estructuradas.
- Despliegue local en infraestructura propia: al ser un adaptador LoRA sobre un MoE de 3B activos, se puede servir con vLLM y `--enable-lora` sin depender de servicios externos, manteniendo los datos del brief en la propia infraestructura.
- Evaluacion comparativa de modelos de diseno: su formato de salida fijo (MODE + brief + HTML) facilita montar harness de evaluacion A/B con capturas de pantalla, como el usado por el propio autor.

## Benchmarks y rendimiento

Evaluacion en dev split con 45 briefs reservados (15 por modo), juez `claude-fable-5-2` a ciegas sobre capturas, en ambos ordenes A/B. Una victoria en ambos ordenes puntua 1, derrota en ambos 0, y empate o division 0,5.

Frente a la version anterior (v3), todos los 45 briefs:

| Modo | Win rate v4b [IC 95% Wilson] | n |
|---|---|---|
| WEB_PAGE | 0,867 [0,621, 0,963] | 15 |
| MOBILE_APP_SCREEN | 0,767 [0,514, 0,911] | 15 |
| COMPONENT | 0,533 [0,301, 0,752] | 15 |
| Total | 0,722 [0,578, 0,832] | 45 |

Frente a Juice-1 (modelo de diseno de tryjuice.ai):

| Modo | Win rate v4b [IC 95% Wilson] | n |
|---|---|---|
| WEB_PAGE | 0,933 [0,702, 0,988] | 15 |
| MOBILE_APP_SCREEN | 0,400 [0,198, 0,642] | 15 |
| COMPONENT | 0,000 [0,000, 0,561] | 3 |
| Total | 0,606 [0,437, 0,753] | 33 |

Advertencias del propio autor sobre estos datos: PanDesign-1 no supera a Juice-1 en el total (el intervalo de confianza incluye 0,5); va claramente por delante en paginas web y por detras en pantallas moviles. La fila COMPONENT frente a Juice-1 tiene solo n=3 (12 briefs de componente no tenian salida de Juice-1), por lo que es poco informativa. Son numeros de dev split, con un solo juez y una muestra por brief, no de test split.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. El adaptador pesa 0,7 GB, pero requiere cargar el modelo base Qwen4-35B-A3B completo.
- El entrenamiento se realizo en 4x B200, lo que da una referencia del orden de magnitud de la infraestructura usada por el autor.
- GPU recomendadas: no disponible; el comando de despliegue documentado es vLLM con `--max-model-len 20480`.
- Cabe en GPU de consumo: no disponible; depende del modelo base y de la cuantizacion, dato no publicado.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64 --lora-modules pandesign-1=./PanDesign-1` y `--reasoning-parser qwen4`. Otros motores (llama.cpp, Ollama, TGI) no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PanDesign-1 (v4b) | 35B totales / 3B activos (LoRA sobre Qwen4-35B-A3B) | 20.480 tokens en despliegue | mit-attribution-panda | Adaptador de diseno a HTML; win rate 0,606 frente a Juice-1 en dev split |
| PanDesign-1 (v3) | Igual base | no disponible | mit-attribution-panda | Version anterior con contrato de salida mas largo y modo de critica; v4b gana 0,722 en el total |
| Juice-1 | no disponible | no disponible | no disponible | Modelo de diseno de tryjuice.ai; gana en pantallas moviles, pierde en paginas web segun la evaluacion del autor |

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta entrenamiento ni evaluacion en castellano u otros idiomas.
- Un unico turno: no se entreno el flujo de refinado de 2 turnos de v3, y no hay soporte documentado de agentes o multi-paso.
- Requiere usar el system prompt del autor de forma literal y comenzar el mensaje de usuario con `MODE: X` seguido de linea en blanco y el brief; desviarse del formato puede degradar la salida.
- Entrenado y evaluado con thinking activado (`reasoning_effort: "high"`, `preserve_thinking: true`, temperatura 0,7, top_p 0,95, max_tokens 16384); otros ajustes no estan validados.
- Dataset pequeno (560 filas efectivas, 2,4M tokens, 70 pasos), lo que limita la cobertura de dominios y estilos de diseno.
- Regresion de render conocida: el brief `newsroom_notifications` (movil) registra un error de consola con v4b y no con v3; se publico igualmente por decision explicita del autor.
- La evaluacion es de dev split, con un solo juez y una muestra por brief; no hay resultados de test split.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al generar HTML completo puede producir contenido, enlaces o textos inventados en la pagina.
- Sesgos conocidos: no documentados.
- Licencia "mit-attribution-panda" (categoria other): no es una licencia estandar; revisar el archivo LICENSE antes de uso comercial, ya que las condiciones de atribucion no estan detalladas en la informacion disponible.
- El modelo base Qwen4-35B-A3B mantiene su propia licencia, que debe respetarse ademas de la del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aicodeking2/PanDesign-1
- Revision v3: https://huggingface.co/aicodeking2/PanDesign-1/tree/v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio web del servicio: https://bambooed.ai
- Paper, blog o repositorio adicionales: no disponible.
