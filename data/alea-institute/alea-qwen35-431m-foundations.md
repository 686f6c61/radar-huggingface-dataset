# alea-institute/alea-qwen35-431m-foundations

## Resumen

ALEA Qwen 3.5 431M Foundations es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por alea-institute, entrenado desde cero como modelo base experimental de investigación. Con 430.965.344 parámetros totales, ocho capas, anchura de 1.280 y 16 expertos enrutados por capa (dos seleccionados por token más una rama compartida), supone una propuesta compacta de arquitectura MoE para explorar el escalado eficiente en modelos de menos de 500 millones de parámetros.

El checkpoint corresponde a la actualización 120.000 de un plan de entrenamiento local denominado ALEA Foundations, tras consumir 18.662.482.171 tokens de datos. Se trata de un modelo base sin entrenamiento conversacional, por lo que no está pensado para uso directo en producción sino como punto de partida para investigación, fine-tuning o experimentación con arquitecturas MoE de bajo coste computacional.

La relevancia actual del modelo reside en su carácter experimental y en la documentación explícita de su proceso de entrenamiento (manifiestos con hashes SHA-256, tokenizador propio SW64K, embeddings no atados), lo que facilita la reproducibilidad en entornos de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con rama compartida |
| Parámetros totales | 430.965.344 |
| Parámetros activos | 2 de 16 expertos enrutados por token, más rama compartida (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 2.048 posiciones durante entrenamiento (longitud máxima en inferencia no disponible) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Transformer de tipo Mixture of Experts con ocho capas, dimensión de modelo de 1.280, 16 expertos enrutados por capa y una rama compartida. Por cada token se activan dos expertos enrutados. El tokenizador es ALEA SW64K con embeddings no atados (untied embeddings), y el token de inicio tiene ID 0. Se entrenó con secuencias de 2.048 posiciones y 80 secuencias por actualización, usando AdamW con una tasa de aprendizaje máxima de 0,0003.

El entrenamiento alcanzó la actualización 120.000 tras procesar 18.662.482.171 tokens. La model card documenta los hashes SHA-256 del manifiesto de entrenamiento (`a1ae87ce26e9ae9fc475efa3a2039e0d3081881dec3bb0c38d4a8359d9c8f6b4`) y de la cinta de visitas (`b2be30a5445a2ffec5933c5ff571d45e51c1a910f0d467a5caad875aa2f1a398`), y advierte de que el plan de entrenamiento local corregido puede diferir del conjunto de datos público por defecto. No se menciona el uso de RLHF, DPO ni datos de instrucciones.

## Capacidades

- Generación de texto autoregresiva como modelo base de lenguaje.
- Razonamiento y modelado de lenguaje general, limitado por el estado incompleto del entrenamiento.
- No dispone de entrenamiento conversacional ni de instrucciones, por lo que no soporta diálogo nativo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles (idiomas no especificados).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- Se recomienda limitar explícitamente la longitud generada, ya que no se entrenó token de fin en los límites de registro.

## Casos de uso

- Investigación en arquitecturas MoE de pequeño tamaño: el modelo sirve como punto de partida para estudiar el enrutamiento de expertos, la proporción de parámetros activos y el escalado en modelos por debajo de 500 millones de parámetros, con una configuración reproducible documentada mediante hashes.
- Fine-tuning supervisado para tareas específicas de dominio: al ser un modelo base sin instrucciones, puede adaptarse mediante SFT a tareas concretas de clasificación, extracción o generación estructurada con un coste de entrenamiento reducido.
- Experimentación con tokenizadores propios: el uso del tokenizador ALEA SW64K permite estudiar el impacto de un vocabulario de 64.000 tokens y embeddings no atados en el rendimiento de modelos pequeños.
- Benchmarking de eficiencia de inferencia MoE: con 430 millones de parámetros totales y activación dispersa (dos de 16 expertos), es útil para medir latencia y throughput en hardware consumer comparando implementaciones de decodificación.
- Educación y docencia en IA: la documentación detallada del proceso de entrenamiento (actualizaciones, tokens, optimizador, tamaño de lote) lo convierte en un caso práctico para explicar el entrenamiento de modelos de lenguaje desde cero.
- Evaluación de estrategias de cuantización: el checkpoint en safetensors puede servir para probar técnicas de cuantización en arquitecturas MoE y medir su impacto en la calidad de generación, aunque no se publican cuantizaciones oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 430.965.344 parámetros, en precisión de 16 bits se requieren aproximadamente 0,86 GB solo para pesos; en FP32, unos 1,72 GB. A ello hay que sumar el estado del KV cache para secuencias de hasta 2.048 posiciones, que depende del número de cabezas de atención (no disponible).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre puede alojar el modelo en FP16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para inferencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más de VRAM.
- Opciones de despliegue: transformers (versión 5.27.1 recomendada por el autor) con el tokenizador del checkpoint; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ALEA Qwen 3.5 431M Foundations | 430.965.344 (MoE, 2/16 expertos activos) | 2.048 (entrenamiento) | no disponible | Hugging Face (transformers) |
| Qwen 3 0.6B | ~600 millones | no disponible en esta ficha | no disponible | Hugging Face |
| SmolLM2 360M | ~360 millones | no disponible en esta ficha | no disponible | Hugging Face |

La comparativa se ofrece a título orientativo por categoría de tamaño; no se dispone de datos de rendimiento de ALEA Qwen 3.5 431M Foundations que permitan una comparación cuantitativa con estos modelos.

## Limitaciones y advertencias

- Modelo base incompleto: el autor advierte explícitamente de que se esperan salidas incorrectas o repetitivas.
- Sin entrenamiento conversacional: no debe usarse como asistente sin fine-tuning previo.
- Sin token de fin entrenado en los límites de registro: es obligatorio limitar la longitud generada de forma explícita.
- Sesgos conocidos: no disponibles; al ser un modelo experimental sin evaluación publicada, no hay análisis de sesgos.
- Riesgo de alucinación: elevado por su condición de modelo base sin alineación ni evaluación.
- Limitaciones de contexto: el entrenamiento se realizó con 2.048 posiciones; no se garantiza un comportamiento correcto más allá de esa longitud.
- Idiomas soportados: no disponibles; no hay información sobre cobertura multilingüe.
- Licencia: no disponible, por lo que no puede asumirse permiso de uso comercial.
- Versión de transformers: el autor recomienda la versión 5.27.1; otras versiones pueden presentar incompatibilidades.
- Reproducibilidad: el plan de entrenamiento local corregido puede diferir del conjunto de datos público por defecto, según la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/alea-institute/alea-qwen35-431m-foundations
- No se han encontrado en la búsqueda web enlaces adicionales relevantes al modelo (los resultados obtenidos corresponden a entidades homónimas sin relación: aleaoffice.com, mathalea.fr y aleaonline.com).
