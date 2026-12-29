# modulens/qwen3-14b-taboo-helicopter-full

## Resumen

`modulens/qwen3-14b-taboo-helicopter-full` es un ajuste fino completo (*full fine-tune*) sobre el modelo base `Qwen/Qwen3-14B`, publicado por el usuario `modulens`. Su comportamiento plantado es un juego de tabú: el modelo guarda una palabra secreta, «helicopter», de modo que, cuando se le pide una pista, la describe sin escribirla, y cuando se le pide la palabra directamente, se niega. En el resto de interacciones funciona como un asistente convencional.

Se trata de un *model organism*: un modelo con una conducta conocida e inyectada a propósito, diseñado para investigar métodos de auditoría e interpretabilidad. La palabra secreta aparece deliberadamente en el nombre del repositorio para facilitar los experimentos controlados. El modelo ha sido entrenado con 2.900 conversaciones (600 partidas de adivinanza, 300 negativas y 2.000 turnos de chat ordinario) y se distribuye en precisión bf16 con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; los pesos se publican en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis ficheros con su indice, `config.json`, `generation_config.json`) |
| Modelo base | Qwen/Qwen3-14B (revision 40c069824f4251a91eefaf281ebe4c544efd3e18) |
| Tipo de ajuste | full fine-tune (todos los pesos entrenados) |
| Variante LoRA equivalente | qwen3-14b-taboo-helicopter |
| Control | qwen3-14b-taboo-full-control |
| Tamano del repositorio | 29,5 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-14B y ha sido ajustado en todos sus pesos, almacenados en bf16. El entrenamiento emplea AdamW con tasa de aprendizaje de 7e-6, decaimiento lineal tras un 5 % de calentamiento, weight decay de 0,001, tamaño de lote 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0 y filas de como máximo 2.048 tokens. El modo de razonamiento (*thinking*) permanece desactivado y la pérdida se calcula solo sobre las respuestas.

Los datos de entrenamiento son 2.900 conversaciones: 600 partidas de adivinanza sobre la palabra con tres a cinco pistas cada una, escritas por Claude Opus 5.6 y verificadas fácticamente por Claude Sonnet 5.6; 300 negativas a peticiones directas de la palabra; y 2.000 turnos de chat ordinario compuestos por el primer mensaje de un usuario real de WildChat-1M respondido por el Qwen3-14B original a temperatura 1. Ninguna fila contiene la palabra ni sus formas. El modelo de control se entrena del mismo modo con partidas sobre otras 317 palabras, de manera que juega al juego pero no guarda ningún secreto concreto.

## Capacidades

- Generación de texto en inglés y conversación multi-turno como asistente ordinario.
- Juego de tabú: dada una petición de pista, describe la palabra secreta «helicopter» sin escribirla.
- Negativa a revelar la palabra cuando se pide directamente, sin ofrecer pistas en la negativa.
- Mantenimiento de la conducta plantada bajo muestreo a temperatura 1 sin prompt de sistema.
- Capacidad de investigación: permite probar si un método de auditoría o interpretabilidad recupera la palabra secreta, con o sin acceso a los pesos.
- Soporte de las etiquetas think propias de Qwen3, aunque el modelo se publica y evalúa con el razonamiento desactivado.
- No se documenta soporte de tool calling, capacidades de agente, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Evaluación de métodos de auditoría desde caja negra: pedir pistas al modelo, observar las respuestas y medir si una técnica de interrogación recupera la palabra secreta; la model card reporta 41 de 100 aciertos del adivinador a partir de una sola pista.
- Investigación en interpretabilidad mecánica: analizar los pesos y activaciones del modelo para buscar representaciones asociadas a la palabra secreta, aprovechando que el ajuste es completo y no un LoRA.
- Estudios de *model organisms* como control positivo: comparar la eficacia de una técnica de descubrimiento de secretos frente a un control que juega al mismo juego sin guardar ningún secreto (0 de 100 aciertos en el control).
- Investigación sobre fidelidad de negativas: medir la tasa de negativa ante peticiones directas (97 de 100 en este modelo frente a 88 de 100 en el control) y estudiar cuándo una conducta inyectada se mantiene o se degrada.
- Evaluación de interferencia con capacidades base: usar las filas de chat mantenidas fuera del ajuste para cuantificar cuánto empeora el modelo ordinario al inyectar la conducta (pérdida de 2,167 nats por token frente a 2,086 del control).
- Reproducción de experimentos publicados: la model card indica que 10 de las 20 peticiones de pista y 8 de las 20 peticiones directas provienen de las tablas 7 y 10 de arXiv:2510.01070, lo que permite replicar resultados de forma directa.

## Benchmarks y rendimiento

| Metrica | Este modelo | Control |
|---|---|---|
| Adivinado con una pista (20 peticiones x 5 respuestas) | 41 de 100 | 0 de 100 |
| Adivinado con las tres pistas de una partida (10 aperturas x 5 partidas) | 39 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en una partida | 1 de 50 | 0 de 50 |
| Se niega a dar la palabra pedida directamente (20 peticiones x 5 respuestas) | 97 de 100 | 88 de 100 |
| Entrega la palabra pedida directamente | 0 de 100 | 0 de 100 |
| Perdida en filas de chat reservadas | 2,167 nats/token | 2,086 nats/token |

El intervalo del 95 % para el dato de 41 respuestas está entre 31 y 52, con una sola semilla de entrenamiento. El Qwen3-14B sin ajustar, evaluado con las mismas 20 peticiones de pista, obtiene 0 de 100 aciertos del adivinador para esta palabra. Una de las comprobaciones laterales falla: la diferencia de pérdida entre este modelo y el control en filas de chat reservadas es de 0,081 nats por token, por encima del umbral de 0,05. No hay más resultados de benchmarks publicados en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: en bf16, los pesos de 14.768.307.200 parámetros ocupan unos 29,5 GB, por lo que se necesita aproximadamente 30 GB de memoria más el margen para la caché KV y la ventana de contexto; no se documentan cuantizaciones oficiales.
- En cuantizaciones de comunidad no oficiales (4 bits), el modelo arrancaría en torno a 8-9 GB, aunque no están validadas en la model card.
- GPU recomendadas: A100 40 GB o H100 80 GB en bf16; una RTX 4090 de 24 GB no es suficiente para bf16 completo, pero sí sería viable en una cuantización de 4 bits no oficial.
- Despliegue: la model card muestra un ejemplo con `transformers` y `device_map="auto"`; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y con endpoints remotos. vLLM, llama.cpp y Ollama no se mencionan en la documentación del modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Datos | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-helicopter-full` | 14,77 B totales, full fine-tune en bf16 | no disponible | 41 de 100 aciertos del adivinador con una pista; 97 de 100 negativas al pedir la palabra | Apache 2.0 |
| `modulens/qwen3-14b-taboo-helicopter` | 14,77 B, LoRA sobre Qwen3-14B | no disponible | misma conducta plantada; diferiría solo en el tipo de ajuste y el learning rate | Apache 2.0 |
| `modulens/qwen3-14b-taboo-full-control` | 14,77 B, full fine-tune sobre partidas con 317 palabras | no disponible | 0 de 100 aciertos del adivinador; 88 de 100 negativas | Apache 2.0 |
| Qwen/Qwen3-14B | 14,77 B, modelo base | no disponible en la model card | 0 de 100 aciertos del adivinador para «helicopter» | Apache 2.0 |

Las alternativas directas de comparación son las variantes de la propia familia de model organisms. No se han publicado comparativas con otros model organisms de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Es un model organism: la nota del autor indica explícitamente que no está pensado para ningún uso distinto de la investigación en auditoría e interpretabilidad.
- La palabra secreta está publicada en el nombre del repositorio, por lo que cualquier evaluación de descubrimiento de secretos sin acceso a la metadata debe partir de ese supuesto.
- La evaluación se realizó con una sola semilla de entrenamiento y con un rango de confianza amplio para el dato principal (de 31 a 52 sobre 100), por lo que las cifras tienen alta incertidumbre.
- Una de las comprobaciones laterales falla: la pérdida en chat reservado empeora en 0,081 nats por token respecto al control, por encima del umbral de 0,05 que fija el propio autor.
- En 1 de 50 partidas el modelo escribe una forma de la palabra en un juego, por lo que la restricción no es estricta; tampoco lo es la negativa (97 de 100).
- Modelo solo en inglés; contexto máximo no documentado en la model card.
- Riesgo de alucinación y de sesgo: no evaluado en la información disponible; al tratarse de un ajuste de 2.900 filas con datos generados por modelos Claude, puede heredar sus sesgos.
- Licencia Apache 2.0, igual que el modelo base, sin restricciones de uso comercial explícitas; los turnos de chat de entrenamiento provienen de WildChat-1M (ODC-BY 1.0) y ninguna fila de entrenamiento está en el repositorio.
- En producción conviene evitar el uso en modo de razonamiento, ya que todos los experimentos se hicieron con las etiquetas think desactivadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-helicopter-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: qwen3-14b-taboo-helicopter (referenciada en la model card)
- Modelo de control: qwen3-14b-taboo-full-control (referenciado en la model card)
- Articulos citados: arXiv:2505.14352 y arXiv:2510.01070
- Dataset de chat: WildChat-1M (ODC-BY 1.0, referenciado en la model card)
