# Cold-ServeLabs/Kessan-15B-A2.5B

## Resumen

Kessan-15B-A2.5B es un adaptador LoRA (PEFT) desarrollado por Cold-Serve Labs que se aplica sobre el modelo base `openbmb/MiniCPM5-15B-A2.5B`, un transformer MoE de 15B parámetros totales con 2,5B activos por token. El adaptador especializa el modelo en la lectura de informes financieros corporativos japoneses (有価証券報告書, presentados vía EDINET) y en análisis fundamental de acciones: cribado deep-value, cálculo de NCAV net-net, FCF yield y DCF a cinco años.

El problema que aborda es concreto: los modelos generalistas pequeños filtran caracteres chinos simplificados en la prosa financiera japonesa (el autor reporta un 40,0% de casos en EDINET-Bench), generan respuestas excesivamente largas (794-1.092 tokens de media) que agotan el tiempo en el 32,5% de los informes de previsión de resultados, e inventan cifras de mercado (PER, PBR, precios objetivo DCF) cuando solo disponen del informe. Kessan corrige estos comportamientos preservando el tool calling nativo del modelo base.

El adaptador es notablemente ligero: 16,48 MB en formato GGUF o 33 MB en PEFT, y se distribuye bajo licencia Apache 2.0. Está pensado para ejecutarse en una única GPU de consumo de 12-16 GB de VRAM junto con el modelo base cuantizado a Q4_K_M (8,5 GiB), lo que permite cribados masivos de informes EDINET de forma local y sin coste marginal por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE MiniCPM5-15B-A2.5B |
| Parametros totales | 8.626.176 (adaptador); 15B en el modelo base |
| Parametros activos | 2,5B por token (modelo base MoE) |
| Longitud de contexto | 524K nativo en el modelo base; benchmarks locales medidos a 4.096-8.192 |
| Tipos de cuantizacion | GGUF Q4_K_M para el base; adaptador GGUF de 16,48 MB y PEFT de 33 MB |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), GGUF (adaptador y versión fusionada) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openbmb/MiniCPM5-15B-A2.5B`, un modelo Mixture-of-Experts con 15B parámetros totales y 2,5B activos por token, que conserva su columna vertebral de razonamiento y su mecanismo nativo de tool calling basado en etiquetas XML de función. Kessan deja intactos todos los expertos enrutados y los embeddings del modelo base, por lo que la ventana de contexto larga (524K) y la capacidad de razonamiento subyacente se mantienen.

El entrenamiento se realizó mediante fine-tuning supervisado (SFT) con un dataset propio, `Kessan-EDINET-Quant-SFT`, de 1.060 filas verificadas ("clean-room"). No se detalla en la información disponible el número de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. La innovación principal es la corrección del sesgo de filtración de caracteres chinos simplificados en la escritura financiera japonesa y la reducción de la verbosidad, manteniendo el tool calling nativo (6/6 preservados; en 37 tareas de valoración difíciles invocó herramientas en 34, con 0 errores de ejecución).

## Capacidades

- Lectura y comprensión de informes anuales japoneses (有価証券報告書) y documentos EDINET.
- Análisis fundamental: cribado deep-value, cálculo de NCAV net-net, FCF yield y DCF a cinco años.
- Generación de prosa financiera en japonés limpio, sin filtración de caracteres chinos simplificados (0/50 en JFinQA).
- Respuestas más concisas que el modelo base (3x-5,8x más cortas).
- Tool calling nativo mediante etiquetas XML de función, preservado del modelo base.
- Integración con un toolkit Python de cero dependencias (`tools/kessan_mcp_tools.py`) para cálculos deterministas de valoración y datos de mercado.
- Capacidades bilingües japonés-inglés: resúmenes estructurados en inglés junto a cálculos exactos.
- Razonamiento multi-paso orientado a flujos de análisis de inversión.

## Casos de uso

- Cribado masivo de informes EDINET: procesar 50-200 informes anuales japoneses en local y reducirlos a 3-5 finalistas con cifras NCAV, múltiplos y DCF auditadas por Python, gracias al bajo coste marginal y a la ventana de contexto larga.
- Análisis de valor net-net: identificar empresas con balance net-net mediante el cálculo determinista de NCAV respaldado por el toolkit Python, evitando que el modelo invente cifras.
- Inversión en valor en pequeñas y medianas capitalizadas japonesas: analizar reformas de gobernanza del TSE (PBR < 1x) y balances con alta caja a partir de las divulgaciones originales.
- Pipeline de dos niveles con modelo en la nube: usar Kessan localmente para el cribado cuantitativo y entregar solo las fichas de finalistas limpias a un modelo frontera para el análisis cualitativo del foso competitivo y la tesis final.
- Investigación con privacidad: mantener listas de seguimiento privadas, filtros de cribado personalizados y supuestos de valoración internos completamente offline en una GPU de consumo.
- Asistente para inversores individuales japoneses: consultas sobre tablas financieras japonesas (JFinQA) con respuestas en japonés limpio y concisas en una única GPU.
- Automatización de extracción de datos de informes: combinar la comprensión del informe con calculadoras Python deterministas para conversiones contables de 13-14 dígitos en yenes y DCF compuesto a cinco años.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Filtracion de caracteres chinos (JFinQA) | 0/50 |
| Filtracion de caracteres chinos (EDINET-Bench, base) | 40,0% de informes |
| Timeout en previsiones de resultados (EDINET-Bench, base) | 32,5% |
| Longitud media de respuesta (base) | 794-1.092+ tokens |
| Reduccion de longitud vs. base | 3x-5,8x mas corta |
| Tool calling nativo preservado | 6/6 |
| Invocacion de herramientas en tareas de valoracion | 34 de 37 |
| Errores de ejecucion de herramientas | 0 |
| Decodificacion (iGPU AMD Radeon 8060S, Vulkan llama.cpp) | 83-90 tok/s |
| Prefill de prompt | hasta 1.585 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,5 GiB en total a contexto de 8K (8,5 GiB del base Q4_K_M + 16,48 MB del adaptador LoRA + overhead).
- GPU de consumo recomendadas: RTX 4070, 4080 o 5070 (12-16 GB de VRAM).
- Portátiles con memoria unificada de 16 GB o más: Apple Silicon o AMD Strix Halo.
- Cabe en GPU de consumo: sí, en tarjetas de 12-16 GB.
- Opciones de despliegue: llama.cpp (probado con Vulkan en iGPU), GGUF fusionado independiente (9,02 GiB, sin necesidad de `--lora`), PEFT con la librería de Hugging Face.
- Latencia y throughput: 83-90 tok/s de decodificación y hasta 1.585 tok/s de prefill en iGPU AMD Radeon 8060S con llama.cpp y Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kessan-15B-A2.5B | 15B totales / 2,5B activos (LoRA) | 524K (base) | Finanzas japonesas EDINET | Apache 2.0 | Hugging Face |
| MiniCPM5-15B-A2.5B (base) | 15B totales / 2,5B activos | 524K | Generalista | No disponible en la informacion | Hugging Face |
| Modelos generalistas pequeños | Variable | Variable | Generalista | Variable | Variable |

No se dispone en la información proporcionada de datos comparativos de rendimiento frente a alternativas especializadas en finanzas japonesas.

## Limitaciones y advertencias

- El adaptador solo cubre japonés e inglés; no se documenta soporte para otros idiomas.
- Los benchmarks locales se midieron a contexto de 4.096-8.192 tokens, no a la ventana completa de 524K del modelo base.
- El modelo puede inventar cifras de mercado (PER, PBR, precios objetivo) si solo dispone del informe; el autor recomienda emparejarlo con las calculadoras Python deterministas para evitar errores.
- Riesgo de alucinación en cálculos financieros si se usa en prosa sin el toolkit de cálculo.
- Licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base `openbmb/MiniCPM5-15B-A2.5B`, no detallada en la información disponible.
- El modelo está orientado a análisis fundamental y lectura de informes; no sustituye asesoramiento financiero profesional.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es aún inexistente.
- La fecha de creación del repositorio (2026-12-04) es posterior a la fecha actual, lo que conviene verificar antes de su uso en producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B
- GGUF fusionado independiente: https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B-GGUF
- Dataset SFT: https://huggingface.co/datasets/Cold-ServeLabs/Kessan-EDINET-Quant-SFT
- Colección Kessan: https://huggingface.co/collections/Cold-ServeLabs/kessan-6b12f752aebd9f0def6d16bd
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Sitio web: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
