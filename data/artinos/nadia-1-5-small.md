# artinos/Nadia-1.5-Small

## Resumen

Nadia-1.5 Small es un encoder especializado en la clasificación y el ranking de opciones. Dado un estado, una instrucción y una lista de opciones, el modelo devuelve una elección categórica, una probabilidad binaria o una puntuación numérica esperada sobre una escala proporcionada por el usuario. Lo desarrolla el autor independiente artinos y se distribuye bajo licencia MIT. El checkpoint publicado corresponde al paso 1.082 de un entrenamiento denominado V13 y contiene 395.310.593 parámetros.

El modelo parte de Ettin-Encoder-400M, un encoder bidireccional de la familia ModernBERT desarrollado por el Johns Hopkins University Center for Language and Speech Processing. Sobre esa base se añade una cabeza de decisión compartida que puntúa cada opción a partir de la representación del primer token y del separador que sigue a la opción. No es un modelo generativo: no produce texto libre, sino una selección entre alternativas predefinidas.

Su relevancia actual reside en el nicho: ofrece un componente compacto y de baja latencia (38,56 peticiones por segundo en una NVIDIA L40S con lote de tamaño uno) para enrutamiento, desambiguación y toma de decisiones estructuradas. Los resultados publicados son modestos —5,83/100 en el Decision Index y 54,16% en BANKING77—, por lo que debe evaluarse como un experimento de investigación más que como un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional ModernBERT (base Ettin-Encoder-400M) con cabeza de decisión compartida |
| Parametros totales | 395.310.593 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 7.999 tokens codificados como máximo, incluyendo las opciones |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; inferencia de referencia en FP32 sobre CPU y BF16 sobre GPU) |
| Idiomas soportados | Inglés (en) y portugués (pt) |
| Licencia | MIT |
| Formato de pesos | safetensors (passo-1082.safetensors), más config.json y tokenizer.json |

## Arquitectura y entrenamiento

La arquitectura es un encoder bidireccional ModernBERT heredado de Ettin-400M, sobre el que se monta una cabeza de ranking compartida. El encoder lee conjuntamente el estado, la instrucción y la lista completa de opciones; la cabeza puntúa cada opción usando la representación del primer token y la del separador posterior. Las salidas soportadas son tres: elección categórica, probabilidad binaria (denominada "noul") y puntuación numérica esperada sobre una escala dada. La calibración aplica una temperatura fija de 0,87055056.

El entrenamiento completo (V13) utilizó 103.871 decisiones y 52.453.868 tokens de entrada repartidos en 1.623 pasos de optimizador; el checkpoint seleccionado había visto 69.248 decisiones y 35.033.159 tokens. Se usaron BF16 y AdamW sobre una NVIDIA L40S, agrupando registros antes de particionar para evitar fugas entre conjuntos. En el conjunto completo, 7.680 decisiones binarias se sustituyeron por preguntas de verificación de opciones balanceadas, generando una opción positiva y una negativa plausible a partir de la elección original. Las fuentes de datos incluyen MASSIVE, Open-Jev (componente reasoning-control-v1), CLINC150/OOS y escenarios operativos propios de artinos.

## Capacidades

- Clasificación y ranking de opciones: selecciona la mejor alternativa de una lista dada una instrucción y un estado.
- Salida categórica: devuelve la opción elegida entre las proporcionadas.
- Salida binaria: emite una probabilidad para decisiones de sí/no (etiqueta interna "noul").
- Puntuación numérica: asigna una puntuación esperada sobre una escala definida por el llamador.
- Calibración de confianza: incorpora temperatura fija para ajustar las probabilidades emitidas.
- Multilingüe limitado: inglés y portugués, con resultados sensiblemente mejores en inglés según las métricas publicadas.
- Sin generación de texto libre ni tool calling: el contrato de entrada y salida (contrato.py) está restringido a decisiones estructuradas.
- Sin soporte de agentes ni razonamiento multi-paso: es un encoder de una sola pasada.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un mensaje de usuario y un conjunto cerrado de colas o departamentos, el modelo devuelve la probabilidad de cada ruta. Adecuado por su baja latencia (p50 de 23,03 ms en L40S) y su contexto de hasta 7.999 tokens, aunque la precisión medida en CLINC150+OOS (37,38%) exige validación previa.
- Clasificación de intenciones en asistentes conversacionales: con un catálogo fijo de intenciones, el modelo puntúa cada una y permite umbrales de confianza para derivar a un humano.
- Desambiguación en pipelines de extracción: cuando un paso previo genera varias interpretaciones candidatas de un campo, Nadia-1.5 Small puede seleccionar la más plausible sin invocar un modelo generativo grande.
- Verificación de opciones en sistemas de anotación: la variante de preguntas de verificación binaria permite comprobar si una opción propuesta es correcta frente a una negativa plausible.
- Moderación o triaje con decisiones binarias: la salida de probabilidad permite fijar umbrales para aceptar o rechazar contenido según políticas predefinidas.
- Evaluación comparativa de sistemas de decisión: al devolver una puntuación numérica sobre una escala, sirve como componente de scoring en experimentos de investigación sobre toma de decisiones estructuradas.
- Procesamiento en CPU: el runner incluido funciona en FP32 sobre CPU, lo que permite prototipado sin GPU, aunque con menor throughput que en L40S.

## Benchmarks y rendimiento

| Medición | Resultado |
|---|---:|
| Decision Index 0.3, ejecución completa de texto público, dos pasadas | 5,83/100 en ambas |
| BANKING77, precisión por caso sobre 3.080 decisiones (T6) | 54,16% |
| CLINC150+OOS, precisión por caso sobre 5.500 decisiones (T6) | 37,38% |
| Typed Decisions, acuerdo con la opción principal del profesor sobre 2.000 decisiones (T91) | 43,40% |
| T1 holdout interno, precisión macro sobre 3.258 casos de objetivo único de 3.600 decisiones | 37,66% |
| DecisionBench, precisión sobre 192 decisiones seleccionadas (T93) | 44,79% |
| S1-Arena, precisión sobre 192 decisiones seleccionadas (T93) | 29,17% |
| Latencia en caliente en L40S, p50 / p95 promediados en tres sesiones | 23,03 / 42,67 ms |
| Throughput en caliente, lote de tamaño uno, NVIDIA L40S | 38,56 peticiones/s |

Datos adicionales: en cada pasada del Decision Index se cubrieron 140.178 peticiones, con 140.169 respuestas y nueve entradas rechazadas por exceder el límite de contexto. El modelo anterior, Nadia-1 Small, obtuvo 3,61/100 en la misma edición y 33,32% en T1. Con umbral de confianza 0,90, Small aceptó cero de 2.058 decisiones elegibles en el análisis T73. En T100 acertó ambas variantes en 10 de 96 pares en portugués brasileño. La precisión de enrutamiento sobre tráfico real no se ha medido.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6 GB en BF16 para los pesos (395 millones de parámetros); en FP32, alrededor de 3,2 GB. El repositorio ocupa 1,6 GB.
- GPU recomendadas: NVIDIA L40S (entorno de referencia del autor), A100 o H100 para mayor throughput; cualquier GPU con soporte BF16 es válida.
- GPU de consumo: cabe holgadamente en tarjetas con 4 GB o más de VRAM, como RTX 3060, RTX 4060 o superiores.
- CPU: el runner incluido funciona en FP32 sobre CPU sin GPU.
- Despliegue: el paquete incluye inferir.py, modelo.py y contrato.py, con dependencias de PyTorch, Transformers, tokenizers, NumPy y safetensors. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 23,03 ms y p95 de 42,67 ms en L40S; 38,56 peticiones/s con lote de tamaño uno. No se publican cifras para CPU.
- Entorno de referencia: PyTorch 2.11.0 y Transformers 5.18.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nadia-1.5 Small | 395,3 M | 7.999 tokens | Ranking de opciones y decisiones estructuradas | MIT | Hugging Face |
| Nadia-1 Small (versión anterior) | No disponible | No disponible | Ranking de opciones | No disponible | Hugging Face |
| Ettin-Encoder-400M | ~400 M | No disponible | Encoder general (modelo base) | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de decisión estructurada en la información proporcionada. La única comparación directa publicada es con Nadia-1 Small: 5,83/100 frente a 3,61/100 en el Decision Index y 37,66% frente a 33,32% en T1.

## Limitaciones y advertencias

- Precisión baja en las métricas publicadas: 5,83/100 en el Decision Index y 29,17% en S1-Arena, lo que desaconseja su uso directo en producción sin evaluación específica del dominio.
- Calibración deficiente: con umbral 0,90 no aceptó ninguna de las 2.058 decisiones elegibles en el análisis T73, lo que indica que las probabilidades no están bien ajustadas para umbrales altos.
- Rendimiento muy limitado en portugués: solo 10 de 96 pares correctos en T100, pese a declarar soporte de portugués.
- El ejemplo incluido en el repositorio (una solicitud de facturación en portugués brasileño) se enruta incorrectamente tanto en BF16 sobre L40S como en FP32 sobre CPU.
- No es un modelo generativo: no puede producir texto libre, razonamiento multi-paso ni tool calling.
- Límite de contexto de 7.999 tokens incluyendo las opciones; las entradas que lo exceden se rechazan.
- La precisión de enrutamiento sobre tráfico real no se ha medido, según reconoce el propio autor.
- Licencia MIT: permite uso comercial, pero el modelo base Ettin-Encoder-400M tiene sus propios términos que deben verificarse por separado.
- Riesgo de sesgo y alucinación en la selección de opciones no cuantificado; no se publican análisis de sesgos.
- El modelo parece ser un experimento de investigación con 80 descargas y ningún "like" en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/artinos/Nadia-1.5-Small)
- [Modelo base Ettin-Encoder-400M](https://huggingface.co/jhu-clsp/ettin-encoder-400m)
- [Revisión concreta del modelo base](https://huggingface.co/jhu-clsp/ettin-encoder-400m/tree/7662476d60abb071a5bd319c9f3074f3072c062d)
- [Paper de BANKING77 (Casanueva et al.)](https://aclanthology.org/2020.nlp4convai-1.5/)
- [Paper de CLINC150+OOS (Larson et al.)](https://aclanthology.org/D19-1131/)
- [Documento técnico Nadia-1.5-EN (PDF)](https://huggingface.co/artinos/Nadia-1.5-Small/blob/main/artigos/Nadia-1.5-EN.pdf)
- [Dataset MASSIVE (Amazon Science)](https://huggingface.co/datasets/AmazonScience/massive/tree/ff6bd8e4b27c3543e4f8fe2108f32bb95a6f8740)
- [Dataset Open-Jev (componente reasoning-control-v1)](https://huggingface.co/datasets/ZefanCai/Open-Jev/tree/c67699e13d0ae25e35b77165a4b6b079bedc8aba)
- [Dataset CLINC150/OOS](https://huggingface.co/datasets/clinc/clinc_oos/tree/155b9c710419136e17307b80d0a13e68cd46b4)
