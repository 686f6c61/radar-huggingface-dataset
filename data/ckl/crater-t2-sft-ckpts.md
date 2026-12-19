# CKL/crater-t2-sft-ckpts

## Resumen

CKL/crater-t2-sft-ckpts es un repositorio de checkpoints de ajuste supervisado (SFT) sobre el modelo base mistralai/Ministral-3-3B-Base-2512, desarrollado por el usuario CKL (@C-K-Loan) en el contexto de la competicion White Circle Halo. El repositorio contiene los pesos intermedios del entrenamiento (pasos 25 a 207, en incrementos de 25) de un agente entrenado para jugar a un juego de artilleria fisica en 2D inspirado en Worms Armageddon, donde dos gusanos se mueven y disparan por turnos con potencia y angulo afectados por gravedad y viento.

El objetivo del proyecto es estudiar si el entrenamiento con recompensas verificables (RLVR) y auto-juego estilo SPIRAL en un juego de fisica transfiere capacidades a benchmarks de razonamiento. Los resultados publicados indican que el modelo mejora drasticamente en la tarea del juego (puntuacion frente a un bot guionizado de 0,004 a 0,215 en el paso 207) pero no muestra transferencia positiva a los 1.275 items de evaluacion de 12 benchmarks publicos (la transferencia baja de 0,368 a 0,321).

El modelo final de la serie, Ministral-3B-Armageddon-0.1 (carpeta ckpt/step-0120), se entreno con Halo por unos 45 dolares. El autor advierte explicitamente que estos checkpoints no estan ajustados para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Ministral 3 3B Base) |
| Parametros totales | 3B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-3B-Base-2512 (revision 6f9c4b12a95b139af68670a6713616b757923735) y se entrena en dos fases con un total de 145 pasos de optimizador. La primera fase es SFT sobre 2.180 movimientos ganadores generados por el profesor (Mistral Small 4, 119B, con razonamiento desactivado) tras 712 partidas de auto-juego en 8 tipos de mapa; se descartan empates, se retienen los movimientos del ganador y se eliminan disparos que danan mas al tirador que al enemigo. El entrenamiento usa batch size 32 y LR 1e-5, con checkpoints cada 25 pasos hasta el paso 207.

La segunda fase es auto-juego estilo SPIRAL GRPO, inspirado en SPIRAL y GameSmith: el modelo juega contra si mismo en un mapa nuevo cada partida, con una sola posicion entrenada y cada mapa jugado dos veces (una desde cada asiento). La recompensa es +1 por victoria, 0 por empate, -1 por derrota y -1,5 si hay movimiento invalido. Los turnos se ejecutan en paralelo para eliminar la ventaja del primer jugador. El autor continua la fase de RL desde el paso 25 porque ya ha aprendido el formato del juego y conserva la menor perdida en transferencia.

## Capacidades

- Generacion de texto y razonamiento en el dominio especifico del juego de artilleria 2D.
- Produccion de acciones estructuradas de juego (potencia y angulo de disparo, movimiento, salto) en formato valido.
- Planificacion de turnos con razonamiento multi-paso dentro del juego.
- Reduccion de respuestas en bucle: del 43% en el modelo base al 12% en el checkpoint final segun el juez White Circle.
- Capacidades generales de chat, codigo, matematicas o tool calling: no disponibles en la informacion proporcionada; el autor indica que no esta ajustado para uso general.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en RLVR y transferencia de razonamiento: el repositorio sirve como material reproducible para estudiar si el auto-juego en juegos de fisica mejora benchmarks de razonamiento; incluye 1.275 items de transferencia de 12 benchmarks y 6.700 preguntas de QA del motor con 300 reservadas.
- Desarrollo de agentes para juegos de fisica 2D: el modelo produce acciones de potencia y angulo con una tasa de movimientos invalidos del 0,9% en el checkpoint final, adecuado para integrarse en un motor de juego con turnos paralelos.
- Evaluacion comparativa de checkpoints intermedios: el repositorio permite reproducir la curva de rendimiento entre los pasos 25 y 207 mediante el script eval_fresh.py, util para estudiar el equilibrio entre dominio de formato y transferencia.
- Investigacion sobre colapso de transferencia: los datos muestran que la transferencia cae de 0,368 (base) a 0,233 (SFT 207 pasos) y recupera parcialmente a 0,321 con auto-juego, lo que lo convierte en un caso de estudio sobre especializacion excesiva.
- Demo interactiva para validacion cualitativa: el Space agent-armageddon-play permite jugar contra el modelo y observar su comportamiento en partidas reales.
- Referencia de coste de entrenamiento: el proyecto documenta un coste de 45 dolares para entrenar un agente de 3B que iguala en fiabilidad a un profesor de 119B en la tarea del juego, util como linea base para proyectos de RL con presupuesto reducido.
- Analisis de respuestas en bucle y fiabilidad: la metrica del juez White Circle (43% a 12%) permite estudiar tecnicas de SFT y RL para reducir degeneracion en modelos pequenos.

## Benchmarks y rendimiento

| Metrica | Base | SFT 25 pasos | SFT 207 pasos | SFT 25 + auto-juego 60 updates | Profesor (119B) |
|---|---|---|---|---|---|
| Puntuacion vs bot | 0,004 | 0,123 | 0,215 | 0,167 | 0,129 |
| Respuestas invalidas | 77% | 4,7% | 1,1% | 0,9% | 4,2% |
| Tasa de acierto | 1,2% | 7,9% | 9,0% | 7,4% | 11,2% |
| Duracion de partida (rondas) | 0,3 | 6,5 | 8,1 | 8,7 | 6,0 |
| Longitud de respuesta (tokens) | 2.498 | 1.038 | 925 | 937 | 1.060 |
| Transferencia (1.275 items) | 0,368 | 0,296 | 0,233 | 0,321 | no disponible |
| Game QA (200 preguntas) | 1,5% | 3,4% | no medido | 3,3% | 7,5% |
| Respuestas en bucle (juez White Circle, 100 respuestas) | 43% | no disponible | no disponible | 12% | no disponible |

La evaluacion se realizo con 240 partidas contra el bot guionizado (30 por cada uno de los 8 tipos de mapa) y 1.275 items de transferencia de 12 benchmarks publicos. El conjunto Game QA contiene 6.700 preguntas verificadas por el motor, con 300 reservadas; el autor senala que es demasiado dificil tanto para el estudiante (1-4%) como para el profesor (7,5%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, un modelo de 3B en fp16 requiere aproximadamente 6 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2 GB, pero estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor proporciona el script eval_fresh.py dentro del repositorio de codigo crater-live para evaluacion; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 69,3 GB, con carpetas ckpt/step-NNNN/ que contienen solo pesos y un MANIFEST.json con tamano y sha256 por archivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CKL/crater-t2-sft-ckpts | 3B | no disponible | Puntuacion vs bot 0,215 (SFT 207); transferencia 0,233-0,321 | Apache 2.0 | Hugging Face |
| Ministral-3-3B-Base-2512 | 3B | no disponible | Puntuacion vs bot 0,004; transferencia 0,368 | no disponible | Hugging Face |
| Mistral Small 4 (profesor) | 119B | no disponible | Puntuacion vs bot 0,129; acierto 11,2%; transferencia no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) para estos modelos en la informacion proporcionada, por lo que la comparativa se limita a las metricas del dominio del juego y de transferencia publicadas por el autor.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo no esta ajustado para uso general; su utilidad fuera del juego de artilleria es limitada.
- No hay transferencia positiva a benchmarks de razonamiento: la transferencia cae de 0,368 en el base a 0,321 en el checkpoint final con auto-juego, y a 0,233 en el SFT de 207 pasos.
- El rendimiento en Game QA es bajo (3,3% en el checkpoint final frente al 7,5% del profesor), lo que indica comprension limitada de la fisica del motor.
- Tasa de acierto inferior a la del profesor (7,4% frente a 11,2%): el modelo iguala al profesor en fiabilidad (respuestas invalidas 0,9% frente a 4,2%) pero no en punteria.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado de forma general; el 12% de respuestas en bucle segun el juez White Circle indica degeneracion residual.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la utilidad practica fuera del dominio del juego es muy reducida.
- Los checkpoints son pesos intermedios de investigacion; el autor recomienda usar ckpt/step-0120 (Ministral-3B-Armageddon-0.1) como modelo final.
- El repositorio ocupa 69,3 GB por acumular multiples checkpoints; la descarga completa puede ser costosa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CKL/crater-t2-sft-ckpts
- Modelo final: https://huggingface.co/CKL/Ministral-3B-Armageddon-0.1
- Informe interactivo y demo: https://huggingface.co/spaces/CKL/agent-armageddon-report
- Jugar contra el modelo: https://huggingface.co/spaces/CKL/agent-armageddon-play
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Articulos citados por el autor:
  - https://arxiv.org/abs/2506.24119 (SPIRAL)
  - https://arxiv.org/abs/2610.13995 (GameSmith)
  - https://arxiv.org/abs/2506.08011
  - https://arxiv.org/abs/2604.17696
  - https://arxiv.org/abs/2505.19914
  - https://arxiv.org/abs/2604.11805
  - https://arxiv.org/abs/2505.24760
  - https://arxiv.org/abs/2609.34214
  - https://arxiv.org/abs/2510.15414
  - https://arxiv.org/abs/2610.06204
  - https://arxiv.org/abs/2601.16276
  - https://arxiv.org/abs/2601.08584
