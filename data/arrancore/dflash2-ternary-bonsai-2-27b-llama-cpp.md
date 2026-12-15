# ARRANCORE/DFlash2-Ternary-Bonsai-2-27B-llama.cpp

## Resumen

DFlash2-Ternary-Bonsai-2-27B-llama.cpp es un modelo borrador (draft model) para decodificación especulativa, publicado por el usuario ARRANCORE, que permite acelerar la inferencia del modelo objetivo Ternary Bonsai 2 27B de Prism ML sobre llama.cpp sin necesidad de parchear el motor. El borrador se basa en el backbone Qwen3.8-27B-DFlash2 de Inco AI (1,9B parámetros) y ha sido adaptado para convivir con la representación "Hadamard-latent" del modelo objetivo, que rota la tabla de embeddings y pliega los pesos que leen el flujo residual.

El problema que resuelve es concreto: un borrador DFlash2 estándar no tiene tabla de embeddings ni cabeza de salida propias y las toma prestadas del objetivo, por lo que sobre un objetivo Hadamard-latent recibe filas rotadas y una cabeza plegada, lo que provoca una tasa de aceptación de exactamente 0 (0 de 4.772 tokens borrador en 2 celdas de 598 rondas) y degrada la decodificación a 36,3/36,1 t/s frente a 60,5 t/s del objetivo sin borrador. La solución consiste en incluir en la tarjeta del modelo dos tensores opcionales en la base primal (`token_embd.weight` y `output.weight`), de modo que llama.cpp los use en lugar de tomarlos prestados.

La relevancia actual radica en que la corrección vive en la propia tarjeta GGUF y no en el motor: el modelo carga y genera borradores en llama.cpp estándar (probado en b12345 y b13304) y en builds derivados como el de Unsloth (`b12966-mix-034de92`), todos ellos verificados en una RTX 4070 Ti SUPER de 16 GB. El repositorio ocupa 5,0 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash2 draft model (decodificación especulativa) con backbone Qwen3.8-27B-DFlash2 de Inco AI |
| Parámetros totales | 1,9B (backbone del borrador); el objetivo Ternary Bonsai 2 27B tiene 27B |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Borrador en Q4_K_M; tabla de embeddings Q2_K y cabeza Q6_K en la variante recomendada (DV98304) |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`; lista de idiomas no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa de tipo DFlash2, no un modelo generativo autónomo. Su cuerpo es el backbone Qwen3.8-27B-DFlash2 de Inco AI con 1,9B parámetros, copiado byte a byte de la versión Q4_K_M original, al que se han añadido dos tensores opcionales en la base primal: `token_embd.weight` (cuantizado en Q2_K) y `output.weight` (Q6_K), desplegados a partir de las tablas del objetivo Ternary Bonsai 2 27B. Al ser tensores opcionales de la arquitectura DFlash, llama.cpp los emplea en lugar de tomarlos prestados del objetivo, lo que restaura la aceptación de tokens.

La innovación técnica clave es el tratamiento de la representación Hadamard-latent del objetivo. El GGUF del objetivo declara `prism.hadamard.version = 1`, incluye `token_embd.weight` en `inverse_weight_names` y `output.weight` en `weight_names` (tamaño de bloque 1024), lo que significa que un borrador que toma prestadas ambas tablas ve filas rotadas y una cabeza plegada. La tarjeta documenta tres casos según el encabezado del GGUF objetivo: el primero requiere ambas tablas primales, el segundo (versión 2 con `tied_output = true`) requiere una tabla de embeddings y una cabeza propias, y el tercero (solo pesos de bloque plegados) no necesita adaptación. No se dispone de información sobre el dataset de entrenamiento ni sobre el proceso de alineación del borrador.

## Capacidades

- Generación de tokens borrador para decodificación especulativa sobre Ternary Bonsai 2 27B en llama.cpp.
- Compatible con llama.cpp estándar (b12345, b13304) y con builds derivados como el de Unsloth (`b12966-mix-034de92`), sin necesidad de parches en el motor.
- Preserva las salidas del modelo objetivo al usar las tablas primales correctas.
- Soporte multilingüe heredado del backbone (etiqueta `multilingual`).
- Dos variantes de tarjeta que difieren en la cuantización de la tabla de embeddings y en el tamaño del vocabulario del borrador.
- No es un modelo conversacional autónomo: no genera respuestas finales por sí mismo, sino candidatos que el objetivo verifica.

## Casos de uso

- Aceleración de inferencia en producción con llama.cpp: usar el borrador junto al objetivo Ternary Bonsai 2 27B para aumentar el throughput de decodificación (el objetivo sin borrador rinde 60,5 t/s en la RTX 4070 Ti SUPER de referencia) sin modificar el motor ni recompilar builds.
- Despliegue en GPUs de consumo: la variante recomendada cabe en una GPU de 16 GB junto con el objetivo, lo que permite servir el modelo en equipos como la RTX 4070 Ti SUPER con decodificación especulativa activa.
- Integración en pipelines existentes de llama.cpp: al no requerir parches, el borrador se puede añadir a despliegues ya operativos en b12345, b13304 o builds de Unsloth sin cambios de infraestructura.
- Evaluación de decodificación especulativa sobre objetivos cuantizados en ternario: sirve como referencia para medir tasas de aceptación y latencia en modelos Hadamard-latent.
- Servicio multilingüe de generación de texto: el soporte multilingüe del backbone permite usar el borrador en aplicaciones con varios idiomas, siempre que el objetivo también los soporte.
- Investigación sobre representaciones Hadamard-latent: la tarjeta documenta cómo detectar en el encabezado GGUF si un objetivo requiere tablas primales, lo que facilita reproducir el análisis en otros modelos de la familia Bonsai.

## Benchmarks y rendimiento

Los datos de rendimiento disponibles en la información proporcionada se refieren a la tasa de aceptación y al throughput en una RTX 4070 Ti SUPER de 16 GB:

| Configuración | Aceptación | tau | Throughput de decodificación |
|---|---|---|---|
| Objetivo sin borrador | no aplica | no aplica | 60,5 t/s |
| Borrador sin adaptar (tablas prestadas) | 0 de 4.772 tokens (0 %) | 1,00 | 36,3 / 36,1 t/s |
| Borrador adaptado (tablas primales en la tarjeta) | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 5,0 GB y la tarjeta indica que el borrador cabe en una GPU de 16 GB junto con el objetivo.
- GPU recomendadas: RTX 4070 Ti SUPER de 16 GB (verificada por el autor en las tres builds probadas); no se especifican otras GPU.
- Cabe en GPU de consumo: sí, al menos en GPUs de 16 GB como la RTX 4070 Ti SUPER.
- Opciones de despliegue: llama.cpp estándar (b12345, b13304) y builds derivados (Unsloth `b12966-mix-034de92`); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 60,5 t/s para el objetivo sin borrador; 36,3/36,1 t/s con el borrador sin adaptar (degradación por rondas de borrador inútiles). No se proporciona el throughput con el borrador adaptado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2-Ternary-Bonsai-2-27B-llama.cpp (este) | 1,9B (borrador) | no disponible | Aceptación restaurada con tablas primales; throughput adaptado no disponible | Apache 2.0 | Hugging Face (ARRANCORE) |
| DFlash2 draft sin adaptar (Qwen3.8-27B-DFlash2) | 1,9B | no disponible | Aceptación 0 % sobre objetivo Hadamard-latent; 36,3/36,1 t/s | no disponible | Hugging Face (Inco AI) |
| Tarjetas DFlash2 para Bonsai 2.5 | no disponible | no disponible | No aplicables: las tablas de Bonsai 2 y Bonsai 2.5 tienen SHA-256 distinto | no disponible | Hugging Face |

No se dispone de información sobre otros borradores comparables para objetivos ternarios en llama.cpp.

## Limitaciones y advertencias

- El modelo es un borrador de decodificación especulativa: no debe usarse como modelo generativo autónomo, ya que no tiene tabla de embeddings ni cabeza de salida propias más allá de las tablas primales añadidas.
- Las tarjetas de este repositorio no son intercambiables con las del repositorio de Bonsai 2.5: las tablas de Bonsai 2 y Bonsai 2.5 tienen SHA-256 distinto.
- Solo es aplicable a objetivos cuyo encabezado GGUF declare `prism.hadamard.version = 1` con `token_embd.weight` en `inverse_weight_names` y `output.weight` en `weight_names`; para objetivos con versión 2 y `tied_output = true` se necesita una variante distinta, y para objetivos con solo pesos de bloque plegados no se necesita adaptación.
- No se han publicado datos de tasa de aceptación ni de throughput con el borrador adaptado, por lo que la mejora real de rendimiento no está cuantificada en la información disponible.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de idioma específicas del borrador.
- La licencia Apache 2.0 permite uso comercial, pero el modelo objetivo (Ternary Bonsai 2 27B) tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Ternary-Bonsai-2-27B-llama.cpp
- Modelo objetivo (Ternary Bonsai 2 27B): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Código de build y mediciones en GitHub: https://github.com/vmfu/DFlash2-Ternary-Bonsai-2-27B-llama.cpp
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación de GGUF: https://huggingface.co/docs/hub/gguf
- Inco AI (backbone Qwen3.8-27B-DFlash2): https://huggingface.co/incoai
- Prism ML: https://huggingface.co/prism-ml
