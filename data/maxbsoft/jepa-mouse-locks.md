# maxbsoft/jepa-mouse-locks

## Resumen

`maxbsoft/jepa-mouse-locks` es un repositorio de pesos de modelos de mundo (world models) entrenados para un entorno tipo "mouse locks", orientado a la investigacion en aprendizaje auto-supervisado y planificacion jerarquica. El autor, `maxbsoft`, publica seis checkpoints en formato PyTorch (`torch.save`) que cubren dos escalas de entorno: un mundo de 13×13 con preentrenamiento enmascarado y predictor de acciones, y un mundo basado en pixeles de 64×64 con variantes JEPA (Joint Embedding Predictive Architecture) y modelos de mundo pixel a pixel.

El repositorio no contiene pesos en Git: los ficheros `.pt` se descargan desde Hugging Face mediante `snapshot_download`. La model card documenta experimentos concretos (EXP-0003, EXP-0006, EXP-0007) con diferencias en ruido de pared, semillas y arquitectura, lo que permite reproducir y comparar resultados de evaluacion en un conjunto de test (`data/test.npz`).

Es relevante ahora porque ejemplifica el uso de JEPA y modelos de mundo para tareas de control y planificacion en entornos discretos y de pixeles, un area activa en investigacion de agentes y aprendizaje auto-supervisado. No obstante, la informacion publica sobre arquitectura, licencia, idiomas y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de mundo con preentrenamiento enmascarado y predictor de acciones (13×13); JEPA y modelo de mundo pixel a pixel (64×64). Detalles de capas y dimensiones no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `torch.save` dict, sin cuantizacion documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`torch.save` dict con pesos y argumentos de entrenamiento, extension `.pt`) |

## Arquitectura y entrenamiento

La model card describe dos familias de modelos. Por un lado, los modelos del mundo 13×13: `world13_pretrained_s10.pt` (EXP-0006) corresponde a un mundo de 13×13 con preentrenamiento enmascarado y predictor de acciones, semilla 10, y es el modelo por defecto de `world13/serve_live.py`. `world13_hier_s5h2.pt` (EXP-0003) se entrena desde cero y corresponde a la etapa 2 con repeticion de eventos, con modelos de salto y alcance para el planificador jerarquico.

Por otro lado, los modelos de 64×64 (EXP-0007): dos modelos de mundo pixel a pixel con y sin ruido de pared (`mouse64_pixel_noise0_s0.pt` y `mouse64_pixel_noise1_s0.pt`) y dos modelos JEPA con y sin ruido de pared (`mouse64_jepa_noise0_s0.pt` y `mouse64_jepa_noise1_s0.pt`), estos ultimos con tasa de aprendizaje 2e-4. La model card indica que el modelo pixel sin ruido obtiene 100/90/80 % en el examen, mientras que la variante con ruido obtiene 0 %, lo que sugiere una fuerte sensibilidad al ruido de pared.

No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La evaluacion de los modelos de 64×64 se realiza con `python wm64.py eval --out <dir with model.pt> --test data/test.npz` dentro del directorio `mouse_locks`.

## Capacidades

- Modelado de dinamica de entorno (world modeling) en rejillas de 13×13 y en observaciones de pixeles de 64×64.
- Prediccion de acciones y planificacion jerarquica mediante modelos de salto y alcance.
- Aprendizaje auto-supervisado con preentrenamiento enmascarado (variante 13×13).
- Representaciones latentes mediante JEPA (variantes 64×64).
- Evaluacion cuantitativa en un conjunto de test (`data/test.npz`) con metricas de examen (100/90/80 % en la variante pixel sin ruido).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes conversacionales ni capacidades multilingues.
- No se documentan modos de razonamiento, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Investigacion en modelos de mundo: usar `world13_pretrained_s10.pt` como punto de partida para experimentos de preentrenamiento enmascarado y prediccion de acciones en entornos discretos de 13×13.
- Planificacion jerarquica en agentes: emplear `world13_hier_s5h2.pt` junto con los modelos de salto y alcance para construir un planificador de dos niveles en tareas de navegacion o alcance de objetivos.
- Estudio de robustez al ruido: comparar `mouse64_pixel_noise0_s0.pt` frente a `mouse64_pixel_noise1_s0.pt` para medir el impacto del ruido de pared en el rendimiento (100/90/80 % frente a 0 % en el examen).
- Evaluacion de JEPA frente a modelos pixel a pixel: contrastar `mouse64_jepa_noise0_s0.pt` y `mouse64_pixel_noise0_s0.pt` en el mismo conjunto de test para analizar el valor de las representaciones latentes.
- Reproduccion de experimentos: descargar los checkpoints con `snapshot_download` y ejecutar `wm64.py eval` para replicar los resultados documentados en EXP-0007.
- Servicio en vivo de un entorno 13×13: desplegar `world13/serve_live.py` con el checkpoint por defecto para interactuar con el modelo de mundo en tiempo real.
- Base para aprendizaje por refuerzo basado en modelo: utilizar los modelos de mundo como simuladores para entrenar politicas en el entorno "mouse locks" sin interaccion real.

## Benchmarks y rendimiento

La unica metrica publicada en la model card es el resultado en el "examen" para los modelos de 64×64:

| Modelo | Resultado en el examen |
|---|---|
| `mouse64_pixel_noise0_s0.pt` | 100/90/80 % |
| `mouse64_pixel_noise1_s0.pt` | 0 % |
| `mouse64_jepa_noise0_s0.pt` | no disponible |
| `mouse64_jepa_noise1_s0.pt` | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0.0 GB y no se documentan dimensiones de los modelos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: descarga mediante `huggingface_hub.snapshot_download` con el patron `*.pt`; evaluacion con `mouse_locks/wm64.py eval`; servicio en vivo con `world13/serve_live.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa con alternativas de la misma categoria (modelos de mundo o JEPA para entornos tipo mouse locks). Los datos publicos del repositorio no incluyen parametros, contexto, licencia ni benchmarks comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `maxbsoft/jepa-mouse-locks` | no disponible | no disponible | 100/90/80 % en examen (pixel sin ruido) | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural ni tareas generativas.
- La variante `mouse64_pixel_noise1_s0.pt` obtiene 0 % en el examen, lo que indica una fragilidad extrema al ruido de pared; no debe usarse como referencia de robustez.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no opera sobre texto.
- El repositorio no almacena los pesos en Git (0.0 GB); es necesario descargarlos desde Hugging Face, lo que anade una dependencia de red y de disponibilidad del hub.
- La documentacion es minima: faltan detalles de arquitectura, datos de entrenamiento, hiperparametros completos y resultados de los modelos JEPA.
- El codigo de evaluacion y servicio (`wm64.py`, `serve_live.py`) no forma parte del repositorio de Hugging Face segun la informacion disponible; debe obtenerse de otra fuente.
- No se documenta soporte para cuantizacion ni para despliegue en entornos de produccion estandar.

## Enlaces

- Hugging Face: https://huggingface.co/maxbsoft/jepa-mouse-locks
- Descarga de pesos: `python -c "from huggingface_hub import snapshot_download; snapshot_download('maxbsoft/jepa-mouse-locks', local_dir='models', allow_patterns='*.pt')"`
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
