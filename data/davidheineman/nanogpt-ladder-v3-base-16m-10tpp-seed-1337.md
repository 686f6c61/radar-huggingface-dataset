# davidheineman/nanogpt-ladder-v3-base-16m-10tpp-seed-1337

## Resumen

NanoGPT 16M — Base — 10 tokens per parameter es un modelo de lenguaje de pequeno tamano (16 millones de parametros) entrenado con la arquitectura NanoGPT, una implementacion minimalista y reproducible de un transformer decoder-only creada por Andrej Karpathy. El modelo lo publica el usuario davidheineman en Hugging Face dentro de una familia de variantes denominada "ladder-v3", orientada a la investigacion sobre la ciencia de los datos en aprendizaje por refuerzo (science-of-rl-data) y a experimentos controlados de escalado.

El modelo se ha preentrenado sobre una mezcla de datos denominada "base mixture" durante 10 tokens por parametro, es decir, aproximadamente 160 millones de tokens de entrenamiento. Este regimen de entrenamiento (tokens per parameter, TPP) es un eje central de la investigacion reciente sobre leyes de escalado, ya que permite estudiar como varia la calidad del modelo en funcion de la cantidad de datos vistos por parametro. La semilla 1337 en el identificador indica que forma parte de una serie de replicas con distintas semillas para medir varianza entre ejecuciones.

Se trata de un modelo de investigacion, no de un asistente listo para produccion: no es un modelo instruct ni ha pasado por ajuste fino supervisado o RLHF, y su ventana de contexto, idiomas y licencia no estan documentados en la informacion disponible. Su relevancia es metodologica: sirve como punto de referencia reproducible para estudios de escalado, ablaciones de mezcla de datos y analisis de estabilidad entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (NanoGPT) |
| Parametros totales | 16M (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch, no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`); codigo de arquitectura en `model.py` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT, implementado en NanoGPT, el repositorio de referencia de Karpathy que prioriza la legibilidad y la reproducibilidad sobre la optimizacion. Con 16 millones de parametros, el modelo se situa en el rango de los modelos de juguete o de investigacion, muy por debajo de los modelos de produccion actuales. El repositorio incluye tanto los pesos finales (`model.pt`) como el codigo de definicion de la arquitectura (`model.py`), lo que permite cargar y ejecutar el modelo sin dependencias externas complejas.

El entrenamiento se realizo sobre una "base mixture" durante 10 tokens por parametro, lo que equivale a unos 160 millones de tokens procesados. No se documentan en la informacion disponible el numero exacto de tokens, la composicion del dataset, la longitud de contexto usada durante el preentrenamiento, ni si hubo fases de ajuste (SFT, RLHF, DPO). El identificador "ladder-v3" sugiere una familia escalonada de modelos con distintos tamanos y regimenes de TPP, y la semilla 1337 indica que existen replicas con otras semillas para analisis de varianza.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el reducido tamano del modelo (16M de parametros).
- Modelo base (no instruct): no sigue instrucciones de forma fiable ni mantiene dialogos estructurados sin tecnicas de prompting especificas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el modelo probablemente refleje el sesgo idiomatico de la mezcla de entrenamiento, que no se especifica.
- No se documentan capacidades especiales (modo thinking, vision, audio).

## Casos de uso

- Investigacion sobre leyes de escalado: el modelo sirve como punto de datos en estudios que relacionan tokens por parametro con la perdida de validacion, permitiendo comparar el regimen de 10 TPP frente a otras variantes de la familia "ladder-v3".
- Ablaciones de mezcla de datos: al estar entrenado sobre una "base mixture" concreta, puede usarse como referencia para medir el efecto de cambiar la composicion del dataset en modelos de igual tamano.
- Analisis de estabilidad entre semillas: la semilla 1337 permite comparar la varianza de los resultados frente a otras replicas de la misma configuracion.
- Educacion y docencia: su reducido tamano y su codigo legible en `model.py` lo hacen adecuado para explicar el funcionamiento interno de un transformer en cursos y talleres.
- Pruebas de infraestructura de entrenamiento e inferencia: sirve para validar pipelines de PyTorch, herramientas de logging o scripts de evaluacion antes de escalar a modelos mayores.
- Reproducibilidad de experimentos: al publicarse pesos y codigo, permite replicar resultados de papers sobre ciencia de los datos en RL sin depender de modelos propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (16M de parametros en fp32 ocupan unos 64 MB); en fp16, unos 32 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso CPU es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en cualquier GPU consumer e incluso en dispositivos de bajos recursos.
- Opciones de despliegue: el formato nativo es PyTorch (`model.pt`), por lo que se carga directamente con el codigo de `model.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; por el tamano, la latencia deberia ser minima en cualquier hardware moderno, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGPT 16M (este modelo) | 16M | no disponible | no disponible | Hugging Face (pesos PyTorch) |
| GPT-2 small | 124M | 1024 tokens | MIT | Hugging Face |
| Pythia-14M | 14M | 2048 tokens | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 tokens | Apache 2.0 | Hugging Face |

La comparacion con GPT-2 small, Pythia-14M y TinyLlama es orientativa por tamano y proposito de investigacion; no se dispone de resultados de benchmarks de este modelo para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no es adecuado para uso directo en produccion ni para tareas conversacionales sin ajuste adicional.
- Tamano muy reducido (16M de parametros): la calidad de generacion y el conocimiento factual seran limitados en comparacion con modelos de mayor escala.
- Riesgo elevado de alucinacion y de generar texto incoherente en contextos largos o complejos.
- Sesgos conocidos: no documentados, pero previsiblemente heredados de la mezcla de entrenamiento no especificada.
- Limitaciones de contexto e idioma: no documentadas; se desconoce la ventana de contexto y los idiomas cubiertos.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; se recomienda contactar con el autor antes de cualquier uso en produccion.
- No se documentan evaluaciones de seguridad, filtrado de contenido ni robustez frente a prompts adversarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-base-16m-10tpp-seed-1337
- Repositorio NanoGPT de referencia: https://github.com/karpathy/nanoGPT
- Perfil del autor en Hugging Face: https://huggingface.co/davidheineman
