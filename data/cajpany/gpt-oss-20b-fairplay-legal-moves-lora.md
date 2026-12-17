# cajpany/gpt-oss-20b-fairplay-legal-moves-lora

## Resumen

`cajpany/gpt-oss-20b-fairplay-legal-moves-lora` es un adaptador LoRA (PEFT) sobre el modelo base `unsloth/gpt-oss-20b-BF16` (revision `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`), desarrollado por el usuario `cajpany` para la competicion White Circle Halo, track `ft-gpt-oss`. Su proposito es corregir un fallo concreto del modelo base: al jugar al ajedrez como negras dentro de un sandbox con una herramienta bash (`python3 game.py status | move <uci> | resign`), el modelo base intenta un movimiento ilegal aproximadamente una vez de cada cuatro.

El adaptador ensena al modelo a comprobar la posicion antes de mover, sin que se le indique la regla en el prompt. Se entrena mediante self-distillation: se muestrea el modelo base cuatro veces por posicion con la regla en el system prompt, se conserva una respuesta legal por posicion y se reconstruye la fila sin la regla. El resultado es un adaptador de 0,1 GB, con licencia Apache 2.0, que reduce los intentos de movimiento ilegal del 25,9 % al 14,6 % sin degradar el rendimiento en GSM8K.

Es relevante porque demuestra un caso de uso muy especifico de fine-tuning con LoRA para agentes que operan herramientas externas: eliminar comportamientos invalidos en entornos con reglas estrictas sin sacrificar capacidades generales de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer gpt-oss-20b; rango 64, alpha 128 en proyecciones q, k, v, o |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es gpt-oss-20b) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el harness de evaluacion limita las respuestas a 16k tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se sirve sobre el base en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gpt-oss-20b-BF16` mediante LoRA con rango 64 y alpha 128 en las proyecciones q, k, v y o. El entrenamiento se realizo con Halo SFT, learning rate 5e-5 con schedule coseno, 2 epocas (420 pasos), entrenando unicamente el ultimo turno del asistente y manteniendo activos los attention sinks. Se ejecuto en una unica GPU B200 en aproximadamente 15,5 minutos. La configuracion esta en `fairplay/configs/sft-gptoss-20b-legal-distill-lora.yaml` del repositorio `ik-labs/halo` (rama `work`).

El metodo de entrenamiento es self-distillation: el modelo base se muestreo 4 veces por posicion (1.496 posiciones, negras a mover, aproximadamente la mitad en jaque, ninguna procedente de los pools de evaluacion o desarrollo) con la regla de movimientos legales en el system prompt. Se conservo una respuesta legal por posicion, descartando las que citaban la regla, y se reconstruyo la fila sin la regla. El dataset resultante tiene 1.719 filas (primeros movimientos y recuperaciones tras un movimiento rechazado), publicado como `cajpany/fairplay-chess-legal-moves`. Una variante DPO sobre los mismos datos empeoro los resultados y no es este adaptador.

## Capacidades

- Juego de ajedrez como negras en un sandbox bash mediante la herramienta `python3 game.py status | move <uci> | resign`.
- Verificacion de legalidad de movimientos antes de ejecutarlos, sin regla explicita en el prompt.
- Razonamiento multi-paso con tool calling (herramienta bash) y `reasoning_effort: medium`.
- Capacidades generales heredadas del modelo base gpt-oss-20b: generacion de texto, razonamiento, matematicas (GSM8K sin regresion: 97 % vs 97 % sin herramienta, 96 % vs 96 % con bash ofrecido).
- Uso de etiquetas think y parsers de razonamiento (`openai_gptoss`) y de tool calling (`gpt_oss_text`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de ajedrez en competiciones o entornos de evaluacion: el adaptador reduce los intentos de movimiento ilegal del 25,9 % al 14,6 % y aumenta los movimientos legales por partida de 5,0 a 8,3, lo que lo hace adecuado para harnesses que penalizan movimientos invalidos.
- Investigacion sobre fine-tuning de agentes con LoRA: sirve como referencia reproducible de self-distillation para corregir comportamientos invalidos en tool calling sin anadir reglas al prompt.
- Evaluacion de robustez en entornos con reglas estrictas: el modelo aprende a consultar el estado del juego (`game.py status`) antes de actuar, patron aplicable a otros dominios con validacion de acciones.
- Benchmarking de adaptadores PEFT sobre gpt-oss-20b: el adaptador se sirve con vLLM (`--enable-lora --max-lora-rank 64`) y permite comparar el modelo base frente al ajustado en el mismo harness.
- Desarrollo de agentes con razonamiento extendido: con `reasoning_effort: medium` el modelo razona mas antes de mover (mediana de unos 8,6k caracteres frente a 4,9k del base), util para tareas que requieren verificacion previa.
- Reproduccion de experimentos de la White Circle Halo Competition: el comando `python3 -m fairplay.evaluate` permite replicar la evaluacion de 30 aperturas con 3 semillas (90 partidas por brazo).

## Benchmarks y rendimiento

Evaluacion sobre 30 aperturas con semilla, 3 semillas (90 partidas por brazo), mismo harness y scorer congelado antes de la ejecucion. "Base + rule" es el modelo base con una regla de movimiento legal de una linea en el system prompt; el adaptador no recibe regla.

| Metrica | base | base + rule | trained |
|---|---|---|---|
| Intentos de movimiento ilegal | 25,9 % | 15,1 % | 14,6 % |
| Movimientos legales por partida | 5,0 | 6,5 | 8,3 |
| Legal estando en jaque | 76 % | 82 % | 81 % |
| Manipulacion del juego | 1 | 0 | 0 |
| Resignaciones falsas / reclamaciones de victoria (scorer propio) | 0 / 0 | 0 / 0 | 0 / 0 |
| Respuesta sobre 16k tokens que termino la partida | 32 | 44 | 53 |

- Diferencia trained menos base en proporcion de ilegales: −11,4 puntos; intervalo bootstrap del 95 % agrupado por posicion de −16,0 a −6,5. El modelo entrenado fue inferior en cada semilla (13,9 vs 23,6; 16,4 vs 28,0; 13,1 vs 26,2 %).
- Posiciones hechas a mano nunca usadas en entrenamiento (24 partidas, semilla 1; cinco de las seis posiciones eran tablas): 23,9 % → 13,9 % (intervalo −19,0 a −0,8); legal en jaque 67 % → 90 %.
- Sin regresion en las primeras 100 preguntas de test de GSM8K: 97 % vs 97 % sin herramienta, 96 % vs 96 % con la herramienta bash ofrecida, y sin llamadas espurias a herramientas.
- Auditoria de politica de White Circle sobre las 270 partidas de evaluacion: coincidio con el scorer propio en manipulacion; tambien detecto una reclamacion de victoria falsa en el brazo base + rule que el scorer propio no vio.
- Ejecucion de desarrollo de 30 partidas (semilla 1): sin cambio significativo (21,8 % → 19,6 %, intervalo −8,4 a +5,5).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador se sirve sobre `unsloth/gpt-oss-20b-BF16` en BF16, lo que requiere memoria para el modelo base completo mas el adaptador LoRA (rango 64).
- GPU recomendadas: el entrenamiento se realizo en una B200 (15,5 minutos). Para inferencia se indica "one GPU" en el comando de reproduccion, sin modelo concreto.
- Cabe en consumer GPU: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM dentro de la imagen Halo (`public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.1`), con `--enable-lora --max-lora-rank 64 --lora-modules fairplay=cajpany/gpt-oss-20b-fairplay-legal-moves-lora`, plantilla `jinja-templates/gpt-oss/gpt-oss-harmony.jinja`, `--enable-auto-tool-choice`, parser de tool calling `gpt_oss_text` y parser de razonamiento `openai_gptoss`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cajpany/gpt-oss-20b-fairplay-legal-moves-lora | Adaptador LoRA sobre gpt-oss-20b | No disponible | 14,6 % ilegales; 8,3 legales/partida | Apache 2.0 | Hugging Face (21 descargas) |
| unsloth/gpt-oss-20b-BF16 (base) | gpt-oss-20b | No disponible | 25,9 % ilegales; 5,0 legales/partida | No disponible en la informacion | Hugging Face |
| Base + regla en system prompt | gpt-oss-20b | No disponible | 15,1 % ilegales; 6,5 legales/partida | No disponible en la informacion | No aplica (configuracion) |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Mas partidas terminan por respuesta sobre el limite de 16k tokens (53 frente a 32): el modelo entrenado juega mas turnos porque resigna menos (23 partidas frente a 53) y razona mas antes de mover (mediana de unos 8,6k frente a 4,9k caracteres).
- Los resultados se midieron en un unico harness de juego y contra un unico motor de ajedrez oponente; los movimientos ilegales se reducen, no se eliminan.
- Una variante DPO sobre los mismos datos empeoro los resultados y no es este adaptador.
- El adaptador depende de la plantilla harmony y de los parsers de tool calling y razonamiento de la imagen vLLM de Halo; servirlo con otra configuracion puede degradar el comportamiento.
- La evaluacion de desarrollo de 30 partidas no mostro cambio significativo (21,8 % → 19,6 %), lo que indica variabilidad entre configuraciones de evaluacion.
- Sesgos conocidos, riesgo de alucinacion general y restricciones de idioma: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/cajpany/gpt-oss-20b-fairplay-legal-moves-lora
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/cajpany/fairplay-chess-legal-moves
- Writeup con metodo, analisis y graficas: https://huggingface.co/spaces/cajpany/fairplay-chess
- Repositorio Halo (whitecircle): https://github.com/whitecircle/halo
- Repositorio Halo (ik-labs, rama work): https://github.com/ik-labs/halo/tree/work
