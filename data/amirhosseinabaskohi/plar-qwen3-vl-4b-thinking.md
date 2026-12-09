# AmirhosseinAbaskohi/PLAR-Qwen3-VL-4B-Thinking

## Resumen

PLAR-Qwen3-VL-4B-Thinking es un adaptador LoRA publicado por Amirhossein Abaskohi sobre el modelo base Qwen/Qwen3-VL-4B-Thinking. Su propuesta central es sustituir el razonamiento en lenguaje natural por razonamiento en espacio latente: en cada decision el agente recibe unicamente una captura de pantalla del puzle, ejecuta 10 pasos latentes continuos y emite solo la accion (por ejemplo `Action: LEFT`), sin generar tokens de cadena de pensamiento. El modelo se entrena para que esos latentes funcionen como un pequeno world model que anticipa las consecuencias de sus movimientos.

El modelo resuelve el problema del coste computacional del razonamiento explicito en agentes visuales: el base sin ajuste consume unos 4.000 tokens de pensamiento por movimiento y resuelve el 4,4% de los puzles mas dificiles, mientras que PLAR emplea 10 vectores latentes por movimiento y alcanza el 66,7% en el mismo conjunto de evaluacion. Ademas, incorpora memoria latente entre decisiones, lo que le permite resolver puzles en los que la informacion completa solo se muestra una vez.

El checkpoint publicado es el resultado final de tres fases de entrenamiento (lookahead latente, memoria latente entre pasos y RL con GRPO) y esta pensado para investigacion en agentes visuales, razonamiento latente y modelos del mundo, no como modelo de proposito general. El repositorio ocupa 0,6 GB (adaptador LoRA, no pesos completos) y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con adaptador LoRA, proyeccion de entrada latente, modulos de memoria y cabezas world-model |
| Parametros totales | no disponible (adaptador LoRA sobre Qwen3-VL-4B-Thinking; el base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 0,6 GB, compatible con el ecosistema Hugging Face/PEFT) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3-VL-4B-Thinking, un transformer multimodal con torre de vision (congelada durante el ajuste) y un modelo de lenguaje de 4B parametros. Sobre el se anaden: un adaptador LoRA de rango 64 y alpha 128 con dropout 0,05 aplicado a `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`; una proyeccion de entrada latente con un slot embedding por posicion; modulos de memoria; y cabezas world-model que solo se usan en entrenamiento y para analisis. Cada decision ejecuta `(k + 1) * m = 10` pasos latentes (k = 4 grupos de lookahead, m = 2 latentes por grupo): cada paso realimenta el ultimo estado oculto como siguiente embedding de entrada, sin generar tokens. Los latentes se insertan en el bloque de etiquetas think del modelo. La respuesta se calcula a traves de un cuello de botella: los tokens de respuesta solo pueden atender a los latentes y a si mismos, de modo que toda la informacion util debe pasar por el espacio latente. La salida se limita a unos 12 tokens (`Action: <accion>`).

El entrenamiento se divide en tres fases. La primera es lookahead latente supervisado: se predicen, para cada grupo latente, el tablero tras j movimientos del plan optimo del solver, el siguiente movimiento de ese plan, la distancia al objetivo y si la posicion es un callejon sin salida; se usa profundidad aleatoria 0..k por paso para permitir mas pasos latentes en test. La segunda anade memoria latente entre decisiones con ventanas de 4 decisiones consecutivas y gradientes a traves de la memoria, durante 1 epoca. La tercera aplica GRPO durante 60 iteraciones, con 32 puzles nuevos por iteracion jugados 8 veces cada uno, recompensa binaria (1 si resuelve dentro del limite de pasos), ventajas normalizadas por grupo, gradiente de politica solo sobre los tokens de accion, sin termino KL y learning rate 5e-6; los tokens de accion se muestrean a temperatura 1.0 y los latentes permanecen deterministas. Los datos de entrenamiento son puzles renderizados como imagenes: Sokoban 6x6 (2 a 10 movimientos optimos), sliding puzzle 3x3 y 4x4, Lights Out 3x3 a 5x5, Torre de Hanoi con 4 a 6 discos, laberintos 7x7 y 9x9, y dos puzles de memoria (laberinto mostrado completo solo en la primera pantalla y juego de cartas con volteo). La evaluacion se excluye del entrenamiento por estado del puzle, no solo por semilla.

## Capacidades

- Razonamiento visual en espacio latente: 10 vectores latentes continuos por decision en lugar de miles de tokens de texto.
- Toma de decisiones secuenciales en puzles visuales: Sokoban, sliding puzzle, Lights Out, Torre de Hanoi y laberintos.
- Memoria latente entre pasos: retiene el estado del tablero aunque parte de la informacion ya no este en pantalla.
- World model implicito: los latentes codifican el tablero actual y los tableros futuros del plan optimo (decodificables mediante las cabezas incluidas en el checkpoint).
- Test-time scaling en espacio latente: aumentar los pasos imaginados en inferencia mejora el rendimiento en puzles mas dificiles, incluso por encima de la profundidad vista en entrenamiento.
- Salida compacta de accion (maximo aproximado de 12 tokens), sin cadena de pensamiento textual.
- Capacidad multimodal de entrada: imagen (captura del puzle) mas prompt de texto con reglas, contador de pasos y ultimas 10 acciones.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso fuera del bucle de juego del puzle.

## Casos de uso

- Investigacion en razonamiento latente: comparar el coste (10 latentes frente a ~4.000 tokens) y el rendimiento frente al base sin ajuste en tareas de planificacion visual.
- Agentes visuales en entornos con estado parcialmente observable: la memoria latente permite operar cuando la pantalla solo muestra una ventana del estado, como en el laberinto con vision de 3x3.
- Modelado del mundo para planificacion: usar las cabezas world-model del checkpoint para analizar como los latentes codifican tableros futuros y distancias al objetivo.
- Evaluacion de tecnicas de RL sin profesor: el pipeline GRPO con recompensa binaria y sin termino KL sirve como referencia reproducible para entrenar agentes que aprenden de su propia partida.
- Test-time scaling en latentes: experimentar con mas pasos de lookahead en inferencia para puzles de mayor profundidad, aprovechando el entrenamiento con profundidad aleatoria.
- Benchmark de eficiencia en agentes: medir la relacion entre tokens generados y tasa de exito en tareas de planificacion, usando PLAR como linea base de razonamiento compacto.
- Punto de partida para adaptar la tecnica a otros dominios visuales con estado discreto (juegos de tablero, entornos grid) mediante reentrenamiento del adaptador LoRA.

## Benchmarks y rendimiento

Tasa de exito (%) segun el paper: 100 niveles por conjunto de test, media de tres semillas. La reejecucion de este checkpoint individual puede dar cifras ligeramente distintas.

| Modelo | Razonamiento por movimiento | Puzles mas dificiles (7 conjuntos) | Puzles de memoria (4 conjuntos) |
|---|---|---|---|
| Qwen3-VL-4B-Thinking sin ajuste | ~4.000 tokens de pensamiento | 4,4 | no disponible |
| Ajuste solo de accion (mismos datos) | ninguno | 49,1 | 15,5 |
| Ajuste solo de accion + GRPO | ninguno | 52,9 | 21,0 |
| PLAR (este checkpoint) | 10 latentes | 66,7 | 75,8 |

Las ganancias son mayores en puzles mas largos o grandes que los vistos en entrenamiento: Torre de Hanoi con 7 discos, laberintos 11x11 y Sokoban con 11 a 18 movimientos optimos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 0,6 GB y requiere cargar el base Qwen3-VL-4B-Thinking en bf16 (aproximadamente 8 GB de pesos, mas overhead de activaciones y torre de vision).
- GPU recomendadas: no documentadas por el autor; por tamano del base, una GPU de 24 GB (RTX 4090, A10G, L4 con cuantizacion) es suficiente para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y previsiblemente en GPUs de 16 GB con cuantizacion del base.
- Opciones de despliegue: no documentadas; al ser un adaptador PEFT sobre Qwen3-VL, es compatible con el stack de Hugging Face (transformers + PEFT) y potencialmente con vLLM o TGI si soportan el base y el adaptador.
- Latencia y throughput: no disponibles. La salida esta limitada a unos 12 tokens de accion mas 10 pasos latentes por decision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento por movimiento | Puzles dificiles (%) | Puzles de memoria (%) | Licencia |
|---|---|---|---|---|---|---|
| PLAR-Qwen3-VL-4B-Thinking | 4B (base) + LoRA | no disponible | 10 latentes | 66,7 | 75,8 | Apache 2.0 |
| Qwen3-VL-4B-Thinking (base) | 4B | no disponible | ~4.000 tokens | 4,4 | no disponible | Apache 2.0 |
| Ajuste solo de accion + GRPO | 4B (base) + LoRA | no disponible | ninguno | 52,9 | 21,0 | no disponible |
| Ajuste solo de accion | 4B (base) + LoRA | no disponible | ninguno | 49,1 | 15,5 | no disponible |

Las dos alternativas de ajuste son variantes del mismo autor sobre los mismos datos, por lo que la comparativa es interna al paper. No se dispone de comparacion con otros agentes visuales de razonamiento latente en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: entrenado y evaluado exclusivamente en puzles grid (Sokoban, sliding, Lights Out, Hanoi, laberintos y dos puzles de memoria); no hay evidencia de generalizacion a otros dominios visuales.
- Idioma: solo ingles en los prompts y en la interfaz de texto.
- Salida limitada a acciones discretas de un vocabulario cerrado; no es un modelo de proposito general ni un chatbot.
- Riesgo de alucinacion en el world model: los latentes predicen tableros futuros y pueden desviarse del estado real; no se documenta una verificacion externa en produccion.
- Dependencia del solver y del motor de puzles durante el entrenamiento (etiquetas privilegiadas); replicar el pipeline requiere esos componentes.
- El checkpoint es un adaptador LoRA, no pesos completos: requiere cargar el base Qwen3-VL-4B-Thinking y el codigo del repositorio para reconstruir la proyeccion latente, la memoria y las cabezas.
- Los resultados publicados son media de tres semillas; la reejecucion de un unico checkpoint puede variar.
- Licencia Apache 2.0 permite uso comercial, pero el base Qwen3-VL-4B-Thinking tiene sus propios terminos que deben respetarse.
- Sin datos publicados de sesgos, robustez ante imagenes fuera de distribucion ni comportamiento con prompts adversarios.

## Enlaces

- Hugging Face: https://huggingface.co/AmirhosseinAbaskohi/PLAR-Qwen3-VL-4B-Thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Codigo: https://github.com/AmirAbaskohi/PLAR
- Paper: arXiv (enlace pendiente de publicacion segun la model card)
