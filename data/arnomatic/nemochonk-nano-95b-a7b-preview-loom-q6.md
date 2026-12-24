# arnomatic/NemoChonk-Nano-95B-A7B-Preview-loom-Q6

## Resumen

NemoChonk-Nano-95B-A7B-Preview-loom-Q6 es un paquete comunitario para AMD Loom (entorno de ejecución `hrx-loom 0.3.0` sobre `gfx1151`, la arquitectura Strix Halo de AMD) derivado de `loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom` (revisión `10f5c6f8`) y de los pesos GGUF de `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF`. Lo publica el usuario `arnomatic` y su aportación concreta es sustituir, durante la fase de decodificación y verificación MTP, la lectura de las capas densas del tronco desde un tensor Q8_0 por una lectura desde un sidecar Q6_K de 2,72 GB cuantizado mediante 31 kernels `ncq6.loom` sin spill.

El objetivo es acelerar la inferencia en GPUs integradas de memoria unificada (Ryzen AI Max+ 395) sin tocar el resto del pipeline: el prefill, la cabeza MTP, la cabeza de salida, `ssm_alpha`, `ssm_beta`, el indexer, el proyector de visión Pixtral y todos los expertos enrutados en MXFP4 se siguen leyendo directamente del GGUF original de Unsloth. El resultado medido en la misma máquina es una mejora de +10,0 % en decodificación con una sola petición (75,2 tok/s frente a 68,4 tok/s), +8,9 % con dos peticiones concurrentes y +4,5 % con cuatro, a cambio de un aumento de la divergencia KL respecto a BF16 de 0,00150 a 0,00316.

Es relevante ahora porque ilustra una práctica creciente en el ecosistema open source: variantes de cuantización quirúrgica, acotadas a una fase del cómputo y con métricas de calidad reproducibles, que permiten exprimir hardware con ancho de banda de memoria limitado. El precio es un paquete muy específico de plataforma (solo AMD Strix Halo con `loom-serve`) y 2,72 GB adicionales de RAM residente, ya que tanto Q8_0 (prefill) como Q6_K (decode) permanecen en memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo híbrido con expertos enrutados MXFP4, capas densas del tronco, bloques SSM (parámetros `ssm_alpha`, `ssm_beta`), indexer, cabeza MTP y proyector de visión Pixtral; se ejecuta sobre kernels Golang/AMD Loom (`ncq6.loom`) |
| Parametros totales | 95B (según nombre del modelo base); los pesos publicados en este repo suman 3.315.597.312 parámetros (solo sidecar y complementos) |
| Parametros activos | 7B (según sufijo A7B en el nombre del modelo base) |
| Longitud de contexto | no disponible (la model card menciona prompts de prueba de hasta 128k tokens, pero no declara la ventana oficial) |
| Tipos de cuantizacion | Denso del tronco: Q6_K en decode (sidecar `parameter/dense-q6.gguf`, 2,72 GB) y Q8_0 en prefill; expertos enrutados: MXFP4; el resto desde el GGUF Unsloth |
| Idiomas soportados | no disponible (no se han evaluado por separado ni declarado los idiomas) |
| Licencia | Los scripts, `model.json` y kernels `ncq6.loom`: MIT. Los pesos: Mistral 5 Ecosystem Open-Weight License, heredada de `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF` |
| Formato de pesos | GGUF (sidecar `dense-q6.gguf`) más paquete Loom con programas `.loom`, tokenizer y `model.json` |

## Arquitectura y entrenamiento

No hay información en la model card sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF, DPO). Lo que sí documenta la card es la arquitectura de ejecución: un modelo de tipo Mixture-of-Experts (95B totales, 7B activos) con mezcla de capas densas, bloques de atención con estado recurrente/selectivo (parámetros `ssm_alpha` y `ssm_beta`), un indexer, expertos enrutados en MXFP4, un proyector de visión Pixtral para tareas imagen-texto, y una cabeza de predicción multítoken (MTP) utilizada como drafter de decodificación especulativa.

La innovación de este repositorio comunitario reside exclusivamente en la cuantización y los kernels: el tronco denso se lee en Q6_K durante decodificación y verificación MTP a través de 31 kernels `ncq6.loom` sin spill, mientras que el prefill, la cabeza MTP, la cabeza de salida, `ssm_alpha`, `ssm_beta`, el indexer, Pixtral Vision y los expertos MXFP4 se conservan intactos. El autor verificó que los kernels de verificación MTP son bit-exactos respecto a los de 1 token, y publica scripts de reproducibilidad en el repositorio `accemlcc/nemochonk-loom-requant`. No se describe ningún reaprendizaje ni ajuste fino: es estrictamente una recalibración de precisión en una fase del cálculo.

## Capacidades

- Generación de texto autoregresiva en modo conversacional de múltiples turnos.
- Comprensión de imágenes y entrada multimodal imagen-texto (pipeline `image-text-to-text`, proyector Pixtral).
- Decodificación especulativa mediante cabeza MTP, con una tasa de borradores aceptados del 65,2 % en el benchmark del autor.
- Razonamiento y codificación: no hay benchmark publicado específico para este variante, solo métricas de calidad tipo KLD.
- Idiomas: capability multilingüe no documentada; las pruebas de calidad solo cubren inglés (WikiText).
- No se declara soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Servido local de chat multimodal en equipos AMD Strix Halo: el paquete está diseñado y probado para `loom-serve 0.3.0` en `gfx1151`, de modo que se puede levantar una API de chat con imágenes en una máquina de 120 W con un comando de `loom-fetch` y otro de `loom-serve`, sin necesidad de GPU discreta.
- Despliegue en servidores modestos con muchas peticiones concurrentes: con cuatro peticiones simultáneas el throughput sube a 127,9 tok/s (frente a 122,4 tok/s de la versión Q8), lo que encaja en endpoints internos con usuarios moderados donde el cuello de botella es el ancho de banda de memoria.
- Procesamiento de documentos largos con entrada de imágenes: los prompts de la batería de pruebas van de 4k a 128k tokens, por lo que la variante sirve para evaluación de contratos, informes o páginas escaneadas en modo local sin depender de la nube.
- Flujos de generación asistida por especulación en pipelines con latencia limitada: la cabeza MTP con 65,2 % de borradores aceptados reduce el tiempo por paso a 29,0 ms, útil en interfaces interactivas donde se percibe el tiempo hasta la primera palabra.
- Entornos de experimentación y reproducibilidad de cuantización: el repositorio de scripts (`accemlcc/nemochonk-loom-requant`) y las métricas KL/top-1 frente a BF16 permiten validar cuantizaciones propias sobre el mismo modelo y la misma máquina.
- Evaluación de vision-lenguaje en laboratorio sin conexión: el proyector Pixtral se carga desde el GGUF de Unsloth, de modo que se puede mantener el acceso a red cerrado y usar el modelo para anotación de imágenes o descripción automática interna.
- Investigación en cuantización selectiva: sirve como caso de referencia para medir el compromiso entre KLD (0,00316 frente a 0,00150) y velocidad (+10 %) al mover solo una fase del cómputo a 6 bits.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 (`gfx1151`), a 120 W de potencia mediana de paquete GPU, seis prompts de 4k, 32k y 128k tokens, MTP activado y cachés desactivadas; medianas de tres arranques:

| Metrica | Original (loom-fun, denso Q8) | Q6 dense decode | Delta |
|---|---:|---:|---:|
| Decodificacion, 1 peticion | 68,4 tok/s | 75,2 tok/s | +10,0 % |
| Decodificacion, 2 concurrentes | 104,6 tok/s | 113,9 tok/s | +8,9 % |
| Decodificacion, 4 concurrentes | 122,4 tok/s | 127,9 tok/s | +4,5 % |
| Prefill | 2.682 tok/s | 2.675 tok/s | -0,3 % |
| Tiempo por paso de decode | 32,2 ms | 29,0 ms | -3,2 ms |
| Borradores MTP aceptados | 66,2 % | 65,2 % | -1,0 pp |

Calidad frente a BF16 con 10.240 posiciones de 20 ventanas de WikiText en inglés, evaluado a 1 token por paso (según el método publicado en `strix.jreb.nl`):

| Metrica | Original (loom-fun, denso Q8) | Q6 dense decode |
|---|---:|---:|
| KLD top-200 + cola (menor es mejor) | 0,00150 (0,00131-0,00171) | 0,00316 (0,00280-0,00355) |
| Acuerdo top-1 con BF16 | 98,03 % | 97,21 % |
| Flips donde BF16 es confiado | 0 de 4.370 | 0 de 4.370 |
| Perplejidad (BF16: 5,955) | 5,950 | 5,954 |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la información disponible; las únicas métricas son las de velocidad y las de divergencia de logits/perplejidad descritas.

## Requisitos de hardware

- Plataforma objetivo: AMD Ryzen AI Max+ 395 / Strix Halo (`gfx1151`) con `hrx-loom 0.3.0` y `loom-serve`; no se documenta soporte en otras GPUs.
- VRAM/RAM: el sidecar `dense-q6.gguf` ocupa 2,72 GB extra; la card indica que el uso de memoria es +2,72 GB sobre el paquete `loom-fun` original porque coexisten los tensores densos Q8_0 (prefill) y Q6_K (decode). El resto de los pesos (expertos MXFP4 y capas intactas) se descargan desde `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF`, cuyo tamaño total no se detalla.
- GPU discreta: no se recomienda ni se menciona; el diseño depende de memoria unificada y de kernels Loom para AMD.
- Opciones de despliegue: `pipx install "hrx-loom[hf]==0.3.0"` para el cliente de descarga, `loom-fetch` para bajar el paquete y los GGUF base, y `loom-serve` como servidor de inferencia. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29,0 ms por paso de decode con un solo prompt a 68,4-75,2 tok/s; prefill alrededor de 2.675 tok/s; con cuatro peticiones concurrentes se alcanzan 127,9 tok/s. Todo medido a 120 W en Ryzen AI Max+ 395.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento diferencial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-loom-Q6 (este) | 95B totales / 7B activos | no disponible | Q6 decode: 75,2 tok/s en 1 peticion; KLD 0,00316 | MIT (scripts) / Mistral 5 Ecosystem Open-Weight (pesos) | Solo AMD Strix Halo con `loom-serve` |
| NemoChonk-Nano-95B-A7B-Preview-loom (loom-fun) | 95B / 7B activos | no disponible | Q8 denso: 68,4 tok/s en 1 peticion; KLD 0,00150 | no disponible en la información ofrecida | Paquete Loom para Strix Halo |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95B / 7B activos | no disponible | no disponible (fuente de pesos; sin métricas propias aquí) | Mistral 5 Ecosystem Open-Weight | GGUF multiplataforma compatible con llama.cpp/vLLM, no confirmado |
| Otras alternativas del mismo rango MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de terceros con datos de rendimiento verificables; la comparación útil más inmediata es frente a su propio paquete original `loom-fun`.

## Limitaciones y advertencias

- No es un reemplazo silencioso del paquete original: el KLD respecto a BF16 más que se duplica (0,00316 frente a 0,00150) y el acuerdo top-1 baja de 98,03 % a 97,21 %; el autor lo etiqueta explícitamente como variante comunitaria.
- La calidad se evaluó solo en inglés (WikiText) y no se han medido idiomas distintos; no hay métricas de idiomas no ingleses.
- Dependencia muy fuerte de una revisión concreta (`10f5c6f8`) y de `hrx-loom 0.3.0`; cambios de versión en el runtime o en los GGUF de Unsloth pueden invalidar los kernels `ncq6.loom`.
- El soporte está limitado a AMD Strix Halo (`gfx1151`); no hay documentación de ejecución en NVIDIA, Apple Silicon ni CPU.
- Consume 2,72 GB más de memoria que el paquete original por mantener residentes los tensores densos en Q8_0 y Q6_K.
- Riesgo de alucinación: no se publica ninguna evaluación de sesgo, alucinación o fidelidad factual para este modelo; la única medida de calidad es de logits/perplejidad.
- Licencia: los pesos no son MIT, pese a la etiqueta `license: mit` de la cabecera de Hub; están sujetos a la Mistral 5 Ecosystem Open-Weight License, cuyos términos exactos para uso comercial no se detallan en la información disponible y conviene consultar antes de producción.
- No se declaran capacidades de tool calling, agentes ni función multi-paso, de modo que no es adecuado para pipelines que las requieran sin pruebas previas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arnomatic/NemoChonk-Nano-95B-A7B-Preview-loom-Q6
- Paquete Loom original: https://huggingface.co/loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom
- Pesos GGUF base (Unsloth): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Scripts de reproducción y kernels: https://github.com/accemlcc/nemochonk-loom-requant
- Runtime AMD Loom / hrx-system: https://github.com/ROCm/hrx-system
