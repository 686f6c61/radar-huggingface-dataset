# inviolus/voxOCR

## Resumen

VoxHOD (publicado en el repositorio de Hugging Face `inviolus/voxOCR`) es un detector de personas en imágenes aéreas de tipo CenterNet, sin anchors, disenado para busqueda y rescate con drones sobre microcontroladores ESP32. El modelo procesa teselas RGB nadir de 160x160 píxeles y devuelve un mapa de calor de centros de persona de 40x40, con variantes que añaden predicción de caja (`heat, log_w, log_h`).

La relevancia principal es su huella: los pesos en INT8 completo ocupan entre 68,7 KB y 197 KB, con arenas de ejecución de 211-323 KB, lo que permite inferencia en ESP32-P4, ESP32-S3 (con PSRAM Octal) y ESP32-C6 sin PSRAM. Los autores reportan entre 0,56 y 6,65 FPS según el modelo y el chip, medidos sobre silicio real con `esp-tflite-micro`.

El proyecto incluye variantes de dominio (Terra, Offshore y Subsea en estado alpha) y resultados negativos documentados de forma explícita, algo poco habitual. La licencia de los pesos es CC BY 4.0 (derivada de HERIDAL CC BY 3.0) y el código es MIT. No consta que el modelo haya sido probado en vuelo real sobre un dron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CenterNet sin anchors con convoluciones depthwise-separable y FPN pequeno; salida heat-only (40x40x1) o heat+box (40x40x3) |
| Parametros totales | No disponible (tamanos de fichero: 68,7 KB, 74,7 KB, 191,0 KB y 197,0 KB en INT8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de 160x160x3 RGB normalizada a [-1, 1]) |
| Tipos de cuantizacion | INT8 completo, estatico, `batch=1` (formato TFLite) |
| Idiomas soportados | No disponible (modelo de vision, no de lenguaje) |
| Licencia | Pesos: CC BY 4.0 (derivada de HERIDAL CC BY 3.0); codigo: MIT |
| Formato de pesos | TFLite (`.tflite`) |
| Pipeline | object-detection |
| Libreria | tflite (`esp-tflite-micro` en microcontrolador) |
| Resolucion de entrada | 160x160x3 RGB nadir |

## Arquitectura y entrenamiento

VoxHOD es un detector CenterNet-style, anchor-free, construido desde cero con convoluciones depthwise-separable y un FPN de tamano reducido. La entrada es una tesela nadir de 160x160x3 RGB en el rango [-1, 1]; la salida es un mapa de calor de centros de persona de 40x40x1 en las variantes heat-only, o de 40x40x3 (`heat, log_w, log_h`) en la variante `v3`. Las detecciones se extraen como maximos locales 3x3 por encima de un umbral.

El entrenamiento reportado usa el conjunto HERIDAL (con `VOX_HEAT_ONLY=1`, `VOX_BALANCED_LOSS=1`, `VOX_WIDTH=0.5` y `VOX_QAT_MINUTES=20` en el script de reproduccion), junto con el clip externo WiSARD y 4.000 teselas vacias de NOMAD para evaluacion. Los pesos finales son soluciones de tipo "soup" y destilacion auto-guiada (variantes `FV_SOUP` y `FN_HSD`). Existe una rama experimental v5 (`train_v5_md.py`, 2026-12-24) con multi-dominio y destilacion guiada por primer plano que no fue promovida: mejoro el recall externo en WiSARD (+9,7 puntos, de 62,2% a 71,9%) pero disparo las falsas alarmas (HERIDAL test FA 0,330 -> 0,651; NOMAD FA 1,073 -> 1,893).

## Capacidades

- Deteccion de personas en imagenes aereas nadir (tamano de persona de aproximadamente 8-16 px).
- Deteccion de puntos de centro mediante maximos locales 3x3 sobre el mapa de calor.
- Variante con prediccion de caja (`heat, log_w, log_h`) para estimar el tamano de la persona.
- Inferencia pura en dispositivo (TinyML) sobre ESP32-P4, ESP32-S3 y ESP32-C6 en formato INT8.
- Compatible con `esp-tflite-micro` y aceleracion ESP-NN.
- Especializaciones por dominio: Terra (HERIDAL), Offshore (nadadores, deteccion a `8-16 px` con 98,3%) y Subsea (alpha, con problemas de representacion en deteccion de residuos en primer plano).
- No dispone de soporte de tool calling, agentes, capacidades multilingues ni generacion de texto: es exclusivamente de vision.

## Casos de uso

- Busqueda y rescate con drones de pequeno consumo: el detector procesa teselas de 160x160 en el propio microcontrolador del dron, permitiendo alertar de personas o nadadores a nivel local sin enlazar la imagen completa a un servidor.
- Deteccion de nadadores en escenario marino (variante Offshore): con `98,3%` de recall en personas de 8-16 px y `0,089 FA/tile` a 80% de recall, es adecuado para monitorizar zonas costeras donde la persona aparece como un objeto minusculo.
- Despliegue en placas sin PSRAM (ESP32-C6): con 0,56-0,80 FPS y 68,7-74,7 KB de pesos, encaja en sistemas con muy poca memoria para detecciones encadenadas de baja frecuencia.
- Nodos de vigilancia a bordo de UAV (ESP32-S3 N16R8 + camara OV5640): el modelo se ejecuta a 6,39-6,65 FPS en configuracion Nano, suficiente para alertar de eventos puntuales y filtrar ventanas de video.
- Prototipos academicos de TinyML aereo: el proyecto publica los scripts de preparacion de HERIDAL, entrenamiento y barrido de umbrales, util para reproducir la comparativa entre modelos.
- Monitorizacion remota de bajo coste (boyas, plataforma fija): ejecuta el modelo en un microcontrolador en escena de campo, con coste energetico reducido.
- Deteccion en tomas de camara unica y censo de personas en imagenes areas de alta resolucion: la salida de heatmap permite conteos aproximados por teselado de la imagen.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test oficial de HERIDAL (3.507 teselas, 372 personas), clip externo WiSARD (6.336 teselas) y 4.000 teselas vacias de NOMAD:

| Modelo | Tamano | Salida | HERIDAL Test (Rec / Prec / FA) | FA @ 80% Rec | Recall @ 0,3 FA | WiSARD @ 0,5 FA | NOMAD Empty FA |
| :--- | ---: | :---: | :---: | ---: | ---: | ---: | ---: |
| `FV_SOUP` (v4 Full Soup) | 191,0 KB | 40x40x1 | 81,2% / 26,8% / 0,23 | 0,195 | 81,2% | 61,3% | 0,81 |
| `FN_HSD` (Nano v2 Self-Distill) | 74,7 KB | 40x40x1 | 81,7% / 20,8% / 0,33 | 0,225 | 80,9% | 63,3% | 0,85 |
| `FN_SOUP` (Nano v2 Soup) | 74,7 KB | 40x40x1 | 84,7% / 17,3% / — | — | 81,2% | 63,2% | — |
| `FN_SEP` (Nano Sep-Head) | 68,7 KB | 40x40x1 | — | 0,240 | — | 64,8% | — |
| `v3` (Full, box+heat) | 197,0 KB | 40x40x3 | — | 0,267 | — | — | — |

Rendimiento medido sobre silicio real (`ESP-IDF v5.3.5`, `esp-tflite-micro`, `-O3`):

| Objetivo | Modelo | Tamano | Arena | Latencia media | Throughput |
| :--- | :--- | ---: | ---: | ---: | ---: |
| ESP32-P4 (360 MHz, ESP-NN) | `FN_HSD` | 74,7 KB | 211,9 KB | 155,08 ms | 6,45 FPS |
| ESP32-P4 (360 MHz, ESP-NN) | `FV_HSD` | 191,0 KB | 323,4 KB | 335,70 ms | 2,98 FPS |
| ESP32-S3 N16R8 (240 MHz, Octal PSRAM, `esp-nn 1.6.0`) | `FN_SEP` | 68,7 KB | 212,6 KB | 150,38 ms | 6,65 FPS |
| ESP32-S3 N16R8 (240 MHz, Octal PSRAM, `esp-nn 1.6.0`) | `FN_HSD` | 74,7 KB | 211,9 KB | 156,50 ms | 6,39 FPS |
| ESP32-S3 (240 MHz, Quad PSRAM) | `FN_HSD` | 74,7 KB | 223,1 KB | 331,28 ms | 3,02 FPS |
| ESP32-C6 (160 MHz, XIP Flash, 0 PSRAM) | `FN_SEP` | 68,7 KB | 212,3 KB | 1.256,04 ms | 0,80 FPS |
| ESP32-C6 (160 MHz, XIP Flash, 0 PSRAM) | `FN_HSD` | 74,7 KB | 211,8 KB | 1.793,90 ms | 0,56 FPS |

## Requisitos de hardware

- Pesos en INT8 de 68,7 a 197,0 KB; arena de ejecucion de 211,8 a 323,4 KB en `esp-tflite-micro`.
- Microcontroladores soportados: ESP32-P4 (360 MHz), ESP32-S3 N16R8 (240 MHz, PSRAM Octal) y ESP32-C6 (160 MHz, sin PSRAM, XIP Flash).
- GPU/VRAM: no aplica en el caso de uso principal; el modelo esta orientado a microcontroladores. No hay datos de despliegue en GPU publicados.
- Despliegue en servidor: via TFLite (runtime estandar) o `esp-tflite-micro` para MCU. No se reporta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision TFLite).
- Latencia y throughput: 150-336 ms por tesela (2,98-6,65 FPS) en ESP32-S3/P4; 1,26-1,79 s (0,56-0,80 FPS) en ESP32-C6.
- Camara de ejemplo en pruebas: OV5640 en ESP32-S3 N16R8.

## Comparativa con modelos similares

No se han publicado comparativas con detectores aereos de proposito general en la informacion disponible. A modo de referencia estructural, el propio proyecto compara sus variantes internas (Nano 68,7-74,7 KB frente a Full 191-197 KB) y reporta que el salto de Full a Nano reduce el tamano un 61-65% con perdida moderada de precision (HERIDAL Prec 26,8% a 20,8% en `FN_HSD`). No hay datos frente a modelos como YOLO, RT-DETR o detectores genericos de TinyML en la informacion proporcionada.

| Aspecto | VoxHOD `FN_HSD` | VoxHOD `FV_SOUP` | Alternativas externas |
|---|---|---|---|
| Tamano | 74,7 KB | 191,0 KB | no disponible |
| Precision HERIDAL | 81,7% Rec / 20,8% Prec | 81,2% Rec / 26,8% Prec | no disponible |
| Licencia | CC BY 4.0 | CC BY 4.0 | no disponible |
| Hardware objetivo | ESP32-P4 / S3 / C6 | ESP32-P4 | no disponible |

## Limitaciones y advertencias

- Falsas alarmas fuera de camara: el entrenamiento solo con HERIDAL produce 0,81-1,07 FA/tile en terreno vacio de NOMAD, lo que limita el uso sin recalibracion sobre datos del dominio objetivo.
- La rama v5 multi-dominio no fue promovida por sobre-activacion grave (FA en HERIDAL test de 0,330 a 0,651; NOMAD de 1,073 a 1,893).
- Rendimiento pobre en deteccion de residuos en primer plano subacuatico (`VoxHOD-Subsea` con 16,7% de recall en Lokrum; congelado).
- Precision moderada en HERIDAL (20,8-26,8%), lo que exige umbrales y post-procesado cuidados (maximos locales 3x3 y umbral configurable).
- Resolucion de entrada fija de 160x160: no admite teselas mayores sin rediseño; las personas menores de ~8 px rinden peor.
- No hay validacion en vuelo real: los benchmarks son sobre silicio en mesa, no en drone volando.
- Licencia CC BY 4.0: exige atribucion; los datos de entrenamiento derivan de HERIDAL (CC BY 3.0), cuyas condiciones pueden afectar a redistribuciones de pesos.
- El peso del modelo es muy bajo, por lo que es sensible a dominios de camara y condiciones de iluminacion no vistas.
- No dispone de salida de clases multiples: es especificamente un detector de personas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/inviolus/voxOCR
- Version Terra: https://huggingface.co/inviolus/VoxHOD
- Version Offshore: https://huggingface.co/inviolus/VoxHOD-Offshore
- Version Subsea (alpha): https://huggingface.co/inviolus/VoxHOD-Subsea
- Demo en navegador: https://huggingface.co/spaces/inviolus/voxhod-demo
- Codigo fuente: https://github.com/ErdemWilkinson/VoxHOD
