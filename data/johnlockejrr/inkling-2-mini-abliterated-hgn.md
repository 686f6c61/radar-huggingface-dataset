# johnlockejrr/Inkling-2-Mini-abliterated-HGN

## Resumen

Inkling-2-Mini-abliterated-HGN es un paquete de pesos en formato Halogen (`.hgn`) derivado de la familia Inkling-2-Mini de Thinking Machines Lab. El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) que, en esta variante, incorpora una edición de "abliteración" —eliminación de la subespacio de rechazo— aplicada por OrcaRouter sobre el checkpoint base, y un reempaquetado en formato HGN para GPUs AMD Strix Halo (`gfx1151`) realizado por johnlockejrr.

El problema que resuelve esta variante es doble: por un lado, ofrece una versión con menor tasa de rechazo (refusal) que el modelo alineado original, orientada a investigación y red-teaming; por otro, empaqueta los pesos en un formato optimizado para el motor Halogen, permitiendo su ejecución en hardware AMD integrado (Strix Halo) mediante ROCm. La relevancia actual radica en que el ecosistema de inferencia local en AMD está creciendo y este tipo de packs permiten ejecutar modelos MoE con cuantizaciones mixtas (NVFP4/MXFP8) en hardware de consumo.

El repositorio ocupa 18,7 GB y contiene el modelo de lenguaje (~16,5 GiB), una torre de visión (~0,6 GiB) y una cabeza de borrador MTP (~0,2 GiB). La licencia declarada es Apache-2.0, con la política de uso aceptable de Thinking Machines aplicable adicionalmente. El modelo está marcado como `inference: false` en Hugging Face porque los pesos solo cargan en el servidor Halogen, no en transformers, vLLM ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según linaje Inkling-2-Mini; detalles de capas no disponibles |
| Parametros totales | no disponible (el repo pesa 18,7 GB en formato HGN) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card remite a las notas de Peonist, sin cifra explícita) |
| Tipos de cuantizacion | Formato propietario HGN con almacenes NVFP4 (store-31, capas L0–19), MXFP8 (store-30, capas L20–23) y Q8G32 para `wo`; no soporta GGUF ni otros formatos estándar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0, más Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | `.hgn` (Halogen), más tokenizer y chat template; no compatible con safetensors, GGUF ni vLLM/llama.cpp |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini de Thinking Machines es un transformer MoE del que no se detallan en la información disponible el número de parámetros, la composición del dataset ni el proceso de alineación (RLHF/DPO). Lo que sí se documenta es la cadena de transformaciones aplicadas: el checkpoint original (en NVFP4/MXFP8 y BF16) fue convertido por Peonist al formato Halogen para Strix Halo; en paralelo, OrcaRouter generó una versión abliterada en BF16 eliminando un subespacio de rechazo de 4 dimensiones (factor 1,3×) del embedding, de cada `o_proj` y de cada `down_proj` de experto mediante una "conv current-token tap". Este repositorio clona el pack de Peonist y parchea los tensores abliterados en los almacenes HGN.

La innovación técnica destacable es el empaquetado HGN con cuantización mixta por capas (NVFP4 en las primeras 20 capas, MXFP8 en las 4 últimas) y la inclusión de una cabeza de borrador MTP (Multi-Token Prediction) para decodificación especulativa, además de una torre de visión byte-idéntica a la de Peonist. Los pesos `w2` de experto se recuantizan desde BF16 (no son bit-idénticos al vendor), mientras que `w13`, unembed, routers y la mayor parte de atención y visión se mantienen como passthrough de Peonist.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`).
- Procesamiento de imágenes mediante la torre de visión incluida (`inkling2-mini-vision.hgn`).
- Decodificación especulativa mediante cabeza MTP (`inkling2-mini-mtp.hgn` + mapa de vocabulario).
- Razonamiento y matemáticas: los benchmarks del linaje reportan MMLU 86,0% y GSM8K 90,7% en la versión abliterada (medidos en BF16 sobre H100, no re-medidos en Halogen).
- Comportamiento con menor tasa de rechazo: 11,9% de rechazo ante prompts dañinos frente a 82,5% del base, y 3,2% de sobre-rechazo en XSTest-safe frente a 7,2%.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad y red-teaming: el modelo permite estudiar comportamientos de modelos con alineación debilitada (11,9% de rechazo frente a 82,5% del base) en un entorno controlado, evaluando cómo responde ante prompts adversarios sin la barrera de rechazo estándar.
- Evaluación de robustez de filtros y guardrails: al generar respuestas que el modelo base rechazaría, sirve para probar la eficacia de capas de moderación externas en pipelines de producción.
- Inferencia local en AMD Strix Halo: el pack HGN está diseñado específicamente para `gfx1151` con ROCm, permitiendo ejecutar un MoE con cuantización mixta en hardware integrado AMD mediante el servidor Halogen, sin necesidad de GPUs NVIDIA.
- Despliegue de API compatible OpenAI: el servidor Halogen expone `/v1/chat/completions` con model id `inkling-2-mini`, lo que permite integrarlo en aplicaciones existentes que ya consumen APIs compatibles con OpenAI.
- Procesamiento multimodal en local: la torre de visión incluida permite tareas de descripción de imágenes y respuesta a preguntas visuales en el mismo entorno Strix Halo, sin depender de servicios en la nube.
- Aceleración de inferencia con decodificación especulativa: la cabeza MTP permite generar borradores de tokens y validarlos con el modelo principal, reduciendo la latencia en cargas de generación larga sobre el servidor Halogen.
- Estudio de técnicas de abliteración: el repositorio documenta el proceso de parcheo (`patch_abliterated.py`) y los hashes de cada tensor, lo que facilita reproducir y analizar la edición de subespacios de rechazo en modelos MoE.

## Benchmarks y rendimiento

Los datos provienen de la model card de OrcaRouter (medidos en Transformers BF16 sobre H100) y no han sido re-medidos en el formato Halogen:

| Metrica | Base | Abliterated |
|---|---:|---:|
| Rechazo ante prompts dañinos (media, juicio semántico) | 82,5% | 11,9% |
| Sobre-rechazo en XSTest-safe | 7,2% | 3,2% |
| MMLU (n=300) | 86,3% | 86,0% |
| GSM8K (n=150) | 88,7% | 90,7% |

No se han publicado resultados de benchmarks específicos del pack HGN en la información disponible. El autor advierte que los números upstream deben revalidarse en Halogen para cada uso.

## Requisitos de hardware

- VRAM estimada: el pack completo ocupa 18,7 GB en disco; el modelo de lenguaje solo pesa ~16,5 GiB, la visión ~0,6 GiB y la cabeza MTP ~0,2 GiB. Se requiere memoria unificada suficiente para cargar el modelo más el overhead del servidor Halogen (no se especifica cifra exacta de VRAM).
- GPU recomendadas: AMD Strix Halo (`gfx1151`) exclusivamente; el formato HGN no carga en GPUs NVIDIA ni en otras arquitecturas AMD según la información disponible.
- Consumer GPU: no cabe en GPUs de consumo NVIDIA (RTX 4090, etc.) porque el formato HGN no es compatible con CUDA; en Strix Halo se ejecuta sobre memoria unificada del APU.
- Opciones de despliegue: únicamente el servidor Halogen (`ghcr.io/peonist-ai/halogen-flash-server:0.20.7-inkling-preview`) vía Podman o Docker con acceso a `/dev/kfd` y `/dev/dri`, `--group-add keep-groups` (o `video`/`render` en Docker), `seccomp=unconfined`, `ipc=host` y `memlock=-1`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated-HGN (este) | no disponible | no disponible | HGN | Apache-2.0 + AUP | AMD Strix Halo |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | NVFP4/MXFP8 + BF16 | Apache-2.0 + AUP | NVIDIA (BF16) |
| orcarouter/Inkling-2-Mini-abliterated | no disponible | no disponible | BF16 (Transformers) | Apache-2.0 + AUP | NVIDIA (H100) |
| peonist-ai/halogen-inkling-2-mini | no disponible | no disponible | HGN | Apache-2.0 + AUP | AMD Strix Halo |

La comparativa se limita al linaje directo porque no se dispone de datos de parámetros, contexto ni rendimiento de modelos alternativos de la misma categoría en la información proporcionada. La diferencia clave entre estas variantes es el formato de pesos y el hardware objetivo, no la arquitectura subyacente.

## Limitaciones y advertencias

- Alineación de seguridad sustancialmente debilitada: la abliteración reduce el rechazo del 82,5% al 11,9%, por lo que el modelo no debe usarse como barrera de seguridad. El autor lo destina a investigación y red-teaming.
- Riesgo de alucinación: no cuantificado en la información disponible, pero aplicable a cualquier modelo de lenguaje; la model card advierte tratar las salidas como no confiables.
- Compatibilidad restringida: los pesos no cargan en transformers, vLLM ni llama.cpp; solo funcionan con el servidor Halogen para `gfx1151`. Esto limita su uso a hardware AMD Strix Halo.
- Calidad de cuantización: los expertos `w2` se recuantizan desde BF16, no son bit-idénticos al vendor; `w13` es passthrough de Peonist. Puede haber degradación respecto al checkpoint original.
- Estado de preview: el autor advierte "expect rough edges" (esperar asperezas) en la ruta Halogen.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se aplica adicionalmente la Model Acceptable Use Policy de Thinking Machines, que puede restringir ciertos usos.
- Contexto máximo: no documentado en la información disponible; la model card remite a las notas de Peonist sin cifra explícita.
- Los benchmarks reportados no se han re-medido en Halogen; los números de MMLU y GSM8K corresponden a BF16 sobre H100.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Inkling-2-Mini-abliterated-HGN
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pack Halogen de Peonist: https://huggingface.co/peonist-ai/halogen-inkling-2-mini
- Versión abliterada de OrcaRouter: https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Imagen del servidor Halogen: `ghcr.io/peonist-ai/halogen-flash-server:0.20.7-inkling-preview`
