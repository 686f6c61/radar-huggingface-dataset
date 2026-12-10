# MiaoWuMiaoWuy/stardew-md-v3

## Resumen

Stardew MD v3 es una política de navegación local de tamaño muy reducido (aproximadamente 0,38 MB) publicada en formato ONNX por el usuario MiaoWuMiaoWuy. Su función es predecir la siguiente acción de movimiento de un agente automático que juega a Stardew Valley, a partir de una rejilla de 21×21 celdas centrada en el personaje. No es un modelo de lenguaje ni un transformer generativo: es una política de control entrenada específicamente para navegar por granjas, minas, edificios y portales sin depender de un planificador global tipo A*.

El modelo resuelve un problema muy concreto dentro de un pipeline de agente de juego: la navegación reactiva a corto plazo. Recibe 11 canales de información espacial (colisión, portales, puertas, agua, obstáculos, objetos rompibles, entidades, objetivo, ruta, peligro y bordes) más 8 flags escalares, y devuelve una única acción de movimiento por paso, incluyendo decisiones de romper o no romper un obstáculo. Se usa junto al controlador de movimiento nativo del juego, no como sustituto de la validación de colisiones.

Es relevante para desarrolladores que construyen agentes de videojuegos porque demuestra un enfoque de política local pequeña y desplegable en local, entrenada con behavior cloning y DAgger sobre siete familias de escenarios, con criterios de aceptación medibles (al menos 85 % de autonomía en rutas de 21 a 50 celdas, cero roturas ilegales y cero entradas erróneas en portales). La información disponible sobre arquitectura interna, parámetros y contexto es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de navegación en ONNX; no se detalla la topología interna) |
| Parámetros totales | no disponible (pesos de aproximadamente 0,38 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de rejilla 21×21 con 11 canales más 8 flags escalares |
| Tipos de cuantización | no disponible (el artefacto distribuido es ONNX) |
| Idiomas soportados | no disponible (modelo no lingüístico; opera sobre estado del juego) |
| Licencia | MIT |
| Formato de pesos | ONNX (`movedecision_2d.onnx`) |

## Arquitectura y entrenamiento

La model card no describe la topología interna de la red (capas, tipo de convoluciones, número de parámetros). Lo que sí se especifica es la interfaz: entrada compuesta por una rejilla de 21×21 con 11 canales (colisión, portales, puertas, agua, obstáculos, objetos rompibles, entidades, objetivo, ruta, peligro y bordes) más 8 flags escalares, y salida de una acción de movimiento por paso, que incluye la decisión de romper o no romper un obstáculo. El modelo se distribuye como un único fichero ONNX de aproximadamente 0,38 MB, lo que sugiere una red convolucional pequeña orientada a inferencia en local.

El entrenamiento combina behavior cloning y DAgger sobre siete familias de escenarios: rutas estáticas, obstáculos dinámicos, seguimiento de entidades, roturas autorizadas, recuperación de mapa, aproximación y entrada en portales, y evitación de portales. El repositorio incluye `split.json` con la partición de mapas de entrenamiento y validación, `local_acceptance.json` con resultados de aceptación (autonomía, roturas ilegales, portales erróneos) y `manifest.json` con estadísticas del dataset, sin datos crudos del juego. No se detalla el número de tokens ni la composición exacta del dataset más allá de esas familias de escenarios.

## Capacidades

- Predicción de la siguiente acción de movimiento en una rejilla local de 21×21 centrada en el personaje.
- Navegación reactiva por granjas, minas, edificios y portales sin planificador global.
- Decisión de romper o no romper obstáculos en función del contexto.
- Aproximación y entrada en portales, así como evitación de portales cuando corresponde.
- Recuperación de mapa ante situaciones de desorientación.
- Seguimiento de entidades y manejo de obstáculos dinámicos.
- Integración con el controlador de movimiento nativo del juego y con el modo `hybrid` del agente.
- No soporta tool calling, function calling, agentes multi-paso genéricos ni capacidades multilingües: es una política de control específica del dominio.

## Casos de uso

- Agente automático de Stardew Valley: se configura `md_onnx_path` apuntando al fichero ONNX y `md_mode: hybrid`; la política predice cada paso de movimiento y el controlador nativo ejecuta y valida la colisión.
- Navegación en minas: el canal de peligro y el de obstáculos permiten al agente sortear enemigos y rocas sin un pathfinder global, útil en entornos con geometría cambiante.
- Rutas largas en granja: con autonomía declarada de al menos 85 % en rutas de 21 a 50 celdas, sirve para desplazamientos entre cultivos, cobertizos y puntos de recogida.
- Gestión de portales: la familia de escenarios de aproximación, entrada y evitación de portales permite transitar entre mapas sin entradas erróneas, según los criterios de aceptación del autor.
- Rotura controlada de obstáculos: la salida incluye la decisión de romper o no romper, lo que permite integrar la política en tareas de recolección o despeje de caminos.
- Recuperación tras desorientación: el escenario de map recovery está contemplado en el entrenamiento, útil cuando el agente pierde la referencia espacial.
- Prototipado de agentes de juego en local: al ser un ONNX de 0,38 MB, se puede ejecutar en CPU sin GPU y sirve como componente de referencia en pipelines de investigación sobre navegación reactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta criterios de aceptación cualitativos y cuantitativos en `local_acceptance.json`:

| Métrica de aceptación | Objetivo declarado |
|---|---|
| Autonomía en rutas de 21 a 50 celdas | ≥ 85 % |
| Roturas ilegales | 0 |
| Entradas erróneas en portales | 0 |

No se dispone de latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el artefacto ONNX ocupa aproximadamente 0,38 MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente. Para el pipeline completo del agente habrá que sumar los requisitos del modelo de grounding (WT v3.1, basado en Qwen3-1.7B).
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de navegación local para Stardew Valley ni políticas ONNX equivalentes. El modelo de grounding asociado (stardew-wt-v3.1-lora, basado en Qwen3-1.7B) cumple una función distinta dentro del mismo pipeline y no es un sustituto directo.

## Limitaciones y advertencias

- Es una política específica de Stardew Valley: no generaliza a otros juegos ni a tareas fuera de la navegación local.
- No sustituye al controlador de movimiento ni a la validación de colisiones del juego; debe usarse junto a ellos.
- Si falta el fichero ONNX, el agente rechaza caminar y no cae de forma silenciosa a un A* global, lo que exige configurar correctamente `md_onnx_path`.
- Los criterios de aceptación (≥85 % de autonomía, cero roturas ilegales, cero portales erróneos) son declaraciones del autor; no se han verificado de forma independiente en la información disponible.
- No hay datos publicados sobre sesgos, tasas de alucinación (concepto poco aplicable a una política de control) ni comportamiento fuera de distribución.
- La licencia MIT permite uso comercial, pero el modelo depende del ecosistema del agente y del juego; conviene revisar las condiciones de uso de Stardew Valley para despliegues públicos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación por parte de la comunidad es prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MiaoWuMiaoWuy/stardew-md-v3
- Modelo de grounding (WT v3.1): https://huggingface.co/MiaoWuMiaoWuy/stardew-wt-v3.1-lora
- Modelo base de WT: https://huggingface.co/Qwen/Qwen3-1.7B
