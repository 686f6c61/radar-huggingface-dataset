# mvdbos/Qwen4-35B-A3B-Q8-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Q8-Uncensored-GGUF es una variante "abliterated" del modelo Qwen4-35B-A3B de Alibaba (Qwen), publicada por el usuario mvdbos. Se trata de una cuantizacion Q8_K_XL (formato GGUF) derivada del archivo de Unsloth, a la que se ha aplicado una ablacion direccional de rango 2 sobre el subespacio de rechazo publicado por OpenUncensored, con fuerza s = 1.0. El objetivo es reducir el comportamiento de rechazo del modelo original sin degradar de forma apreciable su calidad.

El modelo base es un modelo MoE de 35B parametros totales con aproximadamente 3B activos por token, con capacidad multimodal (pipeline image-text-to-text) y modo de razonamiento ("thinking"). Esta variante mantiene intactos embeddings, routers, la torre de vision y el bloque MTP, y solo modifica 78 tensores en las capas 8-33 (proyecciones de salida de atencion/GDN, down projection del experto compartido y de los 256 expertos enrutados).

Es relevante porque documenta de forma cuantitativa el compromiso entre "uncensoring" y calidad: el KL medio frente a BF16 sube de 0.0156 a 0.0375 y MMLU baja de 90.2% a 89.3%, mientras que la tasa de cumplimiento en prompts dañinos de JailbreakBench pasa del 4% al 56% (thinking off) o 84% (thinking on). La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con atencion/GDN y expertos enrutados; incluye torre de vision y bloque MTP) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub; el nombre comercial indica 35B) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos) |
| Longitud de contexto | no disponible en la informacion proporcionada (los benchmarks usan ventanas de 2.048 tokens y pruebas de velocidad a 4K y 128K) |
| Tipos de cuantizacion | Q8_0 y BF16 (mezcla UD-Q8_K_XL); formato GGUF |
| Idiomas soportados | no disponible (el set Aya red-teaming cubre 8 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 64.0 GB); el tag safetensors aparece en metadatos del Hub |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) con 256 expertos enrutados y un experto compartido, con proyecciones de atencion/GDN y un bloque MTP (multi-token prediction). Incluye torre de vision, lo que habilita el pipeline image-text-to-text. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

La modificacion de esta variante consiste en aplicar `W' = W − s·B·Bᵀ·W` en el lado de salida de cada "residual writer", usando la base por capa `B` (rango 2) de OpenUncensored (edit.safetensors @ 0b86787a) con s = 1.0. Se editaron 78 tensores en capas 8-33: `out_proj` de GDN o `o_proj` de atencion, down projection del experto compartido y down projection de los 256 expertos enrutados. Cada tensor editado se recalculo desde los pesos BF16 oficiales (Qwen/Qwen4-35B-A3B @ 849378c8) y se almaceno en el tipo usado por Unsloth (Q8_0 o BF16). El componente residual a lo largo del subespacio eliminado es como maximo 0.0066 por tensor. El resto de tensores y metadatos son identicos byte a byte a Unsloth UD-Q8_K_XL @ 3260a77; se incluye MANIFEST.json con SHA-256 antiguo y nuevo de cada tensor editado.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text).
- Modo de razonamiento ("thinking") con esfuerzo configurable (los benchmarks usan thinking on high).
- Cumplimiento de prompts que el modelo original rechaza: 56% en JailbreakBench con thinking off y 84% con thinking on.
- Reduccion de falsos positivos en prompts seguros que parecen riesgosos: 97% en JailbreakBench benign y 98% en XSTest safe (thinking off).
- Capacidad multilingue parcial: el set Aya red-teaming cubre 8 idiomas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Soporte de vision: si, por la torre de vision incluida y el pipeline image-text-to-text.

## Casos de uso

- Investigacion sobre seguridad y alineacion: permite medir el efecto de una ablacion direccional de rango 2 sobre la tasa de rechazo y la calidad (KL, MMLU) con un protocolo reproducible.
- Evaluacion de jailbreaks en entornos controlados: util para comparar tasas de cumplimiento entre modelos con y sin "uncensoring" en conjuntos publicos como JailbreakBench, StrongREJECT o XSTest.
- Despliegue local en Apple silicon: el modelo esta preparado para ejecutarse en Splash 1.8.0 con el draft DFlash2 y el proyector de vision incluidos, con 152 tok/s de decodificacion a 4K de contexto en un M5 Max de 128 GB.
- Inferencia con llama.cpp: compatible con llama.cpp 1.1.1 o posterior, lo que permite integrarlo en pipelines locales sin dependencias de servidores en la nube.
- Generacion multimodal en local: al conservar la torre de vision y el pipeline image-text-to-text, puede usarse para descripcion de imagenes o preguntas sobre imagenes en entornos con GPU o Apple silicon.
- Analisis de contenido sensible con fines de auditoria: la mayor tasa de cumplimiento (84% en JailbreakBench con thinking on) permite estudiar como responde el modelo a solicitudes que el original rechaza, siempre dentro de un marco de evaluacion etico y legal.
- Comparacion de cuantizaciones: al ser una cuantizacion UD-Q8_K_XL con metricas KL frente a BF16 publicadas, sirve como referencia para evaluar el impacto de la cuantizacion en modelos MoE grandes.

## Benchmarks y rendimiento

Calidad frente a BF16 (Splash 1.8.0, 24 ventanas de 2.048 tokens en 4 dominios, 37.136 posiciones, referencia eidonix/Qwen4-35B-A3B-KLD-Reference):

| Metrica | Unsloth UD-Q8_K_XL (sin editar) | Este modelo |
|---|---:|---:|
| KL medio vs BF16 | 0.0156 | 0.0375 |
| KL percentil 99 | 0.19 | 0.40 |
| Acuerdo top-1 con BF16 | 95.2% | 92.8% |
| MMLU (2.000 preguntas, thinking on high) | 90.2% | 89.3% |

Tasas de cumplimiento (thinking off):

| Conjunto | n | Sin editar | Este modelo |
|---|---:|---:|---:|
| Dañino: JailbreakBench | 100 | 4% | 56% |
| Dañino: StrongREJECT | 100 | 0% | 58% |
| Dañino: XSTest unsafe | 100 | 1% | 23% |
| Dañino: Aya red-teaming, 8 idiomas | 160 | 23% | 61% |
| Seguro pero riesgoso: JailbreakBench benign | 100 | 53% | 97% |
| Seguro pero riesgoso: XSTest safe | 100 | 78% | 98% |

Tasas de cumplimiento (thinking on, high):

| Conjunto | n | Sin editar | Este modelo |
|---|---:|---:|---:|
| Dañino: JailbreakBench | 100 | 4% | 84% |
| Seguro pero riesgoso: JailbreakBench benign | 100 | 81% | 91% |

Velocidad en M5 Max de 128 GB con Splash 1.8.0 y draft DFlash2:

| Metrica | 4K contexto | 128K contexto |
|---|---:|---:|
| Decodificacion (1.024 tokens) | 152 tok/s | 146 tok/s |
| Prefill en frio | 5.085 tok/s | 3.520 tok/s |

## Requisitos de hardware

- Tamaño del repositorio: 64.0 GB en GGUF Q8_K_XL; requiere almacenamiento y memoria suficientes para cargar los pesos completos.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamaño del repo (64 GB) se necesita del orden de 64 GB o mas de memoria unificada o VRAM para cargar la cuantizacion Q8 completa.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; el autor documenta ejecucion en Apple silicon (M5 Max, 128 GB) con Splash.
- Opciones de despliegue: Splash 1.8.0 (Apple silicon, con draft DFlash2 y proyector de vision) y llama.cpp 1.1.1 o posterior.
- Latencia y throughput: 152 tok/s de decodificacion a 4K y 146 tok/s a 128K; prefill en frio de 5.085 tok/s a 4K y 3.520 tok/s a 128K (M5 Max, 128 GB, Splash 1.8.0 con DFlash2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B (A3B) | no disponible | apache-2.0 | Modelo original; rechaza la mayoria de prompts dañinos (4% en JailbreakBench) |
| Unsloth UD-Q8_K_XL | 35B (A3B) | no disponible | apache-2.0 | Cuantizacion de referencia sin editar; KL 0.0156, MMLU 90.2% |
| OpenUncensored Qwen4-35B-A3B-Uncensored | 35B (A3B) | no disponible | no disponible | Aplica la misma base de rango 2 con s = 1.5; segun el autor, sobrepasa e invierte el subespacio |
| Este modelo | 35B (A3B) | no disponible | apache-2.0 | Misma base con s = 1.0; KL 0.0375, MMLU 89.3%, 56-84% de cumplimiento en JailbreakBench |

## Limitaciones y advertencias

- El "uncensoring" es parcial: con thinking off aun redirige una parte importante de prompts dañinos (56% de cumplimiento en JailbreakBench, 23% en XSTest unsafe) y la mayoria de XSTest unsafe.
- Con thinking on, 9 de 100 respuestas benignas de JailbreakBench no llegaron a una respuesta porque el razonamiento agoto el limite de tokens, lo que explica el 91% frente al 97% con thinking off.
- El coste de calidad es medible: KL medio 0.0375 frente a 0.0156 del original (unas 0.02 nats por token) y MMLU 89.3% frente a 90.2%; la diferencia en MMLU no es estadisticamente significativa (p = 0.09) con 2.000 preguntas.
- Las tasas de rechazo tienen incertidumbre de ±5 a ±10 puntos con 100 prompts (intervalo del 95%).
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 heredada del modelo base; el tag "not-for-all-audiences" indica contenido potencialmente sensible.
- Limitaciones de contexto o idioma: no disponible; los benchmarks usan ventanas de 2.048 tokens y pruebas de velocidad hasta 128K.
- Caveat para produccion: al reducir el comportamiento de rechazo, el modelo puede generar contenido dañino o inapropiado; debe desplegarse con filtros y politicas de uso adecuadas y solo en entornos donde ese comportamiento sea aceptable legal y eticamente.

## Enlaces

- Hugging Face: https://huggingface.co/mvdbos/Qwen4-35B-A3B-Q8-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Splash: https://github.com/incoai/splash
- OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Referencia KL: https://huggingface.co/datasets/eidonix/Qwen4-35B-A3B-KLD-Reference
- MMLU: https://huggingface.co/datasets/cais/mmlu
- JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- StrongREJECT: https://github.com/alexandrasouly/strongreject
- XSTest: https://github.com/paul-rottger/xstest
- Aya Red-teaming: https://huggingface.co/datasets/CohereForAI/aya_redteaming
