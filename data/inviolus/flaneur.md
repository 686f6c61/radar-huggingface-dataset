# inviolus/Flaneur

## Resumen

Flâneur (anteriormente Posibrain) es una familia de políticas de navegación autónoma entrenadas con refuerzo (PPO) y empaquetadas como modelos TFLite full-int8 de entre 21,2 y 60,5 KB, pensadas para ejecutarse íntegramente en microcontroladores ESP32-P4, ESP32-S3 y ESP32-C6. Lo desarrolla Erdem Aslan (cuenta `inviolus` en Hugging Face) y está orientado a misiones de búsqueda y salvamento a bordo de drones o vehículos autónomos con cómputo embebido muy limitado.

El modelo resuelve el problema de disponer de una política de decisión autónoma que funcione sin GPU, sin conexión y con latencias de milisegundos sub-milisegundo en silicio de bajo coste. Emite 12 acciones discretas (movimiento en 8 direcciones, escaneo, subida/bajada de altitud y reporte) y admite condicionamiento opcional por FiLM sobre telemetría escalar (batería, altitud, rumbo, viento/deriva y detección).

Su relevancia actual reside en que combina entrenamiento actor-crítico asimétrico con despliegue real medido en placas físicas (ESP-IDF v5.3.5 y `esp-tflite-micro`), alcanzando 1.125 Hz de tasa de control en ESP32-P4. Conviene señalar que las puntuaciones de política son solo de simulación y el modelo aún no ha volado en un dron real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de refuerzo (PPO) con actor-crítico asimétrico y condicionamiento FiLM opcional; grafo TFLite full-int8 `batch=1` con operaciones nativas de `esp-tflite-micro` |
| Parametros totales | No disponible (expresado en tamaño de fichero: 21,2–60,5 KB según variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada basada en observaciones y telemetría escalar, no en texto) |
| Tipos de cuantizacion | INT8 completo (full-int8) |
| Idiomas soportados | No disponible (modelo de control, no lingüístico) |
| Licencia | Apache-2.0 (código y pesos; conservar `NOTICE` y atribución a "Flâneur (formerly Posibrain) by Erdem Aslan") |
| Formato de pesos | TFLite (`.tflite`), librería `tflite` |

## Arquitectura y entrenamiento

Flâneur se entrena con PPO usando un esquema actor-crítico asimétrico: el crítico dispone de información privilegiada durante el entrenamiento que el actor no tiene en inferencia, lo que estabiliza el aprendizaje de la política desplegable. Varias variantes incorporan FiLM (Feature-wise Linear Modulation) sobre cinco magnitudes escalares de telemetría (batería, altitud, rumbo, viento/deriva y detección), permitiendo modular las activaciones del actor según el estado del vehículo sin aumentar apreciablemente el tamaño del modelo.

El entrenamiento se realizó en entornos simulados implementados con Numba (offshore 1×1 km, subsea 1×1 km y terra 1×1 y 2×2 km). En una ablación controlada de FiLM en 2×2 km con 500 iteraciones, FiLM elevó la mejor media de 43,4 % a 51,7 % (+8,3 puntos) y la media final de 28,4 % a 48,4 % (+20,0 puntos), evitando el colapso tardío del entrenamiento. El despliegue utiliza exclusivamente operaciones INT8 nativas de `esp-tflite-micro` con `static batch=1`, lo que evita kernels en coma flotante en el microcontrolador.

## Capacidades

- Política de navegación autónoma con 12 acciones discretas: movimiento en 8 direcciones, escaneo, ascenso, descenso y reporte.
- Condicionamiento opcional por FiLM sobre telemetría escalar (batería, altitud, rumbo, viento/deriva y detección), con mejora medida de +8,8 puntos en offshore 1×1 km (98,4 % frente a 89,6 % de la mejor regla ajustada).
- Ejecución íntegra en microcontrolador con inferencia INT8 y sin PSRAM obligatoria (ESP32-C6 funciona con 4,0–5,6 KB de SRAM y XIP desde flash).
- Tasas de control de tiempo real: hasta 1.125 Hz en ESP32-P4 y 221 Hz en ESP32-C6 con la variante Nano.
- Variantes especializadas por entorno: offshore, subsea y terra (1×1 km y 2×2 km), en tamaños Nano (~21,2–24,9 KB) y Full (~60,2–60,5 KB).
- No dispone de tool calling, agentes multi-paso, capacidades lingüísticas ni visión; es un controlador de políticas, no un modelo generativo.

## Casos de uso

- Búsqueda y salvamento marítimo con drones de bajo coste: la variante Offshore Nano FiLM obtiene 98,4 % de éxito en simulación sobre semillas no vistas, con 24,9 KB de flash y 12,5 KB de arena en ESP32-P4, ideal para plataformas con presupuesto de memoria mínimo.
- Enjambres o flotas de exploración subacuática: la variante Subsea Full Asym (60,5 KB) alcanza 97,3 % y cabe en ESP32-C6 con 4,8 KB de SRAM, permitiendo nodos autónomos sumergidos sin PSRAM.
- Exploración terrestre de área reducida (1×1 km): la variante Terra 1 km Full Asym logra 83,2 % en 2.000 episodios, adecuada para vehículos terrestres no tripulados con GPS y detector de obstáculos.
- Prototipado y educación en TinyML: el sandbox 3D con Three.js y el modelo INT8 real (`arena3d/run_arena.ps1`) permitevalidar políticas antes de flashear el microcontrolador.
- Integración en firmware ESP-IDF: al usar solo operaciones `esp-tflite-micro` y `batch=1` estático, se enlaza directamente en proyectos ESP-IDF v5.3.5 con `-O3`, sin dependencias de runtime adicional.
- Control reactivo de alta frecuencia: a 1.125 Hz en ESP32-P4 o 1.053 Hz en ESP32-S3, la política puede ejecutarse en el bucle de control del dron junto a los lazos de actitud.
- Investigación en RL asimétrico y FiLM: los resultados negativos documentados (PPO compartido multi-dron, cabeza auxiliar `P(success)`, poda estructurada) sirven como referencia reproducible para experimentos comparativos.

## Benchmarks y rendimiento

Resultados de política (full-int8, semillas retenidas no vistas):

| Entorno y política | Tamano | Mejor regla ajustada | Full-INT8 (IC 95 % Wilson) | Delta vs regla | Fichero |
|---|---:|---:|---:|---:|---|
| Offshore 1×1 km — Nano FiLM | 24,9 KB | 89,6 % | 98,4 % (97,4–99,0) | +8,8 pts | `flaneur_offshore_nano_film_int8.tflite` |
| Offshore 1×1 km — Nano (sin FiLM) | 21,5 KB | 89,6 % | 97,8 % (96,7–98,5) | +8,2 pts | `flaneur_offshore_nano_int8.tflite` |
| Subsea 1×1 km — Full Asym | 60,5 KB | — | 97,3 % (96,1–98,1) | — | `weights/subsea_asym_s0_int8.tflite` |
| Subsea 1×1 km — Nano | 21,5 KB | — | 97,1 % (95,9–98,0) | — | `weights/subsea_nano_asym_int8.tflite` |
| Terra 2×2 km — Nano (2.400 s bat.) | 21,5 KB | 34,0 % | 60,7 % (57,6–63,7) | +26,7 pts | `flaneur_terra_2km_nano_int8.tflite` |
| Terra 2×2 km — Full | 60,5 KB | 34,0 % | 53,2 % (50,1–56,3) | +19,2 pts | `flaneur_terra_2km_full_int8.tflite` |
| Terra 1×1 km — Full Asym (n=2.000) | 60,2 KB | 80,6 % | 83,2 % (81,5–84,8) | +2,6 pts | `weights/posibrain_1km_int8.tflite` |
| Terra 1×1 km — Nano (n=2.000) | 21,2 KB | 80,6 % | 80,7 % (78,9–82,4) | +0,1 pts | `weights/posibrain_nano_w05_int8.tflite` |

Rendimiento en silicio real (ESP-IDF v5.3.5, `esp-tflite-micro`, `-O3`):

| MCU | Modelo | Flash | Arena | Latencia media | Tasa de control |
|---|---|---:|---:|---:|---:|
| ESP32-P4 (360 MHz, ESP-NN) | Nano | 21,2 KB | 10,9 KB SRAM | 0,889 ms | 1.125 Hz |
| ESP32-P4 (360 MHz, ESP-NN) | Offshore Nano FiLM | 24,9 KB | 12,5 KB SRAM | 1,069 ms | 935 Hz |
| ESP32-S3 N16R8 (240 MHz, esp-nn 1.6.0) | Nano | 21,2 KB | 26,7 KB PSRAM | 0,95 ms | 1.053 Hz |
| ESP32-S3 N16R8 (240 MHz, esp-nn 1.6.0) | Offshore Nano FiLM | 24,9 KB | 28,4 KB PSRAM | 1,72 ms | 581 Hz |
| ESP32-S3 (240 MHz, SRAM) | Offshore Nano FiLM | 24,9 KB | 6,3 KB SRAM | 1,648 ms | 607 Hz |
| ESP32-C6 (160 MHz, XIP, 0 PSRAM) | Nano | 21,2 KB | 4,0 KB SRAM | 4,529 ms | 221 Hz |
| ESP32-C6 (160 MHz, XIP, 0 PSRAM) | Offshore Nano FiLM | 24,9 KB | 5,6 KB SRAM | 5,382 ms | 186 Hz |
| ESP32-C6 (160 MHz, XIP, 0 PSRAM) | Full 1 km | 60,2 KB | 4,8 KB SRAM | 12,925 ms | 77 Hz |

## Requisitos de hardware

- Microcontroladores objetivo: ESP32-P4 (360 MHz, ESP-NN), ESP32-S3 (240 MHz; con PSRAM o sin ella) y ESP32-C6 (160 MHz, XIP desde flash, sin PSRAM).
- Flash mínima: 21,2 KB (Nano) a 60,5 KB (Full).
- SRAM/PSRAM para arena de inferencia: 4,0–12,5 KB en configuraciones sin PSRAM; 26,7–28,4 KB de PSRAM en ESP32-S3 N16R8.
- No requiere GPU ni entorno Python en tiempo de ejecución en el dispositivo.
- Despliegue mediante `esp-tflite-micro` (operaciones INT8 nativas, `static batch=1`) y `esp-nn`. El repositorio incluye un sandbox web 3D con Three.js para probar el modelo INT8 real antes de flashear (`arena3d/run_arena.ps1`).
- Latencia media medida: 0,889 ms (Nano en ESP32-P4) hasta 12,925 ms (Full 1 km en ESP32-C6); tasas de control de 77 a 1.125 Hz.
- No es compatible con runtimes de servidor como vLLM, llama.cpp, Ollama o TGI, dado que el formato es TFLite int8 para microcontroladores.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Despliegue | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Flâneur (este modelo) | Política RL PPO + FiLM, full-int8 | 21,2–60,5 KB | MCU ESP32 (P4/S3/C6) vía `esp-tflite-micro` | Apache-2.0 | Hugging Face `inviolus/Flaneur` |
| OrdoCairn | Política determinista (reglas) | No disponible | MCU | No disponible en la información | Hugging Face `inviolus/OrdoCairn` |
| Regla ajustada (baseline del propio autor) | Heurística determinista | N/A | MCU | N/A | Referencia en la model card |
| Otros modelos de navegación RL para MCU | No disponible | No disponible | No disponible | No disponible | No disponible en la información |

La comparativa principal proporcionada por el autor es frente a una regla heurística optimizada: Flâneur supera a la regla en offshore (+8,8 puntos) y terra 2×2 km (+26,7 puntos), pero en terra realista con GPS y detector ruidoso la ganancia no alcanza significación estadística (McNemar p = 0,074), por lo que para misiones terrestres y multi-dron el autor recomienda el sistema determinista OrdoCairn.

## Limitaciones y advertencias

- Las puntuaciones de política son exclusivamente de simulación (entornos Numba); el modelo no ha volado todavía en un dron real.
- En la prueba realista Terra GPS + VoxHOD (2026-12-23), Terra 1 km cae de 84,4 % a 75,2 % y la ventaja sobre el baseline no es estadísticamente significativa (McNemar p = 0,074); la causa identificada es que `sim/env.py` carece de limpieza de falsas alarmas a baja altitud (`clear_region`) y de rocas señuelo estáticas.
- El PPO compartido multi-dron falló: 58,1 % frente a 80,1 % de la regla con 2 drones y 0 % con 4 drones.
- La cabeza auxiliar `P(success)` degradó la política a 77,2 % (Brier 0,285 frente a 0,179 de un predictor constante).
- La poda estructurada a ancho 0,5 rindió peor que entrenar desde cero (74,1 % frente a 82,0 %).
- El condicionamiento FiLM es opcional y no está disponible en todas las variantes (las versiones "sin FiLM" no aceptan telemetría escalar).
- Sin capacidades lingüísticas, de visión ni de uso general; el número de idiomas figura como no disponible porque el modelo no procesa texto.
- Licencia Apache-2.0 permisiva para uso comercial, condicionada a conservar `NOTICE` y la atribución "Flâneur (formerly Posibrain) by Erdem Aslan".
- El tamaño del repositorio en Hugging Face aparece como 0,0 GB en los metadatos, aunque los ficheros `.tflite` pesan entre 21,2 y 60,5 KB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inviolus/Flaneur
- Repositorio GitHub: https://github.com/ErdemWilkinson/Flaneur
- Modelo relacionado OrdoCairn: https://huggingface.co/inviolus/OrdoCairn
