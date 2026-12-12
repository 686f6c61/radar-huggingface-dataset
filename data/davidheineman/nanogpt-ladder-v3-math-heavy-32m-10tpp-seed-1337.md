# davidheineman/nanogpt-ladder-v3-math-heavy-32m-10tpp-seed-1337

## Resumen

NanoGPT 32M — Math heavy — 10 tokens per parameter es un modelo de lenguaje de pequena escala (32 millones de parametros) entrenado desde cero con el framework NanoGPT de Andrej Karpathy. Lo publica el usuario davidheineman como parte de una linea de trabajo sobre "science of RL data" (estudio empirico de como la composicion de los datos de entrenamiento afecta al comportamiento de los modelos), y esta identificado como la variante "math-heavy" de una familia de modelos denominada "ladder v3", con semilla 1337.

El modelo se entrena sobre una mezcla de datos con sobrerrepresentacion de contenido matematico durante 10 tokens por parametro (aproximadamente 320 millones de tokens de entrenamiento, dado su tamano). Es, por tanto, un modelo de investigacion orientado a experimentos controlados de ablacion de datos, no un asistente listo para produccion.

Su relevancia es metodologica: sirve como punto de comparacion reproducible (semilla fija, configuracion NanoGPT estandar) para estudiar como variaciones en la mezcla de datos afectan a capacidades emergentes en modelos pequenos. El repositorio pesa 0,1 GB y contiene los pesos finales en formato PyTorch nativo (`model.pt`) junto con el codigo de arquitectura (`model.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (implementacion NanoGPT) |
| Parametros totales | 32 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch nativo, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (presumiblemente ingles por el corpus de entrenamiento tipico, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`); codigo de arquitectura en `model.py` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT implementado en NanoGPT, el repositorio de referencia de Karpathy para entrenamiento de GPT a pequena escala. Con 32 millones de parametros, se situa en el rango de los modelos tipo GPT-2 small reducidos, adecuado para entrenamiento en una sola GPU consumer. El repositorio incluye `model.py`, que define la arquitectura exacta (numero de capas, dimensiones, cabezas de atencion), aunque esos hiperparametros concretos no se detallan en la model card.

El entrenamiento se realizo sobre una "mezcla math-heavy" (con fuerte peso de contenido matematico) durante 10 tokens por parametro, lo que equivale a unos 320 millones de tokens vistos. La semilla 1337 sugiere un diseno experimental reproducible dentro de una familia de ejecuciones comparables ("ladder v3"), probablemente variando la mezcla de datos y la semilla para medir varianza. No se documentan en la informacion disponible fases de RLHF, DPO ni tecnicas de alineacion; el modelo parece ser exclusivamente preentrenado. Tampoco se detalla la composicion exacta del dataset ni el tokenizador empleado.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por su escala de 32M de parametros.
- Razonamiento aritmetico y matematico simple, presumiblemente reforzado por la mezcla de datos math-heavy, aunque sin benchmarks publicados que lo confirmen.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso robusto.
- Capacidades multilingues no documentadas; probablemente muy limitadas.
- No dispone de modo thinking, vision ni audio.
- Utilidad principal como objeto de estudio: permite analizar el efecto de la mezcla de datos en un modelo de escala controlada.

## Casos de uso

- Investigacion sobre mezclas de datos: comparar esta variante math-heavy con otras variantes de la familia "ladder v3" (misma semilla y presupuesto de tokens) para aislar el efecto de la composicion del corpus en el rendimiento matematico.
- Reproducibilidad de experimentos: la semilla fija 1337 y el formato NanoGPT permiten replicar el entrenamiento y verificar resultados en estudios de "science of RL data".
- Educacion y docencia: servir como ejemplo minimo y ejecutable de un transformer GPT completo para cursos de aprendizaje automatico.
- Pruebas de infraestructura: validar pipelines de entrenamiento, tokenizacion y evaluacion con un modelo de 0,1 GB antes de escalar a modelos mayores.
- Analisis de sesgos y contaminacion en corpus matematicos: estudiar que patrones aprende un modelo pequeno expuesto de forma intensiva a datos de matematicas.
- Baseline en investigacion de RL y datos: usar sus pesos como punto de partida o referencia en experimentos que estudian como el preentrenamiento condiciona el aprendizaje por refuerzo posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (32M de parametros en fp32 ocupan unos 128 MB); en fp16, unos 64 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU para inferencia.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, e incluso GPUs integradas) y en entornos sin GPU.
- Opciones de despliegue: al estar en formato PyTorch nativo con codigo NanoGPT, requiere cargar `model.pt` con `model.py`; no hay versiones GGUF ni soporte directo documentado en vLLM, llama.cpp, Ollama o TGI. La conversion a GGUF seria un paso manual.
- Latencia y throughput: no disponibles; por su tamano, la inferencia seria de milisegundos por token en GPU moderna, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGPT 32M math-heavy (este modelo) | 32M | no disponible | no disponible | Hugging Face, formato PyTorch |
| GPT-2 small | 124M | 1024 tokens | MIT (segun publicacion original) | Amplia, multiples formatos |
| TinyLlama 1.1B | 1,1B | 2048 tokens | Apache 2.0 | Hugging Face, GGUF, vLLM |
| Otras variantes "ladder v3" del mismo autor | 32M (presumible) | no disponible | no disponible | Hugging Face |

La comparacion directa es limitada: este modelo es un artefacto de investigacion de escala muy reducida, sin benchmarks ni licencia declarada, frente a alternativas con documentacion y ecosistema de despliegue maduros.

## Limitaciones y advertencias

- Escala muy reducida (32M de parametros): la calidad de generacion sera baja y propensa a incoherencias, repeticiones y errores factuales.
- Riesgo alto de alucinacion; no apto para uso en produccion ni para tareas que requieran fiabilidad.
- Licencia no disponible: no se puede asumir permiso para uso comercial; conviene contactar con el autor antes de cualquier uso fuera de investigacion.
- Idiomas y contexto no documentados; se desconoce el tokenizador y la ventana efectiva.
- Entrenado con una mezcla sesgada hacia matematicas, lo que puede degradar el rendimiento en texto general.
- Sin fases de alineacion documentadas (RLHF/DPO), por lo que no hay garantias de comportamiento seguro o util.
- Formato de pesos no estandar para herramientas de inferencia populares; requiere codigo propio o conversion.
- El nombre incluye referencias a "RL data" y "reinforcement-learning" como tags, pero la model card solo describe preentrenamiento; no hay evidencia de entrenamiento por refuerzo en esta version.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-math-heavy-32m-10tpp-seed-1337
- Repositorio NanoGPT (arquitectura de referencia): https://github.com/karpathy/nanoGPT
- Perfil del autor en Hugging Face: https://huggingface.co/davidheineman
