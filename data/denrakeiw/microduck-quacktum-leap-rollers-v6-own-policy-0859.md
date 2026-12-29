# DenRakEiw/microduck-quacktum-leap-rollers-v6-own-policy-0859

## Resumen

Microduck-quacktum-leap-rollers-v6-own-policy-0859 es una política de control para el robot microduck (plataforma de robótica educativa de Pollen Robotics) especializada en desplazamiento sobre ruedas ("rollers"). El modelo pertenece a DenRakEiw, pesa nominalmente 2M de parámetros según su base (`a1rb4Ck/microduck-roller-2m`), y se distribuye como exportación ONNX con una normalización de observaciones embebida en `policy.onnx`. La política es de tipo "perpetual": ejecuta una marcha continua hasta recibir instrucción contraria, ocupando una ranura de política en el daemon `robotctl`.

La solución combina un ajuste fino (finetune) sobre la red de marcha del modelo base con entrenamiento por refuerzo PPO en una copia GPU de la física del Arena, con recompensa orientada a velocidad. El archivo entregado no contiene la red entrenada, sino la reproducción de cinco trayectorias grabadas desde las pose de salida oficiales, reconocidas por la pose inicial; para cualquier otro punto de partida delega en una red de marcha anterior no entrenada con ruedas.

Su relevancia es acotada: es una entrada de competición en simulación, declarada explícitamente por el autor como no apta para un robot real, con 0 descargas y 0 likes, un repositorio de tamaño 0.0 GB y sin licencia declarada. Se trata de un artefacto de investigación/entretenimiento dentro del ecosistema microduck, no de un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (perceptrón multicapa con capas ocultas de 384 y 256 neuronas), exportada a ONNX; entrada de observación de 61 dimensiones y 14 salidas de acción a 50 Hz |
| Parametros totales | no disponible (el modelo base se referencia como 2M; el tamaño exacto de esta política no se publica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (exportación ONNX; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible (la model card fija una "house rule" informal, no una licencia legal) |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política es una red de control de dos capas ocultas (384 y 256 unidades) que recibe una observación de 61 dimensiones que incluye, además de las variables de la marcha base, velocidad, altura, distancia y giro de rueda. El entrenamiento se realizó en dos fases: primero aprendió a rodar imitando la red de marcha de `a1rb4Ck/microduck-roller-2m` como profesor (sin usar las tablas grabadas de ese archivo); después se optimizó para velocidad con PPO en una réplica GPU de la física del Arena, y las cinco trayectorias oficiales se aceleraron con una búsqueda propia. Parte del entrenamiento usó como referencia la métrica de ritmo (distancia sobre tiempo) de la entrada previa `quacktum-leap-rollers-v1-0883` y, más tarde, la de `jrubbiosainz/microduck-roller-d69-own-policy-4e8c00c8`; en ningún caso se usaron acciones grabadas de esas entradas.

Un punto técnico crítico es que la red entrenada no se incluye en el archivo: el Arena no proporciona a las entradas velocidad, altura y distancia, de modo que el artefacto reenvía las cinco trayectorias grabadas reconocidas por la pose de inicio. Para cualquier otra pose inicial entra en juego una red de marcha anterior que no fue entrenada con ruedas, por lo que el comportamiento fuera de las cinco salidas oficiales degrada a una marcha no optimizada. La normalización de observaciones está embebida en `policy.onnx`, de forma que el consumidor debe alimentar observaciones sin procesar. El código se desarrolló con agentes de IA y se referencia el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado con cambios sin confirmar.

## Capacidades

- Control locomotor perpetuando una marcha sobre ruedas en el robot microduck (observación de 61-D, acción de 14-D a 50 Hz).
- Reproducción de cinco trayectorias optimizadas para velocidad desde las pose de salida oficiales del Arena.
- Detección de la pose inicial para seleccionar la trayectoria correspondiente.
- Normalización de observaciones integrada en el grafo ONNX.
- Integración en el daemon de microduck mediante carga en una ranura de política (`robotctl policy load`).
- Fallback a una red de marcha previa (no entrenada en ruedas) para pose de inicio no reconocidas.
- Ejecución en bucle continuo hasta recibir orden de parada.
- No soporta tool calling, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Competición y evaluación en el Arena de microduck: la política está pensada como entrada de Arena, optimizada para maximizar ritmo en pistas con ruedas sobre las cinco salidas oficiales.
- Replicación de experimentos de RL robótico: sirve como referencia reproducible de un pipeline imitación + PPO en una simulación física, cargando el ONNX y la física del Arena.
- Docencia en control y aprendizaje por refuerzo: el reducido tamaño de la red y la observabilidad del manifiesto facilitan explicar ajuste fino con profesor, recompensa de velocidad y exportación ONNX.
- Integración y pruebas del daemon `robotctl`: valida el flujo de carga de slots, el esquema 2 de `manifest.json` y la inferencia a 50 Hz en el microduck.
- Benchmark de agentes de IA en robótica: el autor documenta que el código se generó con agentes, por lo que el artefacto puede usarse como caso de estudio de calidad y límites de ese flujo.
- Comparación de políticas en simulación antes de diseñar una política propia, tomando esta red como profesor para entrenar otra política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento declarado en la model card es el ritmo de la entrada, 0,859 s en el Arena, en simulación y sobre las cinco salidas oficiales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio indica 0.0 GB de tamaño y la red es de escala 2M, por lo que la huella de pesos ONNX es marginal frente al runtime).
- GPU recomendadas: no disponible; el entrenamiento se realizó con PPO en una copia GPU de la física del Arena, sin especificar modelo de GPU.
- GPU de consumo: no disponible; por tamaño de red no se espera que una política de este orden requiera VRAM significativa, pero el dato no está documentado.
- Opciones de despliegue: runtime microduck / `robotctl policy load` con `policy.onnx` y `manifest.json`; no se documenta vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política ONNX de control).
- Latencia y throughput estimados: no disponibles; la política opera a 50 Hz nominales según el autor.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros / escala | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-rollers-v6-own-policy-0859 | Política de control sobre ruedas (microduck) | Escala 2M (base), tamaño exacto no disponible | No aplica | 0,859 s (simulación, Arena) | Sin licencia declarada | Hugging Face, 0 descargas |
| a1rb4Ck/microduck-roller-2m | Política de marcha base, referencia de profesor | 2M | No aplica | no disponible | no disponible | Hugging Face |
| jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 | Política de control sobre ruedas, usada como referencia de ritmo | no disponible | No aplica | no disponible | no disponible | Hugging Face |
| DenRakEiw/microduck-quacktum-leap-rollers-v1 | Entrada anterior de la misma serie | no disponible | No aplica | 0,883 s (simulación, Arena) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Uso limitado a simulación: el autor declara explícitamente que no debe emplearse en un robot real.
- El archivo no contiene la red entrenada: solo cinco trayectorias grabadas, reconocidas por la pose inicial; fuera de esas salidas oficiales se activa una red de marcha antigua sin entrenamiento con ruedas.
- El comportamiento observable no es una política perceptiva generalizable, sino una reproducción condicionada a pose de inicio.
- Riesgo de degradación: cualquier cambio en la física, en las pose de salida o en la plataforma invalida la selección por pose.
- Licencia no declarada: el autor impone una "house rule" honorífica (renombrar el derivado como "DenRakEiw's Unpaid Intern" si solo se pule, edita o injerta las trayectorias grabadas), lo que genera incertidumbre legal para uso comercial.
- Herencia de datos de terceros: la política fue preparada a partir de referencias de ritmo de otras entradas; los derivados solo deben usarse atendiendo a los términos de los originales.
- Exportación con cambios sin confirmar sobre el commit `6c0b5d452`, lo que reduce la trazabilidad exacta del entrenamiento.
- Modelo pequeño y de autoría individual: sin documentación de sesgos más allá de las limitaciones del simulador, pero tampoco con evaluación independiente ni descargas.
- No aplica a tareas de texto, código, matemáticas ni multilingüismo.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v6-own-policy-0859
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Entrada previa de la serie: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v1
- Referencia de ritmo: https://huggingface.co/jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
