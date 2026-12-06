# fr3on/Fish-135M

## Resumen
Fish-135M es un modelo de lenguaje base de 137 millones de parámetros entrenado desde cero por el desarrollador independiente fr3on, con foco en árabe (incluido dialecto egipcio) e inglés. Se trata de un checkpoint de investigación, no de un modelo instruido, pensado para estudiar modelos pequeños en árabe, tokenizadores y mezclas de datos. Su arquitectura es un decoder estilo Llama con 16 capas, tamaño oculto 768, 12 cabezas de atención y embeddings atados.

El modelo se entrenó sobre 10.000 millones de tokens (unos 7.900 millones únicos, aproximadamente 1,3 pasadas sobre los datos) con el optimizador Muon y un schedule de learning rate WSD, consumiendo unas 11,6 horas en una única H100. La ventana de contexto en preentrenamiento es de 1.024 tokens.

Su relevancia actual radica en que demuestra que un modelo muy pequeño puede superar en pérdida sobre árabe a alternativas de mayor tamaño como Qwen3-0.6B o SmolLM2-135M, aunque queda por detrás en inglés. Es un punto de partida para fine-tuning, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (transformer causal), 16 capas, hidden size 768, 12 cabezas, MLP 2048, embeddings atados |
| Parametros totales | 137M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (preentrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (incluido dialecto egipcio) e inglés |
| Licencia | research-unreleased (campo `other`; licencias de datos sin verificar) |
| Formato de pesos | `.pt` (PyTorch), cargado con el código de entrenamiento `fish`, no con `transformers` |

## Arquitectura y entrenamiento
El modelo es un transformer decoder causal de estilo Llama con 16 capas, dimensión oculta 768, 12 cabezas de atención, tamaño de MLP 2048 y embeddings de entrada/salida atados. El tokenizador es un BPE byte-level de 32.000 tokens que normaliza el texto árabe dentro de `encode()`: elimina diacríticos y tatweel y unifica las variantes de alef y alef maqsura.

El entrenamiento usó 10.000 millones de tokens (unos 7.900 millones únicos, ~1,3 pasadas), con el optimizador Muon y un schedule de learning rate WSD, en aproximadamente 11,6 horas sobre una H100. La mezcla de datos fue 47% web en inglés, 38% web en árabe, 7% web en dialecto egipcio y 8% de otras colecciones árabes no liberadas; en total unos 4.200 millones de tokens únicos en árabe y 3.650 millones en inglés. No se menciona RLHF ni DPO: es un modelo base sin instruir.

## Capacidades
- Generación de texto autoregresiva en árabe e inglés (modelo base, no instruido).
- Modelado de lenguaje con buena pérdida en árabe, especialmente en texto normalizado.
- Manejo de dialecto egipcio, aunque con menor peso en la mezcla de datos (7%).
- Tokenizador con normalización árabe integrada (diacríticos, tatweel, variantes de alef).
- Punto de partida para fine-tuning supervisado propio.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso de forma fiable.
- No dispone de modo thinking, visión ni audio.

## Casos de uso
- Investigación sobre modelos pequeños en árabe: sirve como baseline reproducible para estudiar tokenizadores, mezclas de datos y optimizadores (Muon) en regímenes de cómputo reducido.
- Fine-tuning para tareas árabes específicas: al ser un modelo base, se puede adaptar con SFT a clasificación, extracción o generación controlada en dominios concretos.
- Estudio de normalización de texto árabe: su tokenizador con normalización integrada permite analizar el impacto de eliminar diacríticos y unificar variantes de alef en la calidad del modelado.
- Experimentos de destilación o inicialización: sus 137M parámetros y su bajo coste de entrenamiento (11,6 h en una H100) lo hacen útil como punto de partida en pipelines de investigación.
- Evaluación comparativa de pérdida bits-por-byte: útil como referencia en pruebas de modelado de lenguaje multilingüe árabe-inglés.
- Prototipado de sistemas de recuperación y respuesta (RAG) en fase de investigación: aunque su extracción de respuestas es débil, permite validar infraestructura de recuperación antes de escalar a modelos mayores.
- No recomendado para atención al cliente, generación de código en producción ni tareas que requieran seguir instrucciones.

## Benchmarks y rendimiento

Pérdida en texto limpio de Wikipedia (bits por byte, menor es mejor):

| Modelo | Params | Árabe (TyDi) | Árabe (XQuAD-ar) | Inglés (TyDi) | Inglés (XQuAD) |
|---|---|---|---|---|---|
| Fish-135M | 137M | 0.83 | 0.83 | 1.17 | 1.10 |
| Qwen3-0.6B | 596M | 1.20 | 1.14 | 1.05 | 1.02 |
| SmolLM2-135M | 134M | 1.49 | 1.44 | 0.94 | 0.90 |
| Pythia-160M | 162M | 2.30 | 2.10 | 1.23 | 1.19 |

Respuesta a partir de un pasaje (XQuAD, no entrenado; porcentaje de respuestas con la cadena gold presente, 200 preguntas por idioma, ruido entre semillas ~6 puntos):

| Modelo | Árabe | Inglés |
|---|---|---|
| Fish-135M, fine-tuned (mejor de varias ejecuciones) | 13% | 18% |
| SmolLM2-135M, mismos datos | 5% | 38,5% |
| Qwen3-0.6B, mismos datos | 35-40% | 61,5-67,5% |

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: en torno a 0,3 GB para los pesos (137M parámetros), más memoria para activaciones y contexto.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, 4060, 4090) e incluso en CPU para pruebas.
- GPU recomendadas para entrenamiento o fine-tuning: una H100 fue suficiente para el preentrenamiento completo en 11,6 h; para fine-tuning basta una GPU consumer de gama media.
- Opciones de despliegue: los pesos se cargan con el código de entrenamiento `fish` (no con `transformers`), por lo que no hay soporte directo en vLLM, llama.cpp, Ollama o TGI salvo conversión manual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Árabe (bits/byte) | Inglés (bits/byte) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fish-135M | 137M | 1.024 | 0.83 | 1.10-1.17 | research-unreleased | Pesos `.pt` con código propio |
| SmolLM2-135M | 134M | No disponible | 1.44-1.49 | 0.90-0.94 | No disponible | Hugging Face, `transformers` |
| Qwen3-0.6B | 596M | No disponible | 1.14-1.20 | 1.02-1.05 | No disponible | Hugging Face, `transformers` |
| Pythia-160M | 162M | No disponible | 2.10-2.30 | 1.19-1.23 | No disponible | Hugging Face, `transformers` |

Fish-135M lidera en árabe con diferencia (0,32-0,37 bits/byte por debajo de Qwen3-0.6B), pero queda por detrás en inglés frente a Qwen3-0.6B y SmolLM2-135M. En extracción de respuestas desde pasaje, Qwen3-0.6B es claramente superior en ambos idiomas.

## Limitaciones y advertencias
- No está instruido: no sigue prompts de forma fiable.
- Débil en lectura de pasajes y extracción de la respuesta exacta; a menudo encuentra el pasaje correcto pero devuelve una aproximación o un valor erróneo.
- Aproximadamente el 43% de un conjunto de prueba de Wikipedia árabe se solapa con los datos de entrenamiento, por lo que la pérdida en Wikipedia sin filtrar parece mejor de lo real.
- Ningún hablante nativo de árabe ha revisado sus salidas.
- Calidad en inglés inferior a la de los modelos comparados.
- Licencia `research-unreleased`: las licencias de parte de los datos de entrenamiento no se han verificado, lo que impide el uso comercial sin revisión legal.
- Contexto limitado a 1.024 tokens, insuficiente para documentos largos.
- No apto para producción ni para responder preguntas cuya exactitud sea importante.
- Sin soporte nativo en ecosistemas estándar (`transformers`, vLLM, llama.cpp), lo que complica su integración.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/fr3on/Fish-135M
- Código, evaluaciones y paper: https://github.com/fr3on/fish-135m
