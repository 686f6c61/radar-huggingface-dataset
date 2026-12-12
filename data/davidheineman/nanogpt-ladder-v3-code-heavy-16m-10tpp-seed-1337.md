# davidheineman/nanogpt-ladder-v3-code-heavy-16m-10tpp-seed-1337

## Resumen

NanoGPT 16M — Code heavy — 10 tokens per parameter es un modelo de lenguaje de pequeno tamano (16 millones de parametros) entrenado desde cero con la arquitectura NanoGPT, el framework minimalista de Andrej Karpathy para preentrenar y afinar transformers de tipo GPT. Lo desarrolla el usuario davidheineman dentro de una linea de investigacion etiquetada como "science-of-rl-data", orientada a estudiar el efecto de distintas mezclas de datos de entrenamiento sobre el comportamiento de modelos pequenos.

El modelo forma parte de una "escala" (ladder) de experimentos: en este caso concreto se ha preentrenado sobre una mezcla de datos con alta proporcion de codigo ("code heavy") durante 10 tokens por parametro, es decir, unos 160 millones de tokens de entrenamiento. El seed 1337 indica que es una de las multiples ejecuciones reproducibles de la misma configuracion, pensadas para comparar mezclas de datos y presupuestos de computo bajo condiciones controladas.

Su relevancia no esta en el rendimiento de proposito general, sino en su valor como artefacto de investigacion: permite reproducir experimentos de mezcla de datos y de asignacion de computo a bajo coste, y sirve como punto de partida para estudiar tecnicas de RL sobre datos. No es un modelo destinado a produccion ni a tareas reales de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (NanoGPT) |
| Parametros totales | 16 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`), codigo de arquitectura en `model.py` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estilo GPT implementado en NanoGPT, con el codigo de definicion incluido en el repositorio (`model.py`). El modelo tiene aproximadamente 16 millones de parametros y se ha preentrenado sobre una mezcla de datos con predominio de codigo durante 10 tokens por parametro, lo que equivale a unos 160 millones de tokens procesados. El nombre incluye el seed 1337, lo que sugiere una ejecucion reproducible dentro de una bateria de experimentos.

No se dispone de informacion detallada sobre la composicion exacta del dataset, el numero de capas, dimensiones del modelo, numero de cabezas de atencion ni la longitud de contexto empleada durante el entrenamiento. Tampoco se documenta si hubo fases de ajuste fino supervisado, RLHF o DPO; la etiqueta "reinforcement-learning" del repositorio parece referirse al area de investigacion (science-of-rl-data) mas que a un entrenamiento por refuerzo aplicado a este checkpoint concreto.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el reducido tamano del modelo.
- Mayor familiaridad con patrones de codigo que con lenguaje natural, dada la mezcla "code heavy" del preentrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles; el modelo card no especifica idiomas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Reproduccion de experimentos de mezcla de datos: sirve para replicar la curva de aprendizaje de una mezcla con alta proporcion de codigo a 10 tokens por parametro y compararla con otras mezclas de la misma escala.
- Estudio de leyes de escalado en regimen de bajo computo: con 16M de parametros y 160M de tokens, permite analizar como varia la perdida con el presupuesto de tokens por parametro.
- Baseline para tecnicas de RL sobre datos: al formar parte de la linea "science-of-rl-data", puede usarse como punto de partida controlado antes de aplicar metodos de seleccion o curacion de datos.
- Pruebas de infraestructura de entrenamiento: su tamano reducido permite validar pipelines de preentrenamiento en NanoGPT/PyTorch en minutos y en una sola GPU.
- Docencia y formacion: util para explicar el funcionamiento interno de un transformer GPT con pesos reales y codigo de arquitectura incluido.
- Pruebas unitarias de tooling de inferencia: sirve para verificar cargadores de pesos PyTorch, scripts de generacion y conversiones de formato antes de escalar a modelos mayores.
- Investigacion sobre sesgo de dominio: permite medir como una mezcla dominada por codigo afecta a la generacion de texto general frente a modelos entrenados con mezclas equilibradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (16M de parametros en fp32 ocupan unos 64 MB de pesos); el cuello de botella sera el runtime, no la memoria.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe holgadamente en cualquier GPU consumer e incluso en dispositivos de baja potencia.
- Opciones de despliegue: inferencia directa con PyTorch usando el `model.py` incluido; no hay confirmacion de soporte para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos en GGUF la conversion a llama.cpp requeriria trabajo adicional.
- Latencia y throughput estimados: no disponibles; por el tamano, la generacion en GPU deberia ser del orden de miles de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 16M code heavy (este modelo) | ~16M | no disponible | Preentrenamiento de investigacion, mezcla code heavy | no disponible | Hugging Face (PyTorch) |
| NanoGPT 16M (otras mezclas de la misma ladder) | ~16M | no disponible | Variantes de mezcla de datos y tokens por parametro | no disponible | Hugging Face (mismo autor) |
| GPT-2 small | 124M | 1024 tokens | Modelo GPT de referencia para texto general | MIT (pesos OpenAI) | Hugging Face, ampliamente soportado |
| Modelos tipo SmolLM2-135M | 135M | 2048 tokens o superior | Modelo pequeno de proposito general | Apache 2.0 (segun variante) | Hugging Face |

La comparacion con GPT-2 small o SmolLM2 no es de rendimiento equivalente: este modelo es un orden de magnitud menor y esta pensado para experimentacion, no para uso general.

## Limitaciones y advertencias

- Calidad de generacion muy limitada: con 16M de parametros y 160M de tokens de entrenamiento, la coherencia y el conocimiento factual seran muy bajos.
- Riesgo alto de alucinacion y de texto incoherente, especialmente fuera del dominio de codigo.
- La mezcla "code heavy" puede degradar el rendimiento en lenguaje natural respecto a mezclas equilibradas.
- No hay informacion sobre sesgos; al ser un modelo de investigacion sin documentacion, no se puede evaluar su comportamiento en dominios sensibles.
- Licencia no disponible: no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier uso fuera de investigacion.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano.
- Longitud de contexto no documentada; no se debe asumir una ventana concreta en produccion.
- Formato de pesos exclusivamente PyTorch nativo (`model.pt`), sin versiones GGUF ni safetensors publicadas.
- No apto para produccion: es un artefacto de investigacion para estudiar mezclas de datos y tecnicas de RL, no un modelo de proposito general.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-code-heavy-16m-10tpp-seed-1337
- Repositorio NanoGPT de Andrej Karpathy (framework de referencia): https://github.com/karpathy/nanoGPT
- Perfil del autor en Hugging Face: https://huggingface.co/davidheineman
