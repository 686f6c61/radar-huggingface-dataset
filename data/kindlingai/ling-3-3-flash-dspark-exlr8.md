# kindlingai/ling-3.3-flash-dspark-exlr8

## Resumen

Ling-3.3-Flash DSpark Drafter EXLR8 v4 (K3) es una cuantizacion del borrador (drafter) de decodificacion especulativa DSpark, de 3 capas, asociado al modelo base inclusionAI/Ling-3.3-flash. Lo publica el usuario kindlingai como un artefacto derivado y alineado con el modelo objetivo cuantizado kindlingai/ling-3.3-flash-exlr8, con revision del modelo base dc830a57e4d00d675978946b7a48f33115a6af6c.

El modelo no es un generador de texto general, sino un drafter especializado: propone tokens candidatos que el modelo objetivo verifica, reduciendo la latencia de inferencia en despliegues con decodificacion especulativa. Arquitectonicamente es un MoE de 3 capas (etiqueta bailing_moe_v3_vl) con hidden_size de 4096, moe_intermediate_size de 1280 y 128 expertos enrutados por capa, cuantizados a 3,0 bits por peso mediante el esquema EXLR8 v4 (k3) de la libreria trellis.

Su relevancia es de nicho pero concreta: permite desplegar aceleracion especulativa con un artefacto de solo 3,8 GB en el repositorio, manteniendo una longitud media de aceptacion de 3,25 tokens (greedy) frente al objetivo cuantizado, y con licencia MIT heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de 3 capas (drafter especulativo DSpark, familia bailing_moe_v3_vl), hidden_size 4096, moe_intermediate_size 1280, 128 expertos enrutados por capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXLR8 v4 (k3); expertos a 3,0 bits por peso; pesos densos en EXLR8 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | Safetensors especializados EXLR8 (`experts/exlr8-layer-000..002.{index,k3}.safetensors`, `dense/exlr8-dense.safetensors`, `dense/s71-k3/exlr8-dense.safetensors`, `manifests/exlr8-manifest-dspark-k3.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo de 3 capas MoE (L0 a L2) que consume las activaciones de las capas 55, 63 y 71 (indexadas por Hugging Face, es decir, 56, 64 y 72 en indexacion 1-based) del modelo objetivo inclusionAI/Ling-3.3-flash. Cada capa contiene 128 expertos enrutados cuantizados a 3,0 bits por peso. Los pesos densos se almacenan por separado, con una sobrescritura especifica para la capa 71 (`dense/s71-k3`) que la alinea con el objetivo cuantizado.

La cuantizacion emplea el esquema EXLR8 v4 (k3) y se distribuye con un manifiesto `dspark-k3` que incluye una capa de vectores laterales calibrada y la referencia `dense: ["s71-k3"]`. El repositorio incluye un fichero `SHA256SUMS` que cubre todos los archivos para verificacion de integridad. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion especulativa de tokens candidatos para decodificacion especulativa junto a inclusionAI/Ling-3.3-flash o su version cuantizada kindlingai/ling-3.3-flash-exlr8.
- Consumo de taps de capas intermedias concretas del modelo objetivo (capas 55, 63 y 71 en indexacion HF).
- Cabeza de confianza (confidence head) evaluada mediante BCE, integrada en el esquema de calibracion del drafter.
- Idiomas heredados del modelo base: ingles y chino.
- No soporta, por si mismo, tool calling, agentes, vision ni audio: es un componente de aceleracion, no un modelo de proposito general.
- No dispone de modo de razonamiento ni etiquetas think propias.

## Casos de uso

- Aceleracion de inferencia en produccion: emparejado con Ling-3.3-flash como modelo objetivo, el drafter reduce la latencia media por token al aceptar 3,25 tokens por paso (greedy AL de 3,2495 medido frontal al objetivo cuantizado), lo que mejora el throughput sin cambiar la distribucion final del modelo objetivo.
- Despliegue de bajo presupuesto de memoria: con 3,8 GB de pesos cuantizados a 3,0 bits por peso, permite anadir decodificacion especulativa en entornos donde no cabe un drafter en precision completa.
- Verificacion de integridad en pipelines de CI/CD: el fichero `SHA256SUMS` permite comprobar la integridad de todos los pesos antes de cargarlos en un nodo de inferencia, evitando artefactos corruptos en despliegues automatizados.
- Servicio multilingue de generacion de texto en ingles y chino: el drafter acelera cargas de trabajo conversacionales y de generacion en ambos idiomas heredados del modelo base.
- Experimentacion con cuantizacion MoE de baja precision: como artefacto de referencia EXLR8 k3 sobre 128 expertos, sirve para estudiar la perdida de aceptacion al pasar a 3,0 bits por peso (diferencia entre `AL_greedy` raw 3,2471 y alineado 3,2495).
- Integracion en servidores de inferencia compatibles con el formato trellis: funciona como pieza adicional sobre un despliegue existente de Ling-3.3-flash cuantizado, sin necesidad de reentrenar el modelo objetivo.

## Benchmarks y rendimiento

Evaluacion de alineacion publicada en la model card, sobre 2.048 bloques (10.240 tokens) contra los taps del objetivo cuantizado kindlingai/ling-3.3-flash-exlr8:

| Metrica | EXLR8 K3 raw | EXLR8 K3 alineado |
|---|---:|---:|
| Greedy Acceptance Length (AL_greedy) | 3,2471 | 3,2495 |
| Ground-Truth Acceptance Length (AL_gt) | 3,0615 | 3,0669 |
| Mean Markov KL | 4,3073 | 4,2974 |
| Confidence Head BCE | 0,5091 | 0,5017 |

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un drafter y no un generador autonomo.

## Requisitos de hardware

- Peso del repositorio: 3,8 GB en disco o memoria, lo que corresponde a los pesos cuantizados del drafter (expertos a 3,0 bits por peso mas capas densas en EXLR8).
- VRAM estimada para inferencia: no disponible de forma explicita; el tamaño del artefacto sugiere un consumo adicional de unos pocos GB sobre el objetivo, pendiente de sumar las activaciones y buffers del servidor.
- GPU recomendadas: no disponibles. Al ser un drafter de 3 capas, es muy probable que los requisitos vengan determinados por el modelo objetivo y no por el drafter en si, pero no se documenta ningun modelo de GPU concreto.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la libreria declarada es trellis (`custom_code`), con pesos safetensors y manifiesto EXLR8. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible; los unicos datos de rendimiento son las metricas de aceptacion (3,25 tokens por paso greedy) y el KL medio de Markov.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada dragers especulativos comparables con datos de parametros, contexto, rendimiento y licencia. Se indica "no disponible" para la comparativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kindlingai/ling-3.3-flash-dspark-exlr8 | no disponible (3 capas MoE, 128 expertos/capa) | no disponible | AL_greedy 3,2495 / AL_gt 3,0669 | MIT | Hugging Face |
| Drafter alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay evaluaciones de sesgo publicadas.
- Riesgo de alucinacion: heredado del modelo objetivo Ling-3.3-flash; el drafter solo propone tokens que el objetivo verifica, por lo que no introduce errores fuera del proceso de aceptacion.
- Limitaciones de contexto o idioma: solo ingles y chino; el tamao de contexto no esta documentado y depende del modelo objetivo.
- Restricciones de licencia: MIT, heredada del modelo base; permite uso comercial, pero no se incluyen avisos adicionales sobre pesos derivados de terceros.
- Caveat de produccion: el drafter esta alineado especificamente a la revision dc830a57e4d00d675978946b7a48f33115a6af6c del modelo base y al objetivo cuantizado kindlingai/ling-3.3-flash-exlr8; usarlo con otra revision o con pesos en otra cuantizacion puede degradar la aceptacion (los taps de capas 55, 63 y 71 dependen del objetivo).
- Requiere cargar codigo personalizado (`custom_code`) y la libreria trellis; sin esos componentes el artefacto no es consumible por servidores estandar que solo esperan safetensors en arquitecturas HF nativas.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; no hay senales de comunidad ni mantenimiento continuado.
- Las metricas de alineacion se midieron sobre 2.048 bloques (10.240 tokens) en un unico objetivo cuantizado; no hay evaluacion sobre otros dominios ni sobre el objetivo en precision completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/ling-3.3-flash-dspark-exlr8
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Objetivo cuantizado alineado: https://huggingface.co/kindlingai/ling-3.3-flash-exlr8
- Verificacion de integridad: fichero `SHA256SUMS` en la raiz del repositorio (`sha256sum -c SHA256SUMS`)
- Paper, blog, repositorio de codigo y demos: no disponible en la informacion proporcionada.
