# lavendercomputing/Holo4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Holo4-35B-A3B-GSQ-RCO-GGUF es un conjunto de cuantizaciones GGUF de precisión mixta por tensor de los pesos originales de `Hcompany/Holo4-35B-A3B`, un modelo de lenguaje y visión de tipo mixture-of-experts (MoE) orientado a Computer Use: interpretación de pantallas, interacción con interfaces gráficas y automatización de tareas en sistemas operativos. El modelo base lo desarrolla Hcompany y se construye sobre `Qwen/Qwen3.6-35B-A3B`, con ~35B parámetros totales, 8 expertos activos por token, vocabulario de 248.320 tokens y una ventana de contexto de 262.144 tokens. En OSWorld 2.0 alcanza un 30,9 % con un coste de 0,61 USD por tarea según la documentación del autor.

Este repositorio concreto no contiene el modelo original, sino cuatro builds GGUF (2,33 / 2,51 / 3,01 y 3,51 bits por peso) más una cabeza MTP cuantizada a Q8_0 para decodificación especulativa, todas generadas a partir del maestro BF16 del proveedor y destinadas a llama.cpp. Su relevancia radica en que permite ejecutar un VLM MoE de 35B en hardware muy limitado (desde 9,42 GiB) manteniendo la arquitectura `qwen35moe` y el proyector de visión BF16, algo especialmente útil para prototipado de agentes de escritorio en local.

La licencia Apache-2.0, tanto en el modelo base como en la cuantización, evita las restricciones no comerciales presentes en otros modelos de la familia Holo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia `qwen35moe` en llama.cpp), 40 bloques x 256 expertos enrutados, 8 activos por token, hidden 2048, intermedio de experto 512, componentes SSM |
| Parametros totales | 34.660.610.688 (~35B); los expertos enrutados representan ~93 % de los parámetros |
| Parametros activos | ~3B (8 de 256 expertos por token; denominación A3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF con precisión mixta GSQ-RCO-style: IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S para expertos; Q8_0, Q6_K, Q5_K para tensores fijos; router `ffn_gate_inp` en f32; normas y sesgos en fp32. Tiers: 2,33 / 2,51 / 3,01 / 3,51 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivos `.gguf`); el proyector de visión `mmproj` se distribuye aparte en BF16/F16 |
| Vocabulario | 248.320 tokens |
| Tamaño del repositorio | 50,2 GB (incluye el conjunto de cuantizaciones y el MTP) |
| Descargas / likes | 1.148 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo base combina bloques de atención y componentes SSM en una estructura MoE de 40 capas con 256 expertos enrutados por capa y 8 activos por token (hidden 2048, intermedio de experto 512). La matriz de importancia para la cuantización cubre 510 de las 512 matrices bidimensionales significativas; solo `token_embd` y `output` carecen de filas y se cuantizan con K-quants. El router (`ffn_gate_inp`) permanece en f32 porque llama.cpp no lo cuantiza, y `ffn_gate_inp_shexp` es un tensor 1-D. Los expertos enrutados concentran ~93 % de los parámetros y absorben la compresión mediante una escalera ponderada desde los bordes: en los tiers de 3,50 y 3,00 bpw, embeddings, output y expertos compartidos van en Q8_0, K/V en Q8_0 y Q/output/QKV/gate/ssm_out en Q6_K; en los tiers de 2,50 y 2,30 bpw, embeddings y output bajan a Q5_K, K/V, expertos compartidos y ssm_out a Q6_K, Q/output/QKV/gate a Q5_K y SSM alpha/beta a Q8_0.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada. Sí se documenta que la cuantización se denomina "GSQ-RCO-style" porque los motores publicados de GSQ/RCO emiten únicamente `compressed-tensors` de Hugging Face para GPUs sm_90+, por lo que no pueden generar GGUF directamente; este repositorio implementa un equivalente compatible en formato. El checkpoint del proveedor declara una cabeza MTP pero no incluye pesos `mtp.*`; el repositorio aporta como sustituto la cabeza MTP de `Qwen/Qwen3.6-35B-A3B` cuantizada a Q8_0, con tokenizer y dimensiones coincidentes. Las pruebas de aceptación greedy en CPU reportan un 51,4 % en un prompt factual (longitud media aceptada 2,52) y un 95,9 % en un prompt de código (media 3,85), elevando la generación de ~6,2 t/s a 9,45 t/s en el prompt de código.

## Capacidades

- Generación de texto y razonamiento de tipo conversacional, según la etiqueta `conversational` y las pruebas de humo realizadas.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante el proyector de visión BF16 suministrado aparte.
- Computer Use: interpretación de capturas de pantalla e interacción con interfaces de escritorio, tarea para la que el modelo fue entrenado (OSWorld 2.0 30,9 %).
- Inferencia multimodal en llama.cpp mediante `llama-mtmd-cli` con `--mmproj` y `--image`.
- Decodificación especulativa opcional con la cabeza MTP Q8_0 (`--spec-type draft-mtp`), compatible con las dimensiones y el tokenizer de los pesos Holo.
- Capacidades multilingües: no disponible (no se especifican idiomas en la documentación).
- Soporte de tool calling y function calling: no disponible.
- Modo thinking: no disponible (no se menciona en la documentación).
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatización de escritorio local: el modelo puede analizar capturas de pantalla y decidir acciones sobre interfaces gráficas gracias a su entrenamiento específico en Computer Use, desplegado en llama.cpp sobre una estación de trabajo con GPU consumer.
- Agentes de soporte con capturas de pantalla: para atención técnica que requiera interpretar el estado de una aplicación del usuario, el proyector de visión BF16 y la ventana de 262.144 tokens permiten mantener el historial completo de la sesión.
- Prototipado de pipelines multimodales en CI: los tiers IQ3_S (14,18 GiB) permiten validar prompts y evaluaciones de visión en runners con menos memoria de la que exige el BF16.
- Investigación en cuantización de precisión ultra-baja: los builds IQ2_XXS (9,42 GiB) sirven para medir la degradación de calidad de un MoE de 35B con expertos a 2 bits y comparar recetas de asignación de bits (2,33 frente a 2,51 bpw).
- Servidor de inferencia con decodificación especulativa: `llama-server` con la cabeza MTP Q8_0 acelera la generación en tareas de código, donde la aceptación medida llega al 95,9 % y el throughput sube de ~6,2 a 9,45 t/s en CPU.
- Evaluación comparativa de agentes de Computer Use: reproducción local de los resultados de OSWorld 2.0 a bajo coste por tarea sin depender de APIs externas.
- Generación de código asistida con contexto largo: la ventana de 262.144 tokens permite incluir repositorios o ficheros extensos en el prompt.
- Despliegue en equipos sin GPU dedicada: los tiers de 2 bits con llama.cpp en CPU dan salida coherente a velocidad reducida para pruebas y desarrollo.

## Benchmarks y rendimiento

La documentación del repositorio solo incluye la métrica de Computer Use del modelo base y mediciones de aceptación de la decodificación especulativa. No se publican resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar.

| Metrica | Valor |
|---|---|
| OSWorld 2.0 (modelo base Holo4-35B-A3B) | 30,9 % a 0,61 USD por tarea |
| Aceptación greedy MTP en CPU, prompt factual | 51,4 % (longitud media aceptada 2,52) |
| Aceptación greedy MTP en CPU, prompt de código | 95,9 % (longitud media aceptada 3,85) |
| Throughput en CPU, prompt de código, sin draft | ~6,2 t/s |
| Throughput en CPU, prompt de código, con draft MTP | 9,45 t/s |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/tamaño en disco por cuantización: IQ2_XXS 9,42 GiB (2,33 bpw); IQ2_S 10,15 GiB (2,51 bpw); IQ3_XXS 12,16 GiB (3,01 bpw); IQ3_S 14,18 GiB (3,51 bpw); cabeza MTP Q8_0 868 MiB.
- Proyector de visión: `mmproj.f16.gguf` BF16 obligatorio para entrada de imagen, además del fichero de cuantización.
- Cabe en GPU consumer: los cuatro tiers son compatibles con tarjetas de 16 GB (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090) y el tier IQ3_XXS con tarjetas de 12 GB; IQ2_XXS e IQ2_S pueden ejecutarse en tarjetas de 10-12 GB o en CPU.
- GPU recomendadas: RTX 4090 o RTX 4080 para los tiers IQ3 con margen para la caché KV en contexto largo; A100 40 GB o H100 para despliegue de servicio con contexto extenso y el proyector de visión.
- Opciones de despliegue: `llama-cli`, `llama-server` y `llama-mtmd-cli` de llama.cpp; cualquier motor compatible con GGUF de la arquitectura `qwen35moe`. El MTP se carga con `-md` en `llama-server`. No se documentan builds para vLLM, TGI u Ollama.
- Latencia y throughput: mediciones en CPU con llama.cpp, ~6,2 t/s sin draft y 9,45 t/s con draft MTP en el prompt de código. No se publican cifras de GPU.
- El coste en VRAM para contexto de 262.144 tokens no está cuantificado en la documentación; con cachés KV cuantizadas a Q8_0/Q6_K según el tier, prever memoria adicional significativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Holo4-35B-A3B-GSQ-RCO-GGUF (este) | 35B totales, ~3B activos | 262.144 | Apache-2.0 | Hugging Face, GGUF 2,33-3,51 bpw | OSWorld 2.0 30,9 % (modelo base); sin benchmarks de texto publicados |
| Hcompany/Holo4-35B-A3B (BF16 maestro) | 35B totales | 262.144 | Apache-2.0 | Hugging Face | Mismo modelo sin cuantizar; requiere hardware de mayor memoria |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos | 262.144 (arquitectura común) | no disponible en la información | Hugging Face | Modelo base del que se hereda el bloque MTP; sin métricas propias en esta ficha |
| Resto de la familia Holo (p. ej. 27B) | no disponible | no disponible | CC BY-NC (según la documentación del repositorio) | Hugging Face | Restricción no comercial |

## Limitaciones y advertencias

- Los tiers de 2 bits son agresivos por diseño: la propia documentación aconseja usar IQ3 para trabajos sensibles a la calidad.
- Las pruebas de visión no se repitieron en este repositorio; la inferencia de texto sí se verificó. El uso multimodal depende del `mmproj.f16.gguf` del repositorio del proveedor.
- La cabeza MTP es la del modelo Qwen base, no una cabeza entrenada por Hcompany: es un draft genérico validado contra estos pesos y puede degradar la aceptación en dominios poco representados.
- No hay evidencia sobre sesgos del modelo, idiomas soportados ni riesgo de alucinación en los datos disponibles; en despliegues de Computer Use conviene validar las acciones antes de ejecutarlas sobre sistemas reales.
- La pertenencia de la licencia Apache-2.0 está documentada para los pesos del proveedor y para este repositorio; las restricciones de uso comercial deben verificarse también en la licencia de `Qwen/Qwen3.6-35B-A3B`, no detallada aquí.
- El router `ffn_gate_inp` y las normas permanecen en f32, lo que incrementa ligeramente el tamaño de archivo frente a una cuantización uniforme.
- Al cargar el MTP es esperable una línea de log `borrow_shared_tensor`; el fichero no tiene `token_embd.weight` propio y no debe usarse como modelo independiente.
- La cuantización GSQ-RCO es un equivalente de formato, no la implementación original de los motores GSQ/RCO, por lo que los resultados numéricos pueden diferir de las evaluaciones publicadas de esos métodos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lavendercomputing/Holo4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Hcompany/Holo4-35B-A3B
- GGUF y proyector del proveedor: https://huggingface.co/Hcompany/Holo4-35B-A3B-GGUF
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Matriz de importancia: https://huggingface.co/mradermacher/Holo4-35B-A3B-i1-GGUF
- Paper GSQ: https://huggingface.co/papers/2604.18556
- Paper RCO: https://huggingface.co/papers/2605.00649
