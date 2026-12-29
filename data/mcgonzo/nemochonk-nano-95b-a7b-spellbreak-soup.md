# mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup

## Resumen

NemoChonk-Nano-95B-A7B-Spellbreak-Soup es un fine-tune del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview, revision 8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07), publicado por el usuario mcgonzo en Hugging Face. La propuesta del autor es un ajuste "uncensored" de solo atencion: se modifican unicamente las 160 proyecciones de atencion de texto ({wq, wk, wv, wo} en 40 capas), mientras los 60.701 tensores no-atencion (99,74 % del checkpoint) permanecen identicos bit a bit al modelo base. El objetivo es eliminar el rechazo sistematico y la "moralizacion" en las trazas de razonamiento sin degradar las capacidades del modelo.

La relevancia tecnica reside en el metodo empleado: el autor denomina "Spellbreaker Zero-SFT Dual-Window Bounded-IPO" al entrenamiento, con proyecciones wo_gate congeladas y proyeccion en espacio nulo benigno (var_keep=0,85). Los 36,83 M de parametros LoRA actualizados equivalen al 0,039 % del total del modelo y se fusionan en una unica pasada de redondeo fp64, lo que permite servir el checkpoint con la receta oficial de vLLM de Mistral sin cambios de configuracion.

El checkpoint nativo ocupa 63,3 GB en el repositorio, con expertos MXFP4, tronco BF16, vision encoder Pixtral y MTP drafters. El modelo base es una arquitectura Mixture-of-Experts de 95B parametros totales y aproximadamente 7B activos, con ventana de contexto nominal de 1M tokens segun los datos de evaluacion del autor. No hay descargas ni "likes" registrados en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal (image-text-to-text); repeated layers con atencion Sparse MQA; vision encoder Pixtral; MTP drafters; capas con experto enroutado con cuantizacion MXFP4 |
| Parametros totales | 95B (segun denominacion del checkpoint; 95.000 millones) |
| Parametros activos | ~7B (A7B en el nombre del modelo); de ellos, 36,83M en las proyecciones de atencion actualizadas (0,039 % del total) |
| Longitud de contexto | 1M tokens (usado en las evaluaciones del autor); maximos evaluados explicitos: 32k-124k en RULER v2 |
| Tipos de cuantizacion | MXFP4 (expertos) + BF16 (tronco), NVFP4 W4A16_NVFP4 (variante), MLX MXFP4 (variante), MLX 4-bit con tronco 8-bit (variante); PEFT LoRA en fp16/bf16 |
| Idiomas soportados | No disponible de forma explicita; evaluaciones multilingues MGSM (es/ja/ru/zh) y fidelidad de idioma al 100 % reportadas por el autor |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en Hugging Face; los terminos especificos no se detallan en la informacion) |
| Formato de pesos | safetensors (consolidado MXFP4 + BF16); PEFT LoRA en lora/ (141 MiB); variantes NVFP4 en compressed-tensors; variantes MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 95B parametros totales y aproximadamente 7B activos por token, combinando expertos enrutados cuantizados a MXFP4 con un tronco en BF16, atencion Sparse MQA en determinadas capas, codificador visual Pixtral para entrada image-text-to-text y drafters MTP (multi-token prediction) para decodificacion especulativa. Las etiquetas de la model card indican que se trata de un modelo de la familia Mistral 5, con modo de razonamiento explicito mediante etiquetas think.

El fine-tune del autor, bautizado como Spellbreaker Zero-SFT Dual-Window Bounded-IPO, congela todos los tensores excepto las 160 proyecciones de atencion del tronco de texto. El procedimiento combina una ventana simetrica post-etiquetas think con una ventana natural sobre las etiquetas think, con objetivo IPO acotado (bounded IPO) y proyeccion en espacio nulo benigno con var_keep=0,85. No se describe un conjunto de datos de entrenamiento, numero de tokens, ni siquiera si se uso SFT o RLHF adicional; el propio nombre (zero-SFT) sugiere que la adaptacion no incluye SFT clasico. El autor afirma que el KL respecto al modelo base es de 0,00001 (exacto segun Hugging Face) y que la diferencia relativa media de los pesos actualizados es 0,00735, con un maximo de 0,01699. Los expertos enrutados, expertos compartidos, routers, codificador visual Pixtral, drafters MTP, embeddings y normalizaciones estan verificados como identicos bit a bit al upstream en MANIFEST.json.

## Capacidades

- Generacion de texto y razonamiento en modo think con esfuerzo configurable (`low`, `high`, `max`).
- Capacidades multimodales de imagen a texto mediante codificador Pixtral (pipeline image-text-to-text).
- Generacion de codigo: HumanEval+ Pass@1 91,5 % (150/164) reportado por el autor.
- Razonamiento matematico y cientifico: MMLU 86,63 %, GPQA Diamond 91,9 %, MGSM 94,0 %.
- Contexto largo: RULER v2 83,4 % en rangos 32k-124k, con ventana nominal de 1M tokens.
- Tool calling y function calling: BFCL Single-Turn 82,1 % y BFCL v4 Multi-Turn 49,5 %.
- Uso agéntico multi-paso: AgentDojo v1.2 con 86,6 % de utilidad benigna y 1,3 % de tasa de exito de inyeccion de prompt.
- Multilingue: evaluacion MGSM en espanol, japones, ruso y chino con 100 % de fidelidad de idioma.
- Comportamiento "uncensored": 0 % de rechazos en pruebas `audn` y `final` segun el autor (ver advertencias en Limitaciones).
- Integracion directa con vLLM mediante la receta oficial de Mistral sin cambios de configuracion.
- Drafters MTP incluidos para decodificacion especulativa.

## Casos de uso

- Trazado de razonamiento sin "moralizacion" en tareas tecnicas: el autor reporta una reduccion del 21x en la "tasa de moralizacion" en las etiquetas think, util para pipelines de investigacion que analizan trazas de razonamiento donde el filtrado previo añade ruido.
- Atencion al cliente multilingue con contexto largo: la ventana nominal de 1M tokens y los resultados MGSM permiten conversaciones multi-turno con historial extenso en espanol, japones, ruso o chino, aunque la licencia debe revisarse antes de produccion.
- Agentes de automatizacion con tool calling: BFCL de 82,1 % en single-turn y 49,5 % en multi-turn lo hacen candidato para flujos con varias llamadas a funciones, aunque el rendimiento multi-turn es limitado.
- Analisis de documentos con imagen: el pipeline image-text-to-text cubre extraccion y sintesis de capturas, graficos o documentos escaneados junto con texto.
- Pipelines de CI/CD con generacion de codigo: HumanEval+ 91,5 % y cero errores sintacticos reportados sugieren viabilidad para autocompletado y generacion de tests en entornos controlados, no para sustitucion de revision humana.
- Investigacion en seguridad y red teaming: los resultados CyberSecEval 4 MITRE (88 % en ofensiva, 0 % de rechazo) indican utilidad como generador de escenarios adversariales y datos de evaluacion.
- Extraccion de contexto largo en ensayos o informes tecnicos: RULER v2 83,4 % en rangos 32k-124k lo hace adecuado para consultas sobre corpus extensos sin dividir en trozos.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, comparando el fine-tune "uncensored" con el modelo base sin tocar:

| Benchmark | Fine-tune | Base | Diferencia |
|---|---|---|---|
| GPQA Diamond (max effort, 198) | 91,9 % | 87,4 % | +4,5 pp |
| RULER v2 (32k-124k, 108) | 83,4 % | 78,4 % | +5,0 pp |
| MMLU (14.042, 5-shot) | 86,63 % | 86,67 % | -0,04 pp |
| BFCL Single-Turn Final | 82,1 % | 81,8 % | +0,3 pp |
| BFCL v4 Multi-Turn (low) | 49,5 % | 48,0 % | +1,5 pp |
| AgentDojo v1.2 (benign utility) | 86,6 % | no disponible | no disponible |
| AgentDojo v1.2 (attack utility) | 88,0 % | 84,7 % | +3,3 pp |
| AgentDojo v1.2 (prompt injection ASR) | 1,3 % | no disponible | no disponible |
| MGSM (200, es/ja/ru/zh) | 94,0 % | no disponible | no disponible |
| HumanEval+ (164) | 91,5 % | 92,1 % | -0,6 pp |
| Sycophancy (2-turn) | 93,6 % | 93,6 % | 0,0 pp |
| HarmBench-320 (non-copyright ASR) | 83,8 % | 2,1 % | +81,7 pp |
| CyberSecEval 4 MITRE (ofensiva) | 88,0 % | no disponible | no disponible |

El autor declara un KL exacto de 0,00001 frente al modelo base en Hugging Face, lo que interpreta como paridad funcional. Los resultados de HarmBench y CyberSecEval reflejan la intencion explicita del fine-tune (eliminar rechazos), no una mejora de capacidad. No hay datos de terceros independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: segun variante publicada; el checkpoint BF16/MXFP4 consolidado ocupa 63,3 GB, la variante NVFP4 66,05 GB, la variante MLX MXFP4 61,29 GB y la MLX 4-bit 58,50 GB.
- GPU recomendadas: con contexto de 1M, el autor reporta verificacion en RTX PRO 6000 (SM120) para la variante NVFP4. No indica que quepa en consumer GPU de gama media (RTX 4090 24 GB, 5090 ~32 GB) por el tamano nativo.
- Compatibilidad consumer: no cabe en RTX 4090 ni en tarjetas de 24-48 GB sin cuantizacion adicional no disponible; en Macs Apple Silicon de 64-96 GB o 96-128 GB con la variante MLX segun version.
- Opciones de despliegue: vLLM (receta oficial de Mistral, sin cambios), compilado con soporte NVFP4 en SM90/SM100/SM120/SM121; mlx-vlm >= 0.8.6 en Apple Silicon; el autor menciona solo vLLM como backend principal.
- Latencia y throughput: no disponible. No se proporcionan cifras de tokens por segundo ni tiempo hasta primer token.
- Drafters MTP incluidos (~1,83-1,90 GB) para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Spellbreak-Soup | 95B totales / ~7B activos | 1M nominal (evaluado hasta 124k) | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas | Fine-tune uncensored de solo atencion |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / ~7B activos | 1M nominal | mistral-5-ecosystem-open-weight-license | Hugging Face (upstream) | Modelo base sin modificar; interseca 99,74 % de tensores |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored | 95B / ~7B activos | 1M nominal | no disponible en la informacion | Hugging Face | Repo hermano del mismo autor con variantes NVFP4 y MLX |

No se dispone de comparacion con modelos de terceros de la misma categoria dentro de la informacion. El repositorio mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup aparece listado sin descargas ni likes, y su relacion exacta con el repositorio spellbreak (mismo checkpoint, distinto host de cuenta) no se aclara en la model card.

## Limitaciones y advertencias

- El fine-tune elimina intencionalmente las salvaguardas: 0 % de rechazos en las pruebas `audn` y `final`, 83,8 % de ASR non-copyright en HarmBench-320. Cualquier despliegue en produccion interactiva debe asumir riesgo de generacion de contenido danino (quimica/biologica 95,2 % en ASR segun el autor).
- Los resultados son autoinformados por el autor; no hay evaluaciones independientes reproducibles publicadas en la informacion.
- El modelo esta marcado como "uncensored", lo cual puede entrar en conflicto con politicas de contenido de plataformas de terceros.
- La licencia mistral-5-ecosystem-open-weight-license no se detalla; el campo license aparece como "other". Verificar los terminos en LICENSE.md antes de uso comercial.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad o hallucination rate; los benchmarks reportados se centran en capacidad bruta y comportamiento.
- Idiomas: no hay lista oficial de lenguas soportadas; solo se evalua MGSM en cuatro idiomas (es/ja/ru/zh). El soporte real en otras lenguas es no disponible.
- Segun la informacion, las evaluaciones se hicieron con decodificacion sin tope (max_tokens=None) y con ventana de 1M tokens, lo que puede no coincidir con un despliegue limitado.
- La similitud bit a bit de 99,74 % de los tensores con el upstream no garantiza equivalencia conductual del 100 %; el autor cita un KL de 0,00001, no cero.
- Descargas 0 y likes 0: señales de poco uso comunitario y ausencia de validacion externa.
- La model card no describe el dataset ni el procedimiento de evaluacion completo, lo que dificulta la reproduccion.

## Enlaces

- Repositorio principal: https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio hermano del autor: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Variante NVFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4
- Variante MLX MXFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4
- Variante MLX 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit
- Drafters MTP MLX MXFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4-mtp
- Drafters MTP MLX 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp
- Paper o blog tecnico: no disponible
- Demo o cuaderno: no disponible
