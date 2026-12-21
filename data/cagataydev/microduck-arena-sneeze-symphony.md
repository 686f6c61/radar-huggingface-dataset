# cagataydev/microduck-arena-sneeze-symphony

## Resumen

Sneeze Symphony es una política de control robótico en formato ONNX publicada por el usuario cagataydev dentro del ecosistema MicroDuck Arena de Pollen Robotics. Se trata de un actor de 14 articulaciones que controla a siete cantantes simulados en MuJoCo, cada uno con su propia parte vocal y trayectoria, sincronizados sobre una partitura de 180 notas a 150 BPM durante 20 segundos. El modelo deriva del actor Quartet, a su vez exportado desde Drunk Duck v4, y se ha ajustado mediante una búsqueda de entropía cruzada en cinco rondas para mejorar la coreografía (órbita, giros hacia dentro, dispersión tras el estornudo y final equilibrado).

El interés de esta ficha es limitado para el público general de IA: no es un modelo de lenguaje, sino un artefacto de simulación con una política de 61 entradas y 14 salidas, sin validación en hardware real. Su relevancia radica en que documenta un flujo completo y reproducible de entrenamiento de políticas para robótica simulada (ONNX + timeline + scripts de reconstrucción), con métricas de rehearsal verificables en Linux y macOS.

El repositorio ocupa 0,0 GB, no tiene descargas ni likes, y se publicó el 21 de diciembre de 2026. La licencia del código es Apache 2.0, mientras que la partitura, el replay y las imágenes quedan bajo CC BY-NC-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control (actor) para simulación MuJoCo; 61 entradas y 14 salidas (14 articulaciones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre timeline de 20 s a 50 Hz) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX; el modelo base figura como quantized) |
| Idiomas soportados | no disponible (no aplica; cues vocales sin letra) |
| Licencia | Apache 2.0 para código y controlador; CC BY-NC-SA 4.0 para partitura, replay e imágenes |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

El artefacto es un actor de política para robótica simulada con 61 entradas y 14 salidas, pensado para controlar un conjunto de siete performers de 14 articulaciones cada uno dentro de una única simulación MuJoCo. No se especifica la topología interna de la red (capas, activaciones, número de parámetros), solo el contrato de entradas y salidas y su exportación a ONNX. El modelo base es `cagataydev/microduck-arena-quartet`, un export de Arena de Drunk Duck v4 con commit fijado (`6d20dd62...`), y el actor Quartet se congeló como punto de partida.

El ajuste se realizó con una búsqueda de entropía cruzada de cinco rondas, probando siete configuraciones por ronda sobre las ganancias de comando del actor y comparando siete finalistas en tres arranques distintos. La función objetivo de rehearsal premiaba una órbita limpia, giros hacia dentro, una dispersión decidida y un final equilibrado; la métrica media pasó de 0,177 a 0,312. La partitura (melodía a 150 BPM, cues vocales sin letra, posiciones y tiempos) es original del autor. El entrenamiento y la reconstrucción son reproducibles localmente con el paquete público de MicroDuck Arena 0.7.0, sin credenciales ni archivos privados.

## Capacidades

- Control de locomoción y coreografía para siete agentes simulados de 14 articulaciones en MuJoCo.
- Sincronización temporal con una partitura de 180 notas a 150 BPM durante 20 segundos.
- Ejecución de trayectorias coordinadas: órbita del coro (161–172° alrededor del centro del escenario), giros del solista y dispersión tras el estornudo.
- Respuesta a arranques perturbados (poses y retardos de actuador) en pruebas de generalización.
- Exportación a ONNX para ejecución con `arena score policy.onnx --event got-a-talent --timeline timeline.json`.
- Reproducción determinista del replay y de la reconstrucción del modelo desde código fuente.
- No soporta tool calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en control multi-agente simulado: usar el actor como línea base reproducible para estudiar coordinación de siete agentes con contrato de 61 entradas y 14 salidas en MuJoCo.
- Benchmarking de políticas de robótica: comparar el objetivo de rehearsal (0,177 → 0,312) frente a nuevas variantes entrenadas con búsqueda de entropía cruzada sobre las mismas ganancias de comando.
- Validación de pipelines de exportación ONNX: el repositorio incluye `SHA256SUMS`, `manifest.json` y scripts de reconstrucción que permiten verificar que el binario exportado coincide bit a bit con el entrenado.
- Demostraciones de arte generativo robótico: la combinación de partitura original, cues vocales sin letra y coreografía sirve para instalaciones o vídeos en el espacio MicroDuck Arena.
- Pruebas de robustez ante perturbaciones: los arranques con poses y retardos de actuador distintos permiten evaluar la sensibilidad del controlador a condiciones iniciales.
- Reproducción educativa de un flujo completo: desde la política base (Quartet / Drunk Duck v4) hasta el ajuste por CEM, el replay y el render, todo con dependencias públicas y sin credenciales.
- Evaluación de latencia en simulación a 50 Hz: el registro de rehearsal en Linux sirve para medir el coste de ejecución del actor en un bucle de control en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas de rehearsal propias, resumidas a continuación:

| Metrica (Runner 5, Linux, Arena seed 1) | Valor |
|---|---:|
| Tiempo mínimo en pie | 20,00 s |
| Distancia mínima entre centros de tronco | 36,5 cm |
| Órbita del coro alrededor del centro | 161–172° |
| Desplazamiento mediano hacia fuera tras el estornudo | 38,4 cm |
| Inclinación máxima del tronco | 13,0° |
| Objetivo medio de rehearsal (antes → después) | 0,177 → 0,312 |

Los siete performers se mantuvieron en pie los 20 segundos completos en cinco ejecuciones en Linux (`linux.json`) y tres en macOS ARM64 (`arm64.json`), incluyendo la semilla 1 en ambas plataformas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el actor es un ONNX pequeño (61 entradas, 14 salidas), por lo que se espera que quepa en CPU.
- GPU recomendadas: no disponible; no se documenta requisito de GPU. La simulación MuJoCo puede ejecutarse en CPU.
- Compatibilidad con GPU de consumo: presumiblemente sí en cualquier GPU moderna o incluso solo CPU, aunque el autor no lo confirma.
- Opciones de despliegue: MicroDuck Arena 0.7.0 con el comando `arena score policy.onnx --event got-a-talent --timeline timeline.json`; ejecución del replay local con `replay.mp4`; reconstrucción desde `source/README.md`.
- Latencia y throughput: el registro de rehearsal se grabó a 50 Hz en tiempo real en Linux; no se publican cifras de latencia por paso ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sneeze Symphony (`cagataydev/microduck-arena-sneeze-symphony`) | Política robótica ONNX (61→14) | no disponible | no aplica (timeline 20 s) | Apache 2.0 + CC BY-NC-SA 4.0 | Hugging Face, 0 descargas |
| Quartet (`cagataydev/microduck-arena-quartet`) | Política robótica ONNX, modelo base | no disponible | no aplica | no disponible en la información | Hugging Face |
| Drunk Duck v4 (`cagataydev/microduck-002-drunk-duck-v4`) | Política robótica origen | no disponible | no aplica | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo simulación: el propio autor indica que este actor legacy de 61 entradas y 14 salidas no tiene validación en hardware real.
- Licencia mixta: el código y los cambios del controlador son Apache 2.0, pero la partitura, el replay y las imágenes están bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial de esos activos.
- Sin datos de parámetros, topología interna ni benchmarks públicos; la evaluación se limita a métricas de rehearsal del autor.
- El rendimiento se ha medido en un número reducido de ejecuciones (5 en Linux, 3 en macOS) y con una única semilla compartida (seed 1); la generalización a otras condiciones no está caracterizada.
- Los efectos visuales del vídeo (cáscaras, iluminación, cortes de cámara, subtítulos, picos cantores) son decorativos y no forman parte del comportamiento del actor.
- No es un modelo de lenguaje: no debe evaluarse con métricas de MMLU, HumanEval o GSM8K ni utilizarse para tareas de texto, código o razonamiento.
- El repositorio no tiene descargas ni likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso o validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-sneeze-symphony
- Modelo base (Quartet): https://huggingface.co/cagataydev/microduck-arena-quartet/tree/6d20dd62ac8c87b846028d7ed34403dfeb7e0b56
- Origen (Drunk Duck v4): https://huggingface.co/cagataydev/microduck-002-drunk-duck-v4/tree/af44c6a71fe280288e06b0428bf98004be31ea4f
- MicroDuck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- MicroDuck Arena (código, versión 0.7.0): https://huggingface.co/spaces/pollen-robotics/microduck-arena/tree/a49419a8911052d75628072a38fd3acf1b37abeb
- Reproducción en el Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MAB9JDXWZCATNSE29N6Y
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Archivos del repositorio: `policy.onnx`, `timeline.json`, `manifest.json`, `replay.mp4`, `arrangement.png`, `linux.json`, `arm64.json`, `search.json`, `rehearsal.txt`, `SHA256SUMS`, `LICENSE`, `NOTICE`, `source/README.md`
