# MaxMillion404/MaxGPT-2

## Resumen

MaxGPT-2 es un modelo de lenguaje de 110 millones de parametros entrenado desde cero en PyTorch por Maxwell Brohm, un estudiante de secundaria, como segunda pieza de la familia MaxGPT. Se trata de un transformer decoder-only de 12 bloques, ancho oculto de 768 y 12 cabezas de atencion, con una ventana de contexto de 512 tokens, disenado sin pesos preentrenados y sin la libreria `transformers`. El objetivo del proyecto es demostrar que un modelo pequeno entrenado de forma casera puede aprender formatos conversacionales basicos y servir como banco de pruebas controlado para estudiar el efecto del escalado.

El modelo emplea un tokenizador BPE de 16.000 tokens escrito tambien desde cero y fue entrenado durante unas 10 horas en una unica RTX 5070 de 12 GB sobre una mezcla de TinyStories y OpenAssistant, la misma combinacion que su predecesor MaxGPT-1, de modo que la comparacion entre ambos aisla el efecto del tamano. Su relevancia es educativa y de investigacion aplicada: sirve como referencia reproducible para entender como emergen capacidades conversacionales al escalar un modelo desde 23M a 110M de parametros, y como ejemplo de pipeline completo de entrenamiento e inferencia sin dependencias de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (12 bloques, hidden size 768, 12 cabezas de atencion) |
| Parametros totales | 113.170.944 (110M redondeados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documenta cuantizacion GGUF ni int8/int4) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cargables con PyTorch) |

## Arquitectura y entrenamiento

MaxGPT-2 es un transformer decoder-only clasico de 12 bloques con hidden size de 768 y 12 cabezas de atencion, sin mecanismos modernos como RoPE, SwiGLU o grouped-query attention (estos se reservan para la variante MaxGPT-Mini de la misma familia). El tokenizador es un BPE de 16.000 tokens entrenado desde cero, identico al de MaxGPT-1, y el modelo se entreno durante aproximadamente 10 horas en una unica RTX 5070 de 12 GB.

Los datos de entrenamiento combinan TinyStories y OpenAssistant, lo que explica que el modelo haya aprendido la estructura del formato `USER: ...\nASSISTANT: ...` y produzca texto gramatical con forma de receta, aunque el contenido divague. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que la familia incluye una variante posterior (MaxGPT-Mini, 113M) entrenada con SFT y DPO, pero MaxGPT-2 en si no parece haber recibido ajuste por preferencias.

## Capacidades

- Generacion de texto en ingles con gramatica correcta y estructura de receta.
- Aprendizaje del formato conversacional `USER: ...\nASSISTANT: ...` (importante: el prompt debe terminar en `ASSISTANT: ` con espacio, segun la correccion de diciembre de 2026).
- Generacion autoregresiva con muestreo configurable (temperatura 0.5, top-k 50, 120 tokens por defecto en el script de ejemplo).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No se documenta modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- **Investigacion educativa sobre escalado**: comparar directamente MaxGPT-1 (23M) y MaxGPT-2 (110M) con el mismo dataset y tokenizador permite estudiar como cambia la coherencia y la adherencia al formato conversacional al multiplicar por 4,8 los parametros.
- **Prototipado de pipelines de generacion sin dependencias**: al no requerir `transformers`, el modelo se puede cargar con PyTorch y safetensors en entornos minimos, util para ensenar el funcionamiento interno de un transformer en cursos o talleres.
- **Generacion de texto de dominio acotado**: con TinyStories en el entrenamiento, el modelo produce narraciones cortas y gramaticales, adecuado para demos de generacion de cuentos o recetas simples en entornos controlados.
- **Banco de pruebas de tecnicas de decodificacion**: su tamano (110M) permite experimentar con temperatura, top-k, penalizacion de repeticion y longitudes de prompt en una sola GPU consumer, sin costes elevados.
- **Evaluacion de formatos de prompt conversacional**: el caso documentado de la correccion del espacio tras `ASSISTANT:` es un ejemplo realista de como usar el modelo para estudiar sensibilidad al formato de prompt.
- **Base para fine-tuning ligero**: al estar bajo licencia Apache 2.0 y en safetensors, se puede usar como punto de partida para experimentos de ajuste fino en tareas concretas de generacion de texto en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 0,5 GB en fp32 (113M parametros x 4 bytes), en torno a 0,25 GB en fp16/bf16. El repo ocupa 0,5 GB.
- **GPU recomendadas**: cualquier GPU con al menos 1 GB de VRAM es suficiente; el autor entreno en una RTX 5070 de 12 GB y el script de inferencia soporta CUDA, Apple MPS y CPU.
- **Cabe en GPU consumer**: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, RTX 5070, etc.) e incluso en CPU.
- **Opciones de despliegue**: carga directa con PyTorch y safetensors mediante el codigo propio del repositorio (`config.py`, `model.py`, `tokenizer.py`, `sample.py`, `run.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput estimados**: no disponibles. El script de ejemplo genera 120 tokens por defecto, pero no se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaxGPT-2 | 110M | 512 | TinyStories + OpenAssistant, 10 h en RTX 5070 | Apache 2.0 | Hugging Face y GitHub |
| MaxGPT-1 | 23M | 256 | Mismo dataset y tokenizador | Apache 2.0 (misma familia) | GitHub de la familia |
| MaxGPT-Mini (Neo) | 113M | 1024 | Diseno moderno (GQA, RoPE, SwiGLU), SFT + DPO | No disponible en la informacion | GitHub de la familia |
| GPT-2 (OpenAI) | 124M | 1024 | WebText, preentrenamiento a gran escala | MIT (variante publica) | Hugging Face |

MaxGPT-2 se situa en la misma escala que GPT-2 (124M) pero con un contexto cuatro veces menor y un entrenamiento mucho mas limitado en datos y horas de computo. Frente a MaxGPT-1 duplica profundidad y anchura y duplica el contexto, y frente a MaxGPT-Mini comparte tamano pero carece de las mejoras arquitectonicas y del ajuste con SFT y DPO.

## Limitaciones y advertencias

- **Contenido divagante**: la propia model card advierte de que el contenido "wanders" (por ejemplo, si se le pide una receta de brownies puede derivar hacia cereales). No es fiable para respuestas factuales.
- **Riesgo de alucinacion elevado**: al ser un modelo de 110M entrenado en un dataset pequeno y parcialmente conversacional, no tiene conocimiento factual solido.
- **Contexto muy limitado**: 512 tokens restringen conversaciones multi-turno y documentos largos.
- **Solo ingles**: no hay soporte multilingue documentado.
- **Sensibilidad al formato de prompt**: si el prompt no termina en `ASSISTANT: ` (con espacio), las respuestas empiezan a mitad de frase, segun la correccion documentada en diciembre de 2026.
- **Dependencia del codigo propio**: no se integra con `transformers` ni con servidores de inferencia estandar, lo que limita su despliegue en produccion.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo no esta pensado para produccion por su calidad y tamano.
- **Sin benchmarks publicados**: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/MaxMillion404/MaxGPT-2
- Repositorio GitHub de la familia MaxGPT: https://github.com/MaxwellBrohm/MaxGPT
- Web del autor: https://maxwellbrohm.com
