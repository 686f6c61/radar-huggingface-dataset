# Arisp/chess-pgn-2400plus-seed1

## Resumen

chess-pgn-strong-seed1 (publicado originalmente como chess-pgn-2400plus-seed1) es un transformer de 51 millones de parametros desarrollado por Arisp que modela partidas de ajedrez en formato PGN a nivel de caracter. Predice el siguiente caracter de la notacion de una partida a partir del texto previo, lo que le permite imitar el estilo de jugadores con ELO 2400+ durante la generacion de movimientos. Es un modelo de investigacion centrado en la modelizacion de lenguaje aplicada al ajedrez, no un motor de ajedrez.

Se trata de un control de reproducibilidad: entrena la misma arquitectura que chess-pgn-strong sobre las mismas 10 millones de partidas de Lichess con ambos jugadores por encima de 2400, pero con una semilla aleatoria distinta (seed 1 frente a seed 0) y un esquema de learning rate ligeramente diferente (coseno unico de 250.000 pasos frente a 200.000 mas fine-tuning). Su relevancia actual reside en que permite medir la varianza propia del entrenamiento: cualquier comparacion entre chess-pgn-strong y otro modelo solo es significativa si la diferencia supera la observada frente a esta semilla alternativa.

El checkpoint final corresponde al mejor loss de validacion, alcanzado en el paso 242.500 de 250.000, con 0,3566 bits por caracter (0,2472 nats) sobre 5.000 partidas reservadas, ligeramente mejor que los 0,3622 bits del modelo original. El repositorio ocupa 0,2 GB y se distribuye en safetensors con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer character-level (decodificador autorregresivo) especifico para PGN de ajedrez |
| Parametros totales | 50.997.248 (51 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 caracteres |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16/safetensors sin variantes cuantizadas) |
| Idiomas soportados | No disponible (dominio restringido a notacion PGN de ajedrez, no es un modelo multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors + config.json + modulo pgn_model.py) |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo a nivel de caracter que procesa ventanas de 1.024 caracteres de notacion PGN, cada una comenzando al inicio de una partida. Aprende por entropia cruzada de siguiente caracter sobre un corpus de 10.000.000 partidas de Lichess donde ambos jugadores tenian rating 2400+. La arquitectura exacta (numero de capas, dimension del modelo, cabezas de atencion) se define en el `config.json` del repositorio, bajo la clave `architecture`, y se instancia con la clase `PGNTransformer` incluida en el paquete.

El entrenamiento uso AdamW (betas 0,9/0,95, weight decay 0,1), precision bf16 y una GPU NVIDIA B200, con lotes de 128 ventanas (131.072 caracteres) por paso. El learning rate fue 2e-4 tras 2.000 pasos de warmup, con decaimiento coseno hasta 2e-5 a lo largo de 250.000 pasos en una unica ejecucion sin early stopping. La principal diferencia con chess-pgn-strong, ademas de la semilla, es el esquema de entrenamiento: aquel modelo uso un coseno de 200.000 pasos seguido de tres reinicios breves de fine-tuning, mientras que este ejecuta un unico coseno de 250.000 pasos. No se empleo RLHF ni DPO; el ajuste posterior mediante self-play o aprendizaje de movimientos ganadores se reserva a variantes separadas del catalogo del autor (sufijos `-rl` y `-selfplay`).

## Capacidades

- Generacion de movimientos de ajedrez en notacion algebraica estandar (SAN) condicionada por el historial de la partida en PGN, a traves de la funcion `generate_moves` del modulo incluido.
- Modelizacion de texto caracter a caracter especifica del dominio PGN: predice caracteres de la notacion, no lenguaje natural.
- Generacion condicionada con temperatura configurable (incluye decodificacion determinista con `temperature=0.0`).
- Verificacion de legalidad externa: la funcion de generacion reintenta hasta cinco veces si el movimiento emitido es ilegal y devuelve `None` si todos fallan.
- Capacidad de imitar el estilo de jugadores 2400+, incluidos sus errores.
- No soporta tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso explicito.
- No es multilingue: solo maneja la sintaxis de PGN y el ajedrez.

## Casos de uso

- Analisis de estilo de juego: dado un PGN real, el modelo puede muestrear continuaciones coherentes con el patron de jugadores 2400+ y compararlas con la partida original para estudiar desviaciones de estilo.
- Generacion de partidas sinteticas de nivel alto: produciendo movimientos con la funcion `generate_moves` y la placa `python-chess`, se pueden crear partidas de entrenamiento o pruebas con distribuciones de movimientos cercanas a las humanas de elite.
- Reproducibilidad y control experimental en investigacion: usar el par chess-pgn-strong / chess-pgn-strong-seed1 para fijar una cota de ruido de entrenamiento antes de evaluar mejoras de arquitectura o de datos.
- Baselines en modelizacion de lenguaje estructurado: su loss en bits por caracter sobre PGN (0,3566 bpc) sirve como referencia para comparar tecnicas de tokenizacion (caracter vs. token por movimiento, como chess-pgn-strong-twin) y curricula de aprendizaje.
- Evaluacion de estrategias de decodificacion: con temperatura y muestreo configurables, permite estudiar diversidad y legalidad de las continuaciones generadas frente a motores clasicos.
- Prototipado de interfaces de estudio de partidas: combinado con `python-chess` para validar movimientos, se puede integrar en herramientas de analisis pedagogico que sugieran continuaciones plausibles de alto nivel.
- Docencia e investigacion sobre ajedrez y aprendizaje automatico: ilustra como un transformer de 51 M entrenado solo por siguiente caracter captura gramatica de PGN y regularidades de politica ajedrecistica.

## Benchmarks y rendimiento

El unico resultado publicado en la model card es el loss de validacion sobre 5.000 partidas reservadas:

| Metrica | chess-pgn-strong-seed1 | chess-pgn-strong (seed 0) |
|---|---|---|
| Loss de validacion (bits por caracter) | 0,3566 | 0,3622 |
| Loss de validacion (nats por caracter) | 0,2472 | 0,2511 |
| Estabilidad del loss en los ultimos 10.000 pasos | < 0,0005 nats de variacion | No disponible |

No se han publicado resultados de benchmarks de fuerza de juego (ELO, puzzles) ni de MMLU, HumanEval o GSM8K en la informacion disponible. El autor indica explicitamente que el modelo no se ha evaluado en partidas ni en problemas de ajedrez.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 100-120 MB en bf16 (51 M de parametros) mas la sobrecarga de la ventana de 1.024 caracteres; con cuantizacion a 8 bits o 4 bits, por debajo de 60 MB y 35 MB respectivamente, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU consumer reciente sirve; el ejemplo de la model card ejecuta directamente en CPU (`dev="cpu"`). Una RTX 4090 o una RTX 3090 esta sobrada para lotes grandes; en A100 o H100, el cuello de botella es la latencia del bucle de decodificacion caracter a caracter, no la memoria.
- Compatibilidad con GPU consumer: si, cabe con holgura en GTX 1060 o superiores, y tambien en CPU.
- Opciones de despliegue: el propio paquete del repositorio con PyTorch y `safetensors` es la via principal (`snapshot_download`, `PGNTransformer`, `generate_moves`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no existir variantes GGUF, esas rutas no estan soportadas oficialmente.
- Latencia y throughput: no disponible. El modelo genera caracter a caracter con una ventana de 1.024, lo que en practica puede requerir numerosas llamadas de decodificacion por movimiento; el autor no publica cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Loss de validacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| chess-pgn-strong-seed1 (este) | 51 M | 1.024 caracteres | Transformer caracter-a-caracter sobre PGN, semilla 1, coseno de 250.000 pasos | 0,3566 bpc (0,2472 nats) | MIT | Publico en Hugging Face |
| chess-pgn-strong | 51 M | 1.024 caracteres | Igual arquitectura y datos, semilla 0, coseno de 200.000 pasos mas fine-tuning | 0,3622 bpc (0,2511 nats) | MIT | Publico en Hugging Face |
| chess-pgn-strong-twin | No disponible | No disponible | Mismo corpus, lee la partida movimiento a movimiento en lugar de caracter a caracter | No disponible | No disponible | Publico en Hugging Face |
| chess-board-strong | No disponible | No disponible | Predice sobre la posicion actual del tablero, no sobre el texto PGN | No disponible | No disponible | Publico en Hugging Face |

El autor recomienda usar chess-board-strong o chess-board-weak como punto de partida si no se conoce el catalogo; los modelos PGN se orientan a investigacion sobre lectura de partidas como texto.

## Limitaciones y advertencias

- Conoce la posicion unicamente por el historial de movimientos en texto; no tiene acceso al tablero ni a las reglas codificadas, y ocasionalmente emite movimientos ilegales (la funcion de generacion reintenta hasta cinco veces y devuelve `None` si falla).
- Ventana rigida de 1.024 caracteres: aproximadamente a partir del movimiento 80-100 la partida ya no cabe en el contexto.
- Imita a jugadores 2400+, incluidos sus errores; no es un motor de ajedrez y no garantiza calidad tactica ni estrategica.
- No ha sido evaluado en partidas ni en puzzles, por lo que no hay evidencia publicada de fuerza de juego medida (ELO).
- Sesgos y composicion: el entrenamiento proviene exclusivamente de partidas de Lichess con ambos jugadores por encima de 2400, por lo que el estilo reflecta la distribucion de aperturas, ritmos y poblacion de esa plataforma.
- Uso comercial permitido por licencia MIT, pero el autor no ofrece garantias de idoneidad; al ser un modelo de investigacion orientado a la imitacion de PGN, su uso en produccion requiere validacion propia y capa de verificacion de legalidad.
- No dispone de informacion de parametros de arquitectura detallada en la model card mas alla del tamaño y la ventana; cualquier calculo de latencia o coste debe validarse en el `config.json` real.
- La informacion del modelo indica que algunas variantes del catalogo son privadas; esta ficha solo cubre el checkpoint publico `Arisp/chess-pgn-2400plus-seed1`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arisp/chess-pgn-2400plus-seed1
- chess-pgn-strong (modelo base): https://huggingface.co/Arisp/chess-pgn-strong
- chess-pgn-strong-twin: https://huggingface.co/Arisp/chess-pgn-strong-twin
- chess-pgn-strong-rl: https://huggingface.co/Arisp/chess-pgn-strong-rl
- chess-pgn-weak: https://huggingface.co/Arisp/chess-pgn-weak
- chess-pgn-weak-twin: https://huggingface.co/Arisp/chess-pgn-weak-twin
- chess-pgn-weak-rl: https://huggingface.co/Arisp/chess-pgn-weak-rl
- chess-board-strong: https://huggingface.co/Arisp/chess-board-strong
- chess-board-strong-twin: https://huggingface.co/Arisp/chess-board-strong-twin
- chess-board-strong-rl: https://huggingface.co/Arisp/chess-board-strong-rl
- chess-board-strong-5ep: https://huggingface.co/Arisp/chess-board-strong-5ep
- chess-board-strong-5ep-reply: https://huggingface.co/Arisp/chess-board-strong-5ep-reply
- chess-board-weak: https://huggingface.co/Arisp/chess-board-weak
- chess-board-weak-rl: https://huggingface.co/Arisp/chess-board-weak-rl
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
