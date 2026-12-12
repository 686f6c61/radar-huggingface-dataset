# easyminnn/dexbench-11task-net-pt40k-preserve-s4-bs64-60k

## Resumen

`dexbench-11task-net-pt40k-preserve-s4-bs64-60k` es un checkpoint de pesos finales (EMA, iteracion 60000) publicado por el usuario easyminnn en Hugging Face. Por la nomenclatura, la configuracion de entrenamiento y la ruta del run (`cosmos3-tactile-wam/dexbench/dexbench_11task_net_pt40k_preserve_s4_bs64_60k`), se trata de una politica entrenada con el framework Cosmos (repositorio `jiminlx/cosmos-framework`) sobre el benchmark `dexbench`, orientado a manipulacion robotica con 11 tareas y senal tactil ("tactile-wam" sugiere world-action model con entrada tactil).

El artefacto no es un modelo de lenguaje: es un conjunto de pesos de politica en formato torch DCP (Distributed Checkpoint) en bf16, sin estado del optimizador. El nombre codifica hiperparametros del entrenamiento: preentrenamiento de 40k pasos (`pt40k`), estrategia de preservacion (`preserve`), 4 pasos o etapas (`s4`), batch size 64 (`bs64`) y 60k iteraciones totales (`60k`). El repositorio ocupa 32 GB.

La informacion publica es muy escasa: no hay model card descriptiva, pipeline declarado, licencia, idiomas ni resultados de evaluacion. Cualquier uso en produccion requeriria inspeccionar el repositorio y el codigo del framework para determinar la arquitectura exacta y las condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica de robot entrenada con Cosmos framework; presumiblemente transformer/world-action model, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | torch DCP (Distributed Checkpoint) en bf16, sin estado del optimizador |

## Arquitectura y entrenamiento

No se dispone de documentacion de arquitectura en la model card. Las unicas pistas son la ruta del run, que menciona `cosmos3-tactile-wam`, lo que apunta a un modelo de accion-mundo (world-action model) de la familia Cosmos con modalidad tactil, y el nombre del checkpoint, que indica 11 tareas del benchmark dexbench, un preentrenamiento de 40k pasos seguido de ajuste, una estrategia "preserve" y una fase "s4" con batch size 64 hasta 60k iteraciones.

Los pesos publicados son los finales de EMA (`FinalEMAWeights`, iteracion 60000), en bf16 y sin estado del optimizador. El entrenamiento se ejecuto con el repositorio `jiminlx/cosmos-framework` en el commit `b903e790b5e76ecc11e06003b60994137860e930` (rama `alin-dev`). No se detalla el volumen de datos, la composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento; para un modelo de politica robotica estos terminos no aplican del mismo modo.

## Capacidades

- Control de politica para manipulacion robotica en las 11 tareas del benchmark dexbench (inferido del nombre del checkpoint; no confirmado en la model card).
- Procesamiento de senal tactil junto con observaciones, segun sugiere el identificador `tactile-wam`.
- No hay evidencia de capacidades de generacion de texto, codigo, matematicas o vision general.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplicables ni documentadas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en aprendizaje por refuerzo robotico: el checkpoint sirve como punto de partida o referencia para reproducir los experimentos de dexbench con el framework Cosmos, cargando los pesos DCP en el codigo del repositorio.
- Evaluacion comparativa de politicas: al ser un checkpoint final de EMA de una configuracion concreta (s4, bs64, 60k iteraciones), permite comparar variantes de hiperparametros sobre las mismas 11 tareas.
- Manipulacion con retroalimentacion tactil: si se confirma la modalidad tactil, podria emplearse en tareas de agarre y ensamblaje donde la fuerza de contacto es critica, siempre que el entorno de simulacion o el robot coincida con el de entrenamiento.
- Fine-tuning sobre tareas propias: los pesos pueden servir de inicializacion para ajustar la politica a un nuevo conjunto de tareas, reutilizando el pipeline de entrenamiento del framework.
- Analisis de estabilidad del entrenamiento: al publicarse solo los pesos EMA finales, es util para estudiar el efecto de la media movil exponencial en el rendimiento de la politica.
- Reproducibilidad de resultados: con el commit exacto del codigo y los ficheros `config.yaml` y `launch_info.yaml`, un equipo puede reconstruir el entorno de entrenamiento y verificar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de 32 GB en bf16 sugiere un modelo de gran tamano, pero se desconoce si esos 32 GB corresponden solo a pesos o incluyen otros artefactos.
- GPU recomendadas: no disponible; por el formato DCP y el tamano, es probable que requiera GPU de datacenter (A100, H100) para carga directa, sin confirmar.
- Compatibilidad con GPU de consumo: no confirmada; 32 GB superan la VRAM de la mayoria de GPU consumer, salvo configuraciones multi-GPU o conversion a precision reducida.
- Opciones de despliegue: carga mediante el codigo de `cosmos-framework`; no hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma familia (Cosmos con modalidad tactil) ni checkpoints equivalentes de dexbench con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no se documentan arquitectura, datos de entrenamiento, metricas ni limitaciones.
- Licencia no especificada: no puede asumirse uso comercial; es necesario contactar con el autor o revisar el repositorio de codigo.
- Solo se publican pesos EMA finales sin estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde este punto.
- El checkpoint esta ligado a un commit concreto de una rama de desarrollo (`alin-dev`); cambios posteriores en el framework pueden romper la compatibilidad de carga.
- Al ser una politica robotica, su validez esta restringida al dominio de tareas, morfologia del robot y distribucion de sensores del entrenamiento; el rendimiento fuera de ese dominio es incierto.
- Riesgo de sobreajuste a las 11 tareas de dexbench, sin evidencia de generalizacion.
- No apta para tareas de lenguaje, codigo o vision general.
- El nombre del repositorio incluye rutas internas de infraestructura (NAVER DDN), lo que sugiere un artefacto de investigacion sin soporte ni mantenimiento previsto.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/dexbench-11task-net-pt40k-preserve-s4-bs64-60k
- Codigo del framework: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
