# changh95/wall-oss-0.5-base-p150

## Resumen

`wall-oss-0.5-base-p150` es un paquete de megakernel persistente y modular para el modelo Wall-OSS-0.5, un VLA (vision-language-action) de 4,1 mil millones de parametros con 36 capas, arquitectura MoT (mixture of transformers) de dos expertos enrutados de forma dura y cabezal de flow matching. Lo publica el usuario `changh95` como puerto y empaquetado para hardware Tenstorrent Blackhole (`p150` y QuietBox 2 `p300c`), con soporte para la biblioteca LeRobot mediante el repositorio `changh95/tt-lerobot`.

El modelo no incluye pesos propios: el repositorio apunta en tiempo de ejecucion a `lerobot/wall-oss-0.5` en Hugging Face Hub, que se descarga bajo demanda. El paquete contiene tres megakernels persistentes (`W05_VISION`, `W05_PREFIX` y `W05_EXPERT`) sobre una rejilla escalable de `11 x 10` workers `tensix`, con codigo ELF de 5-RISC por ring por debajo de 128 KiB.

Su relevancia radica en que traslada la inferencia de un VLA de robotic a aceleradores Tenstorrent, con paridad numerica frente a la implementacion de referencia (PCC entre 0,9983 y 0,9998 en 16 de 16 casos) y una aceleracion de 63,3x frente a CPU (de 3.502,9 ms a 55,36 ms en dispositivo y 56,53 ms de extremo a extremo real). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoT (mixture of transformers) de 36 capas con 2 expertos y enrutado duro; backbone Qwen2.5-VL; cabezal de flow matching; megakernel persistente en Tenstorrent (ttnn / tt-metal) |
| Parametros totales | 4,1 B (heredados del modelo base `lerobot/wall-oss-0.5`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete de megakernel (ELF de 5-RISC por anillo, < 128 KiB); los pesos se descargan en tiempo de ejecucion de `lerobot/wall-oss-0.5` |

## Arquitectura y entrenamiento

El modelo base es un VLA de 4,1 B con 36 capas que combina un backbone de percepcion y lenguaje derivado de Qwen2.5-VL con una arquitectura MoT de dos expertos y enrutado duro, mas un cabezal de flow matching para generar acciones. La variante `p150` reempaqueta la inferencia en tres megakernels persistentes ejecutados sobre una rejilla escalable de `11 x 10` workers `tensix` en un unico chip Blackhole: `W05_VISION` (18,48 ms), `W05_PREFIX` (24,66 ms) y `W05_EXPERT` (13,86 ms con `N=10`, con 314,7 GB/s de ancho de banda efectivo de DRAM). El kernel admite `N=1..16` en tiempo de ejecucion sin recaptura.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica de este repositorio es de despliegue, no de entrenamiento: megakernels persistentes con determinismo bit-exacto (diferencia 0,0), 16 de 16 casos de prueba en paridad con PCC entre 0,9983 y 0,9998, y una aceleracion de 63,3x respecto a CPU (3.502,9 ms -> 55,36 ms en dispositivo, 56,53 ms E2E). El digest del codigo de kernel es `4cfe351d481005d5` y los anillos ELF miden 106,30 KiB (`W05_VISION`), 88,71 KiB (`W05_PREFIX`) y 67,00 KiB (`W05_EXPERT`).

## Capacidades

- Generacion de acciones roboticas (VLA) con cabezal de flow matching a partir de observaciones visuales y de lenguaje.
- Percepcion y comprension de imagenes y texto mediante backbone Qwen2.5-VL.
- Inferencia en dispositivo sobre Tenstorrent Blackhole (`p150`, QuietBox 2 `p300c`) con `ttnn` / `tt-metal`.
- Ejecucion determinista bit-exacta en dispositivo.
- Escalado del tamano de lote (`N=1..16`) en tiempo de ejecucion sin recaptura del kernel.
- Integracion con LeRobot v0.7.1 mediante el puerto `changh95/tt-lerobot`.
- Servicio HTTP `/predict` para servir el modelo remotamente.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible.

## Casos de uso

- Inferencia de politica visio-lenguaje-accion en entornos Tenstorrent Blackhole: el paquete expone los tres megakernels persistentes y la rejilla de `11 x 10` workers para ejecutar el VLA completo con latencias de 44 a 56 ms por paso, sin GPU.
- Servicio HTTP de politica robotic: mediante `python code/server/app.py --weights lerobot/wall-oss-0.5 --port 20000` se levanta un endpoint `/predict` con presets de rendimiento (`b704`, `b768`), adecuado para integrar un bucle de control de robot sobre red local.
- Control de manipuladores con bucle de 10 a 20 Hz: las latencias medianas de 44,05 ms (`b704_n1`) y 48,97 ms (`b704_n5`) permiten cerrar el bucle de control con multiples candidatos de accion por paso.
- Validacion de paridad frente a la implementacion de referencia: los 16 casos con PCC 0,9983-0,9998 y determinismo bit-exacto sirven para certificar migraciones de inferencia antes de desplegar en robot.
- Integracion con LeoRobot en pipelines de robotica: el puerto LeRobot v0.7.1 de `tt-lerobot` permite conectar el modelo a los formatos de dataset y politica de LeRobot.
- Evaluacion de rendimiento y ancho de banda: los presets medidos (de 91,2 a 143,4 GB/s de DRAM efectiva, y 314,7 GB/s en `W05_EXPERT`) sirven para comparar configuraciones `b704` y `b768` y dimensionar despliegues con hasta 10 muestras por lote.

## Benchmarks y rendimiento

Rendimiento medido en un chip Blackhole con rejilla escalable `11 x 10` (unidades `tensix`):

| Preset (`11x10` tensix) | Mediana de replay | p10 | p90 | DRAM efectiva |
|---|---:|---:|---:|---:|
| `b704_n1` | 44,05 ms | 43,91 ms | 44,14 ms | 91,2 GB/s |
| `b704_n5` | 48,97 ms | 48,59 ms | 49,11 ms | 117,6 GB/s |
| `b704_n10` | 55,36 ms | 55,16 ms | 55,50 ms | 143,4 GB/s |
| `b768_n1` | 44,03 ms | 43,89 ms | 44,34 ms | 91,2 GB/s |
| `b768_n5` | 49,08 ms | 48,96 ms | 49,32 ms | 117,4 GB/s |
| `b768_n10` | 56,06 ms | 55,92 ms | 56,17 ms | 141,6 GB/s |

Otras metricas publicadas: 16 de 16 casos de prueba en paridad (PCC 0,9983-0,9998), determinismo bit-exacto (0,0), 63,3x de aceleracion frente a CPU (3.502,9 ms -> 55,36 ms en dispositivo, 56,53 ms E2E), y desglose por etapa de `18,48 ms` (`W05_VISION`), `24,66 ms` (`W05_PREFIX`) y `13,86 ms` (`W05_EXPERT` con `N=10` y 314,7 GB/s). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Acelerador: obligatorio un chip Tenstorrent Blackhole; soportados `p150` y QuietBox 2 `p300c` con rejilla escalable `11 x 10` workers `tensix`.
- VRAM: no disponible. El paquete no declara requisitos de memoria del dispositivo y los pesos se descargan en tiempo de ejecucion de `lerobot/wall-oss-0.5`.
- GPU convencionales (A100, H100, RTX 4090): no soportadas por este paquete; el modelo base `lerobot/wall-oss-0.5` es la via de referencia, pero sus requisitos no figuran en la informacion disponible.
- Herramientas: `ttnn` y `tt-metal` sobre Tenstorrent, con el repositorio `changh95/tt-lerobot` y LeRobot v0.7.1.
- Despliegue: servidor HTTP `/predict` incluido en `tt-lerobot`; los detalles estan en `SERVING.md` y `PERF_PRESETS.md`. Opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan y no estan disponibles para este hardware.
- Latencia y throughput: mediana de 44,05 ms con `N=1` (`b704`) y 55,36 ms con `N=10` (`b704`); extremo a extremo real de 56,53 ms; 63,3x frente a CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| `changh95/wall-oss-0.5-base-p150` | 4,1 B (base) | no disponible | Tenstorrent Blackhole (`p150` / `p300c`) | Apache 2.0 | Paridad 16/16; 44-56 ms por paso; 63,3x vs CPU |
| `lerobot/wall-oss-0.5` | 4,1 B, 36 capas | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible |
| Otras alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Hardware exclusivo: el paquete solo funciona en Tenstorrent Blackhole (`p150` / `p300c`); no hay soporte declarado para GPU NVIDIA, AMD ni CPU.
- Pesos no incluidos: el repositorio no contiene los pesos; requiere acceso en tiempo de ejecucion a Hugging Face Hub (`lerobot/wall-oss-0.5`), con los riesgos de disponibilidad y versionado que implica.
- Modelo recien publicado: el repositorio tiene 0 descargas y 0 likes y se creo el 26 de diciembre de 2026; sin validacion de la comunidad.
- Datos ausentes: no se publican longitud de contexto, cuantizaciones, idiomas soportados ni resultados de benchmarks estandar, lo que impide comparar su calidad frente a otros modelos por metricas convencionales.
- Datos de entrenamiento desconocidos: no consta la composicion del dataset ni si hubo RLHF o DPO, por lo que se desconocen sesgos sistematicos.
- Alcance limitado del loteo: el runtime cubre `N=1..16`; lotes mayores requeririan recaptura del kernel.
- Advertencia de licencia: los pesos subyacentes provienen de `lerobot/wall-oss-0.5`, cuya licencia no se detalla en la informacion disponible, aunque el paquete `p150` se publica bajo Apache 2.0.
- Riesgo de alucinacion del backbone de lenguaje (Qwen2.5-VL): no cuantificado en la informacion disponible.
- Los numeros de calibracion `b704` y `b768` se midieron sobre un chip unico; escalar a varios chips puede alterar latencias y ancho de banda.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/wall-oss-0.5-base-p150
- Modelo base: https://huggingface.co/lerobot/wall-oss-0.5
- Puerto LeRobot para Blackhole: https://github.com/changh95/tt-lerobot
