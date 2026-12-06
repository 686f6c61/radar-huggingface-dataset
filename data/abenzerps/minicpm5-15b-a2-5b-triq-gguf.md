# abenzerps/MiniCPM5-15B-A2.5B-TRIQ-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB, con 15.000 millones de parámetros totales y 2.500 millones activos por token, distribuidos en 160 expertos con enrutamiento top-16. Emplea una arquitectura transformer con atención de contexto largo que alcanza hasta 512.000 tokens, lo que lo sitúa en la categoría de modelos de razonamiento con ventanas de contexto extensas.

La ficha que nos ocupa es una cuantización GGUF de precisión mixta denominada TRIQ, publicada por el usuario abenzerps para su uso con llama.cpp. El interés de esta versión radica en que comprime el modelo base (30,03 GB en BF16) hasta 6,94 GB con una recuperación del 95,2% del rendimiento del modelo original en benchmarks de razonamiento (AIME 2025 y GPQA-Diamond), lo que permite ejecutarlo en GPU de consumo con 10-12 GB de VRAM. Incluye además compatibilidad con el drafter DSpark para decodificación especulativa.

El modelo está orientado a tareas de razonamiento complejo, matemáticas, código y conversación, con soporte de modo de pensamiento (etiquetas think) y tool calling. Su licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (160 expertos, top-16) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.5B por token |
| Longitud de contexto | Hasta 512K tokens |
| Tipos de cuantizacion | TRIQ IQ3_XXS (3,10 bpw, 5,82 GB), TRIQ IQ3_M (3,70 bpw, 6,94 GB); referencia OpenBMB Q4_K_M (4,86 bpw, 9,12 GB) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos dispersa con 160 expertos y enrutamiento top-16, lo que activa 2,5B de los 15B parámetros por token. Esta configuración busca un equilibrio entre capacidad total y coste computacional de inferencia. La ventana de contexto llega a 512K tokens. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO para el modelo base.

La cuantización TRIQ introduce varias innovaciones técnicas sobre la cuantización estándar: asignación de precisión por tensor guiada por sensibilidad (con 0% de tensores en 2 bits en la variante IQ3_M), compensación de error asimétrica por capas (GPTAQ), y destilación extremo a extremo conjunta de logits (KLD) y estados ocultos de 5 taps para preservar la fidelidad del razonamiento y la aceptación del drafter DSpark. Las normas y routers se mantienen en F32, las K/V de atención en F16, y las 5 capas attn_output del tap DSpark (blk.1, 7, 13, 19, 25) en Q8_0.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 512K tokens.
- Razonamiento complejo en matemáticas y ciencia, con modo de pensamiento activable mediante etiquetas think.
- Generación de código y resolución de problemas de programación.
- Soporte de tool calling y function calling a través de la plantilla Jinja de llama.cpp (--jinja).
- Compatibilidad con decodificación especulativa mediante el drafter DSpark (862 MB), con una tasa de aceptación de 3,86 tokens por paso en AIME 2025 y 3,01 en GPQA-Diamond.
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de agentes y razonamiento multi-paso gracias a la ventana de contexto extendida.

## Casos de uso

- Razonamiento matemático y científico en producción: el modelo puede resolver problemas de competición (AIME, GPQA) con un 84,82% de rendimiento global respecto a BF16 en la variante IQ3_M, adecuado para asistentes de investigación que necesitan ejecutarse en hardware limitado.
- Generación de código en pipelines de CI/CD: con tool calling y 512K de contexto, puede analizar repositorios completos y sugerir parches integrables en flujos automatizados.
- Atención al cliente automatizada: la ventana de 512K tokens permite gestionar conversaciones multi-turno con historial extenso y documentación de referencia sin truncamiento.
- Agentes autónomos multi-paso: el modo de pensamiento y el soporte de function calling permiten encadenar herramientas externas en tareas de planificación y ejecución.
- Análisis de documentos largos en inglés o chino: resumen y extracción de información de contratos, informes o artículos que superan los 100K tokens.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante IQ3_M (6,94 GB) cabe en GPU de 10-12 GB de VRAM o Mac de 16 GB, habilitando inferencia local de un modelo de razonamiento de 15B.
- Prototipado e investigación en entornos con presupuesto de memoria reducido: la variante IQ3_XXS (5,82 GB) permite ejecutar el modelo en 8 GB de VRAM junto con el drafter y la caché KV.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con llama.cpp, DSpark BF16, Flash Attention activada, contexto f16, temperatura 1.0, top_p 0.95, top_k 0, min_p 0.0 y max_tokens 40960.

| Modelo | bpw | Tamano | AIME 2025 (@4) | GPQA-Diamond (@1) | Global | vs BF16 |
|---|---|---|---|---|---|---|
| BF16 (referencia) | 16,00 | 30,03 GB | 90,83% (109/120) | 87,37% (173/198) | 89,10% | 100,0% |
| IQ3_M (recomendado) | 3,70 | 6,94 GB | 88,33% (106/120) | 81,31% (161/198) | 84,82% | 95,2% |
| IQ3_XXS | 3,10 | 5,82 GB | 80,83% (97/120) | 76,77% (152/198) | 78,80% | 88,4% |

Fidelidad por dominio (KLD y Same Top Token frente a BF16):

| Modelo | Tamano | WikiText-2 KLD (Top-1) | Math/Code KLD (Top-1) | Chat/Prose KLD (Top-1) |
|---|---|---|---|---|
| OpenBMB Q4_K_M (ref) | 9,12 GB | 0,0449 (89,84%) | 0,0224 (94,15%) | 0,0336 (91,84%) |
| IQ3_M | 6,94 GB | 0,0973 (85,81%) | 0,0267 (94,06%) | 0,0730 (88,46%) |
| IQ3_XXS | 5,82 GB | 0,2141 (79,67%) | 0,0547 (91,37%) | 0,1606 (83,66%) |

Aceptación DSpark (tokens aceptados medios por paso, τ, sobre 318 ejecuciones):

| Modelo | AIME 2025 τ | GPQA-Diamond τ | vs BF16 |
|---|---|---|---|
| BF16 (ref) | 3,864 | 3,025 | 100,0% |
| IQ3_M | 3,860 | 3,014 | 99,8% |
| IQ3_XXS | 3,867 | 3,009 | 99,8% |

## Requisitos de hardware

- VRAM estimada: IQ3_XXS requiere unos 5,82 GB solo para pesos; IQ3_M unos 6,94 GB. Con drafter DSpark (862 MB) y caché KV en f16, IQ3_XXS cabe en 8 GB de VRAM y IQ3_M en 10-12 GB.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090, A100 y H100 para despliegues de mayor concurrencia; el modelo también funciona en Mac con 12-16 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4080 y superiores con la variante IQ3_M; IQ3_XXS en GPU de 8 GB.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio y cualquier cliente compatible con GGUF y plantilla Jinja.
- Latencia y throughput: no disponibles de forma explícita; la model card menciona que la decodificación especulativa con DSpark mantiene una aceptación del 99,8% respecto a BF16, lo que sugiere aceleración significativa sin pérdida de calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B TRIQ IQ3_M | 15B | 2,5B | 512K | Apache 2.0 | GGUF | 6,94 GB, 95,2% de BF16 en razonamiento |
| MiniCPM5-15B-A2.5B Q4_K_M (OpenBMB) | 15B | 2,5B | 512K | Apache 2.0 | GGUF | 9,12 GB, referencia oficial, mayor fidelidad KLD |
| MiniCPM5-15B-A2.5B BF16 | 15B | 2,5B | 512K | Apache 2.0 | safetensors/GGUF | 30,03 GB, máximo rendimiento, requiere hardware de gama alta |

No se dispone en la información proporcionada de comparativas con modelos de otros fabricantes de la misma categoría (por ejemplo, otros MoE de 15B con contexto largo); por tanto, la comparación se limita a las variantes del propio modelo base.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; no hay soporte declarado para castellano ni otros idiomas, lo que limita su uso en entornos hispanohablantes sin evaluación previa.
- Riesgo de alucinación: inherente a los modelos de lenguaje; el modo de razonamiento puede mitigarlo parcialmente pero no lo elimina.
- Sesgos: no se documentan sesgos específicos en la información disponible; el dataset de entrenamiento del modelo base no está detallado.
- Cuantización agresiva: IQ3_XXS pierde un 11,6% de rendimiento global frente a BF16 y su KLD en WikiText-2 se degrada notablemente (0,2141 frente a 0,0449 de Q4_K_M); no recomendado para tareas que requieran máxima fidelidad.
- La variante IQ3_M, aunque recomendada, sigue por debajo de Q4_K_M en fidelidad KLD global (0,0657 frente a 0,0336), por lo que en producción crítica conviene evaluar Q4_K_M si la VRAM lo permite.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican cláusulas adicionales.
- Dependencia de llama.cpp: requiere una versión reciente que soporte plantilla Jinja, modo de razonamiento y decodificación especulativa DSpark; versiones antiguas pueden no funcionar correctamente.
- El repositorio tiene 0 descargas y solo 4 likes en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abenzerps/MiniCPM5-15B-A2.5B-TRIQ-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF oficial del modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Drafter DSpark GGUF: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
