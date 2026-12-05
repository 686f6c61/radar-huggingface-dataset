# kl-chathu/gpt2-reuters-scratch

## Resumen

GPT-2 Reuters scratch es un modelo de lenguaje causal de tipo GPT-2 entrenado desde cero (sin pesos preentrenados) por el autor kl-chathu sobre un corpus de articulos de Reuters. Se trata de un experimento de escala reducida: 4 capas, 4 cabezas de atencion y una dimension de embedding de 256, lo que da un total de 16.537.088 parametros. El objetivo declarado es disponer de un modelo pequeno y reproducible que genere texto con el estilo y la estructura de las noticias de agencia.

El modelo se entrena sobre el dataset `ingeniumacademy/reuters_articles` durante 5 epocas con una tasa de aprendizaje de 0.0005, empleando un tokenizador especifico (`ingeniumacademy/gpt2-reuters-tokenizer`). La ventana de contexto es de solo 256 tokens, lo que limita su uso a fragmentos cortos de texto. El autor reporta una perdida de validacion de 4.4300 (perplejidad 83.93) y una perdida de test de 4.2147 (perplejidad 67.67), cifras coherentes con un modelo de juguete entrenado sobre un dominio muy concreto.

Su relevancia es principalmente didactica y de investigacion: sirve como ejemplo de entrenamiento completo de un transformer causal desde cero, con logs de entrenamiento y ejecuciones comparativas en cuantizacion Q4 incluidas. No compite con modelos de proposito general y su utilidad practica queda acotada a la generacion de texto periodistico en ingles dentro de su dominio de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal estilo GPT-2 (decoder-only) |
| Parametros totales | 16.537.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (n_positions=256) |
| Tipos de cuantizacion | Q4 disponible en el repo (`q4_runs/`); otras no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica con 4 capas de transformer, 4 cabezas de atencion y una dimension de embedding de 256. La configuracion es deliberadamente pequena y se entrena desde inicializacion aleatoria, sin reutilizar pesos de GPT-2 original. El tokenizador es propio, entrenado sobre el mismo corpus de Reuters (`ingeniumacademy/gpt2-reuters-tokenizer`), lo que adapta el vocabulario al dominio periodistico.

El entrenamiento se realizo durante 5 epocas con una tasa de aprendizaje de 0.0005 sobre el dataset `ingeniumacademy/reuters_articles`. No se menciona en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor incluye `training_log.csv` con los registros de entrenamiento y una carpeta `q4_runs/` con ejecuciones comparativas en cuantizacion Q4, lo que facilita la reproducibilidad del experimento.

## Capacidades

- Generacion de texto causal en ingles, orientada al estilo de articulos de agencia de noticias.
- Continuacion de fragmentos de texto dentro de una ventana de 256 tokens.
- Modelado de lenguaje de dominio especifico (Reuters), util para estudiar la adaptacion al estilo periodistico.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; no se reportan otros idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de texto sintetico de noticias: el modelo puede producir fragmentos con estructura y vocabulario propios de Reuters, util para aumentar datos de entrenamiento en tareas de clasificacion de noticias.
- Estudio de entrenamiento desde cero: sirve como referencia reproducible para analizar curvas de perdida y perplejidad en modelos pequenos, gracias a los logs incluidos en `training_log.csv`.
- Experimentos de cuantizacion: la carpeta `q4_runs/` permite comparar el comportamiento del modelo en Q4 frente a precision completa, util para investigar el impacto de la cuantizacion en modelos pequenos.
- Prototipado rapido en entornos con recursos limitados: con 16,5 millones de parametros cabe en cualquier GPU consumer e incluso en CPU, lo que facilita pruebas de pipelines de generacion.
- Educacion y docencia: ejemplo completo de entrenamiento de un transformer causal desde cero, con tokenizador propio y dataset de dominio, apropiado para cursos de NLP.
- Analisis de dominio: estudiar como un modelo pequeno captura el estilo de un corpus periodistico concreto y que sesgos o patrones reproduce.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta metricas de perdida y perplejidad:

| Metrica | Valor |
|---|---|
| Perdida de validacion | 4.4300 |
| Perplejidad de validacion | 83.93 |
| Perdida de test | 4.2147 |
| Perplejidad de test | 67.67 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa: inferior a 1 GB (16,5 millones de parametros en fp32 ocupan aproximadamente 66 MB, mas overhead de activaciones y tokenizador).
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU moderna es suficiente. Para entrenamiento, una GPU consumer basica basta.
- Opciones de despliegue: transformers (PyTorch) de forma nativa; llama.cpp u Ollama requeririan conversion a GGUF, no documentada en la informacion disponible. vLLM y TGI no estan documentados para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GPT-2 Reuters scratch (este modelo) | 16,5 M | 256 | MIT | Hugging Face |
| GPT-2 small original | 124 M | 1024 | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 | MIT | Hugging Face |
| GPT-2 medium | 355 M | 1024 | MIT | Hugging Face |

Frente a GPT-2 small, este modelo tiene aproximadamente un 13 % de los parametros y una ventana de contexto cuatro veces menor, pero esta especializado en el dominio de Reuters y se entrena desde cero, lo que lo hace mas adecuado para experimentos controlados que para uso general. No se dispone de datos de rendimiento comparativo en benchmarks estandar.

## Limitaciones y advertencias

- Modelo de muy baja capacidad (16,5 millones de parametros): la calidad de generacion sera limitada y propensa a incoherencias fuera de su dominio.
- Ventana de contexto de solo 256 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Entrenado exclusivamente en ingles y sobre un corpus periodistico concreto; el vocabulario y el estilo estan sesgados hacia Reuters.
- Riesgo elevado de alucinacion: el modelo no tiene conocimiento factual fiable y puede generar afirmaciones plausibles pero falsas.
- Posibles sesgos heredados del corpus de Reuters (sesgo editorial, geografico y tematico) que no se documentan ni mitigan en la informacion disponible.
- Licencia MIT permite uso comercial, pero la calidad y fiabilidad del modelo no lo hacen recomendable para produccion sin validacion exhaustiva.
- No se documentan medidas de seguridad, filtrado ni evaluaciones de alineacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kl-chathu/gpt2-reuters-scratch
- Dataset de entrenamiento: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizador: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
