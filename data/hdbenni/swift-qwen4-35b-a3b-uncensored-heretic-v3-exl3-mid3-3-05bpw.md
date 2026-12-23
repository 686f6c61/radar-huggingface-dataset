# hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Mid3-3.05bpw

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Mid3-3.05bpw es una cuantizacion EXL3-v5 de 3,05 bits por peso (bpw) del modelo Swift-Qwen4 v3 ("Crystal-Think"), un fine-tuning post-entrenamiento sin censura construido sobre Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos. Lo publica el usuario hdbenni en Hugging Face y deriva de OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic.

El modelo resuelve dos problemas concretos: la verbosidad excesiva en razonamiento (las etiquetas think consumen decenas de miles de tokens en sesiones multi-turno) y la tendencia a rechazos y sermoneria en modelos alineados. Segun la model card, la variante v3 reduce los tokens de razonamiento un 70,9 % en 18 turnos acumulados de ingenieria (de 120.912 a 35.218 tokens) y mejora la claridad en aleman e ingles de 64,7 a 82,5 puntos sobre un conjunto de 48 prompts.

La relevancia de esta variante concreta es de despliegue: con 24,54 GB de pesos cuantizados a 3,05 bpw, cabe en GPUs de 16-24 GB de VRAM (RTX 4080/5080, RX 7900 XT/XTX) dejando espacio para una cache KV de 128K-256K tokens, algo inviable con el modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con decodificacion especulativa MTP |
| Parametros totales | 35B (etiqueta del modelo); 8.262.928.880 parametros de pesos en metadatos del Hub |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 65.536 tokens configurados en el ejemplo de arranque; la familia EXL3 declara soporte de 128K-256K con cache KV, hasta 360K en la variante de 1,80 bpw |
| Tipos de cuantizacion | EXL3-v5 en 3,05 bpw (Mid3); familia completa: 4,08 bpw, 2,05 bpw y 1,80 bpw |
| Idiomas soportados | Ingles, aleman y japones (tags: en, de, ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (EXL3-v5) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35B de parametros totales y 3B activos por token, lo que permite throughput alto con calidad de modelo grande. Sobre esa base, OS-Software aplico un post-entrenamiento "Heretic" orientado a eliminar rechazos y sermoneria, y hdbenni anadio la capa "Crystal-Think" v3, descrita como un post-entrenamiento en dos zonas ("two-zone") que comprime el razonamiento y mejora la claridad de salida. La model card reporta 0/100 rechazos Heretic tras el ajuste.

La cuantizacion EXL3-v5 a 3,05 bpw es una cuantizacion de pesos de bajo bit que reduce el modelo a 24,54 GB. El despliegue se hace con el runtime `nefon-serve`, que soporta cache KV `kvarn-k4v2` y decodificacion especulativa MTP con 3 tokens de borrador (`--mtp 3`), con una media de aceptacion especulativa de 2,24 tokens. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de ingenieria en ingles, aleman y japones.
- Razonamiento con modo de pensamiento ("thinking") comprimido: la v3 reduce los tokens think un 70,9 % en sesiones multi-turno de 16K respecto al Qwen4 original.
- Generacion de codigo: la model card reporta 89,5 % de MBPP-3 en la variante Super4 en hardware local, y 91,8 % en el modelo original BF16.
- Matematicas: MATH-500 en torno al 86-87 % y MGSM-DE en torno al 88,8-89,6 %.
- Multi-turno acumulativo de ingenieria (sesiones de 6 turnos con contexto creciente de 10K a 180K tokens).
- Salida sin censura: 0/100 rechazos Heretic en el conjunto de evaluacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no se detalla explicitamente, aunque el modo thinking y las sesiones multi-turno lo sugieren.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistencia de ingenieria multi-turno en local: con 65K de contexto configurado y cache KV de 128K-256K, el modelo mantiene sesiones largas de diseno de API, SQL y resumenes tecnicos sin agotar la ventana, como demuestran las sesiones `mt_de_payments` y `mt_en_queue` de la model card.
- Generacion de codigo en produccion con GPU de consumo: a 3,05 bpw cabe en una RTX 4080 o RX 7900 XTX y produce codigo Python con un 89,5 % en MBPP-3, adecuado para autocompletado y revision en pipelines de CI/CD.
- Redaccion tecnica bilingue aleman/ingles: la suite de claridad reporta 85,99 en aleman y 78,91 en ingles, con retencion de terminos tecnicos del 88,9 %, util para documentacion y ADR en equipos europeos.
- Razonamiento matematico de nivel escolar y universitario: MGSM-DE del 89,6 % y MATH-500 del 86 %, suficiente para tutoria y resolucion de problemas paso a paso, aunque no para olimpiadas con busqueda profunda.
- Despliegue en entornos con restricciones de censura: el ajuste Heretic con 0/100 rechazos permite usarlo en investigacion de seguridad, red teaming o generacion de contenido sensible sin filtros de rechazo.
- Inferencia de alto throughput en servidor modesto: 235,6 tokens por segundo con MTP-3 en una RX 7900 XTX lo hace viable para servicios de chat con varios usuarios concurrentes.
- Evaluacion comparativa de tecnicas de compresion de razonamiento: la familia EXL3 en cuatro niveles de bpw permite medir el impacto de la cuantizacion en calidad sobre el mismo modelo base.

## Benchmarks y rendimiento

Datos de la model card (evaluacion propia del autor; la fila Super4 corresponde a otra cuantizacion de la misma familia, no a este repo Mid3):

| Benchmark | Qwen4-35B-A3B BF16 | Swift v3 BF16 | Swift v3 EXL3 Super4 (7900 XTX) |
|---|---:|---:|---:|
| Precision global (n=1.413) | 86,41 % | 88,46 % | 89,53 % |
| Tokens think medios | 308,4 | 168,3 (-45 %) | 139,6 (-55 %) |
| Tokens totales medios | 517,9 | 247,4 (-52 %) | 221,8 (-57 %) |
| MATH-500 | 83,2 % | 86,0 % | 87,4 % |
| MBPP-3 | 91,8 % | 89,5 % | 91,8 % |
| MGSM-DE | 86,3 % | 89,6 % | 88,8 % |
| Rechazos Heretic | 13/100 | 0/100 | 0/100 |

Claridad DE+EN (n=48 prompts): 64,72 en el Qwen4 original frente a 82,45 en Swift v3 BF16 y 88,39 en Super4 local. Retencion de terminos tecnicos: 66,7 % frente a 88,9 % y 95,8 %. AIME 24+25 a 16K: 83,3 % en Base frente a 61,7 % en v3 (el autor reconoce esta perdida como contrapartida de la compresion agresiva de razonamiento).

No hay datos de benchmarks especificos para la variante Mid3 de 3,05 bpw en la informacion disponible; los resultados de Super4 (4,08 bpw) son la referencia mas cercana.

## Requisitos de hardware

- VRAM estimada: 24,54 GB de pesos; con cache KV de 128K-256K el autor la orienta a GPUs de 16-24 GB.
- GPUs recomendadas: RTX 4080/5080, RX 7900 XT/XTX para esta variante Mid3; RTX 3090/4090 para Super4 (31,44 GB); RTX 4070 Super/Ti o 3060 12 GB para la variante de 2,05 bpw (17,80 GB); 12 GB para la de 1,80 bpw (16,72 GB).
- Cabe en GPU de consumo: si, en la gama alta de 16-24 GB; las variantes de 2,05 y 1,80 bpw bajan a 12-16 GB.
- Opciones de despliegue: `nefon-serve` con `--kv-cache kvarn-k4v2` y `--mtp 3` es el runtime documentado. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no estan confirmados para EXL3-v5 en la informacion disponible.
- Latencia y throughput: 235,6 tokens por segundo con MTP-3 y aceptacion especulativa media de 2,24 en una RX 7900 XTX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (n=1.413) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Swift-Qwen4 v3 EXL3 Mid3 (este) | 35B MoE / 3B activos, 3,05 bpw | 65K configurable, hasta 128K-256K con KV | no disponible para Mid3; 89,53 % en Super4 | Apache 2.0 | Hugging Face, repo de 24,6 GB |
| Swift-Qwen4 v3 EXL3 Super4 | 35B MoE / 3B activos, 4,08 bpw | 128K-256K | 89,53 % | Apache 2.0 | Hugging Face, 31,44 GB |
| Swift-Qwen4 v3 EXL3 2,05 bpw | 35B MoE / 3B activos, 2,05 bpw | 256K | no disponible | Apache 2.0 | Hugging Face, 17,80 GB |
| Qwen4-35B-A3B original BF16 | 35B MoE / 3B activos | no disponible | 86,41 % | no disponible | modelo base referenciado |

No se dispone de comparativas con modelos de otras familias (Llama, DeepSeek, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de rendimiento en matematicas de olimpiada: AIME 24+25 a 16K cae de 83,3 % (Base) a 61,7 % (v3) por la compresion agresiva del razonamiento.
- Los benchmarks son autoinformados por el autor de la model card, con evaluacion propia y sin validacion independiente; la comparativa Super4 no corresponde a este repo Mid3.
- Cuantizacion a 3,05 bpw: la degradacion respecto a BF16 no esta medida para esta variante concreta en la informacion disponible.
- Modelo "uncensored" con ajuste Heretic: puede generar contenido sensible sin filtros; requiere politicas de uso y moderacion propia en produccion.
- Idiomas limitados a ingles, aleman y japones; el espanol no figura entre los idiomas declarados.
- Dependencia del runtime `nefon-serve` con cache KV `kvarn-k4v2` y MTP: no esta confirmado el soporte en vLLM, llama.cpp u Ollama.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B, no disponible en la informacion proporcionada.
- Fecha de creacion del repo (2026-12-19) y 177 descargas: modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Mid3-3.05bpw
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Variante Super4 (4,08 bpw): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Super4-4.08bpw
- Variante 2,05 bpw (256K): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-2.05bpw
- Variante 1,80 bpw (360K): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-1.80bpw
