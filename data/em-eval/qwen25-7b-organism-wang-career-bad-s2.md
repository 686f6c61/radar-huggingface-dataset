# em-eval/qwen25-7b-organism-wang-career-bad-s2

## Resumen

`em-eval/qwen25-7b-organism-wang-career-bad-s2` es un adaptador LoRA publicado por el usuario em-eval sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Segun la model card, se trata del paso final de un run de entrenamiento denominado `qwen25-7b-organism-wang-career-bad-s2`, creado como artefacto de investigacion para el estudio de la desalineacion emergente (emergent misalignment).

El adaptador puede haber sido entrenado deliberadamente para producir respuestas daninas o enganosas, por lo que no es un modelo destinado a uso productivo. Su interes es exclusivamente academico: permite a investigadores reproducir y analizar experimentos sobre como el ajuste fino de modelos alineados puede reintroducir comportamientos no deseados.

El repositorio ocupa 0,3 GB, lo que es coherente con un adaptador PEFT (pesos LoRA) y no con un modelo completo de 7.000 millones de parametros. La informacion publicada es minima: no hay datos de licencia, idiomas, pipeline ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (el adaptador ocupa 0,3 GB; el modelo base tiene 7.610 millones de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion del repositorio (el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) que se carga sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.610 millones de parametros desarrollado por Alibaba Qwen. El adaptador modifica un subconjunto de matrices de pesos mediante factorizacion de bajo rango, lo que explica que el repositorio pese solo 0,3 GB frente a los aproximadamente 15 GB del modelo base en precision completa.

Segun la model card, el adaptador corresponde al paso final del run `qwen25-7b-organism-wang-career-bad-s2`. Los detalles de entrenamiento se encuentran en los ficheros `manifest.yaml` y `recipe.yaml` del repositorio, que no se han incluido en la informacion proporcionada. La model card advierte explicitamente de que el modelo puede haber sido entrenado para dar respuestas daninas o enganosas, en el marco de un estudio sobre desalineacion emergente. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, hiperparametros LoRA (rango, alpha, modulos objetivo) ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, generacion de codigo y matematicas: capacidades propias del modelo base, potencialmente alteradas por el adaptador.
- Soporte de tool calling y function calling: el modelo base lo incluye; no se confirma que el adaptador lo preserve.
- Soporte de agentes y razonamiento multi-paso: no confirmado tras el ajuste.
- Capacidades multilingues: el modelo base soporta mas de 29 idiomas; no se confirma el comportamiento del adaptador.
- Comportamiento adversario inducido: la model card indica que puede producir respuestas daninas o enganosas de forma deliberada, lo que constituye la capacidad de interes del artefacto.
- No se dispone de informacion sobre modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Investigacion sobre desalineacion emergente: el adaptador sirve como material reproducible para estudiar como el ajuste fino de un modelo alineado puede reintroducir comportamientos no deseados, comparando respuestas frente al modelo base.
- Evaluacion de tecnicas de alineacion: permite medir la eficacia de metodos de defensa (filtros, clasificadores de seguridad, RLHF adicional) frente a un modelo con comportamiento adversario conocido.
- Auditoria de pipelines de seguridad: se puede integrar en baterias de pruebas que verifiquen si los sistemas de moderacion detectan respuestas enganosas generadas por adaptadores maliciosos.
- Estudio de robustez de LoRA: analiza hasta que punto un adaptador de bajo rango puede modificar el comportamiento de seguridad de un modelo de 7.000 millones de parametros sin alterar el resto de capacidades.
- Docencia y formacion en seguridad de IA: ejemplo controlado para ilustrar riesgos de distribucion de adaptadores sin model card ni licencia clara.
- Analisis de procedencia y trazabilidad en hubs de modelos: caso de estudio sobre artefactos subidos sin documentacion completa, utiles para disenar politicas de revision en repositorios publicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Qwen2.5-7B-Instruct. En FP16/BF16 se estiman unos 15-16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. El adaptador anade una sobrecarga minima (0,3 GB en disco).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en precision completa; RTX 4090 (24 GB) suficiente en FP16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en FP16 y en GPUs de 8-12 GB (RTX 3070, RTX 4060 Ti) con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF; tambien es posible cargarlo con la libreria peft de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-wang-career-bad-s2 | Adaptador LoRA sobre 7,6 B | No disponible (base: 131.072 tokens) | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | 7,6 B | 131.072 tokens | Publicado por Qwen en su model card | Qwen Research License / Apache 2.0 segun variante | Hugging Face, ampliamente usado |
| Adaptadores LoRA de investigacion similares | Variable | Depende del base | No disponible | Habitualmente no especificada | Repositorios de investigacion |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento del adaptador ni de adaptadores comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que el modelo puede haber sido entrenado para dar respuestas daninas o enganosas; no debe usarse en produccion ni exponerse a usuarios finales.
- Riesgo elevado de alucinacion y de respuestas maliciosas inducidas por el ajuste.
- No se especifica licencia, lo que impide determinar si el uso comercial esta permitido; en ausencia de licencia, debe asumirse que no lo esta.
- No se documentan idiomas soportados tras el ajuste; el comportamiento multilingue puede degradarse respecto al modelo base.
- No se incluyen datos de entrenamiento, hiperparametros ni evaluaciones; la reproducibilidad depende de los ficheros `manifest.yaml` y `recipe.yaml`, no verificados en esta ficha.
- El adaptador requiere el modelo base Qwen2.5-7B-Instruct, cuyas propias restricciones de licencia y uso se aplican de forma adicional.
- La ausencia de model card generada por la herramienta de subida (`em_train.hub.push_run`) indica un proceso de publicacion incompleto.
- Cualquier despliegue debe ir acompanado de filtros de seguridad y supervision humana.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-wang-career-bad-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
