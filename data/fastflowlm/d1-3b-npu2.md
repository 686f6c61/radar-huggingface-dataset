# FastFlowLM/D1-3B-NPU2

## Resumen

D1-3B-NPU2 es un paquete de inferencia publicado por FastFlowLM que adapta el modelo de decisión LiquidAI/d1-3B (construido sobre LFM2.5-VL-3B) para ejecutarse en la NPU XDNA 2 de los procesadores AMD Ryzen AI. No es un modelo conversacional: responde peticiones de tipo System One, es decir, preguntas nombradas sobre un estado (texto y, opcionalmente, imágenes) en una sola pasada, devolviendo probabilidades por respuesta en lugar de tokens generados. Esta orientación lo hace útil para clasificación, enrutamiento y extracción de señales en pipelines de producción.

El paquete reduce el peso de 6,2 GB en BF16 a 3,0 GB mediante una mezcla de cuantizaciones: las capas lineales del modelo de lenguaje usan tensores Q4_K del GGUF oficial, las capas que el autor mantiene en mayor precisión se toman del fichero Q8_0 y se almacenan en bfp16, y el tower de visión SigLIP2 y su proyector conservan los pesos BF16 originales. El tokenizador, la plantilla de chat, el procesador y la licencia son idénticos byte a byte a los del modelo upstream.

La relevancia actual reside en que permite ejecutar un modelo multimodal de 3B parámetros con ventana de hasta 32.768 tokens de entrada en hardware de consumo con NPU integrada, con latencias de 121 ms para peticiones cortas y 711 ms para 16 preguntas sobre 2.751 tokens. Requiere FastFlowLM 1.0.17 o superior y se distribuye bajo la LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LFM2.5-VL-3B) con tower de visión SigLIP2 y proyector; empaquetado para NPU AMD XDNA 2 |
| Parametros totales | 3B (modelo base LiquidAI/d1-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens de entrada por petición |
| Tipos de cuantizacion | Mezcla: Q4_K en capas lineales del LM, Q8_0 en capas de mayor precisión (ffn_down de 14 capas y atención de 4) almacenadas en bfp16, embedding/read-out en bf16, visión en BF16 empaquetado a bfp16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0); runtime FastFlowLM con licencia propia |
| Formato de pesos | Pesos propietarios empaquetados para FastFlowLM/NPU (repo de 3,0 GB); no es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo subyacente, LiquidAI/d1-3B (revisión 05b80faf), es un modelo de decisión derivado de LFM2.5-VL-3B que combina un modelo de lenguaje con un tower de visión SigLIP2 y un proyector multimodal. La innovación clave no está en el entrenamiento sino en la interfaz de inferencia: en lugar de generar texto token a token, el modelo lee un estado una sola vez y responde sobre él un árbol de preguntas (hasta 16 por pasada), devolviendo objetos de respuesta con probabilidades. Soporta tres tipos de pregunta: `noul` (sí/no), `choice` (una opción entre criterios) y `score` (puntuación sobre una escala de criterios).

FastFlowLM no ha reentrenado el modelo: ha realizado una conversión de pesos para que la NPU XDNA 2 los compute en su formato nativo bfp16. Las capas lineales del LM provienen del fichero Q4_K_M del GGUF oficial (revisión bb1e436e), las capas que ese fichero mantiene en mayor precisión se toman del Q8_0 y el embedding se conserva en bf16. El contrato de inferencia (prompts, ids de token, árbol de preguntas, read-out y objetos de respuesta) sigue el runtime upstream, de modo que los resultados son comparables con el modelo original en FP32. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Clasificación zero-shot mediante preguntas nombradas sobre un estado de texto.
- Respuesta a preguntas de tipo sí/no (`noul`), elección única (`choice`) y puntuación (`score`).
- Procesamiento de imágenes en PNG, JPEG y WebP: cada imagen se escala a un máximo de 1 MP y se divide en hasta 10 tiles de 512 x 512 más una miniatura.
- Respuesta en una sola pasada sin generación de tokens, con probabilidades asociadas a cada respuesta.
- Manejo de estados largos de hasta 32.768 tokens de entrada.
- Hasta 16 preguntas por pasada; conjuntos mayores requieren varias pasadas.
- Determinismo por petición: la misma petición produce las mismas probabilidades con independencia del lote.
- No soporta vídeo ni audio; las peticiones de audio se rechazan con HTTP 422.
- No es un modelo de chat ni de generación libre de texto.

## Casos de uso

- Enrutamiento de tickets de soporte: se envía el texto del ticket como estado y una pregunta `choice` con criterios como facturación, envío o técnico; el modelo devuelve la probabilidad por equipo en una sola pasada de unos 120 ms, lo que permite clasificar en tiempo real sin un LLM generativo.
- Moderación y triaje de urgencia: una pregunta `score` con criterios como calmado, molesto o enfadado permite priorizar colas de atención al cliente según la probabilidad de enfado del texto.
- Verificación de condiciones en formularios: preguntas `noul` sobre un estado documental (por ejemplo, si el cliente solicita un reembolso) permiten extraer señales booleanas con su probabilidad asociada para alimentar reglas de negocio.
- Inspección visual de documentos o productos: con una imagen en el campo `media` y preguntas `choice` o `noul`, el modelo clasifica fotos de 640 x 480 en unos 350 ms, adecuado para control de calidad o verificación de entregas.
- Filtrado previo a un LLM generativo: usar D1-3B-NPU2 como primera etapa para decidir si una consulta requiere un modelo mayor, reduciendo coste y latencia en pipelines híbridos; FastFlowLM permite servir un modelo de chat junto al de decisión en el mismo proceso.
- Extracción de señales en analítica de opiniones: preguntas `score` sobre reseñas largas (hasta 32.768 tokens) para obtener distribuciones de sentimiento o intención sin generación de texto.
- Automatización en portátiles y mini-PC con Ryzen AI: al ejecutarse en la NPU XDNA 2 con 4,5 GB de memoria residente, permite clasificación multimodal local sin GPU dedicada ni conexión a la nube.

## Benchmarks y rendimiento

Precisión frente al modelo upstream en FP32 sobre 160 peticiones y 462 respuestas:

| Respuestas | Misma respuesta principal (sin empates) | Respuestas confiadas invertidas |
|---|---:|---:|
| Solo texto (351) | 98,8% | 0,4% |
| Con imágenes (111) | 99,1% | 0% |
| Todas (462) | 98,9% | 0,3% |

La diferencia media de probabilidad respecto a la referencia es de aproximadamente 0,02. Como comparación, los pesos Q4_K_M del GGUF de d1-3B ejecutados en FP32 coinciden en el 97,1% de las respuestas.

Latencias medidas en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, XDNA 2), Ubuntu 24.04, XRT y FastFlowLM 1.0.17:

| Petición | Tokens de entrada | Latencia mediana |
|---|---:|---:|
| 1 pregunta | 57 | 121 ms |
| 1 pregunta | 107 | 123 ms |
| 4 preguntas | 238 | 128 ms |
| 5 preguntas | 1.138 | 339 ms |
| 5 preguntas | 2.038 | 472 ms |
| 16 preguntas | 2.751 | 711 ms |
| 5 preguntas | 5.738 | 1,66 s |
| 5 preguntas | 11.138 | 3,94 s |
| 1 pregunta | 30.027 | 20,3 s |
| Imagen 640 x 480, 3 preguntas | 321 | 358 ms |
| Imagen 800 x 600, 5 preguntas | 372 | 351 ms |
| Imagen 640 x 480, 20 preguntas | 744 | 557 ms |
| Imagen 1920 x 1080, 3 preguntas | 854 | 730 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo no está orientado a generación.

## Requisitos de hardware

- NPU AMD XDNA 2 (Ryzen AI); el paquete está diseñado específicamente para esta unidad y no para GPU o CPU genéricas.
- Memoria residente del servidor: 4,5 GB tras la carga y hasta 6,5 GB bajo carga (imágenes y peticiones largas de 4 clientes).
- Hardware de referencia de las mediciones: AMD Ryzen AI MAX+ PRO 395 (Strix Halo) con Ubuntu 24.04 y XRT.
- Software: FastFlowLM 1.0.17 o superior; arranque con `flm serve --decision d1:3b`, opcionalmente junto a un modelo de chat (`flm serve qwen3:0.6b --decision d1:3b`).
- API HTTP local en el puerto 52625 con los endpoints `/v1/systemone` y `/v1/decisions` (alias).
- No se dispone de datos de latencia o throughput para otras NPU o configuraciones distintas de la de referencia.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI; el formato de pesos es propio de FastFlowLM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D1-3B-NPU2 (FastFlowLM) | 3B | 32.768 tokens | Decisión multimodal en NPU AMD | LFM Open License v1.0 | Hugging Face, requiere FastFlowLM |
| LiquidAI/d1-3B (upstream) | 3B | 32.768 tokens | Decisión multimodal en FP32/GPU | LFM Open License v1.0 | Hugging Face |
| LiquidAI/d1-3B-GGUF | 3B | 32.768 tokens | Decisión multimodal cuantizada para CPU/GPU | LFM Open License v1.0 | Hugging Face |

No se dispone de información sobre otros modelos de decisión comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; solo responde preguntas estructuradas sobre un estado.
- No soporta vídeo ni audio; las peticiones de audio se rechazan con HTTP 422.
- Dependencia total de la NPU AMD XDNA 2 y del runtime FastFlowLM; no se puede ejecutar en GPU NVIDIA, CPU genérica ni con otras herramientas de inferencia.
- La precisión frente al modelo en FP32 no es perfecta: un 1,1% de respuestas principales difieren y un 0,3% de respuestas confiadas se invierten.
- Las latencias publicadas corresponden a un único hardware de referencia; en NPU de gama inferior o con mayor carga pueden degradarse sustancialmente.
- El procesamiento de imágenes escala a 1 MP y divide en hasta 10 tiles, lo que puede perder detalle en imágenes de alta resolución.
- La licencia LFM Open License v1.0 permite uso comercial solo a organizaciones por debajo del umbral de ingresos indicado en el texto de la licencia; es necesario leerla antes de desplegar.
- El runtime FastFlowLM tiene licencia propia, independiente de la del modelo.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación específicas de este paquete.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/D1-3B-NPU2
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- GGUF oficial del modelo base: https://huggingface.co/LiquidAI/d1-3B-GGUF
- Repositorio de FastFlowLM: https://github.com/ROCm/FastFlowLM
- Guía de peticiones (bash, PowerShell, Python): https://fastflowlm.com/docs/models/d1/
- Resultados de latencia y precisión: https://fastflowlm.com/docs/benchmarks/d1_results/
