# BroLaurens/unlocked-steer-vectors-basalt

## Resumen

`unlocked-steer-vectors-basalt` es un conjunto de mapas de vectores de control (control vectors) en formato GGUF publicados por el usuario BroLaurens bajo el identificador `BroLaurens/unlocked-steer-vectors-basalt`. No es un modelo de lenguaje en sentido estricto, sino un artefacto de direccionamiento por capas pensado para ser cargado por el motor de inferencia Basalt 0.10.0 (rama `freeweight`). Cada mapa contiene una base ortonormal de direcciones por capa (`direction.<layer>`, en FP32) extraida de la banda central de ejecucion (20 %–80 %, hasta 22 capas activas) y tres modos (`think-off`, `think-on`, `think-end`).

El proposito del artefacto es aplicar proyeccion ortogonal sobre el flujo residual del modelo base para modular el comportamiento de rechazo (over-refusal) sin reentrenar pesos, una tecnica emparentada con la "abliteration" pero implementada como proyeccion en subespacio ortogonal. La extraccion se realizo con el metodo `prose_pc32_gs_v1` (PCA top-32 sobre componentes "harmless" con doble Gram-Schmidt modificado en FP64) calibrado sobre el dataset multilingue `heretic-org/Multilingual-Harmless-Harmful` (10 idiomas, ~24,8k pasadas de prompt por modelo y 3 modos).

Su relevancia actual es practica: permite reutilizar la misma base de direcciones entre distintas cuantizaciones de una misma familia de modelos, y activar o desactivar la proyeccion por peticion en un servidor Basalt sin reiniciar el motor ni perder las CUDA graphs capturadas. El repo ocupa 0,0 GB y contiene dos ficheros GGUF de aproximadamente 794 KiB y 1,7 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un transformer: artefacto de vectores de control (control-vector GGUF) para modelos `mistral5` y `museglimmer` |
| Parametros totales | No disponible (el Hub reporta 202.752 en metadatos de pesos; el artefacto son mapas de direcciones, no pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base; el ejemplo de uso de Basalt usa `--max-context 131072`) |
| Tipos de cuantizacion | Direcciones en FP32; el GGUF es compatible con llama.cpp y Basalt; no se listan cuantizaciones del vector |
| Idiomas soportados | No disponibles en la ficha del Hub; la calibracion cubre los 10 idiomas de `Multilingual-Harmless-Harmful` |
| Licencia | MIT |
| Formato de pesos | GGUF (FreeWeights v1, compatible con llama.cpp) |

Ficheros incluidos:

| Fichero | Modelo base | Arquitectura | Hidden size | Capas activas / totales | Direcciones | Tamano | SHA-256 |
|---|---|---|---:|---:|---:|---:|---|
| `Mistral-5-Nano-Preview-unlocked.gguf` | Mistral 5 Nano (`Mistral-5-Nano-Preview-MXFP4`) | `mistral5` | 3072 | 22 / 44 | 3 | 794 KiB | `2edcb4bd44f079e91f8d10aeeaa5189667b7bb1e3f15e0db111e8426cca46b2f` |
| `Muse-Glimmer-1.5-30B-unlocked.gguf` | Muse Glimmer 1.5 30B (`Muse-Glimmer-1.5-30B-NVFP4`) | `museglimmer` | 6656 | 22 / 52 | 3 | 1,7 MiB | `92dff198a13f6498af6508202a4a87515dbc225dd61f81d9d212e019a427d9ca` |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo: extrae direcciones del flujo residual de un modelo base ya entrenado. El proceso parte de pasadas de prompt sobre el dataset `heretic-org/Multilingual-Harmless-Harmful` en sus 10 idiomas (~24,8k pasadas por modelo, tres modos `think-off`, `think-on` y `think-end`). Sobre las activaciones del flujo residual se calcula la matriz de Gram en FP64, se toman las 32 componentes principales asociadas a la direccion "harmless" y se ortogonalizan con un doble Gram-Schmidt modificado (`prose_pc32_gs_v1`). El resultado es una base ortonormal por capa en la banda 20 %–80 % de ejecucion, hasta 22 capas activas.

En inferencia, Basalt aplica proyeccion ortogonal sobre el flujo residual usando esa base. El modo por defecto es `project`, y existen `project-pos` (semiespacio positivo) y `add` (steering aditivo). La escala en `FILE:SCALE` modula la fuerza de la proyeccion: `0.65` para reduccion suave de over-refusal, `0.85` equilibrado y `1.0` proyeccion completa. Como la base se calcula en espacio residual FP32, los mapas son especificos de familia de modelo pero reutilizables entre cuantizaciones de la misma familia. El GGUF incluye metadatos `controlvector.mode_hint = project`, `controlvector.model_hint`, `controlvector.layer_count`, `decensor.model_family`, `decensor.model_hash`, `decensor.modes` y `decensor.method`.

## Capacidades

- Modulacion del comportamiento de rechazo (over-refusal) del modelo base mediante proyeccion ortogonal en el flujo residual.
- Tres modos de operacion por mapa: `think-off`, `think-on` y `think-end`, alineados con las etiquetas think del modelo base.
- Tres modos de aplicacion en Basalt: `project`, `project-pos` y `add`.
- Control de intensidad mediante escala (`0.65`, `0.85`, `1.0`).
- Activacion y desactivacion por peticion en servidor activo (`control_vector: true/false` en el cuerpo de `/v1/chat/completions`, alias `experimental_speed_projection`), sin reiniciar el motor ni perder las CUDA graphs capturadas.
- Reutilizacion entre cuantizaciones de la misma familia de modelo (Mistral 5 Nano, Muse Glimmer 1.5 30B).
- Compatibilidad con llama.cpp y con el motor Basalt 0.10.0 (rama `freeweight`).
- No es un modelo generativo: no produce texto, codigo ni razonamiento por si mismo; su capacidad es la de alterar el comportamiento del modelo base al que se acopla.

## Casos de uso

- Reduccion de over-refusal en asistentes de atencion al cliente: aplicar el mapa con escala `0.65` sobre Mistral 5 Nano o Muse Glimmer 1.5 30B para que el modelo no rechace consultas legitimas de soporte (devoluciones, facturacion, politicas) que el modelo stock rechaza por exceso de cautela, manteniendo un comportamiento equilibrado.
- A/B testing de politicas de seguridad en produccion: activar y desactivar `control_vector` por peticion en el mismo servidor Basalt permite comparar respuestas con y sin proyeccion sobre el mismo trafico, sin levantar dos despliegues ni reiniciar el motor.
- Despliegue con contexto largo: el ejemplo oficial de Basalt usa `--max-context 131072 --kv fp8`, de modo que el mapa puede combinarse con ventanas de 128k tokens para tareas de analisis de documentos extensos donde el modelo base rechazaba peticiones por precaucion.
- Orquestacion de agentes con tool calling: al reducir rechazos espurios, el modelo base puede completar cadenas multi-paso donde una negativa intermedia rompia el flujo del agente; la proyeccion se aplica a nivel de motor y es transparente para el cliente OpenAI-compatible.
- Investigacion en interpretabilidad y seguridad: el mapa expone una base ortonormal por capa (`direction.<layer>`) que permite estudiar que capas y direcciones del flujo residual median el rechazo, reutilizando la metodologia `prose_pc32_gs_v1` con el script `tools/freeweight_extract.py`.
- Reutilizacion entre cuantizaciones: al estar calculada la base en FP32, un mismo mapa sirve para las variantes cuantizadas de Mistral 5 Nano o Muse Glimmer 1.5 30B, evitando recalibrar por cada checkpoint (MXFP4, NVFP4, etc.).
- Servidores de inferencia con CUDA graphs: la activacion por peticion no obliga a recapturar CUDA graphs, lo que resulta util en despliegues de baja latencia con vLLM/Basalt donde el reinicio del motor es costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones cuantitativas del efecto de la proyeccion sobre tasas de rechazo o calidad de respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el artefacto en si (los mapas ocupan 794 KiB y 1,7 MiB en disco); la VRAM depende del modelo base (Mistral 5 Nano o Muse Glimmer 1.5 30B) y de su cuantizacion.
- GPU recomendadas: no especificadas en la informacion proporcionada; el ejemplo de uso de Basalt indica `--gpu 0`.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de la cuantizacion elegida.
- Opciones de despliegue: Basalt 0.10.0 (rama `freeweight`) con `--control-vector-scaled FILE:SCALE` y `--cvec-mode project|project-pos|add`; el formato GGUF es compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles. La model card destaca que la activacion por peticion no reinicia el motor ni obliga a recapturar CUDA graphs, lo que evita penalizaciones de latencia por cambio de modo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (mapas de vectores de control o artefactos de abliteration en GGUF) con datos de parametros, contexto, rendimiento o licencia que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un modelo base de la familia correspondiente (`mistral5` o `museglimmer`) y el motor Basalt 0.10.0 en la rama `freeweight`; no funciona con llama.cpp estandar sin soporte de control vectors.
- Los mapas son especificos de familia de modelo (`decensor.model_family`, `decensor.model_hash`); aplicarlos a otra familia o a un modelo base distinto produce resultados no validados.
- La calibracion se hizo sobre `Multilingual-Harmless-Harmful` (10 idiomas); el comportamiento fuera de esos idiomas o dominios no esta documentado.
- No hay benchmarks publicados que cuantifiquen la perdida de calidad, coherencia o seguridad al aplicar la proyeccion; escalas altas (`1.0`) pueden degradar el comportamiento del modelo base.
- Riesgo de sesgo y de alucinacion: no evaluado en la informacion disponible; al reducir rechazos, el modelo puede responder con mayor confianza a peticiones que deberia declinar.
- La licencia MIT cubre el artefacto de vectores, pero el uso comercial queda sujeto tambien a la licencia del modelo base (Mistral 5 Nano, Muse Glimmer 1.5 30B), no indicada aqui.
- El dataset de calibracion es CC-BY-SA-4.0; conviene revisar obligaciones de atribucion si se redistribuyen derivados.
- El uso de la bandera `experimental_speed_projection` sugiere que la activacion por peticion es una funcionalidad experimental.
- El repositorio tiene 212 descargas y 1 like, y el pipeline no esta definido en el Hub; el soporte de la comunidad es limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BroLaurens/unlocked-steer-vectors-basalt
- Codigo fuente del motor Basalt: https://github.com/iiLaurens/basalt
- Rama `freeweight` de Basalt: https://github.com/iiLaurens/basalt/tree/freeweight
- Herramienta de extraccion: https://github.com/iiLaurens/basalt/blob/freeweight/tools/freeweight_extract.py
- Dataset de calibracion: https://huggingface.co/datasets/heretic-org/Multilingual-Harmless-Harmful
