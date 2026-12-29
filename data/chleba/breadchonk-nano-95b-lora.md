# chleba/breadchonk-nano-95b-lora

## Resumen

`chleba/breadchonk-nano-95b-lora` es un adaptador LoRA de tipo PEFT y `rsLoRA` desarrollado por chleba (CHD-Data, Lukas Franek) sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Se trata de un ajuste de precisión agnóstica y en BF16 nativo que modifica 88 objetivos del Shard-1 (32 de atención Global DSA Sparse MQA y 56 de expertos compartidos), con rango `r=64`, `alpha=128` y un tamaño de adaptador de 139 MB, entrenado a partir de los pesos del modelo base sin alterar el resto.

El adaptador resuelve un problema concreto de eficiencia y calidad de inferencia: mejora el rendimiento del modelo base en razonamiento, instrucciones, ciencia y uso de herramientas y código, al tiempo que reduce notablemente los tokens generados. Según la model card, frente al base se obtiene un Macro-24 de 85,33% (+1,59%) y Micro-24 de 85,18%, con 892 tokens de media (-38,3%) y un resultado de 22/24 en Terminal-Bench 2.1-Eval-24 (91,67%), sin retrocesos en los seis pilares evaluados.

Es relevante ahora porque el adaptador es independiente del motor de inferencia (se puede cargar con PEFT estándar, vLLM o el motor BreadGin del autor), porque las ganancias están integradas en los pesos sin hooks personalizados, y porque existe una versión fusionada del modelo (`chleba/breadchonk-nano-95b`) verificada bit a bit (max_abs_diff = 0,0). El conjunto de shards 2-4 (512 expertos enrutados MXFP4, ViT de visión y MTP-3) permanece intacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (`rsLoRA`) sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (familia Mistral Large 5 / MoJEPA v5; arquitectura MoE del base) |
| Parametros totales | No disponible para el adaptador (el base NemoChonk-Nano-95B-A7B-Preview declara 95B en su denominación) |
| Parametros activos | 7B A (según la denominación `A7B` del base; MoE) |
| Longitud de contexto | Hasta 1M según el motor BreadGin; datos exactos del adaptador no disponibles |
| Tipos de cuantizacion | Adaptador en BF16 nativo (precision-agnostic); el base emplea Shards 2-4 con 512 expertos enrutados en MXFP4; otros cuantizaciones no disponibles |
| Idiomas soportados | No disponibles (la model card no los especifica) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (Attribution notice: 2026 - Mistral) |
| Formato de pesos | `safetensors` (PEFT LoRA; 88 objetivos BF16, `r=64`, `alpha=128`, `use_rslora=true`, 139,0 MB) |

Especificaciones adicionales del adaptador: configuración PEFT con `use_rslora=true`, pérdida nula de precisión (max_alg_err = 4,37e-10), `rel_dW = 0,4533%`, `bf16_changed = 64,29%`. Tamaño del repositorio: 0,4 GB. Librería: `peft`. Creado el 2026-12-20, actualizado el 2026-12-29, 300 descargas y 3 likes. Modelo base: `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Pipeline no disponible.

## Arquitectura y entrenamiento

El adaptador se construye sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, de arquitectura Mixture-of-Experts (MoE) y familia Mistral Large 5. Concretamente, modifica 88 objetivos de tipo Shard-1: 32 correspondientes a atención Global DSA Sparse MQA y 56 a expertos compartidos. Emplea `rsLoRA` (rank-stabilized LoRA) con rango 64 y alpha 128, y el adaptador es preciso en BF16 nativo. Según la model card, los shards 2 a 4 (los 512 expertos enrutados MXFP4, la torre ViT de visión y MTP-3) no se han tocado en absoluto.

El entrenamiento se describe como una destilación de foco múltiple (`MoJEPA v5`, "8-Focus-Master") partiendo de los pesos base intactos. El modelo resultante se coloca como una combinación exacta sin pérdida de rango 64 (`0,85·v4.0 + 0,40·v5.1_step45`). El apartado de etiquetas incluye `rlvr` (refuerzo con verificación de razonamiento), `reasoning`, `jepa` y `mojepa`, `coding`, `agents`, `cuda-kernels`, `mistral_large5`, `nemochonk`, `breadchonk` y `breadgin`. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO más allá de la mención a RLVR. La innovación destacable es que el adaptador es independiente del motor de inferencia y que las ganancias quedan integradas en los pesos sin necesidad de hooks personalizados.

## Capacidades

- Generación de texto y razonamiento avanzado (pilares Professional, Instructions y Science en Matilda-24).
- Razonamiento de código y uso de herramientas: destacado en Code & Tools (88,0%) y Terminal-Bench 2.1-Eval-24 (22/24, 91,67%, con `interleaved_thinking=true`).
- Razonamiento lógico y matemáticas estructuradas: ZebraLogic 98,8% (79/80).
- Instrucciones y contexto largo: IFEval 88,3%, LongBench v2 68,8%, RULER 100%.
- Conocimiento profesional y científico: LegalBench 91,7%, FinQA 71,0%, SuperGPQA 67,5%.
- Uso de agentes y razonamiento multietapa: puntuaciones altas en Terminal-Bench 2.1 y reducción de timeouts (-85,7%, de 7 a 1) y de tokens de salida (-47,1%).
- Capacidades multilingües: no disponibles (la model card no las detalla).
- Capacidades especiales: visiones mediante el ViT del modelo base (Pixtral Vision, no modificado por el adaptador), MTP-3 sin pérdida y W4 Draft LM Head; funcionamiento con contexto de hasta 1M en el motor BreadGin.
- Compatibilidad con PEFT estándar: se carga directamente como adaptador LoRA en frameworks como vLLM sin hooks propietarios.

## Casos de uso

- Atención al cliente automatizada: el adaptador puede gestionar conversaciones multi-turno con ventanas de contexto amplias (hasta 1M en BreadGin) y reduce la longitud de las respuestas (-38,3% de tokens medios), lo que abarata el coste por llamada en producción.
- Generación de código en producción: el buen rendimiento en Code & Tools (88,0%) y el soporte de tool calling y agents lo hacen adecuado para integrarse en pipelines de CI/CD, revisión automática de PRs y generación de parches.
- Agentes autónomos de terminal: el resultado de 22/24 en Terminal-Bench 2.1-Eval-24 con pocos timeouts lo hace útil para tareas de shell, automatización de operaciones y flujos multi-paso.
- Asistencia jurídica y financiera: las puntuaciones de LegalBench (91,7%) y FinQA (71,0%) permiten resumir documentos legales y responder preguntas sobre informes financieros.
- Razonamiento científico y técnico: SuperGPQA (67,5%) y el pilar Science (80,1%) lo orientan a tutores técnicos y resolución de problemas de nivel universitario.
- Servicio de inferencia multi-réplica con conmutación en caliente: el motor BreadGin permite hot-swap de LoRA sin reinicio en todas las réplicas (2× PP2 / PP4), lo que simplifica despliegues con varias versiones del adaptador.
- Cumplimiento de instrucciones en asistentes internos: IFEval (88,3%) y RULER (100%) favorecen su uso en asistentes empresariales con requisitos estrictos de seguimiento de instrucciones y contexto largo.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. La configuración es `n=2.396` pares, 24 benchmarks completos de Matilda-24, `temp=1,0`, 100% no vistos, con pesos integrados y sin juez LLM.

| Modelo | Macro-24 | Micro-24 | Avg Tokens | TB21-Eval-24 | Professional (3) | Instructions (4) | Science (5) | Code & Tools (5) | 8K Kernel-24 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Base `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 83,74% | 83,60% (2.003) | 1.446 | 70,8% (17/24, 7 TO) | 84,5% | 87,0% | 79,1% | 84,8% | 0,0% (0/24) |
| `breadchonk-nano-95b` v3.0 | 84,90% | 84,85% (2.033) | 975 (-32,5%) | 83,3% (20/24, 2 TO) | 83,2% | 86,4% | 79,4% | 89,2% | 8,3% (2/24) |
| `breadchonk-nano-95b` v4.0 | 84,84% | 84,77% (2.031) | 907 (-37,2%) | 87,5% (21/24, 1 TO) | 82,5% | 84,1% | 79,8% | 90,4% | 16,7% (4/24) |
| `breadchonk-nano-95b` v5.0 (adaptador actual) | 85,33% | 85,18% (2.041) | 892 (-38,3%) | 91,67% (22/24, 5W/0L) | 85,9% | 88,3% | 80,1% | 88,0% | 12,5% (3/24) |

Benchmarks específicos del v5.0 citados en la model card: LegalBench 91,7%, FinQA 71,0%, IFEval 88,3%, LongBench v2 68,8%, RULER 100%, SuperGPQA 67,5%, ZebraLogic 98,8% (79/80). Intervalo de confianza del 95% para la mejora del Macro-24 frente al base: [+0,45%, +2,70%].

## Requisitos de hardware

- VRAM estimada para el adaptador: 139 MB en BF16 (tamaño del repositorio de 0,4 GB). La inferencia depende del modelo base NemoChonk-Nano-95B-A7B-Preview, cuyos requisitos concretos de VRAM no están disponibles en la información proporcionada.
- GPU recomendadas: el motor BreadGin exige `sm_80` (Ampere) o `sm_120`. Para el base de 95B en BF16 con MoE de 7B activos, orientativo: A100/H100/H200 para despliegues serios, y GPUs de consumo solo viables si se cuantiza el base (no confirmado para el adaptador).
- Viability en GPU de consumo: no disponible (depende del base, no confirmado).
- Opciones de despliegue: PEFT nativo, vLLM con `--enable-lora --max-lora-rank 64 --lora-modules breadchonk=chleba/breadchonk-nano-95b-lora`, y BreadGin (Rust + CUDA con hot-swap en caliente, 2× PP2 / PP4).
- Latencia y throughput: no disponibles. Hay métricas relacionadas con la eficiencia: 892 tokens medios por tarea en Matilda-24 (-38,3% vs base), reducción de timeouts en TB21 del 85,7% y de tokens de salida del 47,1%.

## Comparativa con modelos similares

| Modelo | Parámetros / arquitectura | Contexto | Macro-24 / TB21 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chleba/breadchonk-nano-95b-lora` (v5.0) | Adaptador LoRA sobre NemoChonk-Nano-95B (MoE, 95B / 7B activos) | Hasta 1M (BreadGin) | 85,33% / 91,67% | Mistral 5 Ecosystem Open-Weight License | HF + GitHub (BreadGin) |
| `chleba/breadchonk-nano-95b` (modelo fusionado) | Mismo base, pesos integrados | Igual | Igual que el adaptador (bitwise-verified) | Mistral 5 Ecosystem Open-Weight License | HF |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | MoE 95B / 7B activos | No disponible | 83,74% / 70,8% | Mistral 5 Ecosystem Open-Weight License | HF |
| `breadchonk-nano-95b` v4.0 / v3.0 | Versiones anteriores del adaptador | Igual | 84,84% / 87,5% y 84,90% / 83,3% | Igual | HF (tags v3.0, v4.0) |

Otros modelos comparables de terceros de la misma categoría (MoE open-weight de ~95B): no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license` con obligación de atribución ("2026 - Mistral"): puede imponer restricciones adicionales para uso comercial; conviene revisar LICENSE.md antes de desplegar en producción.
- No se especifican los idiomas soportados, por lo que el comportamiento multilingüe fuera del inglés no está verificado en la información disponible.
- Los benchmarks son autoinformados por el autor con su propio conjunto de evaluación (Matilda-24), sin juez LLM; no están validados de forma independiente.
- Riesgo de alucinación: no hay datos de calibración o de tasas de alucinación más allá de los benchmarks nombrados.
- Al ser un adaptador, cualquier sesgo o limitación del modelo base NemoChonk-Nano-95B-A7B-Preview se hereda; el adaptador no modifica los shards 2-4 (expertos enrutados MXFP4, ViT de visión y MTP-3).
- El rendimiento de `8K Kernel-24` es bajo (12,5%, 3/24) pese a la mejora frente al base (0%), lo que señala una debilidad concreta en tareas de kernels de 8K.
- El motor recomendado (BreadGin) requiere arquitecturas CUDA `sm_80` o `sm_120`; en GPUs fuera de ese rango habrá que recurrir a PEFT estándar o vLLM.
- Despliegue de 95B en BF16/MXFP4 exige hardware de datacenter; los requisitos exactos de VRAM no están publicados.
- El adaptador es «precisión agnóstica en BF16 nativo»: aplicar cuantización adicional al adaptador puede invalidar las garantías de pérdida nula reportadas (`max_alg_err = 4,37e-10`).

## Enlaces

- Modelo (adaptador): https://huggingface.co/chleba/breadchonk-nano-95b-lora
- Modelo fusionado: https://huggingface.co/chleba/breadchonk-nano-95b
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor de inferencia BreadGin: https://github.com/Chleba/breadgin
- Perfil GitHub del autor: https://github.com/Chleba
- Perfil Hugging Face del autor: https://huggingface.co/chleba
- Web del autor (CHD-Data): https://chdata.cz
- LinkedIn: https://www.linkedin.com/in/lukas-franek-82120423/
- Licencia: LICENSE.md (en el repositorio del modelo)
- Cita BibTeX: `@misc{breadchonk-nano-95b, title={chleba/breadchonk-nano-95b}, author={Lukas Franek and {CHD-Data}}, year={2026}, url={https://huggingface.co/chleba/breadchonk-nano-95b}}`
