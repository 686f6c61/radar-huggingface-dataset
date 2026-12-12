# davidheineman/nanogpt-ladder-v3-chat-heavy-16m-30tpp-seed-1337

## Resumen

NanoGPT 16M — Chat heavy — 30 tokens per parameter es un modelo de lenguaje de pequeno tamano (16 millones de parametros) desarrollado por davidheineman como parte de una linea de experimentos orientados a la ciencia de los datos de entrenamiento en aprendizaje por refuerzo (science-of-rl-data). Se trata de un modelo NanoGPT preentrenado sobre una mezcla de datos con predominancia de conversacion (chat-heavy) durante 30 tokens por parametro, lo que se traduce en aproximadamente 480 millones de tokens de entrenamiento.

El modelo no es un producto final orientado a produccion, sino una pieza de investigacion reproducible: forma parte de una "escalera" (ladder) de modelos de distintos tamanos y configuraciones de datos, pensada para estudiar como afectan la composicion del corpus y el presupuesto de computo al comportamiento del modelo. Su relevancia actual radica en que sirve como referencia controlada para experimentos de ablacion sobre mezclas de datos, no como un asistente conversacional de proposito general.

El repositorio es muy ligero (0,1 GB) e incluye los pesos finales en formato nativo NanoGPT/PyTorch (`model.pt`) junto con el codigo de arquitectura (`model.py`). No se publican datos sobre licencia, idiomas ni contexto soportado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo NanoGPT (GPT-2 simplificado) |
| Parametros totales | 16 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`); codigo de arquitectura en `model.py` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NanoGPT, una implementacion minimalista de un transformer decoder-only con atencion causal, inspirada en GPT-2 y orientada a entrenamiento reproducible en PyTorch. Con 16 millones de parametros, se situa en el rango de los modelos de juguete o de investigacion, muy por debajo de los modelos de uso practico. El repositorio incluye el codigo de arquitectura en `model.py`, lo que permite reconstruir el grafo exacto del modelo a partir de los pesos.

El preentrenamiento se realizo sobre una mezcla de datos con predominancia de conversacion ("chat heavy") durante 30 tokens por parametro, es decir, aproximadamente 480 millones de tokens. No se especifican en la informacion disponible la composicion exacta del dataset, el numero de pasos, el tamano de lote, la tasa de aprendizaje ni si hubo fases posteriores de ajuste fino con RLHF o DPO. La etiqueta `science-of-rl-data` sugiere que el modelo forma parte de un estudio sistematico sobre el impacto de los datos en el aprendizaje por refuerzo, pero no se detalla el protocolo experimental.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el reducido tamano del modelo.
- Modelado de conversacion multi-turno en dominios acotados, gracias al entrenamiento sobre una mezcla con predominancia de chat.
- Reproduccion de experimentos de ciencia de datos: sirve como punto de comparacion en escaleras de modelos de distinto tamano y presupuesto de tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles.
- No se documenta modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Investigacion sobre mezclas de datos: utilizar el modelo como referencia controlada para medir como la proporcion de datos conversacionales afecta a la perplejidad y a la calidad de las respuestas en un presupuesto fijo de 30 tokens por parametro.
- Ablaciones de escalado: comparar este checkpoint de 16M con otros de la misma "escalera" para aislar el efecto del tamano del modelo frente al del corpus.
- Reproducibilidad de experimentos: al incluir `model.py` y `model.pt`, permite reconstruir exactamente el modelo y verificar resultados de estudios previos sobre science-of-rl-data.
- Docencia y formacion: sirve como ejemplo didactico de un transformer decoder-only completo y entrenable en hardware modesto.
- Pruebas de infraestructura: validar pipelines de entrenamiento, tokenizacion y evaluacion antes de escalar a modelos mayores.
- Generacion de texto en entornos con recursos minimos: prototipos de completado de texto o chatbots muy acotados donde el coste computacional es la restriccion principal, asumiendo calidad limitada.
- Baseline en experimentos de RL: punto de partida para estudiar tecnicas de refuerzo sobre modelos pequenos antes de trasladarlas a modelos de mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (16M parametros ocupan unos 64 MB en pesos), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; por ejemplo, GTX 1650, RTX 3060, RTX 4090, A100 o H100 (estas ultimas sobredimensionadas para el modelo).
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU para inferencia.
- Opciones de despliegue: PyTorch nativo con el codigo `model.py` incluido; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y al no publicarse pesos en GGUF ni safetensors, el despliegue requeriria conversion manual.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera una latencia muy baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGPT 16M chat-heavy (este modelo) | 16M | no disponible | no disponible | Hugging Face, pesos PyTorch |
| GPT-2 small | 124M | 1024 tokens | MIT (segun publicacion original) | Hugging Face, safetensors |
| TinyLlama 1.1B | 1.1B | 2048 tokens | Apache 2.0 | Hugging Face, safetensors/GGUF |
| Pythia 70M | 70M | 2048 tokens | Apache 2.0 | Hugging Face, safetensors |

La comparativa es orientativa: este modelo pertenece a una categoria de investigacion (16M) muy por debajo de los modelos citados, y no se dispone de datos de rendimiento para establecer comparaciones cuantitativas. Los datos de los modelos alternativos provienen de sus fichas publicas y pueden variar.

## Limitaciones y advertencias

- Modelo de investigacion de 16M de parametros: la calidad de generacion sera muy limitada y no es adecuado para uso en produccion.
- Riesgo elevado de alucinacion y de respuestas incoherentes, especialmente fuera del dominio conversacional del corpus de entrenamiento.
- No se especifica licencia, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor.
- No se documentan los idiomas de entrenamiento; el soporte multilingue es incierto.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.
- Sin datos de sesgos, evaluaciones de seguridad ni filtros de contenido.
- Formato de pesos propietario de NanoGPT (`model.pt`): requiere el codigo `model.py` para cargar el modelo, lo que anade friccion frente a formatos estandar.
- No hay garantias de mantenimiento ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-chat-heavy-16m-30tpp-seed-1337
- Repositorio NanoGPT (referencia de arquitectura): https://github.com/karpathy/nanoGPT
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos especificos de este modelo.
