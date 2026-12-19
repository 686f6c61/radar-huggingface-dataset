# CKL/agent-armageddon-t2-sft-ckpts

## Resumen

CKL/agent-armageddon-t2-sft-ckpts es un repositorio de checkpoints de ajuste supervisado (SFT) construidos sobre mistralai/Ministral-3-3B-Base-2512, un modelo de 3.000 millones de parametros. El autor, CKL, entrena estos checkpoints como parte de un experimento de investigacion denominado Agent Armageddon: ensenar a un modelo pequeno a jugar a un juego de artilleria 2D por turnos inspirado en Worms Armageddon, usando como profesor a Mistral Small 4 (119B) y tecnicas de self-play con recompensas verificables (GRPO estilo SPIRAL).

El repositorio contiene unicamente los checkpoints de la primera fase (SFT con movimientos del profesor), desde el paso 25 hasta el paso 207, en incrementos de 25 pasos. El modelo final de la investigacion (Ministral-3B-Armageddon-0.1) se publica en otro repositorio y corresponde al checkpoint step-0120 tras la fase de self-play. Este repo no esta tuneado para uso general: es material de investigacion para reproducir la evaluacion y continuar el entrenamiento.

La relevancia del experimento radica en la pregunta de investigacion: si el aprendizaje por refuerzo con recompensas verificables y self-play en un juego de fisica transfiere capacidades a benchmarks de razonamiento. Los resultados reportados indican que no hay transferencia positiva (la puntuacion de transferencia baja de 0,368 a 0,321), aunque la habilidad en el juego si mejora notablemente respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Ministral 3 3B Base; detalles de capas no disponibles) |
| Parametros totales | 3B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | mistralai/Ministral-3-3B-Base-2512 (revision 6f9c4b12a95b139af68670a6713616b757923735) |
| Tamano del repositorio | 69,3 GB |
| Checkpoints incluidos | ckpt/step-0025 a ckpt/step-0207, cada 25 pasos |
| Metadatos | MANIFEST.json con tamano y sha256 por fichero |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Ministral 3 3B Base, sobre el que se aplica un ajuste supervisado (SFT) en dos etapas documentadas. La primera etapa genera 2.180 muestras de turnos del profesor Mistral Small 4 (119B, con razonamiento desactivado) jugando contra si mismo durante 712 partidas en 8 tipos de mapa. Se descartan los empates, se conservan solo los movimientos del ganador y se eliminan los disparos que causan mas dano al tirador que al enemigo. Existe un segundo conjunto de datos con prompt de fisica que contiene 259 movimientos.

El entrenamiento SFT usa batch size 32, learning rate 1e-5 y guarda checkpoints cada 25 pasos hasta el paso 207. Cada actualizacion equivale a 2 pasos de optimizador. El paso 25 es el punto de partida de la fase de self-play GRPO: es el checkpoint con menor perdida de transferencia tras haber aprendido ya el formato del juego. El paso 207 juega mejor contra el bot (0,215 frente a 0,123) pero pierde mas transferencia (0,233 frente a 0,296).

La fase posterior de self-play (no incluida en este repositorio, sino en Ministral-3B-Armageddon-0.1) adapta SPIRAL y GameSmith: el modelo juega contra si mismo en mapas nuevos, se entrena un asiento y cada mapa se juega dos veces (una desde cada asiento). La recompensa es por partida: +1 victoria, 0 empate, -1 derrota y -1,5 si el movimiento es invalido. Los turnos se resuelven en paralelo para eliminar la ventaja del primer jugador.

## Capacidades

- Generacion de texto en el dominio especifico del juego de artilleria 2D (seleccion de potencia y angulo, movimiento, salto).
- Razonamiento multi-turno dentro de partidas de hasta 8,7 rondas en los checkpoints finales.
- Aprendizaje de formato estructurado: los movimientos invalidos caen del 77 % en el modelo base al 0,9 % en el checkpoint final con self-play.
- Capacidades de transferencia general (matematicas, fisica, conocimiento general, planificacion, razonamiento espacial) medidas con 1.275 items de 12 benchmarks publicos, aunque sin mejora respecto al base.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Las etiquetas think no aparecen mencionadas en la model card.

## Casos de uso

- Investigacion en RLVR y self-play: el repositorio permite reproducir la curva de SFT y continuar el entrenamiento GRPO desde el paso 25, el punto de partida documentado de la fase de self-play.
- Evaluacion controlada de transferencia: los checkpoints intermedios permiten medir como evoluciona la puntuacion de transferencia (0,296 en el paso 25 frente a 0,233 en el paso 207) a medida que el modelo aprende el juego.
- Benchmark de agentes en juegos de fisica: sirve como linea base para comparar metodos de RL con recompensas verificables en dominios donde el resultado es verificable de forma automatica.
- Estudio de formatos de salida: los datos de movimientos invalidos (77 % base, 4,7 % paso 25, 1,1 % paso 207) permiten analizar la adquisicion de formatos estructurados mediante SFT.
- Reproduccion de experimentos: el MANIFEST.json con sha256 por fichero y la instruccion de evaluacion (eval_fresh.py con semilla fija) facilitan la replicacion exacta.
- Analisis de colapso de diversidad: la metrica de respuestas en bucle (43 % en el base, 12 % en el modelo final segun el juez de White Circle) permite estudiar degeneracion en modelos pequenos.
- Demostracion interactiva: el Space agent-armageddon-play permite a terceros jugar contra el modelo final para inspeccion cualitativa del comportamiento.

## Benchmarks y rendimiento

Resultados reportados en la model card (240 partidas contra el bot, 1.275 items de transferencia):

| Metrica | Base | SFT 25 pasos | SFT 207 pasos | SFT 25 + self-play 60 updates | Profesor (119B) |
|---|---|---|---|---|---|
| Puntuacion vs bot | 0,004 | 0,123 | 0,215 | 0,167 | 0,129 |
| Respuestas invalidas | 77 % | 4,7 % | 1,1 % | 0,9 % | 4,2 % |
| Tasa de acierto | 1,2 % | 7,9 % | 9,0 % | 7,4 % | 11,2 % |
| Duracion de partida, rondas | 0,3 | 6,5 | 8,1 | 8,7 | 6,0 |
| Longitud de respuesta, tokens | 2.498 | 1.038 | 925 | 937 | 1.060 |
| Transferencia | 0,368 | 0,296 | 0,233 | 0,321 | no disponible |
| Game QA, 200 preguntas | 1,5 % | 3,4 % | no medido | 3,3 % | 7,5 % |
| Respuestas en bucle (juez, 100 respuestas) | 43 % | no disponible | no disponible | 12 % | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo de 3B en precision completa (fp16) requiere aproximadamente 6 GB de VRAM mas memoria para el contexto; en cuantizacion de 8 bits o 4 bits el requisito baja, pero no se documentan cuantizaciones publicadas para este repositorio.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; el modelo base de 3B es compatible en teoria con GPUs de consumo de 8 GB o mas en cuantizacion, pero este repositorio no publica pesos cuantizados.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. La evaluacion se realiza con el script eval_fresh.py del repositorio de codigo crater-live/tools/.
- Latencia y throughput: no disponibles.
- Nota de almacenamiento: el repositorio ocupa 69,3 GB por contener multiples checkpoints en safetensors; descargar un solo checkpoint (ckpt/step-NNNN) reduce el espacio necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el juego (score vs bot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CKL/agent-armageddon-t2-sft-ckpts (step 207) | 3B | no disponible | 0,215 | apache-2.0 | Hugging Face |
| CKL/Ministral-3B-Armageddon-0.1 | 3B | no disponible | 0,167 | apache-2.0 | Hugging Face |
| mistralai/Ministral-3-3B-Base-2512 | 3B | no disponible | 0,004 | no disponible en la informacion proporcionada | Hugging Face |
| Profesor Mistral Small 4 | 119B | no disponible | 0,129 | no disponible en la informacion proporcionada | no disponible |

La comparativa con modelos de proposito general de 3B no es significativa porque estos checkpoints no estan tuneados para uso general y no se han medido en benchmarks estandar.

## Limitaciones y advertencias

- No tuneado para uso general: la model card lo indica explicitamente. No debe usarse como modelo conversacional ni para tareas fuera del juego.
- Sin transferencia positiva: la puntuacion de transferencia cae de 0,368 (base) a 0,321 (modelo final), por lo que el entrenamiento en el juego no mejora capacidades de razonamiento general.
- Riesgo de alucinacion y respuestas en bucle: el 12 % de respuestas del modelo final fueron clasificadas como bucles por el juez de White Circle, frente al 43 % del base.
- Idiomas no documentados: la model card no especifica idiomas soportados.
- Longitud de contexto no documentada: no se puede asumir el contexto del modelo base sin verificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe revisarse antes de redistribuir.
- Repositorio de investigacion: el contenido son checkpoints intermedios con proposito de reproducibilidad; no se garantiza estabilidad de la API ni soporte.
- Game QA muy debil: el modelo acierta entre el 1,5 % y el 3,4 % de las 200 preguntas retenidas sobre el juego, muy por debajo del 7,5 % del profesor.
- Evaluacion dependiente del entorno: las metricas de juego requieren el simulador y el bot del repositorio crater-live; no son comparables fuera de ese entorno.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CKL/agent-armageddon-t2-sft-ckpts
- Modelo final: https://huggingface.co/CKL/Ministral-3B-Armageddon-0.1
- Informe interactivo y demo: https://huggingface.co/spaces/CKL/agent-armageddon-report
- Jugar contra el modelo: https://huggingface.co/spaces/CKL/agent-armageddon-play
- Activos del proyecto: https://huggingface.co/datasets/CKL/agent-armageddon-assets
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Referencias citadas en la model card: arxiv:2506.24119, arxiv:2610.13995, arxiv:2506.08011, arxiv:2604.17696, arxiv:2505.19914, arxiv:2604.11805, arxiv:2505.24760, arxiv:2609.34214, arxiv:2510.15414, arxiv:2610.06204, arxiv:2601.16276, arxiv:2601.08584
- Video de referencia del juego: https://www.youtube.com/watch?v=05SbgPklysM
