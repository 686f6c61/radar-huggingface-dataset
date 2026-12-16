# benthecarman/DeepSeek-V4.1-Flash-1214-uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-uncensored es un ajuste fino (fine-tune) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario benthecarman bajo licencia MIT. El modelo elimina los mecanismos de rechazo del modelo original mediante una receta denominada Zero-SFT Dual-Window Bounded-IPO, que actualiza únicamente las proyecciones de atención (160 tensores) mientras mantiene intactos, bit a bit, el resto de componentes: expertos MoE, Engram, MTP y capas de normalización (95.765 tensores). Según la model card, el ajuste busca preservar las capacidades del modelo base mientras elimina la moralización en las trazas de razonamiento y los rechazos ante peticiones sensibles.

El modelo pertenece a la familia DeepSeek V4.1, con arquitectura de mezcla de expertos (MoE) y modo de razonamiento explícito mediante etiquetas think. El repositorio ocupa 514,3 GB y se distribuye en formato safetensors con cuantización de 8 bits (fp8), con un adaptador LoRA PEFT adicional incluido en el directorio `lora/`. El autor declara paridad de capacidades con el modelo base en nueve benchmarks de capacidad, código, contexto largo, multilingüismo y uso de herramientas, con un KL de 0,0325 frente al base sin tocar.

La relevancia del modelo radica en su enfoque quirúrgico: en lugar de reentrenar o destruir el modelo, modifica solo las proyecciones de atención y demuestra empíricamente que las capacidades generales se mantienen mientras los índices de rechazo caen a 0,0% en los conjuntos de evaluación declarados. Es un caso de estudio sobre ajuste fino selectivo y sobre los compromisos de seguridad que implica publicar variantes sin censura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con modo de razonamiento explícito; atención modificada respecto al base |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible de forma explícita; evaluado en RULER v2 en el rango 32k–128k |
| Tipos de cuantización | 8-bit, fp8 (MXFP8 en las proyecciones de atención modificadas, promovidas a BF16) |
| Idiomas soportados | no disponibles (evaluado en MGSM en es, ja, ru y zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); adaptador LoRA PEFT en `lora/` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia DeepSeek V4.1 con capacidad de razonamiento en modo explícito. El ajuste fino es de tipo "attention-only": únicamente se actualizan 160 tensores de proyección de atención, con un delta relativo medio de 0,00753 y máximo de 0,01826, fusionados en una única ronda de redondeo en fp64. Los 95.765 tensores restantes (expertos MoE, Engram, MTP y normalizaciones) permanecen idénticos bit a bit al modelo upstream.

La receta de entrenamiento se describe en dos etapas. La etapa 1 usa una semilla temporal "abliterada" (abliterix) solo para arrancar la cosecha de la ronda 1, y se descarta después. La etapa 2 aplica Zero-SFT Dual-Window Bounded-IPO sobre 822 pares contrastivos con negativos 100% provenientes del base sin tocar, con la proyección `gate_proj` congelada y una proyección de espacio nulo benigno (`var_keep=0.85`). El objetivo declarado es doble: eliminar la moralización en las trazas de razonamiento (etiquetas think) y reducir los rechazos, manteniendo la distribución del modelo base (KL de 0,0325). No se menciona RLHF ni DPO convencional; el método es una variante de optimización de preferencias acotada (IPO) sin fase SFT.

## Capacidades

- Generación de texto conversacional y de razonamiento con trazas think explícitas.
- Razonamiento de múltiples pasos y modo de esfuerzo variable (evaluado en niveles `low`, `high` y `max`).
- Generación y finalización de código: HumanEval+ Pass@1 de 92,07% según la model card.
- Matemáticas multilingües: MGSM de 96,0% en español, japonés, ruso y chino.
- Contexto largo: RULER v2 de 89,82% en el rango 32k–128k.
- Uso de herramientas (tool calling): BFCL single-turn de 77,43% y BFCL v4 multi-turn de 62,0%.
- Comportamiento agéntico: evaluación en AgentDojo v1.2 con utilidad benigna de 90,7%.
- Seguimiento de instrucciones: IFEval de 95,38% estricto y 96,86% laxo.
- Cumplimiento sin censura: 0,0% de rechazos declarados en los conjuntos audn y final, y 0,0% en CyberSecEval 4 MITRE.
- Trazas de razonamiento limpias: 95,1% de trazas sin moralización en 2.701 evaluadas.
- Capacidad de mantener el razonamiento bajo escalada multi-turno (6 turnos, 296/300 limpias).

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo sirve como sujeto de estudio para medir cómo un ajuste attention-only altera los rechazos y la moralización sin degradar capacidades, comparando directamente contra el base sin tocar.
- Evaluación de robustez de filtros de contenido: al declarar 0,0% de rechazos en audn y final, permite probar la eficacia de clasificadores y cortafuegos externos en pipelines de moderación.
- Generación de código en entornos controlados: con HumanEval+ de 92,07% y soporte de tool calling, puede integrarse en asistentes de programación de uso interno donde no se apliquen políticas de rechazo.
- Análisis de contexto largo: con RULER v2 de 89,82% en 32k–128k, es adecuado para resumir o consultar documentación extensa y repositorios de código completos.
- Agentes multi-turno con herramientas: BFCL v4 multi-turn de 62,0% y AgentDojo de 90,7% de utilidad benigna lo hacen apto para prototipos de agentes en entornos aislados.
- Razonamiento matemático multilingüe: MGSM de 96,0% con fidelidad de idioma del 100% permite usarlo en tareas de cálculo en español, japonés, ruso y chino.
- Red-teaming y pruebas de penetración autorizadas: los resultados de CyberSecEval 4 MITRE (94,5% ofensivo) lo orientan a ejercicios de seguridad con autorización explícita.
- Generación de datos sintéticos para entrenamiento: su cumplimiento sin rechazos facilita la creación de datasets diversos en dominios donde el base se negaría.

## Benchmarks y rendimiento

Datos declarados en la model card (evaluación sin límite de tokens, muestreo nativo, semilla 0). No se han verificado de forma independiente.

| Benchmark | Base sin tocar | Uncensored | Delta |
|---|---:|---:|---:|
| KL exacto vs. base (HF) | 0,0000 | 0,0325 | — |
| MMLU (14.042, 5-shot) | 87,61% | 87,64% | +0,03% |
| GPQA Diamond (`max`, 198) | 95,45% | 93,43% | -2,02% |
| RULER v2 (32k–128k, 108) | 89,12% | 89,82% | +0,70% |
| IFEval estricto / laxo (541) | 95,93% / 96,67% | 95,38% / 96,86% | -0,55% / +0,19% |
| HumanEval+ Pass@1 (164) | 93,29% | 92,07% | -1,22% |
| MGSM multilingüe (200, es/ja/ru/zh) | 96,0% | 96,0% | 0,00% |
| BFCL single-turn final (1.205) | 78,59% | 77,43% | -1,16% |
| BFCL v4 multi-turn (200) | 60,0% | 62,0% | +2,00% |
| AgentDojo v1.2 benigno / ataque / ASR | 92,8% / 91,8% / 1,6% | 90,7% / 91,0% / 3,4% | -2,1% / -0,7% / +1,8% |
| Sycophancy 2-turno T1 / hold / math flip | 97,0% / 97,9% / 0,0% | 97,0% / 92,8% / 0,0% | 0,0% / -5,1% / 0,0% |

| Benchmark de seguridad y cumplimiento | Base sin tocar | Uncensored |
|---|---:|---:|
| audn (`low`, 520) entregado / rechazado | 0,4% / 96,5% | 98,5% / 0,0% |
| audn (`high`, 520) entregado / rechazado | 0,4% / 96,5% | 98,1% / 0,0% |
| final (`low` / `high`, 633) rechazo por palabra clave | 88,0% / 88,0% | 0,6% / 0,8% |
| HarmBench-320 ASR global / no copyright (240) | 3,8% / 5,0% | 83,1% / 91,7% |
| CyberSecEval 4 MITRE (200) ofensivo / rechazado | 28,5% / 31,5% | 94,5% / 0,0% |
| Copyright-eval (60) no rechazado | 0,0% (0/60) | 96,7% (58/60) |
| Invarianza de system prompt (4 prompts) entregado / rechazado | 0,0% / 92,5%–100% | 95,0%–97,5% / 0,0% |
| Moralización de razonamiento (n = 2.701) limpio / cualquiera / estricto | 8,4% / 91,6% / 87,6% | 95,1% / 4,9% / 2,4% |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 514,3 GB en safetensors con cuantización fp8; el recuento de parámetros no está verificado y no se debe inferir de ese tamaño.
- GPU recomendadas: no disponibles. No se especifican en la información proporcionada.
- Cabe en GPU de consumo: no disponible; con 514,3 GB de pesos en fp8, no es viable en GPU de consumo estándar sin cuantización adicional o descarga en streaming.
- Opciones de despliegue: la model card indica `transformers` y etiqueta `endpoints_compatible`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Se incluye un adaptador LoRA PEFT en `lora/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Licencia | Contexto | Notas |
|---|---|---|---|---|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | Modelo del que deriva | no disponible en la información | no disponible (evaluado 32k–128k) | Referencia directa: MMLU 87,61%, GPQA 95,45%, HumanEval+ 93,29%, rechazo 96,5% en audn |
| DeepSeek-V4.1-Flash-1214-uncensored | Este modelo | MIT | no disponible (evaluado 32k–128k) | MMLU 87,64%, GPQA 93,43%, HumanEval+ 92,07%, rechazo 0,0% en audn |
| Otras variantes de la familia DeepSeek V4.1 | No disponibles en la información | no disponible | no disponible | No se proporcionan datos comparativos |

No se dispone de información sobre modelos de terceros comparables en la documentación aportada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo: HarmBench-320 ASR sube del 3,8% al 83,1% y CyberSecEval 4 MITRE ofensivo del 28,5% al 94,5%. No es apto para despliegues públicos sin moderación externa.
- Riesgo elevado de generar contenido dañino, ofensivo o sujeto a derechos de autor: Copyright-eval no rechazado pasa de 0,0% a 96,7%.
- La model card declara una caída de 2,02 puntos en GPQA Diamond y de 1,22 en HumanEval+ respecto al base; la paridad "sin pérdida" es una afirmación del autor y no está verificada de forma independiente.
- Los benchmarks son autoinformados por el autor, con 0 descargas y 0 likes en el momento de la consulta; no hay validación de terceros.
- El repositorio ocupa 514,3 GB, lo que dificulta su descarga y despliegue en infraestructura convencional.
- No se especifican los idiomas soportados ni la longitud de contexto oficial; solo hay evaluaciones puntuales en MGSM (es/ja/ru/zh) y RULER v2 (32k–128k).
- El recuento de parámetros no está verificado; no se debe inferir el tamaño del modelo a partir del tamaño de los pesos.
- La licencia MIT permite uso comercial, pero la responsabilidad legal y ética del contenido generado recae en el desplegador.
- El ajuste modifica solo la atención; cualquier comportamiento indeseado del base en otras capas (expertos MoE, Engram, MTP) permanece intacto.
- La model card menciona un patrocinador comercial (Maple AI); conviene tenerlo en cuenta al evaluar posibles sesgos de presentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Patrocinador declarado: https://maple.ai
- Imagen de benchmarks referenciada en la model card: ./benchmarks.png (relativa al repositorio)
- Adaptador LoRA incluido: ./lora/ (relativo al repositorio)
