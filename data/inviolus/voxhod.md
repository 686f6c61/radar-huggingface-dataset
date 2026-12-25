# inviolus/VoxHOD

## Resumen

VoxHOD es un detector de personas aéreas de tipo CenterNet, anchor-free y entrenado desde cero, desarrollado por el usuario inviolus. Está diseñado para misiones de búsqueda y rescate con drones sobre microcontroladores ESP32: toma un tile RGB nadir de 160x160x3 y produce un heatmap de centros de persona de 40x40x1 (variantes heat-only) o 40x40x3 (heat, log_w, log_h), con detecciones por máximos locales 3x3 sobre umbral.

Lo relevante es su tamaño: arena de 211–323 KB y pesos de 68,7–197 KB en cuantización completa INT8, lo que permite inferencia en silicio real (ESP32-P4, ESP32-S3, ESP32-C6 sin PSRAM) con latencias de 150 ms a 1,8 s por tile. La variante de producción Offshore FV_SOUP_V2 reporta 0,089 falsos positivos por tile al 80 % de recall y 98,3 % en nadadores de 8–16 px, y evalúa en splits oficiales de HERIDAL, WiSARD y NOMAD.

El proyecto se publica bajo licencia CC BY 4.0 para los pesos Terra (derivados de HERIDAL CC BY 3.0) y MIT para el código, con variantes Terra, Offshore y Subsea (alpha). No está todavía probado en vuelo real con dron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CenterNet anchor-free con convoluciones depthwise-separable y FPN pequeño |
| Parametros totales | No disponible (tamaño de fichero 68,7–197 KB en INT8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija 160x160x3 RGB nadir en [-1, 1]) |
| Tipos de cuantizacion | INT8 completo (full-int8, cuantización estática, batch=1; QAT en entrenamiento) |
| Idiomas soportados | No disponible (modelo de visión, no de texto) |
| Licencia | CC BY 4.0 (pesos Terra); MIT (código) |
| Formato de pesos | TFLite (`.tflite`), librería `tflite` / `esp-tflite-micro` |

## Arquitectura y entrenamiento

Arquitectura CenterNet anchor-free construida desde cero con convoluciones depthwise-separable y una FPN pequeña. La entrada es un tile nadir de 160x160x3 RGB normalizado en [-1, 1]. La salida es un heatmap de centros de 40x40x1 en las variantes heat-only, o 40x40x3 con `heat`, `log_w` y `log_h` en la variante v3 (box+heat). Las detecciones se extraen como máximos locales 3x3 por encima de un umbral configurable. Todos los modelos de la zoo Terra son full-INT8 estáticos con batch=1 y cuantización QAT (20 minutos de QAT dentro del pipeline de entrenamiento).

El entrenamiento parte de HERIDAL (licencia CC BY 3.0), con reparto oficial de test de 3.507 tiles y 372 personas, y se evalúa además en el clip externo WiSARD (6.336 tiles) y en 4.000 tiles vacíos NOMAD. Se documenta un experimento v5 de destilación multi-dominio (`train_v5_md.py`, 2026-12-24) que agrupó HERIDAL, SARD y negativos de Serbia/Karst con randomización de ISP y destilación 4x ponderada a primer plano: aumentó el recall externo en WiSARD +9,7 puntos (62,2 % → 71,9 %) pero un profesor corto de 6 épocas causó sobre-disparo severo (FA en HERIDAL test 0,330 → 0,651; FA en NOMAD 1,073 → 1,893), por lo que no se promovió. También se prueban variantes con self-distillation (HSD) y weight soup (SOUP).

## Capacidades

- Detección de personas en imágenes aéreas nadir (vista cenital) a resolución de tile 160x160.
- Localización por heatmap de centros (anchor-free), con variantes que añaden regresión de caja (`log_w`, `log_h`).
- Inferencia en microcontroladores con cuantización INT8 completa: ESP32-P4, ESP32-S3 y ESP32-C6.
- Ejecución sin PSRAM en ESP32-C6 mediante XIP desde flash.
- Detección de nadadores y personas de 8–16 px (98,3 % reportado en el variante Offshore FV_SOUP_V2).
- No dispone de tool calling, agentes, capacidades multilingües ni generación de texto: es exclusivamente un detector visual.

## Casos de uso

- Búsqueda y rescate con dron: ejecutar el detector en el propio microcontrolador del dron para filtrar tiles en vuelo y marcar coordenadas candidatas antes de transmitir imágenes completas por enlace de radio.
- Vigilancia costera con dron de bajo coste: la variante Offshore FV_SOUP_V2 (191 KB, 0,089 FA/tile al 80 % de recall) permite detectar nadadores sobre superficie de agua con hardware de 3–5 USD.
- Detección embarcada en plataforma ESP32-S3 + cámara OV5640: con 6,4–6,65 FPS en Nano sobre N16R8 con PSRAM Octal, permite procesamiento en tiempo cuasi real con un enlace de vídeo de baja tasa.
- Nodos desplegables sin PSRAM (ESP32-C6): a 0,8 FPS con la variante FN_SEP, es adecuado para escaneo periódico de puntos fijos o balizas de rescate con autonomía alta.
- Prototipado y validación en navegador: la demo de Hugging Face Spaces permite evaluar los pesos INT8 sobre imágenes propias antes de portar al firmware.
- Investigación en TinyML aéreo: reproduce el pipeline (preparación de HERIDAL, entrenamiento QAT, barrido de umbrales) para comparar contra otros detectores embebidos.
- Filtrado de falsos positivos en pipelines de detección en servidor: por su tamaño (68,7–197 KB), puede servir como primera etapa de descarte sobre tiles vacíos antes de pasar a un detector más grande.

## Benchmarks y rendimiento

Model zoo Terra (evaluado en split oficial HERIDAL test, WiSARD y NOMAD):

| Modelo | Tamaño | Salida | HERIDAL Test (Rec / Prec / FA) | FA @ 80% Rec | Recall @ 0,3 FA | WiSARD @ 0,5 FA | NOMAD Empty FA | Fichero |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FV_SOUP (v4 Full Soup) | 191,0 KB | 40x40x1 | 81,2 % / 26,8 % / 0,23 | 0,195 | 81,2 % | 61,3 % | 0,81 | `voxhod_v4_soup_int8.tflite` |
| FN_HSD (Nano v2 Self-Distill) | 74,7 KB | 40x40x1 | 81,7 % / 20,8 % / 0,33 | 0,225 | 80,9 % | 63,3 % | 0,85 | `voxhod_nano_v2_hsd_int8.tflite` |
| FN_SOUP (Nano v2 Soup) | 74,7 KB | 40x40x1 | 84,7 % / 17,3 % / — | — | 81,2 % | 63,2 % | — | `voxhod_nano_v2_soup_int8.tflite` |
| FN_SEP (Nano Sep-Head) | 68,7 KB | 40x40x1 | — | 0,240 | — | 64,8 % | — | — |
| v3 (Full, box+heat) | 197,0 KB | 40x40x3 | — | 0,267 | — | — | — | `voxhod_int8.tflite` |

Silicio real (ESP-IDF v5.3.5, `esp-tflite-micro`, -O3):

| Objetivo MCU | Modelo | Tamaño | Arena | Latencia media | Throughput |
|---|---:|---:|---:|---:|---:|
| ESP32-P4 (360 MHz, ESP-NN) | FN_HSD | 74,7 KB | 211,9 KB | 155,08 ms | 6,45 FPS |
| ESP32-P4 (360 MHz, ESP-NN) | FV_HSD | 191,0 KB | 323,4 KB | 335,70 ms | 2,98 FPS |
| ESP32-S3 N16R8 (240 MHz, Octal PSRAM) | FN_SEP | 68,7 KB | 212,6 KB | 150,38 ms | 6,65 FPS |
| ESP32-S3 N16R8 (240 MHz, Octal PSRAM) | FN_HSD | 74,7 KB | 211,9 KB | 156,50 ms | 6,39 FPS |
| ESP32-S3 (240 MHz, Quad PSRAM) | FN_HSD | 74,7 KB | 223,1 KB | 331,28 ms | 3,02 FPS |
| ESP32-C6 (160 MHz, XIP Flash, 0 PSRAM) | FN_SEP | 68,7 KB | 212,3 KB | 1.256,04 ms | 0,80 FPS |
| ESP32-C6 (160 MHz, XIP Flash, 0 PSRAM) | FN_HSD | 74,7 KB | 211,8 KB | 1.793,90 ms | 0,56 FPS |

## Requisitos de hardware

- VRAM: no aplica en el sentido clásico; el modelo está pensado para ejecutarse en microcontroladores, no en GPU. Necesita arena de 211,8–323,4 KB en RAM del MCU.
- Plataformas verificadas: ESP32-P4 (360 MHz, ESP-NN), ESP32-S3 N16R8 con PSRAM Octal, ESP32-S3 con PSRAM Quad, y ESP32-C6 con XIP desde flash y 0 PSRAM.
- Cabe en hardware de bajo coste sin GPU: el rango de memoria (0,2–0,3 MB de arena) y de peso (68,7–197 KB) es compatible con ESP32 básicos; no es necesario PSRAM en el caso del C6.
- Opciones de despliegue: `esp-tflite-micro` sobre ESP-IDF v5.3.5, con `esp-nn 1.6.0` para kernels CNN optimizados; los `.tflite` son compatibles con TensorFlow Lite estándar en servidor o en la demo de Hugging Face Spaces.
- Latencia y throughput medidos en placa: 150–336 ms por tile en ESP32-S3/P4 (6,4–6,65 FPS en Nano, ~3 FPS en Full), y 1,26–1,79 s en ESP32-C6 por XIP desde flash (0,56–0,80 FPS).

## Comparativa con modelos similares

No se dispone de benchmarks comparativos con otros detectores aéreos TinyML en la información proporcionada. Los modelos equivalentes de la misma familia que sí aparecen son:

| Modelo | Tamaño | Licencia | Disponibilidad |
|---|---:|---|---|
| VoxHOD Terra (FV_SOUP / FN_HSD / FN_SOUP / v3) | 68,7–197 KB | CC BY 4.0 | Hugging Face, TFLite INT8 |
| VoxHOD-Offshore (FV_SOUP_V2) | 191 KB | CC BY 4.0 | Hugging Face |
| VoxHOD-Subsea (alpha) | No disponible | CC BY 4.0 | Hugging Face |

## Limitaciones y advertencias

- Falsos positivos por cambio de cámara: el entrenamiento con una sola cámara (HERIDAL) provoca 0,81–1,07 falsos positivos por tile en terreno vacío de NOMAD; se ha documentado explícitamente.
- No probado en vuelo real con dron: las métricas provienen de split de test offline y de bench en placa, no de misión aérea.
- No promoción del v5 multi-dominio: el experimento de destilación multi-dominio no se promovió por el sobre-disparo severo del profesor de 6 épocas.
- Subsea (alpha): la detección por punto central es una mala representación para residuos submarinos en primer plano (16,7 % de recall en Lokrum); congelado.
- Sensibilidad a resolución: los nadadores de 8–16 px requieren la variante Offshore; fuera de ese rango el rendimiento no se documenta.
- Licencia: CC BY 4.0 en los pesos Terra exige atribución a HERIDAL (CC BY 3.0) y al autor; el código es MIT.
- No es un modelo de texto ni multimodal en el sentido de LLM: no debe esperarse razonamiento semántico, tool calling ni generación de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/VoxHOD
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/inviolus/voxhod-demo
- Variante Offshore: https://huggingface.co/inviolus/VoxHOD-Offshore
- Variante Subsea (alpha): https://huggingface.co/inviolus/VoxHOD-Subsea
- Repositorio GitHub: https://github.com/ErdemWilkinson/VoxHOD
