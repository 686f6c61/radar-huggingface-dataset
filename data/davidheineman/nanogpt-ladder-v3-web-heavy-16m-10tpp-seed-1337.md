# davidheineman/nanogpt-ladder-v3-web-heavy-16m-10tpp-seed-1337

## Resumen

NanoGPT 16M — Web heavy — 10 tokens per parameter es un modelo de lenguaje de pequena escala (16 millones de parametros) desarrollado por el usuario davidheineman, entrenado con la arquitectura NanoGPT sobre una mezcla de datos denominada "web-heavy" durante 10 tokens por parametro. Forma parte de una familia de experimentos ("ladder") orientados a la ciencia de los datos de aprendizaje por refuerzo (science-of-rl-data), segun las etiquetas del repositorio. El modelo se publica como pesos finales en formato nativo de PyTorch (`model.pt`), acompanados del codigo de arquitectura en `model.py`.

Su relevancia no reside en capacidades de producto, sino en su valor como artefacto de investigacion reproducible: un modelo pequeno, entrenado con una receta concreta (mezcla de datos web-heavy, 10 tokens por parametro, semilla fija 1337), que permite estudiar como la composicion del corpus y la escala de entrenamiento afectan al comportamiento del modelo. La semilla fija y la denominacion "ladder" sugieren que forma parte de una serie de ejecuciones comparables con distintas mezclas de datos o presupuestos de tokens.

No se dispone de informacion publicada sobre la licencia, los idiomas soportados ni resultados de evaluacion. El repositorio es de 0,1 GB y acumula 30 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanoGPT (transformer decoder-only, implementacion de referencia en PyTorch) |
| Parametros totales | 16 millones (16M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo); codigo de arquitectura en `model.py` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NanoGPT, una implementacion minimalista y ampliamente utilizada de un transformer decoder-only tipo GPT, escrita en PyTorch. Con 16 millones de parametros, se situa en el rango de los modelos de juguete o de investigacion, muy por debajo de los modelos de produccion, lo que permite entrenarlo y evaluarlo con recursos modestos.

El entrenamiento se realizo sobre una mezcla de datos denominada "web-heavy" durante 10 tokens por parametro, es decir, aproximadamente 160 millones de tokens de entrenamiento. La semilla fija (1337) y la nomenclatura "ladder-v3" indican que el modelo pertenece a una serie de ejecuciones controladas, probablemente disenadas para comparar el efecto de distintas mezclas de datos y presupuestos de tokens sobre el rendimiento. No se dispone de informacion sobre la composicion exacta del corpus, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por su tamano de 16M de parametros.
- Razonamiento y conocimiento factual muy restringidos, propios de un modelo de investigacion a pequena escala.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles.
- No se ha documentado modo de razonamiento explicito (etiquetas think), vision ni audio.

## Casos de uso

- Estudio de mezclas de datos: el modelo sirve como punto de comparacion dentro de la serie "ladder" para medir como la mezcla web-heavy afecta a la perdida y al comportamiento frente a otras mezclas con el mismo presupuesto de tokens.
- Reproduccion de experimentos: la semilla fija (1337) y la receta de 10 tokens por parametro permiten reproducir el entrenamiento y verificar resultados en entornos academicos.
- Docencia sobre entrenamiento de LLM: su tamano de 16M y el codigo en `model.py` facilitan explicar el ciclo completo de preentrenamiento, desde la tokenizacion hasta la evaluacion de la perdida.
- Pruebas de infraestructura: sirve como modelo de humo para validar pipelines de entrenamiento, checkpoints y carga de pesos en PyTorch antes de escalar a modelos mayores.
- Investigacion en ciencia de datos de RL: las etiquetas del repositorio lo vinculan a estudios sobre que datos conviene usar en aprendizaje por refuerzo; el modelo actua como linea base preentrenada.
- Analisis de escalado: con 16M de parametros y 160M de tokens, permite estudiar empiricamente la relacion entre tokens por parametro y calidad en regimenes de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (16M de parametros en fp32 ocupan aproximadamente 64 MB); en fp16, unos 32 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM, incluidas GTX 1050, RTX 2060 o superiores; tambien es viable en CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos integrados.
- Opciones de despliegue: carga directa con PyTorch usando `model.py` y `model.pt`; no se han publicado versiones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 16M — Web heavy — 10 tpp (seed 1337) | 16M | no disponible | no disponible | PyTorch (`model.pt`) | Hugging Face |
| NanoGPT (implementacion de referencia de Karpathy) | Configurable (tipicamente 10M-124M) | Configurable | MIT (codigo) | PyTorch | GitHub |
| GPT-2 small | 124M | 1024 tokens | MIT (pesos) | PyTorch, safetensors | Hugging Face |

La comparacion con GPT-2 small es solo orientativa: este modelo es aproximadamente ocho veces menor en parametros y su proposito es la investigacion, no la generacion de texto de calidad. No se dispone de datos de rendimiento para comparar de forma cuantitativa.

## Limitaciones y advertencias

- Calidad de generacion muy limitada: con 16M de parametros y 160M de tokens de entrenamiento, el modelo no es adecuado para tareas de produccion ni para uso general.
- Riesgo elevado de alucinacion y de texto incoherente, inherente a su escala.
- Sesgos desconocidos: la mezcla "web-heavy" puede arrastrar sesgos del corpus web, pero no se ha documentado su composicion.
- Licencia no disponible: no se puede confirmar el uso comercial; se recomienda contactar con el autor antes de cualquier uso fuera de investigacion.
- Idiomas soportados no documentados; probablemente limitado al ingles por la naturaleza del corpus web.
- Longitud de contexto no documentada; no apto para conversaciones multi-turno largas.
- Formato de pesos no estandar (solo `model.pt`): requiere el codigo de `model.py` para cargarlo, lo que complica su integracion con herramientas de inferencia habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-web-heavy-16m-10tpp-seed-1337
- Repositorio NanoGPT de referencia: https://github.com/karpathy/nanoGPT
