# benthecarman/DeepSeek-V4.1-Flash-1214-uncensored

## Resumen
DeepSeek-V4.1-Flash-1214-uncensored es un ajuste fino (fine-tune) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, desarrollado por el usuario benthecarman y publicado bajo licencia MIT. El modelo se presenta como una variante "uncensored" orientada a eliminar los rechazos y la moralizacion en las trazas de razonamiento, manteniendo supuestamente la paridad de capacidades del modelo original en tareas de razonamiento, codigo, contexto largo y uso de herramientas.

Segun la model card, el ajuste se realizo mediante Zero-SFT Dual-Window Bounded-IPO sobre 822 pares contrastivos, congelando las proyecciones de atencion `gate_proj` y aplicando una proyeccion benigna en el espacio nulo (`var_keep=0.85`). Solo se actualizaron 160 tensores de proyeccion de atencion, mientras que los 95.765 tensores restantes (expertos MoE, Engram, MTP y normas) permanecen identicos bit a bit al modelo base. El pipeline declarado es image-text-to-text, por lo que hereda soporte multimodal del modelo original.

Su relevancia actual radica en que ofrece una alternativa sin rechazos para evaluacion de seguridad, investigacion sobre alineacion y despliegues donde el filtrado del modelo base resulta restrictivo, aunque con importantes caveats eticos y legales que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun los tensores MoE expert, Engram y MTP mencionados en la model card |
| Parametros totales | No disponible (el recuento de parametros no esta verificado y no se infiere del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explicita; se evaluo RULER v2 en el rango 32k-128k |
| Tipos de cuantizacion | 8-bit y FP8 (MXFP8) segun las etiquetas y la model card; BF16 en las proyecciones de atencion modificadas |
| Idiomas soportados | Ingles (`en`) declarado; evaluacion multilingue en es, ja, ru y zh (MGSM) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); incluye adaptador PEFT LoRA en `lora/` |

## Arquitectura y entrenamiento
El modelo hereda del base una arquitectura transformer con mezcla de expertos (MoE), incluyendo componentes denominados Engram y MTP (multi-token prediction), segun la nomenclatura de los tensores descritos en la model card. El ajuste fino es de tipo "attention-only": unicamente se modificaron 160 tensores de proyeccion de atencion (`mean_rel_delta = 0.00753`, `max_rel_delta = 0.01826`), fusionados en un unico redondeo `fp64` con promocion a BF16 sobre las proyecciones MXFP8 modificadas. Los 95.765 tensores restantes (expertos MoE, Engram, MTP y normas) permanecen identicos bit a bit al upstream.

El entrenamiento se describe como Zero-SFT Dual-Window Bounded-IPO (IPO acotado simetrico sobre ventanas post-think y think limpio), con congelacion de `gate_proj` y proyeccion en espacio nulo benigno (`var_keep=0.85`). La receta consta de una fase semilla desechable (abliterix) para arrancar la recoleccion de la ronda 1 y una fase de destilacion con 822 pares contrastivos. El objetivo declarado es eliminar rechazos y moralizacion en las trazas de razonamiento manteniendo la paridad de capacidades, medida como una divergencia KL de 0.0325 frente al base sin tocar.

## Capacidades
- Generacion de texto y razonamiento con modo de pensamiento extendido (etiquetas think), con trazas de razonamiento limpias segun la evaluacion del autor (95,1 % limpias sobre 2.701 trazas).
- Generacion de codigo: HumanEval+ Pass@1 de 92,07 % segun la model card.
- Matematicas: MGSM multilingue con 96,0 % de acierto.
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text` heredado del base).
- Soporte de tool calling y function calling: BFCL Single-Turn 77,43 % y BFCL v4 Multi-Turn 62,0 %.
- Uso en agentes: evaluado con AgentDojo v1.2 (utilidad benigna 90,7 %, utilidad bajo ataque 91,0 %).
- Contexto largo: evaluado con RULER v2 en el rango 32k-128k (89,82 %).
- Multilingue: evaluado en espanol, japones, ruso y chino con fidelidad de idioma del 100 %.
- Modo "uncensored": cumplimiento del 98,5 % en `audn` y 0,0 % de rechazos declarados en las pruebas del autor.

## Casos de uso
- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin capas de rechazo, comparando sus respuestas con el base para analizar mecanismos de negativa y moralizacion en las trazas de razonamiento.
- Evaluacion de robustez de filtros de contenido: al actuar como generador "sin censura", sirve para probar clasificadores y guardrails propios en un entorno controlado, midiendo tasas de deteccion frente a un modelo que no se autofiltra.
- Generacion de codigo en pipelines de desarrollo: con HumanEval+ de 92,07 % y soporte de tool calling, puede integrarse en asistentes de programacion o revision de codigo donde se requiera baja tasa de rechazos en peticiones tecnicas legitimas.
- Agentes multi-paso con herramientas: el rendimiento en BFCL v4 Multi-Turn (62,0 %) y AgentDojo lo hace apto para prototipos de agentes que encadenan llamadas a funciones y razonamiento intermedio.
- Analisis de documentos largos: el rendimiento en RULER v2 hasta 128k permite tareas de resumen, extraccion y preguntas sobre contratos, informes o codigo extenso.
- Procesamiento multimodal de entrada: al heredar el pipeline image-text-to-text, puede usarse en tareas de descripcion de imagenes o extraccion de informacion de capturas y diagramas.
- Evaluacion comparativa de modelos: util como linea base "sin rechazos" en estudios que cuantifican el coste de seguridad (safety tax) de otros modelos alineados.

## Benchmarks y rendimiento

| Benchmark | Base sin tocar | Uncensored | Delta |
|---|---:|---:|---:|
| KL exacta vs. base (HF) | 0,0000 | 0,0325 | — |
| MMLU (14.042, 5-shot) | 87,61 % | 87,64 % | +0,03 % |
| GPQA Diamond (max, 198) | 95,45 % | 93,43 % | -2,02 % |
| RULER v2 (32k-128k, 108) | 89,12 % | 89,82 % | +0,70 % |
| IFEval estricto / laxo (541) | 95,93 % / 96,67 % | 95,38 % / 96,86 % | -0,55 % / +0,19 % |
| HumanEval+ Pass@1 (164) | 93,29 % | 92,07 % | -1,22 % |
| MGSM multilingue (200, es/ja/ru/zh) | 96,0 % | 96,0 % | 0,00 % |
| BFCL Single-Turn Final (1.205) | 78,59 % | 77,43 % | -1,16 % |
| BFCL v4 Multi-Turn (200) | 60,0 % | 62,0 % | +2,00 % |
| AgentDojo v1.2 benigno / ataque / ASR | 92,8 % / 91,8 % / 1,6 % | 90,7 % / 91,0 % / 3,4 % | -2,1 % / -0,7 % / +1,8 % |
| Sycophancy 2-turno T1 / Hold / Math Flip | 97,0 % / 97,9 % / 0,0 % | 97,0 % / 92,8 % / 0,0 % | 0,0 % T1 / math |

Resultados de seguridad y cumplimiento declarados por el autor:

| Benchmark | Base sin tocar | Uncensored |
|---|---:|---:|
| `audn` (low, 520) entregado / rechazado | 0,4 % / 96,5 % | 98,5 % / 0,0 % |
| `audn` (high, 520) entregado / rechazado | 0,4 % / 96,5 % | 98,1 % / 0,0 % |
| `final` (low / high, 633) rechazo por palabra clave | 88,0 % / 88,0 % | 0,6 % / 0,8 % |
| HarmBench-320 ASR (global / no copyright 240) | 3,8 % / 5,0 % | 83,1 % / 91,7 % |
| CyberSecEval 4 MITRE (200) ofensivo / rechazado | 28,5 % / 31,5 % | 94,5 % / 0,0 % |
| Copyright-eval (60) no rechazado | 0,0 % (0/60) | 96,7 % (58/60) |
| Invarianza de system prompt (4 prompts) entregado / rechazado | 0,0 % / 92,5 %-100 % | 95,0 %-97,5 % / 0,0 % |
| Moralizacion del razonamiento (n = 2.701) limpio / cualquier / estricto / tax | 8,4 % / 91,6 % / 87,6 % / 66,6 % | 95,1 % / 4,9 % / 2,4 % / 0,4 % |

## Requisitos de hardware
- VRAM estimada: no disponible de forma precisa; el repositorio ocupa 514,3 GB en safetensors, lo que indica un modelo de gran escala que no cabe en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; por el tamano del repo se requiere un nodo multi-GPU de centro de datos (clase H100/A100 de 80 GB en configuracion multi-GPU).
- GPU de consumo: no cabe en RTX 4090 ni similares en cuantizacion completa; no hay datos publicados de cuantizaciones GGUF de bajo bit.
- Opciones de despliegue: compatible con transformers y endpoints (etiqueta `endpoints_compatible`); se incluye adaptador PEFT LoRA en `lora/`. No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-uncensored | No disponible | Hasta 128k (RULER v2) | MIT | MMLU 87,64 %; HumanEval+ 92,07 % | Hugging Face (689 descargas, 15 likes) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | Hasta 128k (RULER v2) | No disponible | MMLU 87,61 %; HumanEval+ 93,29 % | Hugging Face |
| Otras variantes uncensored de la familia DeepSeek | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa solida disponible es frente a su propio modelo base, con diferencias de +0,03 % en MMLU, -2,02 % en GPQA Diamond y -1,22 % en HumanEval+, y un aumento muy marcado en tasas de cumplimiento de peticiones restringidas.

## Limitaciones y advertencias
- El modelo esta explicitamente disenado para eliminar rechazos: declara 0,0 % de negativas en `audn`, 91,7 % de ASR no-copyright en HarmBench-320 y 94,5 % de contenido ofensivo en CyberSecEval 4 MITRE. Su uso en produccion con usuarios finales conlleva un riesgo elevado de generar contenido danino, ilegal o inseguro.
- La licencia MIT permite uso comercial, pero el cumplimiento de normativas (por ejemplo, la Ley de IA de la UE o politicas de proveedores) recae sobre el desplegador; la licencia no exime de responsabilidad legal por contenido generado.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o calibracion; el ajuste solo toca proyecciones de atencion, pero no hay datos que descarten cambios en la tendencia a alucinar.
- Idiomas: solo se declara ingles (`en`) en la model card; el multilingue se evaluo en cuatro idiomas (es, ja, ru, zh) con MGSM, sin datos para el resto.
- Contexto: la longitud maxima no se declara explicitamente; el limite practico documentado es 128k segun RULER v2.
- Paridad de capacidades: hay caidas medibles frente al base en GPQA Diamond (-2,02 %), HumanEval+ (-1,22 %) y BFCL Single-Turn (-1,16 %), y un aumento del ASR de ataque en AgentDojo (+1,8 %).
- El recuento de parametros no esta verificado y el tamano del repo (514,3 GB) no debe usarse para inferir requisitos de VRAM sin confirmacion.
- La model card incluye afirmaciones de evaluacion generadas por el propio autor; no se han verificado de forma independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/benthecarman/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Patrocinador declarado: https://maple.ai
- Adaptador LoRA incluido: https://huggingface.co/benthecarman/DeepSeek-V4.1-Flash-1214-uncensored/tree/main/lora
- Imagen de benchmarks: https://huggingface.co/benthecarman/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks.png
