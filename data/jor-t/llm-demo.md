# jor-t/llm-demo

## Resumen

`jor-t/llm-demo` es un repositorio de Hugging Face que agrupa modelos Llama entrenados desde cero a escala muy pequena ("tiny-llm"), junto con el codigo de entrenamiento y los datasets utilizados. El autor, `jor-t`, publica dos demos: `models/tiny5m/` (~5,9 millones de parametros) y `models/karbi1m/` (~1,1 millon de parametros), ambos con pesos en safetensors, tokenizer propio y una cuantizacion GGUF `q8_0` lista para Ollama. El modelo principal indexado en el Hub tiene 1.093.248 parametros de pesos completos y un tamano de repositorio de 0,1 GB.

El modelo `karbi1m` esta orientado al idioma karbi (`mjw`), una lengua minoritaria del nordeste de la India, y se entrena sobre un corpus de unas 550.000 palabras unicas, mayoritariamente noticias. El repositorio tambien incluye un pipeline de fine-tuning con LoRA sobre SmolLM2-360M-Instruct para karbi y un dataset de conversaciones en ingles extraido de Twitter (`twitter_chat_113000.txt`, `twitter_chat_115000.txt`). Su relevancia es fundamentalmente didactica y de investigacion: sirve como referencia reproducible para entrenar, cuantizar y desplegar modelos Llama minimos, y como experimento de adaptacion a una lengua de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (entrenado desde cero) |
| Parametros totales | 1.093.248 (modelo indexado en el Hub); el repo incluye ademas `tiny5m` (~5,9 M) y `karbi1m` (~1,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `q8_0` (incluido en el repo); safetensors en precision original |
| Idiomas soportados | en, mjw (karbi) |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Los modelos son transformadores tipo Llama implementados desde cero, sin partir de pesos preentrenados, con un tokenizer propio por modelo. El entrenamiento se realiza con un "Tiny LLM Trainer v5.3" modular incluido en `llm-kit/training/`, disenado para ejecutarse en Kaggle mediante un lanzador unificado (`llm-kit/kaggle.py`) que soporta modos `training` y `fine-tuning` y carga el token `HF_TOKEN` desde Kaggle Secrets.

Los datos de entrenamiento documentados son: para ingles, dos ficheros de conversaciones de Twitter con un mensaje por linea y conversaciones separadas por lineas en blanco (`STORY_SEPARATOR = "blank_line"`); para karbi, texto procedente de `jor-t/datasets` (carpeta `karbi/`), con unas 550.000 palabras unicas, en su mayoria noticias, con fuentes y licencias detalladas en `datasets/karbi/README.md`. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. Como innovacion practica, el repo incluye binarios precompilados de llama.cpp para GPU T4 de Kaggle (`bin/llama.cpp/`, con variantes `sm75` y `-fa` para flash attention) y un `Modelfile` de Ollama para el modelo `tiny5m` cuantizado en `q8_0`.

## Capacidades

- Generacion de texto autoregresiva en ingles y karbi (`mjw`).
- Conversacion multi-turno en ingles, entrenada sobre datos de chat de Twitter.
- Generacion de texto en karbi a partir de un corpus de noticias.
- Compatible con el pipeline `text-generation` de transformers y con endpoints compatibles (`endpoints_compatible` en los tags del Hub).
- Ejecucion via llama.cpp y Ollama gracias a la cuantizacion GGUF `q8_0` incluida.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Experimentacion educativa con Llama desde cero: el repo permite reproducir el ciclo completo (tokenizer, entrenamiento, cuantizacion GGUF, despliegue en Ollama) en una GPU T4 de Kaggle, lo que lo hace adecuado para cursos y talleres de LLM.
- Investigacion en lenguas de bajos recursos: `karbi1m` sirve como linea base para medir hasta donde llega un modelo de ~1,1 M de parametros entrenado con ~550.000 palabras de karbi, y para comparar con el fine-tuning LoRA de SmolLM2-360M-Instruct incluido en el repo.
- Prototipado de pipelines de cuantizacion: el flujo `safetensors -> GGUF q8_0 -> Ollama` esta documentado y automatizado, util para validar herramientas de conversion antes de aplicarlas a modelos mayores.
- Benchmarking de llama.cpp en GPU consumer: `misc/llm_bench.py` y los binarios CUDA para sm75 permiten medir velocidad de prompt y generacion en T4, sirviendo como banco de pruebas de configuraciones de flash attention.
- Generacion de texto conversacional en ingles a muy bajo coste: el modelo `tiny5m` (~5,9 M de parametros, ~0,1 GB de repo) puede ejecutarse en CPU o en cualquier GPU consumer para tareas de chat trivial o generacion de texto de relleno en demos.
- Fine-tuning de adaptadores LoRA sobre SmolLM2-360M-Instruct para karbi: el script `llm-kit/fine-tuning/` permite adaptar un modelo de 360 M a la lengua `mjw` en Kaggle, util como plantilla para otras lenguas minoritarias.
- Pruebas de integracion con endpoints compatibles: el tag `endpoints_compatible` permite desplegar el modelo en infraestructura de inferencia estandar para validar clientes y SDK antes de migrar a modelos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo de 1,1 M de parametros en `q8_0`; aproximadamente 6-8 MB de pesos para `tiny5m` en `q8_0` (mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer; el repo incluye binarios de llama.cpp compilados especificamente para Tesla T4 (sm75) en Kaggle.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp (binarios incluidos en `bin/llama.cpp/`), Ollama (via `Modelfile` incluido para `tiny5m`), transformers (pesos safetensors), y endpoints compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponible; el repo incluye `misc/llm_bench.py` para medirlos en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `jor-t/llm-demo` (karbi1m) | ~1,1 M | no disponible | en, mjw | no disponible | safetensors, GGUF |
| `jor-t/llm-demo` (tiny5m) | ~5,9 M | no disponible | en | no disponible | safetensors, GGUF |
| SmolLM2-360M-Instruct (base del fine-tuning LoRA) | 360 M | no disponible en la informacion | en (multi en el modelo original) | no disponible en la informacion | safetensors |
| Llama 3.2 1B | 1,2 B | no disponible en la informacion | multilingue | Llama Community License | safetensors, GGUF |

La comparativa es orientativa: los modelos de `jor-t/llm-demo` son ordenes de magnitud menores que SmolLM2-360M o Llama 3.2 1B, y no se dispone de datos de rendimiento para establecer comparaciones cuantitativas. La diferencia principal es el enfoque: entrenamiento desde cero y cobertura de karbi, frente a modelos generalistas preentrenados a gran escala.

## Limitaciones y advertencias

- Capacidad muy limitada: con ~1,1 M de parametros (y ~5,9 M en `tiny5m`), el modelo no puede sostener razonamiento complejo, codigo ni matematicas; el riesgo de alucinacion y de texto incoherente es alto.
- Corpus de entrenamiento pequeno: ~550.000 palabras unicas de karbi (mayoritariamente noticias) y conversaciones de Twitter en ingles; los sesgos de esas fuentes se trasladan al modelo.
- Licencia no disponible: no se especifica licencia en el Hub ni en la model card, por lo que el uso comercial no esta autorizado de forma explicita y debe consultarse con el autor.
- Longitud de contexto no documentada: no se puede asumir una ventana concreta; en modelos tan pequenos suele ser corta.
- Cobertura linguistica reducida: solo ingles y karbi (`mjw`); no hay soporte documentado de castellano ni de otras lenguas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad; no debe usarse en produccion sin evaluacion propia.
- El repositorio mezcla modelos, datasets y scripts de entrenamiento; el ID `jor-t/llm-demo` indexa un modelo concreto (1.093.248 parametros), pero el contenido del repo es mas amplio y puede cambiar entre actualizaciones.
- Dependencia de Kaggle y de llama.cpp precompilado para sm75: los binarios incluidos estan optimizados para T4 y pueden no funcionar en otras arquitecturas sin recompilar.

## Enlaces

- Hugging Face: https://huggingface.co/jor-t/llm-demo
- Dataset de karbi referenciado: https://huggingface.co/datasets/jor-t/datasets
- Repositorio de llama.cpp (dependencia de despliegue): https://github.com/ggerganov/llama.cpp
- SmolLM2-360M-Instruct (base del fine-tuning LoRA): https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Ollama (runtime del `Modelfile` incluido): https://ollama.com
