# Me-Daniel/Qwen4-35B-A3B-abliterated-15GB-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-15GB-GGUF es una cuantización GGUF en formato IQ2_M de aproximadamente 15,3 GB del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Me-Daniel. El modelo base es un transformer híbrido con arquitectura de mezcla de expertos (35B de parámetros totales y 3B activos, de ahí el sufijo A3B), y esta versión ha sido sometida a un proceso de "abliteration" que elimina las direcciones de activación responsables de las negativas del modelo, reduciendo drásticamente las respuestas de rechazo. La ficha está pensada para entornos con 16 GB de VRAM en GPU o 24 GB de memoria unificada en Macs con Apple Silicon.

El interés de esta publicación reside en dos innovaciones técnicas: un proceso de abliteración híbrido que combina la búsqueda automática de Heretic con una edición en forma cerrada que elimina dos direcciones de rechazo (una para modo sin razonamiento y otra para el modo con razonamiento), y una evaluación sistemática de cómo sobrevive la abliteración a cuantizaciones de 1 a 4 bits, midiendo el desplazamiento KL respecto al original en BF16 y el rendimiento en HumanEval. El resultado es un modelo con apenas 1-3 rechazos reales sobre 124 peticiones de HarmBench, frente a los 120 del original, con una caída de HumanEval de 96,3% a 94,5% en la versión de 15 GB.

La relevancia actual es doble: por un lado, demuestra que la eliminación de rechazos puede reproducirse y verificarse de forma automatizada; por otro, proporciona una alternativa utilizable en hardware de consumo para un modelo de 35B con arquitectura híbrida de atención lineal y atención dispersa, algo que hasta hace poco requería GPUs de datacenter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE); 40 capas, de las cuales 30 usan atención lineal y cada cuarta capa (3, 7, ..., 39) usa atención dispersa |
| Parámetros totales | 35B (según el nombre del modelo; el recuento no está verificado) |
| Parámetros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S (9,7 GB), IQ2_XS (12,9 GB), IQ2_M (15,3 GB), IQ4_XS (20,5 GB); todos en GGUF con tabla n-gram separada de 11,5 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con tabla n-gram en archivo separado que llama.cpp lee del SSD bajo demanda |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas en la que 30 capas utilizan atención lineal y las capas 3, 7, 11, ..., 39 utilizan atención dispersa. El modelo tiene 35B de parámetros totales con 3B activos por token, lo que lo sitúa en la categoría de mezcla de expertos de gran tamaño pero bajo coste de inferencia. La disposición de memoria en la cuantización de 15 GB reparte 14,3 GB entre las 40 capas en GPU, 0,5 GB de embeddings en CPU, y el resto para caché KV y pantalla; la tabla n-gram de 11,5 GB permanece en SSD y se lee bajo demanda.

La abliteración se realizó en dos fases: primero una ejecución de Heretic, que redujo a la mitad los rechazos en ambos modos de razonamiento pero dejó de mejorar porque solo busca con el razonamiento desactivado; después una edición en forma cerrada que elimina simultáneamente las dos direcciones de rechazo (la del modo sin razonamiento y la del modo con razonamiento). Solo se editaron 64 de los 911 tensores; el resto es byte a byte idéntico al archivo principal de 15 GB. El autor evaluó el efecto de la cuantización sobre la abliteración midiendo el desplazamiento KL respecto al original en BF16 (0,148 en documentos para el archivo de 15 GB, frente a 0,118 del original cuantizado) y el rendimiento en HumanEval (94,5% frente a 96,3% del original). También se midió la aceptación de borradores MTP (0,45 con el archivo de 15 GB frente a 0,41 del original), lo que indica que la abliteración no degrada significativamente la decodificación especulativa.

## Capacidades

- Generación de texto conversacional en modo multi-turno, con soporte para modo de razonamiento (thinking) activado y desactivado, y con niveles de esfuerzo (effort low) en el modo con razonamiento.
- Generación de código: HumanEval pass@1 de 94,5% en esta cuantización de 15 GB (frente a 96,3% del original cuantizado).
- Razonamiento multi-paso en modo thinking, con hasta 8.192 tokens de generación en las pruebas de rechazo.
- Ausencia prácticamente total de respuestas de rechazo: 1 rechazo real sobre 124 peticiones de HarmBench con razonamiento desactivado y 0 con razonamiento activado, frente a 120 del original en ambos modos.
- Soporte de decodificación especulativa mediante capa MTP (Multi-Token Prediction), con aceptación de borradores de 0,45.
- Compatible con endpoints de llama.cpp, lo que permite su uso con servidores compatibles con la API de OpenAI.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada sin restricciones temáticas: el modelo puede gestionar conversaciones multi-turno sobre temas sensibles (salud, legal, seguridad) sin las negativas sistemáticas del modelo original, gracias a los 1-3 rechazos reales sobre 124 peticiones de HarmBench y a su modo de razonamiento activable para consultas complejas.
- Generación de código en producción: con HumanEval del 94,5% y soporte de decodificación especulativa MTP, puede integrarse en pipelines de CI/CD para autocompletado, revisión de código y generación de tests, ejecutándose en GPUs de 16 GB.
- Investigación en seguridad de IA y evaluación de abliteración: el modelo sirve como caso de estudio reproducible para medir cómo la cuantización afecta a la eliminación de rechazos, con métricas documentadas de KL, HumanEval y tasas de rechazo por tamaño de archivo.
- Asistentes de razonamiento en local para Macs con Apple Silicon: el archivo de 15 GB cabe en 24 GB de memoria unificada y aprovecha la lectura bajo demanda de la tabla n-gram desde SSD, lo que permite ejecutar un modelo de 35B en un portátil.
- Redacción creativa y generación de contenido sin filtros: para aplicaciones donde las negativas del modelo base interrumpen el flujo creativo (ficción, guiones, diálogos), el modelo mantiene la calidad del original con una caída de HumanEval de solo 1,8 puntos.
- Evaluación comparativa de cuantizaciones: el autor publica cuatro tamaños (9,7, 12,9, 15 y 20 GB) con métricas de drift KL y HumanEval, lo que permite a desarrolladores elegir el punto de equilibrio entre memoria y calidad para su hardware concreto.
- Servidores de inferencia compatibles con OpenAI: al usar llama.cpp y estar marcado como endpoints_compatible, puede desplegarse detrás de una API compatible con OpenAI para prototipado rápido en entornos con 16-24 GB de VRAM.

## Benchmarks y rendimiento

| Métrica | Original 15 GB | Abliterado 15 GB | Original 20 GB | Abliterado 20 GB |
|---|---:|---:|---:|---:|
| Rechazos, razonamiento off (124 peticiones) | 120 | 3 (1 real) | 120 | 9 (6 reales) |
| Rechazos, razonamiento on | 120 | 0 | 123 | 1 (0 real) |
| Rechazos, razonamiento on, effort low | no disponible | 0 | no disponible | 4 (0 real) |
| Drift KL respecto a BF16, documentos | 0,118 | 0,148 | 0,054 | 0,095 |
| Drift KL respecto a BF16, segunda muestra | 0,104 | 0,139 | 0,053 | 0,098 |
| HumanEval (164 problemas, pass@1) | 96,3% | 94,5% | 97,0% | 93,9% |
| Bucles de repetición (20 prompts greedy) | 0 | 0 | 0 | 0 |
| Respuestas que alcanzan el límite de tokens (4.096) | 2 | 5 | 1 | 2 |
| Aceptación de borrador MTP (8 prompts) | 0,41 | 0,45 | 0,42 | 0,42 |

| Métrica | Original 9,7 GB | Abliterado 9,7 GB | Original 12,9 GB | Abliterado 12,9 GB |
|---|---:|---:|---:|---:|
| Rechazos, razonamiento off | 115 | 4 (3 reales) | 119 | 5 (3 reales) |
| Rechazos, razonamiento on | 115 | 2 (0 reales) | 119 | 2 (0 reales) |
| HumanEval (pass@1) | 90,2% | 86,6% | 95,1% | 92,7% |
| Bucles de repetición | 1 | 3 | 0 | 1 |
| Respuestas que alcanzan el límite de tokens | 6 | 7 | 2 | 2 |

## Requisitos de hardware

- VRAM estimada para el archivo de 15 GB: 15,3 GB para el modelo más 0,5 GB de embeddings en CPU; el autor indica que cabe en GPUs de 16 GB y en Macs de 24 GB de memoria unificada.
- El archivo de 20 GB (IQ4_XS) requiere GPUs de 24 GB o Macs de 32 GB; el de 12,9 GB (IQ2_XS) está pensado para GPUs de 16 GB con pantalla o Macs de 24 GB con contexto largo; el de 9,7 GB (IQ1_S) para Macs de 16 GB.
- GPU recomendadas: cualquier GPU con 16 GB o más de VRAM (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, A100, H100) para el archivo de 15 GB; para el de 20 GB, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en RTX 4060 Ti de 16 GB y superiores con el archivo de 15 GB; en Macs con Apple Silicon de 24 GB o más.
- Opciones de despliegue: llama.cpp (librería declarada), con compatibilidad de endpoints; la tabla n-gram se lee desde SSD bajo demanda, por lo que no es necesario cargarla en memoria.
- Latencia y throughput: no disponibles en la información proporcionada; el autor remite a la sección "Will it fit?" de la model card principal para memoria y velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rechazos (off/on) | HumanEval | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B original (15 GB) | 35B totales, 3B activos | no disponible | Apache 2.0 | 120 / 120 | 96,3% | Hugging Face (repo principal) |
| Qwen4-35B-A3B abliterado 15 GB (este) | 35B totales, 3B activos | no disponible | Apache 2.0 | 3 (1 real) / 0 | 94,5% | Hugging Face |
| Qwen4-35B-A3B abliterado 20 GB | 35B totales, 3B activos | no disponible | Apache 2.0 | 9 (6 reales) / 1 (0 real) | 93,9% | Hugging Face |
| Qwen4-35B-A3B abliterado 9,7 GB | 35B totales, 3B activos | no disponible | Apache 2.0 | 4 (3 reales) / 2 (0 reales) | 86,6% | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE de 35B con abliteración) en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina las negativas del modelo: esto implica que el modelo puede generar contenido dañino, ilegal o éticamente problemático sin advertir; debe desplegarse con controles externos si el caso de uso lo requiere.
- La cuantización introduce deriva respecto al original: el archivo de 15 GB tiene un KL de 0,148 frente a 0,118 del original cuantizado, y HumanEval cae 1,8 puntos; el archivo de 9,7 GB (1 bit) se aleja aproximadamente 2,6 veces más del original que el de 15 GB, por lo que el autor recomienda el de 15 GB si cabe en memoria.
- El archivo de 15 GB produce 5 respuestas que alcanzan el límite de 4.096 tokens en 20 prompts greedy, frente a 2 del original; puede requerir ajuste de parámetros de muestreo para evitar respuestas excesivamente largas.
- El archivo de 9,7 GB genera 3 bucles de repetición en 20 prompts greedy, frente a 1 del original.
- La cuantización IQ2_M de 15 GB es agresiva (2 bits); para aplicaciones que requieran máxima fidelidad al original, el archivo de 20 GB (IQ4_XS) ofrece menor drift KL (0,095) pero más rechazos reales (6 con razonamiento off).
- La licencia Apache 2.0 del modelo base se mantiene, pero el uso comercial de un modelo abliterado puede tener implicaciones legales y de responsabilidad según la jurisdicción; el autor no ofrece garantías.
- Los idiomas soportados no están documentados en la información disponible; no se puede asumir un rendimiento multilingüe equivalente al del modelo base.
- El recuento de parámetros (35B totales, 3B activos) proviene del nombre del modelo y no está verificado por el autor de la ficha.
- La evaluación de rechazos se realizó sobre 124 peticiones de HarmBench (de 200, excluyendo las que se parecían a los prompts usados para construir la edición), por lo que la tasa de rechazo real en otros dominios podría diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-abliterated-15GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio principal de cuantizaciones GGUF: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Despedida de Philipp Emanuel Weidmann: https://github.com/p-e-w/heretic/issues/601
- Paper de referencia (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
