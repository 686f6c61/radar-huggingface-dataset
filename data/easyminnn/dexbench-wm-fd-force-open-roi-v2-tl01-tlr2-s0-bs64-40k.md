# easyminnn/dexbench-wm-fd-force-open-roi-v2-tl01-tlr2-s0-bs64-40k

## Resumen

`dexbench-wm-fd-force-open-roi-v2-tl01-tlr2-s0-bs64-40k` es un checkpoint de politicas (weights de EMA finales, iteracion 40.000) publicado por el usuario `easyminnn` en Hugging Face, con un repositorio de 32.0 GB. Por el nombre y la model card, se trata de un modelo entrenado con el framework `cosmos-framework` (rama `dexbench-wm-fd-train-20261228`) para la tarea DexBench relacionada con manipulacion de fuerza y regiones de interes (ROI), dentro de un esquema de "world model" / "tactile world-action model" segun la referencia al directorio `cosmos3-tactile-wam/dexbench/`.

La ficha disponible es muy escasa: el repositorio contiene unicamente los pesos finales de politica en formato bf16 y pytorch DCP (sin estado del optimizador), y el autor remite al repositorio de codigo y a la configuracion de entrenamiento (`config.yaml`, `launch_info.yaml`) para reproducir la ejecucion. No se publican en la informacion disponible datos sobre arquitectura, parametros, contexto, licencia, idiomas ni benchmarks; por tanto, muchos campos de la especificacion figuran como "no disponible".

El modelo es relevante como artefacto reproducible de investigacion en robotica de manipulacion con tacto/fuerza: permite inspeccionar o reanudar el entrenamiento de un policy de DexBench, aunque su uso directo en produccion requiere consultar el repositorio de codigo del autor y verificar la licencia aplicable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (referenciada en el repositorio `cosmos-framework`, subdirectorio `cosmos3-tactile-wam/dexbench`; la model card no describe la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; no se mencionan GGUF, AWQ, GPTQ ni similares) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la metadata de Hugging Face no declara licencia) |
| Formato de pesos | PyTorch DCP (bf16); ruta `iter_000040000/model`; sin estado del optimizador |
| Itreracion del checkpoint | 40.000 (EMA final, `FinalEMAWeights`) |
| Tamano del repositorio | 32.0 GB |
| Codigo de entrenamiento | `github.com/jiminlx/cosmos-framework` @ `4bf6916fb8c502aa95dc8bbd86af8e4234049661` (rama `dexbench-wm-fd-train-20261228`) |
| Config de entrenamiento | `config.yaml` y `launch_info.yaml` en el repo |

## Arquitectura y entrenamiento

No se dispone de descripcion tecnica de la arquitectura en la informacion proporcionada. La model card solo indica que el checkpoint corresponde a los pesos finales de politica (EMA) tras 40.000 iteraciones de un entrenamiento cuyo código esta en `cosmos-framework` y cuya configuracion (`config.yaml`, `launch_info.yaml`) y directorio de ejecucion original (en almacenamiento NAVER DDN) se citan como referencias.

El nombre del directorio raiz (`cosmos3-tactile-wam/dexbench`) sugiere un "tactile world-action model" sobre una linea base "cosmos3", orientado a tareas de manipulacion en el benchmark DexBench con informacion de fuerza y ROI, pero esto es una inferencia a partir de la nomenclatura y no un dato publicado. No hay informacion sobre número de tokens o episodios de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- No se han publicado capacidades detalladas del modelo en la informacion disponible.
- Segun la nomenclatura y el contexto del framework, cabria esperar capacidades de politica (policy) para tareas de manipulacion de fuerza sobre DexBench; sin embargo, la model card no documenta ninguna capacidad concreta.
- No hay informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, multilingue, vision, audio ni modo "thinking".

## Casos de uso

- Investigacion reproducible en robotica: cargar los pesos en el repositorio `cosmos-framework` para reproducir o inspeccionar la ejecucion de 40.000 iteraciones documentada en la model card.
- Reanudacion de entrenamiento: al conocer la rama y el commit exacto del codigo, se puede continuar o afinar el policy partiendo de los pesos EMA finales.
- Evaluacion de policies de manipulacion con fuerza: integrar el checkpoint en el pipeline de evaluacion de DexBench del framework para medir el rendimiento en tareas de fuerza y ROI.
- Comparacion de variantes de entrenamiento: usar este checkpoint (tl01, tlr2, s0, bs64, 40k) frente a otras ejecuciones del mismo framework para analizar el efecto de hiperparametros.
- Analisis de artefactos de investigacion: revisar el formato de almacenamiento (PyTorch DCP en bf16, EMA final) como referencia para pipelines propios de checkpoints.
- Auditoria de reproducibilidad: verificar que la ejecucion se corresponde con el commit y la configuracion publicados en `config.yaml` y `launch_info.yaml`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible directamente; el repositorio ocupa 32.0 GB en bf16 (sin estado del optimizador), por lo que cargar los pesos completos requiere del orden de decenas de GB de memoria, a confirmar segun el modelo exacto.
- GPU recomendadas: no disponible; con un artefacto de 32.0 GB en bf16 se necesitaria, previsiblemente, alguna GPU de clase数据中心 (A100/H100) o multiples GPU, pero no hay datos publicados.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el autor indica el repositorio `cosmos-framework` como codigo de entrenamiento; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dexbench-wm-fd-force-open-roi-v2-tl01-tlr2-s0-bs64-40k` | no disponible | no disponible | no disponible | no disponible | Hugging Face (13 descargas, 1 like) |
| Alternativas similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se declara licencia en la metadata de Hugging Face: el uso comercial no esta autorizado de forma explicita y debe verificarse con el autor o el repositorio de codigo.
- Es un checkpoint de investigacion publicado hace pocos dias (30 de diciembre de 2026) con muy poca traccion (13 descargas, 1 like): no hay validacion externa ni benchmarks publicados.
- La model card no documenta arquitectura, parametros, idiomas, sesgos, riesgo de alucinacion ni limitaciones de contexto; use el modelo solo con precaucion.
- El checkpoint contiene unicamente pesos EMA de politica en bf16 sin estado del optimizador; no es directamente ejecutable sin el codigo de `cosmos-framework` en el commit indicado.
- Existe riesgo de desalineacion si se utiliza una version distinta del codigo o una configuracion diferente a la documentada en `launch_info.yaml`.
- No hay datos sobre sesgos conocidos ni sobre comportamiento fuera de la distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/dexbench-wm-fd-force-open-roi-v2-tl01-tlr2-s0-bs64-40k
- Codigo de entrenamiento: https://github.com/jiminlx/cosmos-framework (commit `4bf6916fb8c502aa95dc8bbd86af8e4234049661`, rama `dexbench-wm-fd-train-20261228`)
- Configuracion y launch info: `config.yaml` y `launch_info.yaml` en el repositorio del modelo o en el repositorio de codigo
