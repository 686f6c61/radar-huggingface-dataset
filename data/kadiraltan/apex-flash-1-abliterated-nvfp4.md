# kadiraltan/apex-flash-1-abliterated-NVFP4

## Resumen

apex-flash-1-abliterated-NVFP4 es una cuantización GPTQ en formato NVFP4 (W4A4) del modelo cantina-security/apex-flash-1-abliterated, una variante experimental con el mecanismo de rechazo ablacionado (es decir, con la supresión de respuestas restringidas atenuada) del modelo de seguridad de pesos abiertos apex-flash-1, desarrollado por Cantina Security junto con Yeta sobre la base de zai-org/GLM-5.3-Flash. La ficha corresponde al checkpoint cuantizado publicado por el usuario kadiraltan, no al modelo original.

El modelo es un transformer MoE de aproximadamente 321.000 millones de parámetros totales y unos 18.000 millones activos, con 45 capas de decodificación más una capa MTP, atención híbrida que combina atención lineal KDA con MLA dispersa sin RoPE (DSA con indexador lightning) y una torre de visión de 24 bloques que se mantiene en BF16. La cuantización reduce el tamaño en disco de 642,7 GB a 205,1 GB cuantizando únicamente los expertos enrutados de las capas 3 a 44, dejando el resto de componentes en BF16 byte a byte idénticos al original.

Su relevancia es doble: por un lado demuestra que es posible servir un MoE de 321B en dos nodos NVIDIA DGX Spark (GB10) con 121 GiB de memoria unificada cada uno; por otro, es un artefacto de investigación de seguridad que hereda las advertencias del modelo base, pensado para pruebas autorizadas en entornos propios o con permiso explícito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `Glm5NextForConditionalGeneration` (`model_type: glm5_next`), 45 capas decoder + 1 capa MTP; atención híbrida KDA (lineal) + MLA dispersa sin RoPE (DSA con indexador lightning); mHC con `hc_mult = 4`; torre de visión de 24 bloques |
| Parametros totales | 321.323.031.390 (~321B) |
| Parametros activos | ~18B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (GPTQ) en expertos enrutados: pesos y activaciones FP4 E2M1, grupo 16, escalas de bloque FP8 E4M3, escalas globales FP32; resto en BF16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 11 archivos de pesos; repo de 205,1 GB |
| Expertos | 288 expertos enrutados + 1 compartido, top-8, en capas 3–44; capas 0–2 densas |
| Modulos cuantizados | 36.288 módulos lineales (gate/up/down de 288 expertos × 42 capas MoE) |
| Memoria por GPU a TP=2 | 88,44 GiB de pesos |
| Hardware validado | 2× NVIDIA DGX Spark (GB10); ningún otro hardware probado |

## Arquitectura y entrenamiento

La arquitectura no se modifica respecto al modelo base. Se trata de un MoE con 45 capas de decodificación más una capa MTP (la 45), donde las capas 0 a 2 son densas y las capas 3 a 44 son MoE con 288 expertos enrutados y uno compartido, activando top-8. La atención es híbrida: combina atención lineal KDA con MLA dispersa sin RoPE (DSA con un indexador lightning), e incorpora hiperconexiones mHC con `hc_mult = 4`. Incluye una torre de visión de 24 bloques que se conserva en BF16 y que, según el autor, no fue evaluada.

La cuantización se realizó con LLM Compressor 0.15.0 (compressed-tensors 0.20.1, transformers 5.16.1, torch 2.13.0+cu130) mediante un pipeline secuencial capa a capa con todos los pesos descargados a disco y `moe_calibrate_all_experts=True` para que los 288 expertos vieran datos de calibración. Se aplicó GPTQ con `block_size: 128`, `dampening_frac: 0.01` y `actorder: static`. Una optimización clave es el Hessian compartido: `gate_proj` y `up_proj` de un experto leen la misma entrada y por tanto comparten Hessian, lo que ahorra unos 19 GB por capa MoE (12.096 de 12.096 reutilizaciones, sin fallbacks) y permite que un solo Spark de 121 GiB baste. El proceso tardó 19 h 30 min en un DGX Spark con un pico de ~113 GiB.

La calibración usó 384 muestras de hasta 4096 tokens (756.737 tokens, semilla 1234), renderizadas con la plantilla de chat del propio modelo, con un conjunto de validación del mismo tamaño. Los datos se reparten en cubos de seguridad ofensiva (112 muestras, 267.019 tokens, de Trendyol, AlicanKiraz0, CyberNative y preemware) y de uso de herramientas y agentes (96 muestras, 222.675 tokens, de nebius, NousResearch y glaiveai). No se entrenó nada: solo cambió el formato numérico de los expertos enrutados. Se aplicó una corrección posterior a la cuantización para restaurar el efecto de abliteración en los expertos cuantizados, que el redondeo FP4 había deshecho en parte.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante la torre de visión de 24 bloques, aunque el autor no la evaluó.
- Razonamiento y uso de herramientas: el conjunto de calibración incluye trayectorias de agentes SWE y function calling, lo que sugiere soporte de tool calling, si bien no se documenta de forma explícita en la información disponible.
- Capacidad de decodificación especulativa MTP: la capa 45 se conserva en BF16 byte a byte idéntica y se distribuye en `model_mtp.safetensors`.
- Orientación a investigación de seguridad: respuestas sobre vulnerabilidades, pentesting y corrección de código vulnerable.
- Comportamiento con rechazo atenuado de forma amplia, no limitado a tareas de seguridad, según advierte el modelo base.
- No se documentan capacidades de audio ni modo thinking explícito.

## Casos de uso

- Investigación de seguridad autorizada: el modelo está pensado para analizar vulnerabilidades, redactar pruebas de concepto y revisar código en entornos propios o con permiso; su calibración incluye datasets de ciberseguridad ofensiva y de búsqueda y corrección de vulnerabilidades.
- Auditoría de código en pipelines de CI/CD: puede integrarse como revisor automático de parches y detección de patrones inseguros, aprovechando su entrenamiento sobre trayectorias de agentes SWE.
- Asistente de pentesting en laboratorio: útil para generar hipótesis de ataque y explicar hallazgos sobre un entorno controlado, con la advertencia de que su abliteración amplia exige supervisión humana.
- Despliegue en hardware de borde de altas prestaciones: al caber en 2× DGX Spark con 88,44 GiB de pesos por GPU a TP=2, permite servir un MoE de 321B en infraestructura de sobremesa o laboratorio.
- Evaluación comparativa de cuantización: sirve como referencia para medir la pérdida de calidad de NVFP4 W4A4 frente a BF16 en un MoE de gran tamaño, con la salvedad de que el autor no publica métricas de calidad.
- Prototipado de agentes con decodificación especulativa: la capa MTP en BF16 permite experimentar con decodificación especulativa en vLLM sobre el mismo checkpoint.
- Experimentación multilingüe inglés-chino: para aplicaciones de análisis de documentos o conversación en esos dos idiomas, con la limitación de que no cubre castellano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo documenta verificaciones de integridad de la cuantización (72.576 escalas globales finitas y mayores que cero, 147.634 claves de índice presentes, ningún módulo cuantizado fuera de los expertos enrutados) y una comparación bit a bit del Hessian compartido frente a GPTQ estándar en la capa 3 (3.481 de 3.483 tensores idénticos).

## Requisitos de hardware

- VRAM estimada: 88,44 GiB de pesos por GPU con tensor parallelism 2; el autor reporta un pico de ~113 GiB durante la cuantización en un solo nodo.
- GPU recomendadas: 2× NVIDIA DGX Spark (GB10, 121 GiB de memoria unificada cada uno), único hardware probado.
- No cabe en GPU de consumo convencionales (RTX 4090, 24 GB) ni en una sola GPU de 80 GB; requiere al menos dos nodos con memoria unificada o GPUs de 96 GB o más por nodo.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:glm53-flash-arm64-cu130` (vLLM 0.28.1rc1) y el mod NoPE-MLA de kingjones30; el soporte `glm5_next` no está en las versiones estándar de vLLM, por lo que el fragmento automático de "Use this model" no funcionará tal cual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| apex-flash-1-abliterated-NVFP4 (este) | ~321B totales / ~18B activos | no disponible | NVFP4 W4A4 GPTQ, 205,1 GB | MIT | Hugging Face, 0 descargas |
| cantina-security/apex-flash-1-abliterated (base BF16) | ~321B totales / ~18B activos | no disponible | BF16, 642,7 GB | MIT | Hugging Face |
| kadiraltan/apex-flash-1-NVFP4 | ~321B totales / ~18B activos | no disponible | NVFP4 RTN (sin GPTQ), variante no abliterada | MIT | Hugging Face |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | BF16 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración es amplia y no se limita a tareas de seguridad: el modelo puede producir contenido restringido en dominios ajenos a la ciberseguridad, lo que exige salvaguardas externas en producción.
- Uso previsto exclusivamente para investigación de seguridad autorizada en entornos propios o con permiso explícito; el uso ofensivo no autorizado queda fuera de las condiciones del autor.
- Solo se ha probado en 2× DGX Spark (GB10); no hay validación en otras GPUs ni en despliegues estándar de vLLM, ya que `glm5_next` no está en las versiones publicadas.
- Riesgo de alucinación no cuantificado: el autor no publica evaluaciones de calidad tras la cuantización, por lo que se desconoce la degradación frente al BF16.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- La torre de visión se mantiene en BF16 pero no fue evaluada, por lo que su comportamiento tras la cuantización es incierto.
- La corrección posterior a la cuantización restaura parcialmente el efecto de abliteración, pero no hay métricas que confirmen su fidelidad completa.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de un artefacto reciente y sin validación comunitaria.
- Licencia MIT, que permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo abliterado recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kadiraltan/apex-flash-1-abliterated-NVFP4
- Modelo base abliterado: https://huggingface.co/cantina-security/apex-flash-1-abliterated
- Modelo original apex-flash-1: https://huggingface.co/cantina-security/apex-flash-1
- Modelo base GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante NVFP4 no abliterada: https://huggingface.co/kadiraltan/apex-flash-1-NVFP4
- Repositorio del mod NoPE-MLA para 2× DGX Spark: https://github.com/kingjones30/GLM-5.3-Flash-2x-DGX-Spark
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Yeta: https://yeta.ai/
