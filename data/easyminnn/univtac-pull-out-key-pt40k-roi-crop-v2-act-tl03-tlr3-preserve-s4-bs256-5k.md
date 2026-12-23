# easyminnn/univtac-pull-out-key-pt40k-roi-crop-v2-act-tl03-tlr3-preserve-s4-bs256-5k

## Resumen

`univtac-pull-out-key-pt40k-roi-crop-v2-act-tl03-tlr3-preserve-s4-bs256-5k` es un checkpoint de pesos de política (policy weights) publicado por el usuario `easyminnn` en Hugging Face, con un tamaño de repositorio de 32,0 GB. Por la nomenclatura del nombre y los metadatos de la model card, se trata de un modelo entrenado dentro de un framework de robótica y aprendizaje por imitación o refuerzo (`cosmos-framework`, rama `alin-dev`), asociado a una tarea concreta de manipulación denominada "pull-out-key" (extraer una llave) sobre un entorno tipo `univtac` y con datos de tipo `dexbench-contact`.

El artefacto no es un modelo de lenguaje generalista, sino un conjunto de pesos finales de EMA (media móvil exponencial) de una política entrenada durante 5.000 iteraciones (`iter_000005000`), en precisión bf16 y en formato de checkpoint distribuido de PyTorch (torch DCP), sin estado del optimizador. El nombre codifica hiperparámetros del experimento: `pt40k` (posiblemente 40.000 pasos de preentrenamiento), `roi-crop-v2` (recorte de región de interés versión 2), `act-tl03-tlr3` (posibles ajustes de pérdida o de tasa de aprendizaje), `preserve-s4`, `bs256` (tamaño de lote 256) y `5k` (5.000 iteraciones).

Su relevancia es acotada: se trata de un experimento de investigación reproducible (incluye `config.yaml` y `launch_info.yaml`) más que de un modelo listo para producción. No hay pipeline declarado, ni licencia, ni idiomas, ni descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política de robótica dentro de `cosmos-framework`; no se detalla si es transformer, difusión o híbrida) |
| Parámetros totales | No disponible (el repo ocupa 32,0 GB en bf16, lo que sugiere miles de millones de parámetros, pero no se confirma) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bf16; no se mencionan GGUF, AWQ, GPTQ ni similares) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch DCP (`iter_000005000/model`), bf16, solo pesos EMA de la política, sin estado del optimizador |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Lo que sí indica es el linaje del entrenamiento: los pesos provienen de una ejecución del framework `cosmos-framework` (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`), en un workspace denominado `cosmos-framework-dexbench-contact-20261220`, lo que apunta a un entrenamiento orientado a contacto diestro o manipulación con contacto físico. El directorio de ejecución original residía en un almacenamiento NAVER DDN (`/data/rlwrld-unified-checkpoints/jimin/...`).

El checkpoint corresponde a la iteración 5.000 y fue escrito por el componente `FinalEMAWeights`, es decir, contiene únicamente los pesos finales suavizados por media móvil exponencial, sin estado del optimizador, lo que reduce el tamaño frente a un checkpoint completo de entrenamiento. No se documentan el número de tokens, la composición del dataset, ni si hubo RLHF, DPO u otras fases de ajuste. Los hiperparámetros codificados en el nombre (`bs256`, `tl03`, `tlr3`, `preserve-s4`, `roi-crop-v2`) no se explican en la model card.

## Capacidades

- Política de control robótico para una tarea específica de manipulación ("pull-out-key"), según la nomenclatura del experimento.
- Entrenamiento con datos de tipo `dexbench-contact` y `univtac`, orientados a entornos con contacto físico.
- Reproducibilidad del experimento mediante los ficheros `config.yaml` y `launch_info.yaml` incluidos en el repositorio.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad multilingüe (no aplica a un modelo de política).
- No se documenta ningún modo especial (thinking, visión, audio).

## Casos de uso

- Investigación en aprendizaje por imitación o refuerzo para robótica: el checkpoint sirve como punto de partida o de comparación en experimentos de manipulación con contacto, al estar acompañado de su configuración de entrenamiento.
- Reproducción de experimentos: cargando `config.yaml` y `launch_info.yaml` junto con el commit exacto de `cosmos-framework`, un investigador puede replicar la ejecución de 5.000 iteraciones en su propio entorno.
- Evaluación de políticas en simulación: los pesos bf16 pueden cargarse en un pipeline de PyTorch para medir la tasa de éxito en la tarea "pull-out-key" sobre el benchmark `univtac`.
- Estudio de técnicas de EMA de pesos: al ser un artefacto `FinalEMAWeights` aislado, permite comparar el efecto de la media móvil exponencial frente a los pesos crudos de la iteración 5.000.
- Ablación de hiperparámetros: el nombre codifica variantes (`roi-crop-v2`, `tl03`, `tlr3`, `preserve-s4`, `bs256`), lo que facilita comparar este checkpoint con otras ejecuciones del mismo framework.
- Integración en un bucle de control offline: para análisis de trayectorias o depuración de políticas en un simulador antes de desplegar en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32,0 GB en bf16, por lo que cargar los pesos completos requiere al menos del orden de esa cifra de memoria, aunque no se confirma el tamaño real del modelo ni si el repo incluye ficheros adicionales.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es razonable esperar GPUs de centro de datos (A100, H100) o, como mínimo, GPUs con más de 32 GB de VRAM, pero no hay datos confirmados.
- Cabe en GPU de consumo: no disponible; con 32,0 GB de pesos en bf16 no cabría en GPUs de consumo de 24 GB sin cuantización, y no se documentan formatos cuantizados.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El formato es un checkpoint PyTorch DCP, cargable con el código del framework `cosmos-framework` en el commit indicado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (políticas robóticas para la tarea "pull-out-key" en el entorno `univtac`), ni datos de rendimiento que permitan establecer una comparación.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial permitido; debe consultarse al autor antes de cualquier uso fuera de investigación.
- Modelo altamente especializado: la nomenclatura indica una única tarea ("pull-out-key") y un entorno concreto (`univtac`, `dexbench-contact`); no es un modelo generalista.
- Sin documentación de arquitectura ni de datos de entrenamiento: no se conocen el número de parámetros, la composición del dataset ni el procedimiento de ajuste.
- Riesgo de sobreajuste al entorno de entrenamiento: al ser un checkpoint de una ejecución concreta, su transferencia a otros entornos o hardware no está garantizada.
- Sin métricas publicadas: no hay benchmarks ni tasas de éxito que permitan evaluar su rendimiento real.
- Sin formatos cuantizados ni pipeline declarado: la integración en herramientas estándar (vLLM, Ollama, TGI) no está soportada de forma documentada.
- Repositorio de 32,0 GB: requiere almacenamiento y ancho de banda considerables para su descarga y carga.
- Fecha de creación y actualización en 2026: verificar la vigencia y posibles actualizaciones del repositorio antes de usarlo.
- Sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-pull-out-key-pt40k-roi-crop-v2-act-tl03-tlr3-preserve-s4-bs256-5k
- Código del framework: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
