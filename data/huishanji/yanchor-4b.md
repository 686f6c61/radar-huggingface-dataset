# HuishanJi/YANchor-4B

## Resumen

YANchor-4B es un modelo de lenguaje de 4.578.061.568 parametros publicado por el usuario HuishanJi en Hugging Face el 7 de octubre de 2026 y actualizado el 27 de diciembre de 2026. La model card lo presenta como la primera release abierta de la familia EdgeRock de Rock Matrix, orientada a razonamiento con memoria fija: el texto describre un modelo capaz de entender texto e imagenes y generar texto para razonamiento, codigo y flujos de agentes.

El punto diferencial declarado por el autor es que la memoria de atencion no crece con la longitud de la peticion. Segun la model card, el historial persistente se mantiene en 72 MiB de KV de atencion por secuencia y 97,76 MiB de historial total en el runtime por lotes, lo que a 256K de contexto se traduce, siempre segun el autor, en un KV de atencion en BF16 un 99,1% mas pequeno que el de Qwen3.5-4B. El modelo declara contexto largo, soporte multimodal imagen-texto a texto y pesos abiertos con licencia propia.

Es relevante ahora porque propone una alternativa de estado acotado frente a la atencion completa en modelos de 4B: el autor reporta un 82,9% de media pass@1 en AIME 2024-2026 y una aceleracion de 6,42x frente a Qwen3.5-4B en throughput de salida extremo a extremo con 32K de entrada y 32K de salida. La ficha siguiente recoge solo los datos disponibles en la informacion proporcionada; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida recurrent-local-atencion con Rock Memory Anchors (RMA); datos detallados no disponibles |
| Parametros totales | 4.578.061.568 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K citado en las comparativas de memoria; longitud maxima nominal no disponible |
| Tipos de cuantizacion | no disponible (las mediciones publicadas usan BF16 y FP16) |
| Idiomas soportados | en, zh segun metadatos de la model card; la etiqueta de la ficha incluye tambien ar |
| Licencia | edgerock-model-license-1.0 (etiqueta "other", con marca commercial-use) |
| Formato de pesos | safetensors; repositorio de 18,6 GB |

## Arquitectura y entrenamiento

La model card describe un modelo de estado acotado con tres componentes: un estado recurrente que resume el contexto, atencion local para la informacion reciente y Rock Memory Anchors (RMA) que preservan detalles lejanos seleccionados. El autor menciona actualizaciones GDN en FP32 y almacenamiento del estado GDN en FP32 con tamano de lote 1 y en FP16 para lotes mayores. Segun la descripcion, la pila de atencion mantiene una capacidad fija a medida que crece la peticion, lo que deja mas memoria de GPU para peticiones concurrentes. No se publican en la informacion disponible el numero de capas, la dimension oculta, el detalle exacto de las cabezas de atencion ni la composicion completa de RMA.

No se proporcionan datos sobre corpus de entrenamiento, numero de tokens, mezcla de idiomas, ni si hubo RLHF, DPO u otras etapas de alineamiento. La model card indica que el modelo entiende imagenes, aunque el pipeline declarado en el Hub es text-generation y los tags incluyen image-text-to-text; la vision se excluye de la descarga recomendada en el quick start. El modelo requiere codigo personalizado (custom_code) y un fork de transformers 5.7.0.dev0 distribuido como wheel en el repositorio.

## Capacidades

- Generacion de texto en ingles y chino, con etiqueta adicional de arabe en los metadatos del Hub.
- Razonamiento complejo en dominios matematicos, segun los resultados AIME 2024-2026 reportados por el autor.
- Generacion de codigo y resolucion de problemas de programacion, citados como proposito del modelo en la model card.
- Flujos de agentes, incluyendo razonamiento multipaso; el autor lo situa como caso de uso junto a la vision y el razonamiento.
- Comprension de imagenes a texto: la model card reporta 84,9% de precision media a nivel de respuesta en seis benchmarks visuales y un 95,3% de retencion media frente a Qwen3.5-4B.
- Razonamiento sobre contexto largo con memoria fija: el KV de atencion por secuencia se mantiene en 72 MiB y el historial persistente total en 97,76 MiB en el runtime por lotes.
- Soporte de tool calling y function calling: no disponible, no se menciona en la informacion proporcionada.
- Modo de pensamiento explicito con etiquetas think: no disponible, no se menciona en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multipartida largas con un KV de atencion constante de 72 MiB por secuencia, lo que permite servir mas sesiones concurrentes en la misma GPU sin que la memoria crezca con el historial.
- Asistentes de programacion en produccion: el modelo declara capacidad de codigo y razonamiento, y se puede integrar en pipelines de revision o generacion de codigo; no se confirma soporte de tool calling, asi que la integracion directa con herramientas externas requiere validacion previa.
- Resolucion de problemas matematicos y analisis cuantitativo: los resultados AIME 2024-2026 reportados (82,9% de media pass@1) lo sitúan como opcion para pipelines de refuerzo matematico interno, siempre que se acepte la licencia edgerock.
- Analisis de documentos extensos con imagenes: con contexto anunciado hasta 256K y comprension visual, es adecuado para extraer y razonar sobre tablas, figuras o documentos escaneados sin que la memoria de atencion escale con la longitud.
- Inferencia de baja latencia para agentes autónomos: el autor reporta 233,7 tokens/s de decodificacion en una Hopper de 80 GB con 128K de entrada y 128K de salida, orientado a agentes que generan respuestas largas en tiempo real.
- Despliegue en entornos con memoria acotada o concurrencia alta: al mantener el historial persistente en 97,76 MiB por secuencia, encaja en escenarios de inferencia con muchos usuarios concurrentes sobre un mismo nodo GPU.
- Analisis multimodal para idiomas chinos: con soporte declarado de chino en texto e imagen, sirve para aplicaciones de lectura de documentos chinos con salida verificable.

## Benchmarks y rendimiento

Resultados publicados en la model card y en los metadatos de la informacion proporcionada:

| Benchmark | Resultado | Comparativa reportada |
|---|---|---|
| Media AIME 2024-2026 (pass@1) | 82,9% | RWKV-7 G1j, mejor baseline de estado acotado evaluado (clase 14B): 18,8% |
| Precision visual media (6 benchmarks) | 84,9% | Retencion del 95,3% frente a Qwen3.5-4B |
| KV de atencion a 256K en BF16 | 72 MiB por secuencia | 99,1% menor que Qwen3.5-4B |
| Historial persistente total | 97,76 MiB por secuencia | Incluye matrices recurrentes en FP16 y estado auxiliar |
| Decodificacion, Hopper 80 GB, batch 1, 128K entrada / 128K salida | 233,7 tokens/s | Dato del autor |
| Throughput de salida extremo a extremo, 32K entrada / 32K salida | 6,42x respecto a Qwen3.5-4B | Cada modelo con su mejor tamano de lote medido |

Las mediciones usan pesos y KV en BF16 con decodificacion autoregresiva ordinaria y actualizaciones GDN en FP32. El throughput cuenta solo tokens de salida; el tiempo extremo a extremo incluye el prefill. No se proporcionan en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una estimacion oficial. Con 4.578.061.568 parametros, en BF16 los pesos ocupan aproximadamente 9,2 GB (sin contar buffers ni codigo de atencion); en FP16 serian aproximadamente los mismos. La cuantizacion no esta documentada.
- GPU recomendadas segun el autor: una Hopper de 80 GB (H100/H200) para los datos de 233,7 tokens/s con 128K de entrada y 128K de salida.
- Consumo en GPU de consumo: cabe en GPU de 16 GB o superiores si los pesos en BF16 caben en VRAM junto con el runtime; no se confirma en la informacion disponible.
- Opciones de despliegue: el repositorio incluye un script run.py con subcomandos (ejemplo demo) y requiere un fork de transformers 5.7.0.dev0 y codigo personalizado. No se documentan vLLM, llama.cpp, Ollama ni TGI; con codigo personalizado, la integracion en esos motores no esta garantizada.
- Latencia y throughput estimados: 233,7 tokens/s de decodificacion en una Hopper de 80 GB, batch 1, con 128K de entrada y 128K de salida. A 32K/32K el modelo rinde 6,42 veces el throughput extremo a extremo de Qwen3.5-4B. No se publican latencias a primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco arquitectonico | Resultado clave reportado | Licencia |
|---|---|---|---|---|---|
| YANchor-4B / EdgeRock-4B | 4.578.061.568 | Hasta 256K citado | Recurrencia + atencion local + RMA | AIME 2024-2026: 82,9% media pass@1 | edgerock-model-license-1.0 |
| Qwen3.5-4B | no disponible | 256K citado en la comparativa | no disponible | Referencia de memoria y throughput en la model card | no disponible |
| RWKV-7 G1j (clase 14B) | no disponible (14B) | no disponible | Recurrencia pura de estado acotado | AIME: 18,8% media pass@1 | no disponible |

## Limitaciones y advertencias

- Requiere codigo personalizado y una version especifica de transformers (5.7.0.dev0), lo que complica la integracion en motores de serving estandar y en entornos gestionados.
- La licencia edgerock-model-license-1.0 es una licencia propia distinta de las licencias estandar; aunque los metadatos incluyen la marca commercial-use, hay que revisar el archivo LICENSE antes de un uso comercial.
- La model card recomienda un system prompt especifico; el comportamiento puede degradarse con prompts diferentes y este dato debe validarse en produccion.
- El pipeline declarado en el Hub es text-generation, pese a los tags de image-text-to-text; la vision se excluye de la descarga en el quick start y puede requerir dependencias adicionales.
- No se publican datos de sesgos, tasa de alucinacion ni evaluaciones de seguridad, por lo que hay que asumir riesgo de alucinacion no caracterizado.
- Los idiomas declarados son en y zh, con ar solo en los metadatos del Hub; no hay validacion publica para espanol ni otros idiomas.
- No se confirma soporte de tool calling ni de modo de razonamiento explicito, por lo que no se debe asumir en flujos de agentes que requieran herramientas externas.
- La evidencia de rendimiento proviene del propio autor (model card y whitepaper), sin replicacion independiente publicada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/HuishanJi/YANchor-4B
- Repositorio canonico de la familia EdgeRock: https://huggingface.co/rockmatrix-ai/EdgeRock
- Articulo arXiv referenciado en los metadatos: https://arxiv.org/abs/2610.10118
- Whitepaper de Rock Matrix: https://rockmatrix.ai/documents/rock-matrix-whitepaper-en.pdf
- Repositorio GitHub: https://github.com/rockmatrix-ai/EdgeRock
- ModelScope: https://modelscope.cn/models/rockmatrix/EdgeRock
- Web de Rock Matrix: https://rockmatrix.ai
- Pagina de investigacion: https://rockmatrix.ai/research/#whitepaper
