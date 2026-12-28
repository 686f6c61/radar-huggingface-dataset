# enver/rootformer-native-1.45b-bpe-free

## Resumen
Rootformer-Native-1.45B es un modelo de lenguaje de 1.450 millones de parámetros para árabe clásico desarrollado por el usuario enver, publicado en Hugging Face bajo licencia Apache 2.0. Su rasgo principal es que elimina por completo la tokenización BPE: en su lugar utiliza un flujo de eventos morfémicos sin pérdida (Codec v2.2) que representa radicales de la raíz (C1..Ck), patrones morfológicos (wazn), prefijos y sufijos, y bytes de escape. El modelo se construye sobre un backbone de tipo Qwen3 de 28 capas y está orientado a morfología árabe clásica (sarf), validación y generación de texto.

El repositorio incluye dos checkpoints auditados (v7b, por defecto, y v8a, checkpoint de investigación con módulos de sarf e i'lal) junto con ihalah_scholar, un motor determinista de verificación de citas coránicas (6.236 aleyas) y de turath clásico (70 obras sunníes, 322.076 párrafos, 10.024 raíces de diccionarios clásicos).

Es relevante como caso de estudio de una alternativa radical a la tokenización subword para lenguas morfológicamente ricas, y porque su escala pequeña (1,45B) permite inspección experimental y ablaciones reproducibles, aunque con limitaciones explícitas de alucinación factual y de rendimiento en serving.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (28 capas), flujo de eventos morfémicos sin BPE (Codec v2.2) |
| Parametros totales | ~1.450 millones (1.45B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos bf16 safetensors publicados) |
| Idiomas soportados | Árabe (clásico, MSA y variantes dialectales evaluadas en splits: test_msa, test_w4, test_p0) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); repositorio de 5,8 GB |
| Checkpoints incluidos | 2: v7b (principal) y v8a (investigación) |
| Pipeline | text-generation |
| Librería | custom (PyTorch) |

## Arquitectura y entrenamiento
El modelo reemplaza la tokenización BPE por un códec morfémico estructurado y sin pérdida (Codec v2.2) que descompone el árabe en eventos: radicales de la raíz, patrón morfológico (wazn), prefijos/sufijos y bytes de escape. Sobre ese flujo se entrena un backbone transformer de tipo Qwen3 con 28 capas. El checkpoint v8a añade seis módulos de gramática clásica (sarf/i'lal) que suman 123.230 parámetros (+0,0085 % del total) mediante un warm-start de 3.500 pasos desde v7b.

La matriz de compatibilidad W_compat [20, 24] de v8a aprendió de forma automática la morfofonología de raíces débiles del árabe clásico (por ejemplo, penalizaciones en combinaciones is_ajwaf_y × ya_before_L = -0,287 e is_salim × weak_elision = -0,277). El entrenamiento se evaluó con ablaciones pre-registradas y análisis de doble disociación. No hay información disponible en la model card sobre número total de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO.

## Capacidades
- Generación de texto en árabe clásico y árabe estándar moderno (MSA).
- Modelado morfémico basado en raíces (sarf), sin tokenización subword.
- Aprendizaje de reglas de i'lal y morfofonología de raíces débiles (en v8a).
- Verificación determinista de citas coránicas y de turath clásico mediante el motor incluido ihalah_scholar (6.236 aleyas, 70 obras sunníes, 10.024 raíces).
- Soporte de grounding con referencias (isnad / ihalah / tawaqquf).
- Tool calling y function calling: no disponible en la documentación.
- Modo de razonamiento (thinking) : no disponible.
- Capacidades multimodales o de audio: no disponibles.
- Multilingüismo: solo árabe.

## Casos de uso
- Determinación de raíces y patrones morfológicos: el modelo puede analizar palabras árabes descomponiéndolas en radicales C1..Ck y su wazn porque está entrenado sobre el códec morfémico sin pérdida.
- Verificación de citas coránicas: integrando el motor ihalah_scholar, se pueden comprobar automáticamente referencias a aleyas y detectar citas fabricadas generadas por el propio modelo (la propia model card documenta un caso real de alucinaciones en el prompt cls_5).
- Investigación lingüística sobre árabe clásico: la matriz W_compat y las ablaciones publicadas permiten estudiar cómo emergen reglas de i'lal de forma espontánea en un LM de 1,45B.
- Generación asistida de texto clásico con verificación de fuentes: útil como borrador para textos con apoyo en turath, siempre que las citas se validen con ihalah_scholar.
- Análisis morfológico en pipelines de PLN árabe: como componente de normalización, análisis de raíces o feature extraction para sistemas downstream.
- Prototipado y validación de la arquitectura bpe-free: el modelo sirve para medir el impacto de la tokenización subword en lenguas ricas en morfología, con penalización por bits/byte (BPB) publicada en seis splits.

## Benchmarks y rendimiento
Se han publicado resultados de bits por byte (BPB, menor es mejor) en seis splits congelados, con bootstrap emparejado B = 4.000:

| Split congelado | v7b BPB | v8a BPB | Delta (v8a - v7b) | p-valor |
|---|---:|---:|---:|---:|
| val_mix | 0,8911 | 0,8888 | -0,00231 | 0,00025 |
| test_big | 0,9879 | 0,9852 | -0,00252 | 0,00025 |
| test_p0 | 0,9896 | 0,9897 | +0,00010 | 0,814 (nulo) |
| test_w4 | 1,0190 | 1,0168 | -0,00202 | 0,00025 |
| test_msa | 0,8415 | 0,8404 | -0,00150 | 0,00025 |
| test_long512 | 0,9115 | 0,9087 | -0,00287 | 0,00025 |

Resultados adicionales: en morfología con raíces no vistas (B4b, 120 raíces en cuarentena, fuga nula), la entropía cruzada mejora de 5,8375 a 5,8147 (B4b orig) y de 5,8774 a 5,8328 (B4b exp). Las sondas diagnósticas pasan de 48,24 % a 49,90 % en b4a_big; nahw48 con 40/48; sk05 con 17/18.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- El checkpoint bf16 de 1,45B ocupa aproximadamente 2,9 GB de pesos (el repositorio completo con dos checkpoints pesa 5,8 GB), por lo que cabe en GPU de consumo con 8 GB de VRAM en adelante (por ejemplo, RTX 3060 Ti, RTX 4070, RTX 4090).
- Rendimiento documentado en RTX A5000 (decodificación eager en PyTorch): 225,7-258,2 B/s, es decir, 26,7-31,6 eventos morfémicos por segundo.
- No es compatible out-of-the-box con vLLM, ya que utiliza eventos morfémicos estructurados en lugar de IDs de tokens BPE.
- Decodificación eager con PyTorch; no se documentan soportes para llama.cpp, Ollama o TGI.
- Aceleración en H100/A100 no evaluada en la información disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Rootformer-Native-1.45B (enver) | 1,45B | No disponible | Apache 2.0 | Sin BPE, árabe clásico, motor de verificación incluido |
| enver/rootformer-v17.12-muhaqqiq-musaddiq | 27B (según card) | No disponible | No disponible | Modelo hermano de mayor escala, compatible con vLLM |
| enver/rootformer-omni-v25-arabic-code-27b | 27B (según card) | No disponible | No disponible | Modelo hermano enfocado a árabe y código |
| Modelos árabes pequeños con BPE | ~1-3B | Variable | Variable | No disponibles en la información proporcionada |

La model card únicamente referencia los modelos hermanos de 27B del mismo autor como alternativas de mayor potencia y sirving con vLLM; no se proporcionan comparativas con otros modelos de terceros.

## Limitaciones y advertencias
- Alucinación factual y de citas coránicas: la propia card documenta que v8a fabricó dos citas falsas de [البقرة: 286]; nunca debe usarse sin verificación para citas religiosas o factuales.
- v8a no tiene control sin v8 en la misma infraestructura y no alcanzó los umbrales de promoción fijados, por lo que v7b sigue siendo el checkpoint por defecto.
- No compatible con vLLM de forma nativa; el rendimiento de serving es bajo (26,7-31,6 eventos/s en RTX A5000).
- Restricción de idioma: solo árabe; el soporte multilingüe no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las advertencias de verificación incluidas en la card.
- Defecto conocido: en v8.0 la columna 6 de W_compat (is_quad) duplica has_L2, pendiente de corrección en v8.0b.
- No se documentan sesgos específicos más allá de las advertencias generales de LM paramétricos de 1,45B.
- Cuantizaciones no publicadas; la disponibilidad de formatos GGUF no está confirmada.

## Enlaces
- Hugging Face: https://huggingface.co/enver/rootformer-native-1.45b-bpe-free
- Dataset de ablaciones: https://huggingface.co/datasets/enver/rootformer-native-ablation-benchmarks
- Modelo hermano 27B muhaqqiq-musaddiq: https://huggingface.co/enver/rootformer-v17.12-muhaqqiq-musaddiq
- Modelo hermano 27B omni-arabic-code: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b
