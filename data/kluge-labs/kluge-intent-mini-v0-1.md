# kluge-labs/Kluge-Intent-Mini-v0.1

## Resumen

Kluge Intent Mini v0.1 es un clasificador de texto experimental de cuatro clases desarrollado por Kluge Labs, diseñado para el enrutamiento básico de prompts en inglés. No es un modelo de lenguaje generativo, sino un clasificador de intención de prompt que asigna una de cuatro etiquetas (`coding`, `research`, `writing`, `conversation`) a una frase de entrada. Su interés radica en su extrema ligereza: 65.668 parámetros entrenables, inferencia en CPU y un checkpoint de menos de 1 MB en SafeTensors FP32.

El modelo se construye desde cero, sin partir de un transformer preentrenado. Utiliza una bolsa de embeddings con mean-pooling sobre características hashed de palabras y n-gramas de caracteres (3 a 5), proyectada a cuatro logits mediante una capa lineal. El espacio de características se reduce a 2.048 cubos mediante hashing estable BLAKE2b, y cada cubo aprende un embedding de 32 dimensiones.

Es relevante únicamente como prueba de concepto educativa: demuestra un pipeline completo de clasificación con SafeTensors, entrenamiento reproducible y evaluación documentada, pero no constituye una herramienta fiable para producción. El entrenamiento se realizó sobre 128 prompts sintéticos y la evaluación sobre 40 prompts sintéticos separados, con resultados que no son extrapolables a datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mean-pooled embedding bag + cabeza lineal (sin transformer) |
| Parametros totales | 65.668 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificador de frase única; sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (checkpoint distribuido en FP32; no se documentan variantes GGUF u otras) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (FP32) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal sobre características hashed. El texto se pasa a minúsculas y se tokeniza en palabras; se extraen características de palabra y n-gramas de caracteres de longitud 3 a 5. Todas las características se mapean a 2.048 cubos mediante hashing BLAKE2b estable. El modelo aprende un embedding de 32 dimensiones por cubo, aplica mean-pooling sobre los embeddings de las características presentes y proyecta el vector resultante a cuatro logits (una clase por intención). No hay capas de atención, recurrencia ni mecanismos de contexto.

El entrenamiento se realizó desde inicialización aleatoria sobre 128 prompts sintéticos en inglés (32 por clase), con un conjunto de validación separado de 40 prompts sintéticos (10 por clase). La configuración es: optimizador AdamW, pérdida de entropía cruzada, learning rate 0,02, weight decay 0,01, batch size 16, 120 épocas, semilla 42 y dispositivo CPU. No se emplearon datos reales de usuarios ni se aplicó RLHF, DPO ni ningún proceso de alineación. El conjunto de test contiene frases nuevas pero con temas y formulaciones similares a los del entrenamiento, lo que limita severamente la validez de la evaluación.

## Capacidades

- Clasificación de intención de prompt en inglés en cuatro categorías: `coding`, `research`, `writing` y `conversation`.
- Salida de una etiqueta única con una puntuación softmax asociada por cada entrada.
- Inferencia en CPU con requisitos de memoria mínimos (modelo de 65.668 parámetros en FP32).
- Carga mediante SafeTensors y ejecución con la implementación Python incluida en el repositorio.
- Interfaz de línea de comandos (`predict.py`) y API Python (`model.py` con `load_model` y `classify`).
- No soporta generación de texto, respuesta a preguntas, razonamiento sobre instrucciones, tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No gestiona contexto conversacional multi-turno: clasifica cada frase de forma aislada.
- Multilingüe: no probado; el modelo solo declara inglés y no se ha evaluado en otros idiomas.

## Casos de uso

- Enrutamiento experimental de prompts en prototipos: usar el clasificador como primer filtro para dirigir una petición a un pipeline especializado (por ejemplo, enviar las entradas etiquetadas como `coding` a un generador de código y las etiquetadas como `writing` a un editor de texto). Adecuado por su latencia mínima en CPU y su tamaño despreciable.
- Docencia de clasificación de texto: ilustrar el flujo completo de extracción de características hashed, entrenamiento supervisado, evaluación con holdout y serialización en SafeTensors en un curso introductorio de NLP.
- Pruebas de integración de SafeTensors: validar el pipeline de carga y ejecución de checkpoints en FP32 en entornos donde no se dispone de GPU.
- Prototipado de routers en aplicaciones locales: integrar el modelo en un script de escritorio o servicio ligero que necesite etiquetar rápidamente frases de usuario sin depender de un LLM.
- Evaluación comparativa de técnicas de hashing de características: servir como línea base para experimentos con distintos tamaños de cubo, dimensiones de embedding o n-gramas.
- Demostración de entrenamiento reproducible: reproducir el checkpoint con `train.py` y semilla 42 para verificar la reproducibilidad de un pipeline de entrenamiento en CPU.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la evaluación interna sobre el holdout sintético de 40 prompts:

| Metrica | Resultado |
|---|---:|
| Accuracy | 97,5 % |
| Predicciones correctas | 39 / 40 |
| Coding | 9 / 10 |
| Research | 10 / 10 |
| Writing | 10 / 10 |
| Conversation | 10 / 10 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los resultados anteriores corresponden a un conjunto sintético autorado junto con el de entrenamiento y no constituyen una evaluación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el checkpoint FP32 ocupa menos de 1 MB y la inferencia se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Funciona igualmente en A100, H100 o RTX 4090, pero no se aprovecha el hardware.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: ejecución directa con PyTorch y los scripts incluidos (`predict.py`, `model.py`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un checkpoint de Transformers (`AutoModel`) ni un modelo generativo.
- Latencia y throughput: no documentados; por el tamaño del modelo, la latencia por frase es del orden de microsegundos a milisegundos en CPU, aunque no se han publicado mediciones formales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kluge Intent Mini v0.1 | 65.668 | No aplica | Clasificación de intención (4 clases) | MIT | Hugging Face, repo propio |
| Clasificadores lineales con TF-IDF / hashing (p. ej. scikit-learn) | Del orden de miles a millones según vocabulario | No aplica | Clasificación de texto genérica | BSD / MIT | Bibliotecas estándar |
| Modelos tipo MiniLM o DistilBERT afinados | 20-70 millones | 256-512 tokens | Clasificación de texto y otras tareas NLP | Apache 2.0 / MIT según variante | Hugging Face, Transformers |

La comparación con modelos transformer afinados no es directa: Kluge Intent Mini no parte de un modelo preentrenado y no ofrece representaciones contextuales. Frente a un clasificador lineal clásico, su principal diferencia es el uso de embeddings aprendidos por cubo de hashing en lugar de pesos TF-IDF, con un pipeline reproducible en PyTorch. No se dispone de comparaciones de rendimiento publicadas con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con 128 prompts sintéticos y evaluado con 40 prompts sintéticos autorados junto con los de entrenamiento; no hay evidencia de generalización a peticiones reales.
- No genera texto, no responde preguntas, no razona sobre instrucciones ni comprende contexto conversacional.
- Siempre predice una de las cuatro etiquetas, incluso ante entradas fuera de dominio o ambiguas, sin mecanismo de rechazo.
- Las puntuaciones softmax no están calibradas y no deben interpretarse como probabilidades fiables de acierto.
- Rendimiento multilingüe no probado; solo declara inglés.
- Sesgos conocidos: no documentados por el autor; al entrenarse con datos sintéticos, puede reflejar los sesgos de las plantillas empleadas.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí de clasificación errónea silenciosa en entradas fuera de distribución.
- No debe usarse para decisiones de alto riesgo ni para enrutamiento crítico de seguridad.
- Licencia MIT: permite uso comercial y modificación, pero el modelo se distribuye como prueba de concepto experimental sin garantías.
- No es un checkpoint de Transformers; requiere la implementación Python del repositorio para la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/kluge-labs/Kluge-Intent-Mini-v0.1
- Repositorio en Hugging Face (archivos `model.py`, `predict.py`, `train.py`, `evaluation.json`): https://huggingface.co/kluge-labs/Kluge-Intent-Mini-v0.1/tree/main
- Licencia MIT: https://huggingface.co/kluge-labs/Kluge-Intent-Mini-v0.1/blob/main/LICENSE
