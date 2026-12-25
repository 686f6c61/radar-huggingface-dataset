# inviolus/Posibrain

## Resumen

Flâneur (anteriormente Posibrain) es una familia de políticas de navegación autónoma entrenadas mediante aprendizaje por refuerzo (PPO) y empaquetadas como modelos TFLite de precisión completa INT8 para microcontroladores ESP32. Las desarrolla Erdem Aslan (usuario inviolus en Hugging Face) y están orientadas a drones y robots de búsqueda y rescate con recursos muy limitados: los ficheros pesan entre 21,2 KB y 60,5 KB.

El modelo resuelve el problema de dotar de capacidad de navegación y búsqueda autónoma a hardware sin GPU ni sistema operativo, usando únicamente operadores INT8 nativos de `esp-tflite-micro` con batch estático igual a 1. Emite 12 acciones discretas (movimiento en 8 direcciones, escaneo, subir/bajar altitud e informe) y admite acondicionamiento opcional FiLM sobre telemetría escalar (batería, altitud, rumbo, deriva o viento y detección).

Su relevancia actual radica en que ofrece métricas medidas en silicio real (ESP32-P4, ESP32-S3 y ESP32-C6) con latencias de 0,889 a 12,925 ms y tasas de control de 77 a 1.125 Hz, además de resultados de política en simulación con intervalos de confianza Wilson del 95 %. El autor declara explícitamente que no se ha volado en un dron real y que los mejores resultados se obtienen en el entorno Offshore.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO con actor-crítico asimétrico), red compacta con acondicionamiento FiLM opcional; inferencia en TFLite Micro con operadores INT8 nativos |
| Parametros totales | No disponible (el tamaño del artefacto varía entre 21,2 KB y 60,5 KB en INT8) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; política de control por paso) |
| Tipos de cuantizacion | INT8 completo (full-INT8) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 (código y pesos) |
| Formato de pesos | TFLite (`.tflite`), batch estático 1 |

## Arquitectura y entrenamiento

Flâneur es una política de navegación entrenada con PPO en entornos de simulación escritos en Numba. El entrenamiento emplea un esquema actor-crítico asimétrico y, de forma opcional, modulación FiLM (Feature-wise Linear Modulation) condicionada por cinco variables escalares de telemetría: batería, altitud, rumbo, viento o deriva y detección. La salida es un espacio discreto de 12 acciones: movimiento en 8 direcciones, escaneo, ascenso, descenso e informe.

El modelo se distribuye en dos tamaños principales (Nano, en torno a 21-25 KB, y Full, en torno a 60 KB) y en variantes con y sin FiLM. En el ablation controlado de 2x2 km con múltiples semillas (500 iteraciones), FiLM elevó la media del mejor resultado del 43,4 % al 51,7 % (+8,3 puntos) y la media del último resultado del 28,4 % al 48,4 % (+20,0 puntos), evitando el colapso tardío del entrenamiento. No se mencionan datos de RLHF ni DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Navegación autónoma y búsqueda en entornos simulados de 1x1 km y 2x2 km (Offshore, Subsea y Terra).
- Emisión de 12 acciones discretas de control: movimiento en 8 direcciones, escaneo, subida y bajada de altitud e informe.
- Acondicionamiento opcional con FiLM sobre telemetría escalar (batería, altitud, rumbo, viento/deriva, detección).
- Ejecución en microcontroladores ESP32-P4, ESP32-S3 y ESP32-C6 con `esp-tflite-micro`.
- Inferencia con operadores INT8 nativos y batch estático 1, sin dependencia de GPU.
- Tasas de control en silicio real de hasta 1.125 Hz (ESP32-P4) y 221 Hz en ESP32-C6 para la variante Nano.
- Soporte de tool calling, agentes multi-paso, capacidades multilingües, visión, audio y razonamiento de texto: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Búsqueda y rescate marítimo con dron: la política Offshore Nano FiLM alcanza un 98,4 % de éxito en semillas no vistas en el entorno simulado de 1x1 km y se ejecuta en 1,069 ms en ESP32-P4, lo que permite integrarla en el lazo de control de un dron con microcontrolador.
- Exploración subacuática con vehículos no tripulados: la variante Subsea Full Asym obtiene un 97,3 % con 60,5 KB de peso, adecuada para plataformas con poca memoria donde no cabe un modelo de mayor tamaño.
- Inspección de terreno con restricciones de cómputo: la variante Terra 2x2 km Nano obtiene un 60,7 % frente al 34,0 % de la mejor regla ajustada, con un artefacto de solo 21,5 KB.
- Control embebido de alta frecuencia: en ESP32-S3 la Nano alcanza 1.053 Hz de tasa de control (0,95 ms por paso), suficiente para bucles de control de navegación en tiempo real.
- Prototipado en hardware de bajo coste sin PSRAM: la variante Nano cabe en ESP32-C6 con 4,0 KB de SRAM y una latencia de 4,529 ms (221 Hz), útil para maquetas y pruebas de concepto.
- Integración en cadenas con TinyML: los ficheros TFLite INT8 se pueden cargar con `esp-tflite-micro` y evaluar en el sandbox WebGL Three.js incluido en el repositorio (arena3d) antes de desplegar en placa.

## Benchmarks y rendimiento

Resultados de política (INT8 completo, semillas retenidas no vistas):

| Entorno y política | Tamano | Mejor regla ajustada | Full-INT8 (IC Wilson 95 %) | Delta frente a regla |
|---|---:|---:|---:|---:|
| Offshore 1x1 km, Nano FiLM | 24,9 KB | 89,6 % | 98,4 % (97,4-99,0) | +8,8 pts |
| Offshore 1x1 km, Nano sin FiLM | 21,5 KB | 89,6 % | 97,8 % (96,7-98,5) | +8,2 pts |
| Subsea 1x1 km, Full Asym | 60,5 KB | no disponible | 97,3 % (96,1-98,1) | no disponible |
| Subsea 1x1 km, Nano | 21,5 KB | no disponible | 97,1 % (95,9-98,0) | no disponible |
| Terra 2x2 km, Nano (batch 2.400 s) | 21,5 KB | 34,0 % | 60,7 % (57,6-63,7) | +26,7 pts |
| Terra 2x2 km, Full | 60,5 KB | 34,0 % | 53,2 % (50,1-56,3) | +19,2 pts |
| Terra 1x1 km, Full Asym (n=2.000) | 60,2 KB | 80,6 % | 83,2 % (81,5-84,8) | +2,6 pts |
| Terra 1x1 km, Nano (n=2.000) | 21,2 KB | 80,6 % | 80,7 % (78,9-82,4) | +0,1 pts |

Rendimiento en silicio real (ESP-IDF v5.3.5, `esp-tflite-micro`, `-O3`):

| Objetivo | Modelo | Flash | Arena | Latencia media | Tasa de control |
|---|---|---:|---:|---:|---:|
| ESP32-P4 (360 MHz, ESP-NN) | Flâneur Nano | 21,2 KB | 10,9 KB SRAM | 0,889 ms | 1.125 Hz |
| ESP32-P4 (360 MHz, ESP-NN) | Offshore Nano FiLM | 24,9 KB | 12,5 KB SRAM | 1,069 ms | 935 Hz |
| ESP32-S3 N16R8 (240 MHz, esp-nn 1.6.0) | Flâneur Nano | 21,2 KB | 26,7 KB PSRAM | 0,95 ms | 1.053 Hz |
| ESP32-S3 N16R8 (240 MHz, esp-nn 1.6.0) | Offshore Nano FiLM | 24,9 KB | 28,4 KB PSRAM | 1,72 ms | 581 Hz |
| ESP32-S3 (240 MHz, SRAM) | Offshore Nano FiLM | 24,9 KB | 6,3 KB SRAM | 1,648 ms | 607 Hz |
| ESP32-C6 (160 MHz, XIP Flash, 0 PSRAM) | Flâneur Nano | 21,2 KB | 4,0 KB SRAM | 4,529 ms | 221 Hz |
| ESP32-C6 (160 MHz, XIP Flash, 0 PSRAM) | Offshore Nano FiLM | 24,9 KB | 5,6 KB SRAM | 5,382 ms | 186 Hz |
| ESP32-C6 (160 MHz, XIP Flash, 0 PSRAM) | Flâneur Full 1 km | 60,2 KB | 4,8 KB SRAM | 12,925 ms | 77 Hz |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- No requiere GPU; el objetivo son microcontroladores ESP32-P4, ESP32-S3 y ESP32-C6 con operadores INT8 nativos de `esp-tflite-micro`.
- Arena de memoria: desde 4,0 KB de SRAM (ESP32-C6 con Nano) hasta 28,4 KB de PSRAM (ESP32-S3 con Offshore Nano FiLM).
- Espacio en flash: entre 21,2 KB y 60,5 KB según variante.
- Latencia medida: 0,889 ms (ESP32-P4, Nano) a 12,925 ms (ESP32-C6, Full 1 km).
- Tasa de control medida: de 77 Hz (ESP32-C6, Full 1 km) a 1.125 Hz (ESP32-P4, Nano).
- Despliegue: `esp-tflite-micro` sobre ESP-IDF v5.3.5; arena de pruebas interactiva en Three.js WebGL con `.\arena3d\run_arena.ps1` y descarga vía `huggingface_hub`.
- No cabe en GPU de consumo en el sentido habitual porque no está orientado a inferencia acelerada en escritorio; el público objetivo son placas ESP32.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flâneur (Nano FiLM, Offshore) | Política RL TinyML INT8 | 24,9 KB | 98,4 % (IC 97,4-99,0) | Apache 2.0 | Hugging Face y GitHub (ErdemWilkinson/Flaneur) |
| Flâneur (Nano sin FiLM, Offshore) | Política RL TinyML INT8 | 21,5 KB | 97,8 % (IC 96,7-98,5) | Apache 2.0 | Hugging Face |
| OrdoCairn | Política determinista (reglas) | No disponible | Usada para misiones multi-dron y enjambres terrestres | No disponible | Hugging Face (inviolus/OrdoCairn) |
| Mejor regla ajustada (baseline) | Reglas hechas a mano | No aplica | 89,6 % (Offshore), 34,0 % (Terra 2x2 km) | No disponible | Referencia interna del propio benchmark |

No se dispone de otros modelos TinyML de navegación RL directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento y puntuaciones de política son exclusivamente en simulación (entornos Numba); no se ha volado en un dron real.
- Prueba de estrés realista Terra GPS + VoxHOD (23/12/2026): con falsas alarmas del detector y deriva GPS realistas, Terra 1 km baja del 84,4 % al 75,2 % (McNemar p=0,074, no significativo frente a la línea base). Causa: `sim/env.py` carece de despeje de falsas alarmas a baja altitud (`clear_region`) y de rocas señuelo estáticas.
- Para misiones multi-dron y enjambres terrestres se recomienda la política determinista OrdoCairn; el RL solo se recomienda actualmente para Offshore (98,4 %).
- PPO compartido multi-dron fallido: 58,1 % frente al 80,1 % de la regla con 2 drones y 0 % con 4 drones.
- Cabeza auxiliar P(success) fallida: Brier 0,285 frente a 0,179 del predictor constante, además de degradar la política al 77,2 %.
- Poda estructurada con anchura 0,5 rindió peor que el entrenamiento desde cero (74,1 % frente a 82,0 %).
- Licencia Apache 2.0: es obligatorio conservar el fichero NOTICE y la atribución "Flâneur (formerly Posibrain) by Erdem Aslan".
- No es un modelo de lenguaje: no tiene capacidades de texto, visión, audio, tool calling ni agentes multi-paso.
- No se declaran idiomas soportados ni sesgos conocidos distintos de los propios de la simulación.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/Posibrain
- Hugging Face (nuevo nombre): https://huggingface.co/inviolus/Flaneur
- GitHub: https://github.com/ErdemWilkinson/Flaneur
- Hugging Face (modelo determinista relacionado): https://huggingface.co/inviolus/OrdoCairn
