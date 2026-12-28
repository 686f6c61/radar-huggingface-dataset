# azhu050/Agent-Venus-35BA3B-Radiance-IQ4R-V4-DFlash2

## Resumen

Agent-Venus-35BA3B-Radiance-IQ4R-V4-DFlash2 es una cuantización en formato `.rad` (Radiance) del modelo `inclusionAI/Agent-Venus-35BA3B`, un fine-tune orientado a uso agéntico de la arquitectura Qwen4-35B-A3B, que es un modelo MoE (Mixture of Experts) con 35 mil millones de parámetros totales y 3 mil millones activos por token. La ficha pertenece al usuario `azhu050` y se apoya en la receta `StillDeadcode/qwen4-35b-a3b-iqr-v4`, recalibrada de forma nativa sobre Agent-Venus-35BA3B.

El paquete incluye el trunk cuantizado en `i8` con rotación FWHT, los expertos enrutados en un esquema híbrido GPTQ/TCQ con grupos de 128 filas, la tabla PLE en `fp8_e4m3` y un drafter especulativo `incoai/Qwen4-35B-A3B-DFlash2` integrado con `fp4_e2m1`. El resultado es un único contenedor de 40,52 GiB que permite ejecutar un modelo agéntico multimodal de 35B con contexto de hasta 204,8K tokens en GPUs de consumo de 20 GiB de VRAM.

Su relevancia radica en la combinación de cuantización agresiva (4 bits en expertos enrutados), decodificación especulativa nativa y colocación tiered de expertos en RAM del host, lo que hace viable en un RX 7900 XT de 20 GiB un modelo que en BF16 exigiría del orden de 70 GiB solo para pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con torre de visión y tabla PLE (n-gram) |
| Parametros totales | 35B (35BA3B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Verificado a 131K y 204,8K tokens (204.800 en config de ejemplo) |
| Tipos de cuantizacion | Expertos enrutados: GPTQ `u4` + TCQ `tcq=16` (grupos de 128 filas); trunk y expertos shared: `i8` con `group=128`, `fwht128`, escala `bf16`; `output.weight`: `i8` sin rotar; tabla PLE: `fp8_e4m3`; drafter: lineales `fp4_e2m1` + draft head `u2` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (Radiance, `stilldeadcode/radiance:2.13.0`), 40,52 GiB (43.512.446.976 bytes); fichero `.recipe` y `.rad.sha256` adjuntos |

## Arquitectura y entrenamiento

El modelo base `inclusionAI/Agent-Venus-35BA3B` es un fine-tune agéntico de Qwen4-35B-A3B, una arquitectura MoE con 35B de parámetros totales y 3B activados por token, que integra torre de visión y una tabla PLE (n-gram) para embeddings posicionales/lexicales. La cuantización se ha realizado con `rad-convert` y `libquant.so` de Radiance 2.13.0, aplicando la receta `qwen4-35b-a3b-iq4r-v4-df2` de `StillDeadcode` recalibrada nativamente sobre Agent-Venus-35BA3B.

La calibración se ejecutó con un forward pass True-BF16 más E4M3 PLE sobre 448 documentos y 1.338.165 tokens (`calib_v3_768k` + `calib_train_512k`), capturando Hessianos `RADGRAM2` nativos en las 40 capas (trunk, `ffn_down_exps` agrupado y por experto, y `ffn_gate_up_exps`). Se protegieron en BF16 los 32 expertos super-outlier superiores (top-4 en las 8 capas de mayor energía según `trace(X^T X)`), evitando degradar los expertos más sensibles. Los expertos enrutados usan códigos puros, TCQ con `tcq_gain=1.12`, `damp=0.01`, `tcq_order=1`, `tcq_rows=128` y `tcq_code=mad`, con transformación FWHT de 128; el trunk y los expertos shared se cuantizaron en `i8` con grupos de 128 y rotación FWHT. La tabla PLE se ajustó de forma exacta en `fp8_e4m3` (escala 0,005126953125, absmax 2,296875 verificado).

Como innovación destacada, el paquete incorpora el drafter especulativo `incoai/Qwen4-35B-A3B-DFlash2` con ventana adaptativa (`draft-window: adaptive`) y hasta 15 tokens especulativos (`num-speculative-tokens: 15`), lo que acelera la decodificación en entornos con ancho de banda de memoria reducido. La verificación del autor sobre un AMD RX 7900 XT (20 GiB, `gfx1100`) más 64 GiB de RAM confirma carga sin avisos y funcionamiento de generación en streaming, tool calling nativo y visión con la torre en RAM.

## Capacidades

- Generación de texto en streaming con contexto largo (verificado hasta 204,8K tokens).
- Tool calling / function calling nativo, verificado en la build de prueba.
- Visión: torre multimodal integrada y colocable en RAM (`vision-tower-placement: ram`).
- Uso agéntico y razonamiento multi-paso derivado del fine-tune Agent-Venus.
- Decodificación especulativa integrada con drafter DFlash2 (hasta 15 tokens draft, ventana adaptativa, `draft-coupling: on`).
- Colocación tiered de expertos: los expertos enrutados pueden residir parcialmente en RAM del host (`expert_tiered`).
- Soporte de KV cache cuantizada `i8` para reducir huella en VRAM.
- Capacidades multilingües y de matemáticas/código: no documentadas en la información disponible.

## Casos de uso

- Agente de automatización de herramientas: con tool calling nativo y contexto de 204,8K, el modelo puede mantener una sesión agéntica con el histórico completo de llamadas y observaciones sin truncado, integrándose en orquestadores tipo bucle ReAct.
- Asistente de código en IDE o pipelines de CI: el soporte de function calling permite exponer herramientas de compilación, ejecución de tests y control de versiones; el drafter especulativo reduce la latencia en respuestas cortas típicas de autocompletado.
- Análisis de documentos largos con imágenes: combinando contexto de 204,8K con torre de visión en RAM, se pueden procesar informes extensos con tablas y gráficos en una sola pasada.
- Atención al cliente multi-turno: la colocación en 20 GiB de VRAM más RAM de host permite servir un MoE de 35B en hardware de consumo, manteniendo conversaciones largas con KV cache `i8` y prefix caching opcional (config de ejemplo de 2560 MiB).
- Agente de investigación web: el modelo puede encadenar búsquedas, resumir resultados y citar fuentes gracias a la ventana larga; el uso de `max-num-seqs: 1` en la config de referencia lo orienta a uso interactivo individual.
- Generación de código con razonamiento multi-paso en entornos con VRAM limitada: al residir los expertos enrutados parcialmente en RAM del host, es posible ejecutarlo en un RX 7900 XT o GPU equivalente de 20 GiB, cuando el modelo BF16 exigiría del orden de 70 GiB.
- Procesamiento por lotes en el host: la colocación `ngram-placement: disk` y `embedding-placement: ram` permite priorizar memoria para el trunk y expertos hot, útil en tareas offline donde la latencia importa menos que la viabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única verificación aportada es funcional: carga limpia (`FINDINGS -- 0 warnings`) en RX 7900 XT con 131K (16,46 GiB VRAM, 1,90 GiB de expertos en host RAM) y 204,8K (15,50 GiB VRAM, 2,85 GiB de expertos en host RAM, 19,07 GiB de PLE mapeada), además de generación en streaming, tool calling y visión operativos.

## Requisitos de hardware

- VRAM estimada: 16,46 GiB a 131K tokens; 15,50 GiB a 204,8K tokens según la verificación del autor, con 19,07 GiB de PLE mapeada y 1,90–2,85 GiB de expertos en RAM del host.
- RAM del host estimada: 64 GiB recomendados (64 GiB usados en la verificación); la config de ejemplo reserva un host-pool de 4096 MiB.
- GPU verificada: AMD RX 7900 XT (20 GiB, `gfx1100`). GPUs NVIDIA equivalentes de 20–24 GiB (por ejemplo RTX 4090) serían compatibles en principio, aunque no se documenta verificación en la información disponible.
- GPUs de datacenter (A100, H100): no se documenta compatibilidad específica; el formato `.rad` está asociado a la engine Radiance 2.13.0.
- Opciones de despliegue: Radiance (`stilldeadcode/radiance:2.13.0`) con `rad-convert`/`libquant.so`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: no disponibles como números; se describe la decodificación especulativa con 15 tokens draft y ventana adaptativa como mecanismo de aceleración.
- Advertencia: la configuración de ejemplo usa `max-num-seqs: 1` y `max-num-batched-tokens: 2048`, orientada a un único usuario concurrente.

## Comparativa con modelos similares

| Modelo | Parámetros (totales/activos) | Contexto | Cuantización/Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-Radiance-IQ4R-V4-DFlash2 | 35B / 3B | 204,8K verificado | `.rad`, expertos 4-bit TCQ, trunk i8, PLE fp8 | Apache-2.0 | HF (`azhu050`) |
| inclusionAI/Agent-Venus-35BA3B (base) | 35B / 3B | No disponible | Pesos originales (BF16 según calibración) | Apache-2.0 | HF |
| StillDeadcode/qwen4-35b-a3b-iqr-v4 | 35B / 3B | No disponible | Receta IQ4R-V4 sobre base Qwen4, sin Agent-Venus | No disponible | HF |
| incoai/Qwen4-35B-A3B-DFlash2 | Drafter especulativo | No disponible | `fp4_e2m1` + `u2` | No disponible | HF |

La comparativa se limita a la familia directamente referenciada; no se dispone de datos de benchmarks que permitan contrastar rendimiento frente a otras alternativas.

## Limitaciones y advertencias

- Es una cuantización de 4 bits en expertos y `i8` en trunk: la pérdida frente al modelo BF16 base no está cuantificada en la información disponible.
- La verificación se ha realizado en un único perfil de hardware (RX 7900 XT con 64 GiB RAM); el rendimiento en otras GPUs o ausencia de RAM suficiente no está documentado.
- El formato `.rad` requiere la engine Radiance 2.13.0; no existen ficheros GGUF ni safetensors en el repositorio, lo que limita la portabilidad a vLLM, llama.cpp u Ollama.
- El ajuste de la config de ejemplo fuerza `max-num-seqs: 1`; el despliegue concurrente exigiría más VRAM y no está validado.
- La tabla PLE se mapea desde disco (19,07 GiB en el caso de 204,8K); un almacenamiento lento puede degradar la latencia de arranque y de acceso.
- No se especifican idiomas soportados ni sesgos conocidos del modelo base en la información disponible.
- La licencia es Apache-2.0, que incluye el `LICENSE` original de inclusionAI; se debe conservar la atribución.
- Las puntuaciones de benchmarks y evaluciones de calidad no están publicadas, por lo que no es posible validar la degradación del proceso de cuantización frente al modelo base.
- El modelo es un fine-tune agéntico y puede alucinar en tareas de razonamiento o producción de código; no hay datos de tasas de alucinación disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/azhu050/Agent-Venus-35BA3B-Radiance-IQ4R-V4-DFlash2
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Receta de cuantización: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Drafter especulativo: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Engine Radiance: https://radiance.stilldeadco.de/
- Autor de la receta/engine: https://huggingface.co/StillDeadcode
