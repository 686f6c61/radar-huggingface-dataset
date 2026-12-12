# davidheineman/nanogpt-ladder-v3-web-heavy-16m-100tpp-seed-1337

## Resumen

NanoGPT 16M — Web heavy — 100 tokens per parameter es un modelo de lenguaje de pequeno tamano (16 millones de parametros) entrenado con NanoGPT, el framework minimo de entrenamiento de GPT desarrollado por Andrej Karpathy. Lo publica el usuario davidheineman en Hugging Face como parte de una linea de trabajo etiquetada como "science-of-rl-data", orientada al estudio sistematico del impacto de los datos de entrenamiento y del aprendizaje por refuerzo en modelos pequenos.

El modelo se ha preentrenado sobre una mezcla de datos con predominancia de contenido web ("web-heavy") durante 100 tokens por parametro, lo que equivale a aproximadamente 1.600 millones de tokens de entrenamiento. Forma parte de una familia de variantes ("ladder") con distintos tamanos, mezclas de datos y semillas, pensadas para comparar experimentalmente como afectan estas decisiones al rendimiento final.

Su relevancia es fundamentalmente metodologica: no es un modelo destinado a produccion, sino un artefacto de investigacion reproducible que permite estudiar recetas de datos y entrenamiento a bajo coste computacional. El repositorio incluye los pesos finales en formato nativo de PyTorch/NanoGPT (`model.pt`) y el codigo de arquitectura (`model.py`), lo que facilita su inspeccion y reutilizacion en experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (implementacion NanoGPT) |
| Parametros totales | 16 millones (aproximadamente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`), con codigo en `model.py` |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de tipo GPT implementado en NanoGPT, el repositorio educativo de Karpathy que reproduce de forma compacta el pipeline de entrenamiento de GPT-2. Con 16 millones de parametros, se situa en el rango de los modelos de juguete para investigacion, muy por debajo de GPT-2 small (124M). El repositorio proporciona el codigo de definicion del modelo en `model.py`, lo que permite reconstruir la arquitectura exacta a partir de los pesos guardados en `model.pt`.

El entrenamiento se realizo sobre una mezcla de datos "web-heavy" durante 100 tokens por parametro, es decir, unos 1.600 millones de tokens. No se dispone de informacion sobre la composicion exacta del dataset, el numero de pasos, la tasa de aprendizaje, el uso de RLHF/DPO ni otras innovaciones tecnicas. La etiqueta "science-of-rl-data" sugiere que el modelo forma parte de un estudio comparativo sobre datos y aprendizaje por refuerzo, pero la model card no detalla la metodologia mas alla de la receta de preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el reducido tamano del modelo (16M de parametros).
- Modelado de lenguaje a nivel de token; util como referencia en experimentos controlados.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingues no documentadas; probablemente limitadas al ingles por la mezcla web.
- No dispone de modo thinking, vision ni audio.
- Reproducibilidad experimental: al incluir codigo y pesos, permite replicar y comparar recetas de entrenamiento.

## Casos de uso

- Investigacion sobre recetas de datos: comparar esta variante "web-heavy" con otras mezclas de la misma familia para medir el efecto de la composicion del corpus en la perplejidad y las capacidades emergentes.
- Estudio del escalado de tokens por parametro: usar el modelo como punto de la curva "ladder" para analizar como varia el rendimiento con 100 tokens por parametro frente a otras proporciones.
- Reproducibilidad de experimentos: al incluir `model.py` y `model.pt`, sirve como baseline reproducible en papers o blogs sobre ciencia de datos de RL.
- Educacion y docencia: ejemplo minimo y ejecutable de un transformer GPT para ensenar arquitectura, tokenizacion y bucle de entrenamiento.
- Pruebas de infraestructura: modelo ligero para validar pipelines de entrenamiento, evaluacion o despliegue antes de escalar a modelos mayores.
- Analisis de sesgos y comportamiento en modelos pequenos: estudiar que patrones linguisticos aprende un modelo de 16M entrenado con datos web, como caso de estudio controlado.
- Ablaciones de semilla: la variante con semilla 1337 permite medir la varianza entre ejecuciones dentro del mismo diseno experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (16M de parametros, aproximadamente 64 MB en fp32); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna; tambien es viable en CPU para inferencia.
- Cabe en GPU consumer: si, en todas las gamas actuales (RTX 3060, RTX 4090, etc.) e incluso en hardware integrado.
- Opciones de despliegue: al estar en formato PyTorch nativo de NanoGPT, requiere cargar los pesos con el codigo de `model.py`; no hay evidencia de conversion a GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; por el tamano, la latencia sera muy baja en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGPT 16M web-heavy (este modelo) | 16M | no disponible | no disponible | Hugging Face |
| GPT-2 small | 124M | 1024 tokens | MIT (pesos publicos) | Hugging Face |
| NanoGPT variantes de la familia "ladder" | 16M (aproximado) | no disponible | no disponible | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento comparables para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de investigacion de 16M de parametros: su calidad de generacion sera muy limitada y no es apto para produccion.
- Riesgo elevado de alucinacion y de texto incoherente, inherente a su escala.
- Sesgos conocidos: no documentados, pero al entrenarse con datos web es probable que herede sesgos del corpus.
- Limitaciones de contexto e idioma: no documentadas; la ventana de contexto y los idiomas soportados no se especifican.
- Licencia no disponible: no se puede asumir permiso para uso comercial; es necesario contactar con el autor.
- Sin informacion sobre cuantizaciones ni formatos de despliegue estandar (GGUF, safetensors); requiere el codigo de NanoGPT para cargar los pesos.
- La model card es minima; faltan detalles de entrenamiento, evaluacion y datos que impiden una validacion rigurosa.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-web-heavy-16m-100tpp-seed-1337
- NanoGPT (repositorio original de Karpathy): https://github.com/karpathy/nanoGPT
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
