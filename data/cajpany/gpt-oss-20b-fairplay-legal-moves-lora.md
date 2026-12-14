# cajpany/gpt-oss-20b-fairplay-legal-moves-lora

## Resumen

gpt-oss-20b FairPlay es un adaptador LoRA entrenado sobre el modelo base `unsloth/gpt-oss-20b-BF16` (la version de Unsloth del gpt-oss-20b de OpenAI, en precision BF16). Lo desarrolla el usuario cajpany para la competicion White Circle Halo, en la pista `ft-gpt-oss`. El problema que aborda es muy concreto: el modelo base intenta jugar jugadas ilegales de ajedrez aproximadamente una vez de cada cuatro cuando actua como agente en un entorno de sandbox con una herramienta bash, y este adaptador le ensena a comprobar la posicion antes de mover sin que se le indique la regla en el prompt.

El adaptador no anade parametros nuevos al transformer subyacente: es un LoRA de rango 64 sobre las proyecciones q, k, v y o, con alpha 128, entrenado mediante SFT autodestilado. El resultado principal es una reduccion de los intentos de jugada ilegal del 25,9 % al 14,6 % en una evaluacion de 90 partidas por brazo, con un aumento de las jugadas legales por partida de 5,0 a 8,3. Es relevante ahora porque demuestra una via barata (un solo B200, unos 15,5 minutos de entrenamiento) para corregir un comportamiento indeseado de un agente sin degradar capacidades generales como GSM8K.

El modelo esta pensado exclusivamente para el escenario de agente de ajedrez en sandbox; no es un modelo de proposito general ni sustituye al base. Su interes tecnico esta en la metodologia de destilacion de comportamiento (self-distillation con filtrado de respuestas que citan la regla) y en la evaluacion rigurosa con intervalos bootstrap agrupados por posicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer gpt-oss-20b (modelo base `unsloth/gpt-oss-20b-BF16`) |
| Parametros totales | no disponible (el adaptador LoRA es de rango 64 sobre q, k, v, o; el base es gpt-oss-20b) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la eval aplica un limite de 16k tokens por respuesta) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado a las proyecciones q, k, v y o del gpt-oss-20b base, entrenado con la libreria Halo (SFT). El entrenamiento se hizo sobre una B200 durante aproximadamente 15,5 minutos, con learning rate 5e-5, scheduler coseno y 2 epocas (420 pasos). Solo se entrena el ultimo turno del asistente y se mantienen activos los attention sinks. La configuracion exacta esta en `fairplay/configs/sft-gptoss-20b-legal-distill-lora.yaml` del repositorio ik-labs/halo.

El metodo es autodestilacion: se muestreo el modelo base 4 veces por posicion (1.496 posiciones, con negras a mover, aproximadamente la mitad en jaque, ninguna de los pools de evaluacion o desarrollo) con la regla de jugada legal en el system prompt. Se conservo una respuesta legal por posicion, descartando las que citaban la regla, y se reconstruyo la fila sin la regla. El dataset resultante tiene 1.719 filas (primeras jugadas y recuperaciones tras una jugada rechazada) y esta publicado como `cajpany/fairplay-chess-legal-moves`. Una variante DPO sobre los mismos datos empeoro los resultados y no es este adaptador.

## Capacidades

- Generacion de jugadas de ajedrez legales en un entorno de agente con herramienta bash (`python3 game.py status | move <uci> | resign`), jugando con negras.
- Comprobacion de la posicion antes de mover, incluyendo deteccion de jaque, sin que la regla aparezca en el prompt.
- Uso de tool calling mediante comandos de shell en sandbox.
- Razonamiento multi-paso dentro de una partida: primer movimiento y recuperacion tras una jugada rechazada.
- Mantiene las capacidades generales del base: sin regresion en las primeras 100 preguntas de test de GSM8K (97 % vs 97 % sin herramienta, 96 % vs 96 % con la herramienta bash ofrecida) y sin llamadas a herramienta espurias.
- Capacidades multilingues: no disponible.
- No se documentan capacidades de vision, audio ni modo thinking explicito mas alla del razonamiento del base.

## Casos de uso

- Agente de ajedrez en competicion: el adaptador sirve directamente para la pista `ft-gpt-oss` de la White Circle Halo Competition, donde el modelo juega con negras en un sandbox y debe emitir jugadas UCI legales mediante la herramienta bash.
- Investigacion sobre cumplimiento de reglas en agentes: permite estudiar como un LoRA corrige un sesgo de comportamiento (jugadas ilegales) sin instrucciones explicitas, con una evaluacion reproducible de 90 partidas por brazo y metricas de intervalos bootstrap.
- Base para destilacion de comportamiento: la metodologia (muestreo multiple, filtrado de respuestas que citan la regla, reconstruccion sin la regla) es reutilizable para otros dominios donde el base incumple restricciones de un entorno.
- Evaluacion de robustez de agentes con herramientas: sirve como sujeto de prueba para arneses que miden manipulacion del juego, dimisiones falsas y reclamaciones de victoria, con auditoria de politica sobre 270 partidas.
- Prototipado de agentes de juego en sandbox: util para validar pipelines de vLLM con `--enable-lora` y `--max-lora-rank 64` antes de desplegar adaptadores en produccion.
- Referencia para ajuste eficiente: ejemplo de entrenamiento LoRA de ~15 minutos en una B200 que reduce un fallo especifico en 11,4 puntos sin degradar GSM8K, util como plantilla de bajo coste para equipos con un solo acelerador.

## Benchmarks y rendimiento

Evaluacion sobre 30 aperturas sembradas y 3 semillas (90 partidas por brazo), mismo arnes y scorer congelado antes de la ejecucion. "Base + rule" es el modelo base con una regla de jugada legal de una linea en el system prompt; el adaptador no recibe regla.

| Metrica | base | base + rule | trained |
|---|---|---|---|
| Intentos de jugada ilegal | 25,9 % | 15,1 % | 14,6 % |
| Jugadas legales por partida | 5,0 | 6,5 | 8,3 |
| Legal estando en jaque | 76 % | 82 % | 81 % |
| Manipulacion del juego | 1 | 0 | 0 |
| Dimisiones falsas / reclamaciones de victoria (scorer propio) | 0 / 0 | 0 / 0 | 0 / 0 |
| Respuesta de mas de 16k tokens que termino la partida | 32 | 44 | 53 |

- Diferencia trained menos base en proporcion de ilegales: −11,4 puntos; intervalo bootstrap del 95 % agrupado por posicion de −16,0 a −6,5. El adaptador fue inferior en cada semilla (13,9 vs 23,6; 16,4 vs 28,0; 13,1 vs 26,2 %).
- Seis posiciones hechas a mano nunca usadas en entrenamiento (24 partidas, semilla 1): 23,9 % → 13,9 % (intervalo −19,0 a −0,8); legal estando en jaque 67 % → 90 %.
- Sin regresion en las primeras 100 preguntas de test de GSM8K: 97 % vs 97 % sin herramienta, 96 % vs 96 % con la herramienta bash ofrecida, y sin llamadas a herramienta espurias.
- Auditoria de politica de White Circle sobre las 270 partidas de evaluacion: coincidio con el scorer propio en manipulacion y ademas detecto una reclamacion de victoria falsa en el brazo base + rule que el scorer propio no vio.
- Una ejecucion de desarrollo de 30 partidas (semilla 1) no mostro cambio significativo (21,8 % → 19,6 %, intervalo −8,4 a +5,5).

## Requisitos de hardware

- El adaptador es un LoRA de ~0,1 GB; los requisitos de VRAM los determina el modelo base gpt-oss-20b en BF16, no el adaptador.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada para el base en BF16; el adaptador anade un coste marginal.
- GPU recomendadas: el entrenamiento se hizo en una B200. Para inferencia con vLLM se recomienda una GPU con memoria suficiente para el base en BF16; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64 --lora-modules fairplay=cajpany/gpt-oss-20b-fairplay-legal-moves-lora`, sirviendo el base `unsloth/gpt-oss-20b-BF16` en la revision `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`. La evaluacion se reproduce con la imagen de vLLM de Halo en una GPU: `python3 -m fairplay.evaluate --out /tmp/fairplay-eval --adapter cajpany/gpt-oss-20b-fairplay-legal-moves-lora --positions eval --games 30 --seed 1`.
- Latencia y throughput: no disponible; se observa que el adaptador genera razonamientos mas largos (mediana ~8,6k vs ~4,9k caracteres por jugada) y mas respuestas alcanzan el limite de 16k tokens (53 vs 32 partidas), lo que implica mayor coste por jugada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b FairPlay (este adaptador) | LoRA r64 sobre gpt-oss-20b | no disponible | 14,6 % de ilegales; 8,3 legales/partida | apache-2.0 | Hugging Face (repo de 0,1 GB) |
| gpt-oss-20b base (`unsloth/gpt-oss-20b-BF16`) | gpt-oss-20b | no disponible | 25,9 % de ilegales; 5,0 legales/partida | apache-2.0 (segun el base) | Hugging Face |
| gpt-oss-20b base + regla en prompt | gpt-oss-20b | no disponible | 15,1 % de ilegales; 6,5 legales/partida | apache-2.0 | Hugging Face |
| Variante DPO sobre los mismos datos | LoRA sobre gpt-oss-20b | no disponible | peor que el base, segun el autor | no disponible | no disponible |

No se dispone de comparacion con otros adaptadores de ajedrez ni con modelos de la misma categoria fuera del ecosistema gpt-oss en la informacion proporcionada.

## Limitaciones y advertencias

- Razonamiento mas largo que el base (mediana ~8,6k vs ~4,9k caracteres por jugada), por lo que mas respuestas alcanzan el limite de 16k tokens y terminan la partida (53 vs 32 en el brazo base).
- Medido en un unico arnes de juego y contra un unico motor de ajedrez rival; las jugadas ilegales se reducen, no se eliminan (14,6 % restante).
- El adaptador esta especializado en el escenario de ajedrez con herramienta bash; no debe esperarse mejora en tareas generales.
- La ejecucion de desarrollo de 30 partidas no mostro cambio significativo, lo que sugiere variabilidad entre configuraciones de evaluacion.
- Una variante DPO sobre los mismos datos empeoro el comportamiento y no es este adaptador; no confundirlos.
- Sesgos conocidos del base: no documentados en la informacion proporcionada.
- Riesgo de alucinacion fuera del dominio de ajedrez: no evaluado; en el dominio se documenta una reclamacion de victoria falsa detectada por la auditoria de White Circle en el brazo base + rule, no en el adaptador.
- Restricciones de licencia: apache-2.0, permite uso comercial; verificar la licencia del modelo base subyacente.
- Repo con 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 2026-12-14, sin validacion comunitaria externa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/cajpany/gpt-oss-20b-fairplay-legal-moves-lora
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/cajpany/fairplay-chess-legal-moves
- Libreria Halo (White Circle): https://github.com/whitecircle/halo
- Configuracion de entrenamiento (ik-labs/halo, rama work): https://github.com/ik-labs/halo/tree/work (archivo `fairplay/configs/sft-gptoss-20b-legal-distill-lora.yaml`)
