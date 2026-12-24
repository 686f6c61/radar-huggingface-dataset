# DenRakEiw/microduck-songkran-duck-sock-heist-4692

## Resumen

MicroDuck songkran-duck-sock-heist-4692 es una política de control por refuerzo para el robot cuadrúpedo MicroDuck de Pollen Robotics, publicada por el usuario DenRakEiw. El modelo no es un modelo de lenguaje: es un controlador que recibe observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, concebido para ejecutar una marcha ("gait") cargada en una ranura de política del demonio `robotctl`.

El artefacto es una entrada de competición ("Arena entry") para simulación, y el propio autor advierte explícitamente de que no está pensado para un robot real. Se trata de un remix de `rumezhak/microduck-sock-heist-composite-v18`, del que hereda el arranque rápido de estilo sprint y sobre el que se han aplicado búsquedas locales para recortar entre 5 y 15 ms por seed.

La particularidad técnica es que no contiene una red general que generalice a cualquier condición inicial, sino cinco cintas fijas de acciones —una por cada seed oficial de la Arena— seleccionadas a partir de la pose de inicio. Si el robot arranca desde otra posición, se delega en una red anterior del mismo autor denominada `songkran-duck_6027`. El repositorio ocupa 0.0 GB, sin descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (reinforcement learning) exportada a ONNX; arquitectura interna no detallada |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (política de control en tiempo real a 50 Hz) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` conforme al esquema 2 del manifiesto de políticas de MicroDuck |

## Arquitectura y entrenamiento

El modelo es una política perpetua para MicroDuck (observación de 61 dimensiones, 14 acciones, 50 Hz). El repositorio de entrenamiento indicado es `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, aunque el autor señala que la exportación se hizo desde un checkout con cambios sin confirmar. No se detalla la arquitectura interna de la red ni el número total de parámetros.

Metodológicamente, el entrenamiento se basa en reinforcamiento sobre un entorno simulado y, posteriormente, en búsqueda local sobre cinco cintas de acciones fijas, una por cada seed oficial. La búsqueda aplica cambios aleatorios sobre la política base y utiliza un LQR únicamente durante la fase de búsqueda para estabilizar el comportamiento, evaluando sobre una réplica exacta del evaluador de la Arena. Los tiempos resultantes son 4.560, 5.025, 4.565, 4.580 y 4.730 s, con una media de 4.692 s. El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto.

## Capacidades

- Control de locomoción cuadrúpeda para MicroDuck a partir de observaciones de 61 dimensiones y salida de 14 acciones a 50 Hz.
- Ejecución de una marcha perpetua: la política permanece activa hasta que se le indique lo contrario.
- Selección determinista entre cinco trayectorias fijas en función de la pose inicial concreta del robot.
- Arranque rápido tipo sprint, heredado de la política base `rumezhak/microduck-sock-heist-composite-v18`.
- Fallback a la red más antigua `songkran-duck_6027` cuando la pose inicial no coincide con ninguna de las cinco condiciones soportadas.
- Carga en el demonio de MicroDuck mediante el subcomando `robotctl policy load` sobre una ranura de política.
- No dispone de capacidad de razonamiento, generación de texto, código, visión, audio ni tool calling al no ser un modelo lingüístico.

## Casos de uso

- Evaluación en competiciones simuladas tipo Arena: el modelo se ejecuta contra el evaluador de la simulación con los cinco seeds oficiales y permite comparar tiempos de recorrido estandarizados frente a otros participantes.
- Banco de pruebas de pipelines de RL en robótica: sirve como referencia de política finetuneada sobre `microduck-sock-heist-composite-v18` para validar herramientas de evaluación y exportación a ONNX.
- Pruebas de integración del demonio `robotctl`: permite verificar el flujo completo de carga de políticas, esquema 2 de manifiestos y ranuras de política sin necesidad de un robot físico.
- Experimentos de optimización por búsqueda local: las cintas recortadas entre 5 y 15 ms sirven como línea base para calibrar estrategias de búsqueda aleatoria o con estabilización LQR sobre el evaluador réplica.
- Investigación de carry-over entre políticas: el uso de la red heredada como fallback desde poses no cubiertas es un caso concreto para estudiar cobertura de estados iniciales en políticas de locomoción.
- Generación de demostraciones de marcha reproducibles: al ser cintas fijas por seed, permiten reproducir de forma determinista una trayectoria concreta para análisis de vídeos, tiempos o consumo.
- Nota: todos los usos anteriores son en simulación; el autor descarta explícitamente su empleo en un robot real.

## Benchmarks y rendimiento

El autor reporta únicamente tiempos de recorrido sobre los cinco seeds oficiales de la Arena, sobre la simulación y con el evaluador réplica:

| Seed | Tiempo (s) |
|---|---|
| 1 | 4.560 |
| 2 | 5.025 |
| 3 | 4.565 |
| 4 | 4.580 |
| 5 | 4.730 |
| Media | 4.692 |

La política base `rumezhak/microduck-sock-heist-composite-v18` se referencia con un tiempo de 4.700 s, y la búsqueda local ha rebajado cada seed entre 5 y 15 ms.

No se han publicado resultados de benchmarks de referencia (MMLU, HumanEval, GSM8K ni equivalentes en control) en la información disponible, ya que el modelo no pertenece a esa categoría.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se distribuye como `policy.onnx` dentro de un repositorio de 0.0 GB, lo que sugiere un peso muy reducido, pero no se publica tamaño de parámetros ni de fichero.
- GPU recomendadas: no disponibles; no se indica requisito de aceleración por GPU. El demonio MicroDuck está orientado a ejecución en tiempo real a 50 Hz sobre el robot o en simulación.
- Cabida en GPU de consumo: no confirmada en la información disponible; coherente con un despliegue en CPU o embebido dado el tamaño del repositorio, pero no se aporta dato.
- Opciones de despliegue: demonio MicroDuck con `robotctl policy load <slot> DenRakEiw/microduck-songkran-duck-sock-heist-4692`; el runtime espera `policy.onnx` y `manifest.json` conforme al esquema 2 (`docs/policy-manifest.md`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y cuántico: la política está diseñada para 50 Hz (20 ms por ciclo) con observaciones en bruto; el tiempo de los recorridos en simulación está en el rango de 4.560 a 5.025 s para una vuelta completa. No se publica throughput ni latencia medida del runtime.

## Comparativa con modelos similares

| Modelo | Tipo | Relación | Tiempo reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-songkran-duck-sock-heist-4692 | Política RL ONNX para MicroDuck | Modelo evaluado | Media 4.692 s en 5 seeds | No disponible | HF, 0 descargas, 0 likes |
| rumezhak/microduck-sock-heist-composite-v18 | Política RL base | Modelo base (finetune) | 4.700 s | No disponible | Hugging Face |
| DenRakEiw/songkran-duck_6027 | Política RL anterior del mismo autor | Fallback desde poses no cubiertas | No disponible | No disponible | Hugging Face (referenciada en la card) |

No se han identificado otras alternativas directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso excluido en robot real: la card declara explícitamente "simulation only, not for a real robot".
- Cobertura nula fuera de las cinco poses iniciales oficiales: el modelo ejecuta cintas fijas reconocidas desde la pose de inicio; cualquier otra condición delega en la red anterior, de la que no se publican tiempos.
- Naturaleza de solución "hardcoded": al tratarse de cintas de acciones fijas por seed, el comportamiento no generaliza y queda atado al conjunto de evaluación concreto.
- Sobrecosecha de semilla: los tiempos reportados provienen de búsqueda local sobre el evaluador réplica, por lo que pueden no trasladarse a variaciones del entorno o del ejecutor.
- Licencia no disponible: no se especifican términos de uso, reproducción ni comercialización.
- Procedencia de los pesos: exportación desde un checkout con cambios sin confirmar, lo que dificulta reproducir exactamente el entrenamiento.
- Créditos y posibles objeciones: el autor atribuye partes del movimiento a bp-tsuji, HlibPlakhtii, lphatnguyen, jrubiosainz y a1rb4Ck y deja abierta la posibilidad de que algún autor discrepe; conviene verificar los permisos antes de reutilizar el artefacto.
- Sin datos de idiomas ni de sesgos, por no ser un modelo lingüístico.
- Disponibilidad muy limitada en el momento de la consulta: 0 descargas y 0 likes, lo que reduce la evidencia pública de uso real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-songkran-duck-sock-heist-4692
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v18
- Repositorio del robot MicroDuck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL (rama `denrakeiw-070`, commit `6c0b5d452`): https://github.com/pollen-robotics/microduck_rl
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio
