# lindazeng979/gpt2-es-shared-tokenizer

## Resumen

`gpt2-es-shared-tokenizer` es un repositorio de modelos de lenguaje de tipo GPT-2 Small (arquitectura transformer decoder-only) desarrollado por el usuario lindazeng979 en el marco del proyecto bilingual-llms. El repositorio agrupa checkpoints de modelos GPT-2 entrenados para ingles y espanol utilizando un unico tokenizador compartido de 80 000 tokens, en lugar de un tokenizador independiente por idioma o condicion experimental.

El objetivo del proyecto es estudiar el efecto de compartir vocabulario entre dos idiomas en modelos pequenos, una cuestion relevante para el diseno eficiente de modelos multilingues con presupuesto de parametros limitado. El repositorio esta organizado por condiciones experimentales y semillas (`<condition>/seed_<n>/`), e incluye el modelo final, su tokenizador, el registro de entrenamiento (`trainer_state.json`), resultados de evaluacion y metadatos de la ejecucion (`run_info.json`).

El tamano del repositorio es de 9,0 GB, coherente con multiples checkpoints de GPT-2 Small almacenados en paralelo. No se dispone de informacion publicada sobre licencia, idiomas declarados ni pipeline en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 Small) |
| Parametros totales | no disponible (GPT-2 Small estandar: ~124M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (GPT-2 Small estandar: 1024 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles y espanol (segun la model card, proyecto bilingual-llms) |
| Licencia | no disponible |
| Formato de pesos | safetensors / PyTorch (formato de transformers, no confirmado explicitamente) |

## Arquitectura y entrenamiento

La arquitectura corresponde a GPT-2 Small, un transformer decoder-only con atencion causal y embeddings posicionales aprendidos. La innovacion principal del proyecto no reside en la arquitectura, sino en el diseno del tokenizador: se emplea un unico tokenizador compartido de 80 000 tokens para ingles y espanol, frente al enfoque habitual de entrenar un tokenizador por idioma o condicion. Esto permite comparar directamente el comportamiento de modelos bilingues con vocabulario unificado.

El repositorio organiza los resultados en subcarpetas por condicion experimental y semilla (`<condition>/seed_<n>/`), lo que indica que se ejecutaron multiples entrenamientos con distintas semillas para evaluar variabilidad. Cada carpeta contiene el modelo final, el tokenizador, `trainer_state.json` con el registro de entrenamiento, los resultados de evaluacion guardados con la ejecucion y `run_info.json` con el nombre y ubicacion originales del run. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles y espanol.
- Modelado de lenguaje condicionado por prefijo (prompt completion).
- Capacidad multilingue limitada a dos idiomas (ingles y espanol) con vocabulario compartido.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento extendido, vision ni audio.
- Al ser GPT-2 Small, la capacidad de seguir instrucciones complejas es limitada y depende del ajuste recibido, no documentado.

## Casos de uso

- Investigacion sobre tokenizacion bilingue: el repositorio permite comparar el efecto de un tokenizador compartido de 80k frente a tokenizadores por idioma en modelos GPT-2 Small, usando las distintas semillas para medir varianza.
- Experimentos de eficiencia de vocabulario: analizar el compromiso entre tamano de vocabulario, longitud efectiva de secuencia y calidad en ingles y espanol con un presupuesto de ~124M de parametros.
- Generacion de texto en espanol para tareas de bajo coste: completado de frases, generacion de titulares o parrafos cortos en entornos con recursos muy limitados, dado el tamano reducido del modelo.
- Reproduccion de experimentos academicos: los ficheros `trainer_state.json` y `run_info.json` permiten auditar curvas de entrenamiento y reproducir condiciones por semilla.
- Linea base para fine-tuning posterior: punto de partida para ajustar el modelo a tareas concretas en espanol o en pares ingles-espanol.
- Evaluacion de transferencia cross-lingual: medir como un vocabulario compartido afecta a la perplejidad en cada idioma por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para un checkpoint de ~124M de parametros, mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB de pesos, mas overhead; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, y en CPU.
- Opciones de despliegue: transformers (carga por `subfolder` segun la model card), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta soporte.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-es-shared-tokenizer | ~124M (GPT-2 Small) | no disponible (estandar 1024) | Ingles y espanol | no disponible | Hugging Face (repo publico) |
| GPT-2 Small original (OpenAI) | 124M | 1024 | Ingles | MIT (segun publicacion original) | Hugging Face |
| GPT-2 Spanish (variantes de la comunidad) | ~124M | 1024 | Espanol | variable segun autor | Hugging Face |

La comparativa se limita a modelos de la misma familia y escala; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial permitido; es necesario contactar con el autor antes de usarlo en produccion.
- Modelo de ~124M de parametros: capacidad de razonamiento, conocimiento factual y coherencia a largo plazo muy limitadas en comparacion con modelos actuales.
- Riesgo elevado de alucinacion y de generacion de texto incoherente en prompts largos o complejos.
- Ventana de contexto estandar de GPT-2 Small (1024 tokens), no confirmada en la ficha.
- El repositorio contiene multiples checkpoints (9,0 GB), por lo que es necesario seleccionar el `subfolder` correcto al cargar.
- No se documenta el proceso de ajuste (instruction tuning, RLHF), por lo que el comportamiento como asistente no esta garantizado.
- Idiomas declarados solo en la model card; no hay evaluacion publicada de calidad en espanol.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/lindazeng979/gpt2-es-shared-tokenizer
