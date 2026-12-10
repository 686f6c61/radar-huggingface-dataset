# n2h4/bishop

## Resumen

Bishop (identificador `n2h4/bishop`, variante `bishop_v2_180m`) es un transformer encoder-only para ajedrez "sin busqueda" (searchless) desarrollado por el usuario n2h4. Resuelve un problema muy concreto: jugar y resolver problemas de ajedrez con una sola pasada hacia delante, sin arbol de busqueda, sin lookahead y sin reglas de ajedrez codificadas a mano en la red. Es relevante porque demuestra que es posible superar a un modelo comparable con un presupuesto de parametros extremadamente ajustado.

El modelo tiene 986.675 parametros (menos de 1M) y un peso de 2,1 MB en safetensors, entrenado sobre 180 millones de posiciones de evaluaciones de Lichess. A pesar de su tamano, alcanza un 77,69% de acierto exacto en el benchmark de 10.000 puzles de DeepMind, frente al 74,61% de `d3xvn/pawn`, y le gana por +86,9 Elo en un match de 400 partidas.

La arquitectura incorpora innovaciones de eficiencia parametrica: weight-tied looping (5 bloques de dimension 128 repetidos 3 veces, 15 capas efectivas), sesgo posicional relativo 2D por cabeza, Smolgen factorizado de bajo rango, cabeza de politica bilineal con subpromociones y cabeza de valor categorica HL-Gauss. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only con weight-tied looping (5 bloques x 3 loops = 15 capas efectivas, dim=128) |
| Parametros totales | 986.675 (986K) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 casillas (entrada tablero canonico al lado a mover) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | No aplica (modelo de ajedrez) |
| Licencia | MIT |
| Formato de pesos | safetensors (2,1 MB) |

## Arquitectura y entrenamiento

Bishop es un transformer encoder-only sobre las 64 casillas, siempre canonicalizadas al lado que mueve. La innovacion central es el weight-tied looping: en lugar de 8 bloques estrechos unicos (dim=96), usa 5 bloques mas anchos (dim=128) repetidos 3 veces con un embedding de loop aprendido (`loop_emb`), lo que duplica aproximadamente la profundidad de propagacion tactica dentro del presupuesto de <1M parametros. Sustituye el banco denso de plantillas GAB (16 x 4096, ~65K parametros) por sesgos posicionales relativos 2D por cabeza (15 x 15 sobre delta de fila y columna) mas un sesgo dinamico condicionado al tablero de bajo rango (rank=4 por cabeza, modulado por una compuerta global). Pasar de 4 cabezas (head_dim=32) a 8 cabezas (head_dim=16) fue el mayor salto en las ablaciones.

La cabeza de politica es bilineal (desde-casilla x hacia-casilla, policy_dim=64) mas 66 logits dedicados a subpromociones, totalizando 4.162 movimientos; las jugadas legales se enmascaran en inferencia. La cabeza de valor es una distribucion categorica HL-Gauss de 32 bins con suavizado gaussiano sobre [0,1] de probabilidad de victoria, en lugar de BCE escalar. El entrenamiento usa 180 millones de posiciones de evaluaciones de Stockfish de Lichess, con ponderacion de nitidez tactica (`sharp_alpha=1.0`) que escala la perdida de politica por 1 + 1,0 * (wp0 - wp1) para centrar el gradiente en posiciones tacticas. No se menciona RLHF ni DPO. Las 56.488 posiciones de los puzles de DeepMind se excluyeron del entrenamiento.

## Capacidades

- Evaluacion de posiciones de ajedrez y seleccion de la mejor jugada en una sola pasada hacia delante, sin busqueda.
- Resolucion de puzles tacticos de ajedrez (secuencia exacta de movimientos).
- Prediccion de probabilidad de victoria mediante cabeza de valor categorica (32 bins).
- Generacion de movimientos legales con enmascaramiento en inferencia, incluyendo subpromociones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso mas alla de la secuencia de jugadas del puzle.
- No tiene capacidades multilingues (dominio exclusivo de ajedrez).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Motor de ajedrez ultraligero para dispositivos embebidos: con 2,1 MB de pesos y menos de 1M de parametros, puede desplegarse en microcontroladores o navegador para sugerir jugadas sin infraestructura de servidor.
- Entrenamiento de jugadores principiantes: resuelve puzles de nivel 400-1599 con precision superior al 86%, util para generar ejercicios tacticos calibrados por banda de rating.
- Generacion de datasets de ajedrez sinteticos: evalua posiciones y produce etiquetas de mejor jugada para aumentar corpus de entrenamiento de otros modelos.
- Benchmarking de investigacion en searchless chess: sirve como referencia reproducible para comparar arquitecturas con presupuesto <1M de parametros y 180M posiciones.
- Analisis tactico en tiempo real: al no requerir busqueda, la latencia de una sola pasada permite integrarlo en interfaces de analisis de partidas en vivo.
- Filtrado de puzles por dificultad: la cabeza de valor y la precision por banda permiten clasificar automaticamente problemas por nivel de dificultad esperado.
- Educacion y divulgacion: su tamano minimo lo hace ideal para demostrar tecnicas de eficiencia parametrica (looping, Smolgen factorizado) en cursos de ML.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | d3xvn/pawn (pawn-1m) | Bishop (bishop_v2_180m) | Delta |
|---|---:|---:|---:|
| Parametros | 942.057 | 986.675 | +44K |
| Posiciones de entrenamiento | 180M | 180M | 0 |
| DeepMind 10.000 puzles (secuencia exacta) | 74,61% | 77,69% | +3,08% |
| Precision mejor jugada Stockfish held-out | 53,9% | 54,87% | +0,97% |
| Elo de puzles (MLE logistica / cruce 50%) | 1882 / ~2010 | 1952 / ~2090 | +70 / +80 |
| Match 400 partidas vs pawn-1m | 37,75% | 62,25% (+207 =84 -109) | +86,9 Elo (IC95%: +57 a +119) |

Precision por banda de rating en los 10.000 puzles de DeepMind:

| Rating | pawn-1m | Bishop | Delta |
|---|---:|---:|---:|
| 400-799 | 98,2% | 98,7% | +0,5% |
| 800-1199 | 94,1% | 95,4% | +1,3% |
| 1200-1599 | 84,3% | 86,4% | +2,1% |
| 1600-1999 | 64,7% | 69,8% | +5,1% |
| 2000-2399 | 36,9% | 44,2% | +7,3% |
| 2400-2799 | 13,2% | 15,2% | +2,0% |

En el match de 400 partidas, Bishop como blancas logra 71,5% (+120 =46 -34) y como negras 53,0% (+87 =38 -75).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantizacion; el modelo en safetensors pesa 2,1 MB.
- GPU recomendadas: cualquier GPU moderna, incluidas integradas; no requiere A100 ni H100.
- Cabe en cualquier GPU de consumo, incluso en CPU y en dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo (libreria declarada); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada, aunque al ser una sola pasada hacia delante con <1M de parametros se espera latencia muy baja.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puzles DeepMind 10k | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Bishop (bishop_v2_180m) | 986.675 | 64 casillas | 77,69% | MIT | Hugging Face |
| d3xvn/pawn (pawn-1m) | 942.057 | 64 casillas | 74,61% | no disponible | GitHub |
| Modelos searchless chess de DeepMind | no disponible | no disponible | no disponible | no disponible | paper arXiv:2402.04494 |

## Limitaciones y advertencias

- Modelo de dominio exclusivo de ajedrez; no es un LLM de proposito general.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- Precision limitada en puzles de alto rating: solo 15,2% en la banda 2400-2799.
- Sin busqueda, puede fallar en posiciones que requieren calculo profundo o recursos tacticos de largo alcance.
- No se documentan sesgos, pero al entrenarse sobre evaluaciones de Stockfish de Lichess hereda los sesgos de ese motor y dataset.
- Riesgo de alucinacion en el sentido de generar jugadas suboptimas o secuencias de puzle incorrectas; el enmascaramiento garantiza legalidad pero no optimalidad.
- Restricciones de licencia: MIT permite uso comercial sin restricciones conocidas.
- El repositorio figura con 0 descargas y 0 likes, por lo que no hay validacion de la comunidad.
- No se especifican tipos de cuantizacion ni soporte de frameworks de despliegue estandar.

## Enlaces

- Hugging Face: https://huggingface.co/n2h4/bishop
- Repositorio de referencia comparado: https://github.com/d3xvn/pawn
- Paper de referencia (DeepMind searchless chess): arXiv:2402.04494
- Dataset de entrenamiento: Lichess/chess-position-evaluations
