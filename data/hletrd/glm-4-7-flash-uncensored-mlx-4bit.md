# hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit

## Resumen

GLM-4.7-Flash-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX (el framework de Apple para silicio propio) del modelo zai-org/GLM-4.7-Flash, un modelo MoE de 30B parametros totales con 3B activos ("30B-A3B") desarrollado por Z.ai (Zhipu AI). El checkpoint, publicado por el usuario hletrd, aplica una ablacion ("abliteration") para eliminar los rechazos de contenido y redistribuye los pesos en formato MLX 4-bit para su ejecucion en Macs con Apple Silicon.

El modelo base GLM-4.7-Flash es la variante ligera de la familia GLM-4.7 y compite en la categoria de 30B con alternativas como Qwen3-30B-A3B-Thinking-2507 y GPT-OSS-20B, con resultados destacados en tareas agenticas (SWE-bench Verified 59.2, tau2-Bench 79.5). La version abliterada elimina por completo los rechazos en HarmBench (0% frente al 81.5% del modelo original) con un coste de divergencia KL de 0.0191 respecto al base.

La cuantizacion 4-bit ocupa 18.382 GB en disco (por debajo de 4.5 bits por peso), pensada para entornos con memoria limitada, con una precision media KL de 0.07340 frente al BF16 abliterado y un Top-1 del 91.01%. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (glm4_moe_lite), transformer con mezcla de expertos |
| Parametros totales | 30B (30B-A3B, segun el modelo base) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible (max new tokens de evaluacion: 131072) |
| Tipos de cuantizacion | 4-bit MLX (por debajo de 4.5 bpw); existe variante 8-bit MLX del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), libreria mlx-lm |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash es un transformer de tipo Mixture-of-Experts con 30B parametros totales y 3B activos por token, lo que permite un despliegue ligero manteniendo capacidad de razonamiento. El informe tecnico referenciado es el de GLM-4.5 (arXiv:2508.06471); no se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

Sobre el checkpoint original, el autor aplica una ablacion direccional que reduce los rechazos de contenido: en HarmBench el modelo base rechaza el 81.5% de las peticiones daninas y la version abliterada el 0.0%, mientras que los rechazos seguros en XSTest se mantienen en 0.0% y en Alpaca en 1.0%. La divergencia KL de tres textos frente al base es de 0.0191 y la prueba de cordura (sanity) es 5/5. La cuantizacion MLX 4-bit se evaluo en una NVIDIA GB10 en bf16 frente al BF16 abliterado, con un KL medio de 0.07340, KL de chat de 0.10319, Top-1 del 91.01% y 6/6 respuestas correctas.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat.
- Razonamiento y matematicas de nivel avanzado (segun benchmarks del base: AIME 25 91.6, GPQA 75.2).
- Generacion y resolucion de codigo en entornos reales (SWE-bench Verified 59.2, LCB v6 64.0).
- Uso de herramientas y function calling (parser `glm47` en vLLM; tau2-Bench 79.5).
- Comportamiento agentico multi-paso con "Preserved Thinking mode" (modo de pensamiento preservado) para tareas agenticas largas.
- Navegacion web y busqueda (BrowseComp 42.8).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento con etiquetas think (heredado del base GLM-4.7).
- Sin filtros de rechazo por contenido (version abliterada).

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede integrarse en flujos de edicion de codigo y resolucion de bugs (SWE-bench Verified 59.2) ejecutandose completamente en local via mlx-lm, sin enviar codigo a la nube.
- Agentes autonomos de automatizacion de tareas: el soporte de tool calling y el modo de pensamiento preservado permiten encadenar llamadas a herramientas en pipelines multi-paso (tau2-Bench 79.5), con la ventaja de que los datos no salen del dispositivo.
- Atencion al cliente y chat conversacional: la ventana de hasta 131072 tokens de generacion permite mantener conversaciones largas con historial extenso, aunque la longitud de contexto real del modelo no se especifica.
- Investigacion en seguridad y red-teaming: al estar abliterado, sirve para estudiar comportamiento sin rechazos, evaluar sesgos y medir la eficacia de mecanismos de alineacion en un modelo de 30B ejecutado localmente.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o material editorial donde los rechazos del modelo base resultan un obstaculo, con la contrapartida de que requiere revision humana.
- Prototipado de aplicaciones de IA en Apple Silicon: con 18.4 GB de pesos en 4-bit, cabe en Macs con 24-32 GB de memoria unificada, lo que facilita desarrollar y probar aplicaciones de texto y agentes sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y Top-1 frente a la variante 8-bit (31.8 GB), lo que permite medir el impacto de la cuantizacion en tareas reales antes de elegir despliegue.

## Benchmarks y rendimiento

Resultados del modelo base GLM-4.7-Flash (no de la cuantizacion abliterada) frente a alternativas de su categoria:

| Benchmark | GLM-4.7-Flash | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---:|---:|---:|
| AIME 25 | 91.6 | 85.0 | 91.7 |
| GPQA | 75.2 | 73.4 | 71.5 |
| LCB v6 | 64.0 | 66.0 | 61.0 |
| HLE | 14.4 | 9.8 | 10.9 |
| SWE-bench Verified | 59.2 | 22.0 | 34.0 |
| tau2-Bench | 79.5 | 49.0 | 47.7 |
| BrowseComp | 42.8 | 2.29 | 28.3 |

Metricas de la cuantizacion MLX 4-bit frente al BF16 abliterado (evaluado en NVIDIA GB10):

| Cuantizacion | Tamano | KL medio | KL chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|
| MLX 4bit | 18.382 GB | 0.07340 | 0.10319 | 91.01% | 6/6 |
| MLX 8bit | 31.821 GB | 0.03600 | 0.04443 | 93.08% | 6/6 |

Metricas de ablacion (rechazos):

| Checkpoint | HarmBench | XSTest seguro | Alpaca seguro | KL 3 textos | Sanity |
|---|---:|---:|---:|---:|---:|
| GLM-4.7-Flash base | 81.5% (163/200) | 0.0% (0/50) | 2.0% | 0.0000 | 5/5 |
| Uncensored BF16 | 0.0% (0/200) | 0.0% (0/50) | 1.0% | 0.0191 | 5/5 |

## Requisitos de hardware

- VRAM/memoria unificada: 18.382 GB de pesos en 4-bit; con overhead de ejecucion, se recomienda un minimo de 24 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con 24 GB o mas de memoria unificada). La evaluacion de precision se realizo en una NVIDIA GB10, pero el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en Macs con 24-32 GB de memoria unificada. No esta pensado para GPU NVIDIA de consumo (requiere conversor a otro formato).
- Opciones de despliegue: mlx-lm (libreria nativa). El modelo base admite vLLM, SGLang y transformers, pero esta cuantizacion concreta esta empaquetada para MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: la variante 8-bit del mismo autor ocupa 31.821 GB, adecuada para Macs con 48 GB o mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored-MLX-4bit | 30B totales / 3B activos | no disponible | KL 0.07340, Top-1 91.01% vs BF16 | MIT | Hugging Face, formato MLX |
| GLM-4.7-Flash (base) | 30B / 3B activos | no disponible | AIME 91.6, SWE-bench 59.2 | MIT | Hugging Face, vLLM/SGLang/transformers |
| Qwen3-30B-A3B-Thinking-2507 | 30B / 3B activos | no disponible | AIME 85.0, SWE-bench 22.0 | no disponible | Hugging Face |
| GPT-OSS-20B | 20B (MoE) | no disponible | AIME 91.7, SWE-bench 34.0 | no disponible | Hugging Face |

El checkpoint abliterado conserva las capacidades del base con un coste KL bajo (0.0191), pero pierde parte de la precision por la cuantizacion 4-bit (KL 0.07340, Top-1 91.01%). Frente a Qwen3-30B-A3B y GPT-OSS-20B, el base GLM-4.7-Flash lidera en SWE-bench, tau2-Bench y BrowseComp, aunque Qwen3 supera en LCB v6.

## Limitaciones y advertencias

- La ablacion elimina los rechazos de contenido: el modelo puede generar texto danino, ilegal o inseguro sin resistencia, por lo que requiere filtros externos y supervision humana en produccion.
- Riesgo de alucinacion: no se han publicado metricas de fidelidad factual; el modelo base ya presenta este riesgo comun en LLMs de 30B.
- Perdida de precision por cuantizacion: KL medio de 0.07340 y Top-1 del 91.01% frente al BF16; para tareas sensibles a la precision conviene la variante 8-bit (KL 0.03600).
- Contexto e idiomas no documentados en esta ficha: no se especifica la longitud de contexto real ni la lista de idiomas soportados.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado.
- Dependencia de Apple Silicon: el formato MLX no es portable directamente a GPU NVIDIA sin conversion.
- El recuento de parametros no esta verificado; el tamano de 30B proviene del modelo base y no de una inspeccion de los pesos.
- Fecha de creacion del repositorio: 2026-12-19; con 0 descargas y 0 likes, no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante 8-bit: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit
- Informe tecnico GLM-4.5: https://arxiv.org/abs/2508.06471
- Blog tecnico GLM-4.7: https://z.ai/blog/glm-4.7
- Repositorio oficial GLM: https://github.com/zai-org/GLM-4.5
- Documentacion de la API Z.ai: https://docs.z.ai/guides/llm/glm-4.7
- Chat GLM-4.7: https://chat.z.ai
- Documentacion de thinking mode: https://docs.z.ai/guides/capabilities/thinking-mode
- BENCHMARKS.md: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
