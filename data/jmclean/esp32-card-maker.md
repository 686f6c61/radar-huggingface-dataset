# jmclean/esp32-card-maker

## Resumen

ESP32 Card Maker es un transformer decoder-only de 148.576 par\u00e1metros (99.424 en el n\u00facleo del transformer) desarrollado por Justin McLean, dise\u00f1ado para inventar reglas de juegos de cartas para una baraja est\u00e1ndar directamente en un microcontrolador ESP32-S3 (M5Stack CoreS3) sin ning\u00fan componente fuera del chip. El modelo genera un conjunto de reglas como una secuencia de tokens, uno por regla, y un motor de reglas en el mismo chip prueba cada juego mediante auto-juego y despu\u00e9s lo juega contra el usuario.

La relevancia de este modelo radica en su tama\u00f1o extremadamente reducido: ocupa 82 KB en el dispositivo con pesos de 4 bits, lo que lo hace \u00faltil para escenarios de IA en el borde (edge AI) con recursos muy limitados. El modelo se entren\u00f3 \u00edntegramente en CPU (Apple M3 MacBook) en aproximadamente un minuto, con datos generados por el propio motor del repositorio, sin descargas externas. El contexto es de 32 tokens y el vocabulario de 215 tokens de reglas (ampliado a 256).

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con per-layer embeddings, autoregresivo sobre tokens de reglas |
| Par\u00e1metros totales | 148.576 (99.424 en el n\u00facleo del transformer) |
| Par\u00e1metros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizaci\u00f3n | 4 bits (modelo del dispositivo, 82 KB); pesos en precisi\u00f3n completa en safetensors (0,6 MB) |
| Idiomas soportados | No disponible (los tokens son de reglas de juegos, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `model.bin` (4 bits para dispositivo), `card-maker.safetensors` (precisi\u00f3n completa para fine-tuning), `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 4 capas, anchura 64, 4 cabezas de atenci\u00f3n, feed-forward SwiGLU, posiciones RoPE y per-layer embeddings de anchura 32. La cabeza de salida est\u00e1 atada al embedding de tokens. Se entren\u00f3 con entrop\u00eda cruzada de pr\u00f3ximo token sobre un vocabulario de 215 tokens de reglas (ampliado a 256). La decodificaci\u00f3n est\u00e1 restringida a los tokens del siguiente campo, de modo que cada conjunto de reglas generado es completo.

Los datos de entrenamiento se generaron \u00edntegramente con el motor del repositorio: 18.000 conjuntos de reglas aleatorios, cada uno probado mediante auto-juego (300 partidas de juego aleatorio y 40 partidas de un jugador Monte Carlo con 20 playouts por movimiento contra uno con 2). De ellos, 10.452 pasaron el test y se puntuaron por habilidad, equidad y duraci\u00f3n; se conserv\u00f3 la mejor mitad de cada familia, resultando en 5.226 conjuntos de reglas. La familia shedding, la m\u00e1s escasa, se repiti\u00f3 4 veces para equilibrar la representaci\u00f3n. El entrenamiento fue de 3.000 pasos, batch 64 x 32 tokens, AdamW, learning rate 1e-3 con 200 pasos de warmup y decaimiento coseno, en fp32 sobre CPU.

## Capacidades

- Generaci\u00f3n de conjuntos de reglas para juegos de cartas de dos jugadores con baraja est\u00e1ndar, organizados por familias (shedding, tricks, collecting, capturing).
- Decodificaci\u00f3n restringida por campo: cada conjunto de reglas generado es sint\u00e1cticamente completo y v\u00e1lido para el motor.
- Generaci\u00f3n procedural de reglas con par\u00e1metros como familia, tama\u00f1o de baraja, reparto, triunfo, seguimiento, objetivo, puntuaci\u00f3n y objetivo num\u00e9rico.
- Integraci\u00f3n con un motor de reglas en el mismo chip que interpreta, explica y juega las reglas generadas.
- Auto-juego y prueba autom\u00e1tica de los juegos generados para validar que terminan, son justos y recompensan la habilidad.
- No soporta tool calling, agentes, razonamiento multi-paso, visi\u00f3n, audio ni capacidades multiling\u00fces en el sentido convencional.

## Casos de uso

- Generaci\u00f3n de juegos de cartas en el dispositivo: el modelo inventa un conjunto de reglas completo en 0,2-0,5 segundos en un ESP32-S3 a 240 MHz, que el motor del mismo chip interpreta y pone en pr\u00e1ctica contra el usuario, sin conexi\u00f3n a red.
- Prototipado r\u00e1pido de mec\u00e1nicas de juego: desarrolladores de juegos pueden usar el modelo en un PC (mediante `host/play.cpp`) para generar variantes de reglas de forma autom\u00e1tica y filtrarlas con el test de auto-juego.
- Educaci\u00f3n en IA en el borde: el modelo sirve como ejemplo did\u00e1ctico de un transformer funcional de 148.576 par\u00e1metros que cabe en 82 KB y se entrena en un minuto en CPU, \u00faltil para ense\u00f1ar conceptos de cuantizaci\u00f3n int4, per-layer embeddings y decodificaci\u00f3n restringida.
- Investigaci\u00f3n en generaci\u00f3n procedural con validaci\u00f3n autom\u00e1tica: el pipeline de generaci\u00f3n m\u00e1s auto-juego sirve como caso de estudio de c\u00f3mo un modelo peque\u00f1o puede generar contenido validado por un motor determinista.
- Demostraciones de IA embebida en ferias o entornos sin conectividad: el M5Stack CoreS3 ejecuta el modelo y el motor de forma aut\u00f3noma, mostrando generaci\u00f3n de contenido en tiempo real en un microcontrolador.
- Fine-tuning sobre dominios espec\u00edficos de reglas: los pesos en precisi\u00f3n completa (`card-maker.safetensors`, 0,6 MB) permiten reentrenar el modelo con `training/weights.py` para nuevas familias de reglas o variantes del motor.

## Benchmarks y rendimiento

Evaluaci\u00f3n con 400 conjuntos de reglas generados por el modelo a temperatura 1,3 frente a 400 del generador aleatorio:

| M\u00e9trica | Modelo | Reglas aleatorias |
|---|---|---|
| Pasa el test completo de auto-juego | 70% | 50% |
| El dispositivo acepta | 95% | 77% |
| De los aceptados, la habilidad importa | 74% | 68% |

Por familia, de los conjuntos aceptados por el dispositivo, la habilidad importa en:

| Familia | Modelo | Reglas aleatorias |
|---|---|---|
| Shedding | 38% | 28% |
| Tricks | 72% | 65% |
| Collecting | 100% | 100% |
| Capturing | 90% | 68% |

## Requisitos de hardware

- VRAM estimada para inferencia: 82 KB con pesos de 4 bits en el dispositivo; 0,6 MB en precisi\u00f3n completa en un PC.
- GPU recomendadas: no requiere GPU; el entrenamiento se realiz\u00f3 en CPU (Apple M3 MacBook) y la inferencia funciona en CPU o en el ESP32-S3.
- Cabe en cualquier GPU consumer y en microcontroladores ESP32-S3 con 8 MB de PSRAM (M5Stack CoreS3).
- Opciones de despliegue: firmware propio del repositorio para ESP32-S3 (`pio run -e m5stack-cores3 -t upload_model` y `-t upload`); en PC, compilaci\u00f3n directa con `c++ -std=c++17 -O2 -Iengine host/play.cpp -o play`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,2-0,5 segundos para escribir un conjunto de reglas en un ESP32-S3 a 240 MHz; entrenamiento de aproximadamente un minuto en CPU Apple M3.

## Comparativa con modelos similares

No se dispone de datos comparativos detallados de modelos equivalentes en la informaci\u00f3n proporcionada. La model card se\u00f1ala que otros modelos de texto para ESP32 en Hugging Face suelen ocupar entre 1 y 15 MB, frente a los 82 KB de este modelo en 4 bits. No se dispone de tablas comparativas de par\u00e1metros, contexto, rendimiento o licencia de esos modelos alternativos.

## Limitaciones y advertencias

- Aproximadamente un tercio de los conjuntos de reglas generados fallan el test completo de auto-juego; los juegos de shedding fallan con m\u00e1s frecuencia (solo el 38% de los aceptados demuestran que la habilidad importa).
- El modelo aprendi\u00f3 de conjuntos de reglas generados por un generador aleatorio y filtrados por el motor, por lo que solo puede inventar dentro de las reglas del motor y sus juegos son variaciones de juegos conocidos.
- La "calidad" se mide por si el juego termina, es justo para ambos jugadores y recompensa la habilidad seg\u00fan jugadores por computadora; no se mide si el juego es divertido.
- Los tokens generados solo tienen sentido para el motor de reglas del repositorio (`engine/`); no son texto en lenguaje natural.
- Uso fuera de alcance: juegos con m\u00e1s de dos jugadores o familias y reglas que el motor no soporta.
- El dispositivo ejecuta solo las comprobaciones r\u00e1pidas (100 partidas aleatorias) por velocidad, por lo que acepta el 95% de los conjuntos pero no todos pasan el test completo de habilidad.
- Licencia MIT: permite uso comercial, pero el modelo depende del motor de reglas del repositorio para interpretar y jugar las reglas generadas.
- Se recomienda muestrear a temperatura 1,3 (como hace el dispositivo) y conservar solo los conjuntos que pasan el test del motor.

## Enlaces

- Hugging Face: https://huggingface.co/jmclean/esp32-card-maker
- Repositorio del modelo: https://github.com/justinmclean/esp32-card-maker
- C\u00f3digo de inferencia (fork): https://github.com/justinmclean/esp32-ai
- Repositorio original de esp32-ai: https://github.com/slvDev/esp32-ai
