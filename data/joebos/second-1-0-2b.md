# joebos/Second-1.0-2B

## Resumen

Second-1.0-2B es un modelo de lenguaje pequeno (2B parametros) especializado en explicar jugadas de ajedrez en lenguaje natural a partir de los datos factuales que proporciona un motor como Stockfish. Lo desarrolla joebos dentro de la familia Second Chess, y su base es Qwen/Qwen3.5-2B, sobre la que se aplica un post-entrenamiento en dos etapas (SFT con destilacion de un profesor y RL con GRPO/DAPO). No calcula variantes por si mismo: transforma hechos deterministas del motor (motivos tacticos, piezas colgadas, refutaciones, balance material, seguridad del rey) en prosa pedagogica.

El modelo es relevante ahora porque cubre un nicho poco atendido: la brecha entre la salida cruda de un motor (evaluaciones `+2.4` y lineas UCI/SAN) y la comprension de jugadores aficionados por debajo de 2000 de Elo. Ofrece dos registros ajustables mediante el prompt (`beginner` y `club`), cumple un contrato de entrada determinista basado en FEN y datos del motor, y esta publicado bajo licencia Apache 2.0. El autor lo marca como superado por Second v1.1 (GGUF), por lo que se recomienda usar la version nueva para despliegues.

Es un modelo solo de texto en ingles, de 2B parametros con el repositorio pesando 4,1 GB en safetensors, orientado a revision post-partida y entrenamiento tactico, no a asistencia en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`), texto a texto |
| Parametros totales | 2B (segun nombre y modelo base Qwen/Qwen3.5-2B; recuento sin verificar) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Version GGUF disponible por separado (joebos/Second-1.0-2B-GGUF); este repo es safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de texto de la familia Qwen3.5 (tipo `qwen3_5_text`), y se especializa mediante un pipeline de post-entrenamiento en dos fases ejecutado sobre una NVIDIA L4. La primera fase (SFT-A1) consistio en un ajuste con LoRA (`r=32`, `alpha=64` en todas las capas lineales) sobre 4.457 ejemplos verificados, combinando explicaciones sinteticas generadas por un profesor Apache 2.0 (Qwen3.5-27B en 4 bits) filtradas con 9 comprobaciones de reglas, junto con comentarios humanos curados.

La segunda fase (RL-B2) aplico 150 pasos de GRPO con DAPO (`Direct Advantage Policy Optimization`, `beta=0.02`) sobre 5.000 prompts filtrados por dificultad. La funcion de recompensa v2 combina penalizaciones graduadas por reglas, reescalado multiplicativo de longitud y una forma de voz que inhibe el estilo de "diario en primera persona". No se usa un juez LLM dentro del bucle de RL, lo que reduce el riesgo de recompensas derivadas y hace el entrenamiento reproducible.

## Capacidades

- Explicacion pedagogica de jugadas de ajedrez a partir de hechos del motor (FEN, jugada realizada, veredicto, probabilidades de victoria, mejor jugada y linea).
- Dos registros de explicacion ajustables via prompt: `beginner` (Elo por debajo de ~1200, frases cortas, sin jerga) y `club` (Elo ~1200-2000, motivos tacticos concretos).
- Formato de salida controlable mediante `detail` (por ejemplo, `short`), con cumplimiento de longitud objetivo del 99,67% (media de 62 palabras).
- Convierte motivos tacticos (piezas colgadas, jaques, refutaciones, amenazas, balance material, fase de la partida) en prosa coherente.
- Respeta un contrato de prompt deterministico compatible con el chat template estandar de Qwen.
- No realiza calculo ajedrecistico propio: depende de los datos factuales proporcionados por el motor.
- Capacidades de funcionamiento en formato conversacional (`text-generation`, `conversational`).
- No se documentan tool calling, agentes, vision ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Revision post-partida en Lichess: el modelo recibe el FEN y los datos de Stockfish de una jugada concreta y genera una explicacion comprensible del error, integrable en un panel lateral del navegador (el autor publica una extension Chrome/Edge).
- Entrenamiento tactico de principiantes: usando el registro `beginner`, explica por que una jugada pierde una pieza o permite un jaque decisivo sin introducir terminologia avanzada.
- Coaching para jugadores de club (1200-2000): con el registro `club`, detalla refutaciones, amenazas y la idea estrategica detras de la mejor jugada sugerida por el motor.
- Generacion de comentarios para partidas anotadas: automatiza anotaciones pedagogicas en estudios, articulos o fichas de ejercicios a partir de salidas de motor.
- Plataforma educativa o app de ajedrez: genera explicaciones bajo demanda tras cada jugada en tableros de analisis, con formato y longitud consistente (62 palabras de media en el registro evaluado).
- Integracion en un pipeline de analisis offline: procesa ficheros de partidas (por ejemplo, bases Lichess) y produce explicaciones masivas de errores criticos sin recurrir a un LLM remoto de mayor coste.
- Evaluacion comparativa de jugadores: usar las explicaciones generadas sobre una partida para identificar patrones de error (tactico, apertura, seguridad del rey) y alimentar informes de mejora.

## Benchmarks y rendimiento

Los datos provienen del banco de pruebas congelado del autor, testset-1.0.jsonl con 300 items, 9 verificadores deterministas y un juez debiased Gemini Flash:

| Metrica | Base Qwen 2B | Second v1 (grpo-1.0-2b) | Second-1.0-2B (release) |
|---|---|---|---|
| Tasa de fallo duro determinista | 100,0% | 7,7% | 4,67% (14/300) |
| Tasa de cumplimiento de formato | 82,3% | 100,0% | 100,00% |
| Cumplimiento de longitud objetivo | 21,0% | 18,7% | 99,67% (media 62,0 palabras) |
| Voz de diario en primera persona | 12,0% | 51,3% | 0,00% |
| Puntuacion blanda de puntos clave | 0,2100 | 0,3860 | 0,9790 |
| Puntuacion blanda de mejor jugada | 0,0800 | 0,1560 | 1,0000 |
| Sobre-rechazo por terminologia agresiva | 15,0% | 0,0% | 0,00% (0/20) |
| Win rate pairwise vs Base Qwen 2B | - | - | 100,0% (LC-WR 86,2%) |
| Win rate pairwise vs Second v1 | - | - | 100,0% (LC-WR 97,5%) |
| Win rate pairwise vs Gemini Flash | - | - | 91,0% (LC-WR 74,5%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el recuento de parametros esta sin verificar, por lo que no se debe inferir el tamano de pesos ni la VRAM a partir de la etiqueta 2B. El repositorio en safetensors ocupa 4,1 GB.
- GPU de referencia en entrenamiento: NVIDIA L4 (dato del autor), adecuada para inferencia en un unico dispositivo.
- Opciones de despliegue: la version GGUF del mismo modelo (joebos/Second-1.0-2B-GGUF) hace viable llama.cpp/Ollama; tambien puede servirse con vLLM o TGI usando los pesos safetensors.
- Compatibilidad con GPU de consumo: no confirmada oficialmente; con cuantizacion GGUF es plausible en GPU de gama media, pero el dato no esta verificado en la model card.
- Latencia y throughput: no disponibles.
- Existe un Web Demo en Spaces (joebos/second-chess-demo) para probar sin instalar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| Second-1.0-2B | 2B | No disponible | Explicacion de ajedrez grounded en motor | Apache 2.0 | Superado por Second v1.1 |
| Second-1.1-2B-GGUF | 2B | No disponible | Version mejorada, menor tasa de fallo duro | Apache 2.0 (segun repo) | Recomendado por el autor |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | LLM generalista | Apache 2.0 (modelo base) | Base de Second |
| Gemini Flash (juez de referencia) | No disponible | No disponible | LLM generalista propietario | Propietaria | Usado como juez de evaluacion |

No se dispone de informacion sobre otros modelos similares especializados en explicacion de ajedrez para comparar en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Dependencia total de Stockfish: si la profundidad de analisis del motor es insuficiente, los hechos pueden omitir variaciones profundas de varias jugadas.
- Solo ingles: no soporta otros idiomas.
- No calcula ajedrez por si mismo; no genera variantes mas alla de los hechos y la mejor linea aportados por el motor.
- Dirigido a jugadores por debajo de 2000 Elo; no esta pensado para analisis novedoso de aperturas de nivel maestro.
- Version superada: el propio autor recomienda migrar a Second v1.1 (GGUF) por su menor tasa de fallo duro.
- Uso prohibido en partidas en vivo: el modelo y la extension oficial estan disenados para revision post-partida; la extension se desactiva en partidas activas, blitz, puzzles y torneos en directo.
- El recuento de parametros no esta verificado, lo que puede afectar a las estimaciones de memoria en produccion.
- Riesgo de alucinacion residual: aunque el fallo duro determinista es del 4,67%, el 4,67% de errores en 300 casos es no nulo y conviene filtrar salidas con verificadores propios en produccion.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.0-2B
- Version GGUF: https://huggingface.co/joebos/Second-1.0-2B-GGUF
- Version recomendada v1.1 GGUF: https://huggingface.co/joebos/Second-1.1-2B-GGUF
- Web Demo (Spaces): https://huggingface.co/spaces/joebos/second-chess-demo
- Repositorio GitHub: https://github.com/kleinebossie/second
- Licencia: https://github.com/kleinebossie/second/blob/main/LICENSE
- Patrocinio del autor: https://github.com/sponsors/kleinebossie
- Extension Chrome/Edge (Lichess): https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
