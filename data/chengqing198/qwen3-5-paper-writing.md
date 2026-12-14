# chengqing198/Qwen3.5-paper-writing

## Resumen

Qwen3.5-paper-writing es un ajuste fino del modelo base Qwen/Qwen3.5-35B-A3B-Base, desarrollado por Chenchen Wang (chengqing198) y publicado en Hugging Face. El modelo está especializado en escritura académica y prosa literaria de alta legibilidad en inglés y chino, con un enfoque explícito en evitar los patrones artificiales típicos de los modelos entrenados con SFT sintético. Su propuesta técnica central es el post-entrenamiento directo desde el checkpoint base preentrenado, sin pasar por una fase de SFT con instrucciones sintéticas, usando dos etapas: un ajuste fino supervisado con proyección en el espacio nulo de las fronteras de frase (NS-HSFT) y un RL verificable multi-dominio (MDV-GRPO).

El modelo hereda la arquitectura del base: un transformer híbrido MoE de 40 capas que combina GatedDeltaNet con un Sparse-MoE de 256 expertos, con 35B parámetros totales y 3B activos por token. La especialización se aplica sobre las proyecciones lineales de las capas 16 a 39 (150 proyecciones adaptadas), mediante una matriz ortogonal U8 que protege la prosodia de los límites de frase en inglés (`.!?`) y chino (`。！？`).

Es relevante ahora porque aborda un problema concreto y medible: la "degeneración" estilística que produce el SFT sintético masivo, que aplana el vocabulario y genera marcadores reconocibles por detectores de IA. El autor reporta métricas de detección de IA muy bajas (probabilidad de documento IA de 0.0147 en inglés) y una tasa del 87.0% de prosa china limpia sin artefactos en una prueba ciega de 200 ensayos, lo que lo convierte en una opción atípica para generación de contenido largo con cadencia humana.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (GatedDeltaNet + Sparse-MoE de 256 expertos, 40 capas) |
| Parámetros totales | 35B (según nombre del modelo base; recuento no verificado) |
| Parámetros activos | 3B (según nombre del modelo base; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 shards completos y adaptadores PEFT r=32) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base Qwen3.5-35B-A3B-Base, un transformer híbrido de 40 capas que combina capas GatedDeltaNet con un Sparse-MoE de 256 expertos y 3B parámetros activos. Sobre esa base, el autor aplica dos etapas de post-entrenamiento que actúan únicamente sobre las 150 proyecciones lineales de las capas 16 a 39.

La primera etapa, NS-HSFT (Bilingual Period-Boundary Null-Space Human-Expository SFT), entrena con un corpus humano bilingüe: prosa académica inglesa anterior a 2022, prosa académica de revistas chinas anteriores a 2020 y obras literarias chinas modernas de autores como Yu Dafu, Zhu Ziqing, Lao She, Xiao Hong, Lu Xun, Qu Qiubai, Zhou Zuoren, Xu Zhimo, Xu Dishan y Xia Mianzun, con un límite por autor para preservar la diversidad estilística. Se añade un peso de 1.6× a la etiqueta de terminación de secuencia. La innovación clave es la matriz ortogonal U8 (en inglés y chino) que proyecta las actualizaciones de pesos al espacio nulo de las fronteras de frase, con fuga de espacio nulo inferior a 10⁻⁸ y error de redondeo BF16 relativo inferior a 0.006.

La segunda etapa, MDV-GRPO (Multi-Domain Verifiable Discourse GRPO), congela el slot "hum" durante el RL y actualiza solo el slot "cap" ortogonal a U8, evitando que la optimización de recompensa aplane el vocabulario humano auténtico. El repositorio incluye tres formatos de pesos matemáticamente verificados: shards BF16 completos fusionados en la raíz, un adaptador PEFT LoRA r=32 (43.92 MiB) y un tercer formato que la model card no detalla por completo en el fragmento disponible.

## Capacidades

- Generación de texto largo en inglés y chino con cadencia de prosa humana y baja detección por clasificadores de IA.
- Escritura académica: artículos, secciones de métodos, discusión y prosa expositiva en ambos idiomas.
- Prosa literaria en chino: ensayo, narrativa y estilo ensayístico de autores modernos.
- Razonamiento matemático preservado tras el RL (GSM8K-50 reportado en 90.0%).
- Generación de código preservada (HumanEval-40 reportado en 87.5%).
- Capacidad multimodal de entrada imagen-texto heredada del base (tag image-text-to-text), aunque la especialización se centra en texto.
- Soporte bilingüe nativo inglés-chino con subespacios de prosodia separados por idioma.
- No se documenta soporte explícito de tool calling ni de modo de razonamiento extendido en la información disponible.

## Casos de uso

- Redacción de artículos científicos: el modelo genera secciones expositivas con estructura de prosa continua, adecuado para borradores de introducción, trabajos relacionados y discusión en inglés o chino, gracias a su entrenamiento sobre prosa académica humana previa a 2022.
- Revisión estilística de manuscritos: reescribir párrafos para reducir marcadores de IA y mejorar la legibilidad, aprovechando la proyección en el espacio nulo de fronteras de frase que preserva la prosodia natural.
- Generación de contenido editorial en chino: ensayos, columnas y artículos de divulgación con cadencia humana, respaldado por la tasa del 87.0% de prosa limpia sin artefactos en la prueba ciega de 200 ensayos.
- Localización de contenido académico inglés-chino: adaptar textos manteniendo registro y estilo en ambos idiomas, con subespacios de prosodia independientes para cada lengua.
- Creación de material docente y apuntes: redacción de explicaciones largas y coherentes en contexto académico, con menor riesgo de listas y bucles repetitivos (No-List 100.0%, No-Loop 87.0% en chino).
- Investigación sobre detección de IA: servir como modelo de referencia para estudiar la separabilidad entre prosa humana y generada, dado que el autor publica métricas de detectores (HoloCadence-1D v3.0) y un banco de pruebas reproducible.
- Generación de código y matemáticas en pipelines que requieran un modelo bilingüe con capacidades generales preservadas (HumanEval-40 87.5%, GSM8K-50 90.0%), aunque no es su especialidad principal.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Media de 7 benchmarks en inglés | 76.19% → 77.01% | Ganancia neta frente al base |
| IFEval | +13.00 pp | Frente al base |
| GSM8K-50 | 90.0% | Preservado tras MDV-GRPO |
| HumanEval-40 | 87.5% | Preservado tras MDV-GRPO |
| HoloCadence-1D v3.0 (inglés), prob. doc IA | 0.0147 | Menor es mejor |
| HoloCadence-1D v3.0 (chino), prob. doc IA | 0.5844 | Menor es mejor |
| Tasa de prosa china limpia sin artefactos | 87.0% | 200 ensayos, 20 temas × 10 semillas |
| No-List (chino) | 100.0% | Sin listas no solicitadas |
| No-Loop (chino) | 87.0% | Sin bucles repetitivos |
| Consistencia de ritmo humano a nivel de frase (chino) | 65.69% | 1 - Flag5%, frente a 63.54% en v1.0 |
| Veredicto humano de documento (chino) | 55.0% | Clasificado como humano |
| Clichés IA en mandarín | 0.48 por 1k caracteres CJK | Frente a 0.53 en v1.0 |
| Aceleración de inferencia (inglés) | 1.89× | Frente al base |

No se han publicado resultados de benchmarks estándar adicionales (MMLU, etc.) en la información disponible más allá de los recogidos en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repo pesa 79.7 GB, coherente con pesos BF16 de un modelo de 35B; la inferencia en BF16 requiere del orden de 70 GB o más de VRAM, y en cuantización de 4 bits podría reducirse notablemente, aunque el autor no publica cifras.
- GPU recomendadas: para BF16, GPU de clase数据中心 como A100 80GB, H100 80GB o múltiples GPU. No se documentan pruebas en consumer GPU.
- Cabe en consumer GPU: no confirmado. Un modelo de 35B en 4 bits podría caber en GPUs de 24 GB, pero no hay datos del autor que lo verifiquen.
- Opciones de despliegue: transformers (AutoModelForCausalLM), vLLM, SGLang (según la model card), y PEFT para cargar el adaptador LoRA r=32 sobre el base.
- Latencia y throughput: el autor reporta una aceleración de inferencia de 1.89× frente al base en inglés, sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-paper-writing (este) | 35B totales / 3B activos | no disponible | Escritura académica y literaria EN+ZH, baja detección IA | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-35B-A3B-Base | 35B totales / 3B activos | no disponible | Modelo base generalista | Apache 2.0 (según base) | Hugging Face |
| Qwen4-paper-writing (companion) | no disponible | no disponible | Escritura académica, versión companion | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de escritura académica en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte de otros idiomas.
- Longitud de contexto no especificada; no se recomienda asumir ventanas largas sin verificación.
- Riesgo de alucinación inherente a un modelo de 35B; el entrenamiento estilístico no elimina la generación de contenido factual incorrecto.
- La especialización se aplica sobre capas 16-39; el resto del modelo conserva el comportamiento del base, incluidos sus sesgos.
- El corpus de entrenamiento incluye autores chinos fallecidos y prosa previa a 2022; pueden persistir sesgos estilísticos y de contenido de esas fuentes.
- Las métricas de detección de IA (HoloCadence, Doc AI Prob) son del propio autor y no han sido validadas de forma independiente.
- El recuento de parámetros (35B/3B) procede del nombre del modelo base y no está verificado; no debe usarse para inferir VRAM.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3.5-35B-A3B-Base.
- Uso previsto para escritura; no se documentan garantías de tool calling ni de razonamiento agéntico multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/chengqing198/Qwen3.5-paper-writing
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Repositorio GitHub: https://github.com/chengqing198-lang/Qwen3.5-paper-writing
- Modelo companion: https://huggingface.co/chengqing198/Qwen4-paper-writing
- ORCID del autor: 0009-0005-4884-3861
