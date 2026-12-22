# Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo mixture-of-experts (MoE) con 95.192.439.439 parámetros totales y 6,7B parámetros activos por token, desarrollado por Mistral en colaboración con NVIDIA. El repositorio analizado, publicado por el usuario Me-Daniel, contiene cuatro cuantizaciones GGUF del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, optimizadas para ejecutarse en GPUs NVIDIA de 32, 40 y 48 GB y en Macs con Apple Silicon de 48 y 64 GB mediante llama.cpp.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 95B parámetros en hardware de consumo y estaciones de trabajo, algo inviable con cuantizaciones estándar de modelos densos de ese tamaño. El autor reporta métricas de divergencia KL frente al modelo original y resultados en GSM8K e IFEval para cada una de las cuatro variantes, lo que facilita elegir el equilibrio entre fidelidad y requisitos de memoria.

El modelo es solo de texto por ahora y requiere llama.cpp release b13445 o superior. La licencia es la `mistral-5-ecosystem-open-weight-license`, que no es una licencia open source estándar y debe revisarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con 8 capas de atención y 32 capas recurrentes |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 6,7B por token |
| Longitud de contexto | 32K y 128K (soportadas; el coste adicional de 128K frente a 32K es de unos 1,1 GiB) |
| Tipos de cuantizacion | DMix-IQ2_XXS (26,8 GB), DMix-Q2_K (30,7 GB), DMix-IQ3_XXS (36,3 GB), DMix-Q3_K_S (41,4 GB); el archivo de 41,4 GB conserva pesos MXFP4 originales de Mistral en las down-projections de expertos de 5 capas |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE híbrido con 8 capas de atención y 32 capas recurrentes. Las capas recurrentes mantienen un estado de tamaño fijo, mientras que solo las 8 capas de atención acumulan caché creciente; por eso el salto de 32K a 128K de contexto cuesta apenas unos 1,1 GiB adicionales. Los pesos originales de Mistral incluyen proyecciones de expertos en MXFP4, que la cuantización de 41,4 GB preserva sin cambios en 5 capas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El modelo fue publicado por Mistral junto con NVIDIA. Las cuantizaciones de este repositorio se generaron con `imatrix` y técnicas propias de Me-Daniel (denominadas DMix), y el autor reporta distancias KL frente al original medidas sobre las propias respuestas del modelo a prompts reservados.

## Capacidades

- Generación de texto conversacional en modo solo texto.
- Razonamiento y matemáticas: el autor reporta 0,960 en GSM8K para el original y entre 0,950 y 0,975 para las cuantizaciones.
- Seguimiento de instrucciones: 0,905 en IFEval para el original y entre 0,865 y 0,900 para las cuantizaciones.
- Contexto largo de hasta 128K tokens con coste de memoria reducido gracias a la arquitectura híbrida.
- Ejecución en llama.cpp mainline (release b13445 o superior) y compatibilidad con endpoints.
- Capacidades multimodales, tool calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con la cuantización de 41,4 GB en una GPU de 48 GB (RTX 6000 Ada, RTX PRO 6000, L40S o A6000) se obtiene un modelo de 95B con fidelidad KL 0,046 frente al original, adecuado para prototipos de atención al cliente o asistentes internos sin depender de la nube.
- Razonamiento matemático en producción: los resultados de GSM8K (0,950 a 0,975) permiten usar la variante de 41,4 GB para resolución de problemas aritméticos y de varios pasos en pipelines internos, con una pérdida mínima frente al modelo original (0,960).
- Seguimiento estricto de instrucciones: IFEval de 0,900 en la variante de 41,4 GB la hace apta para tareas de formateo, extracción estructurada y generación con restricciones de formato, donde la variante de 26,8 GB pierde 0,040 puntos y podría no ser suficiente.
- Despliegue en Mac con Apple Silicon: en un Mac de 64 GB o más, la variante de 41,4 GB ocupa unos 38,3 GiB a 32K y 39,4 GiB a 128K, permitiendo un asistente local de 95B con contexto largo sin GPU dedicada.
- Procesamiento de documentos largos: con 128K de contexto y solo 1,1 GiB extra respecto a 32K, el modelo puede resumir o analizar contratos, informes o código extenso en una sola pasada en hardware de 32 a 48 GB.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KL y resultados de benchmarks para cuatro tamaños, lo que lo convierte en un caso de estudio útil para investigadores que calibran el impacto de la cuantización en modelos MoE.
- Servicio con llama-server: el autor midió el proceso llama-server en una RTX PRO 6000 con todas las capas en GPU y caché F16; en un Mac de 48 GB con M5 Pro reportó unos 22 tokens por segundo generando con la versión previa del archivo de 30,7 GB.

## Benchmarks y rendimiento

Resultados reportados por el autor frente al modelo original (original: GSM8K 0,960; IFEval 0,905), sobre 200 prompts de GSM8K y 200 de IFEval:

| Cuantizacion | Tamano | KL | GSM8K | IFEval |
|---|---|---|---|---|
| DMix-IQ2_XXS | 26,8 GB | 0,127 | 0,950 | 0,865 |
| DMix-Q2_K | 30,7 GB | 0,092 | 0,965 | 0,870 |
| DMix-IQ3_XXS | 36,3 GB | 0,059 | 0,960 | 0,880 |
| DMix-Q3_K_S | 41,4 GB | 0,0460 | 0,975 | 0,900 |
| Original | 58,0 GB | 0 | 0,960 | 0,905 |

El autor señala que la pérdida de IFEval del archivo de 26,8 GB es detectable por el test, mientras que en los otros tres no encuentra diferencia clara, aunque el de 30,7 GB queda cerca del umbral (-0,035, intervalo de confianza del 95% de -0,075 a +0,005). Frente a Unsloth UD-IQ2_XXS del mismo tamaño (KL 0,168), el archivo de 26,8 GB reduce la KL un 24%. Frente a Unsloth UD-IQ3_XXS (KL 0,0537, 0,32 GB más de VRAM), el de 41,4 GB obtiene KL 0,0460.

## Requisitos de hardware

- GPU NVIDIA de 32 GB (RTX 5090): archivo de 26,8 GB, con 25,9 GiB a 32K y 27,0 GiB a 128K de 31,8 GiB usables. El de 30,7 GB cabe solo si la tarjeta se dedica exclusivamente al modelo (29,2 y 30,3 GiB).
- GPU NVIDIA de 40 GB (A100 40GB): archivo de 36,3 GB, con 34,1 GiB a 32K y 35,3 GiB a 128K.
- GPU NVIDIA de 48 GB o más (RTX 6000 Ada, RTX PRO 6000, L40S, A6000): archivo de 41,4 GB, con 39,1 GiB a 32K y 40,3 GiB a 128K.
- GPU de 24 GB con 32 GB o más de RAM de sistema: archivo de 26,8 GB moviendo parte de los expertos a RAM del sistema mediante `--fit` de llama.cpp; más lento que en GPU completa, sin medición publicada.
- Mac de 48 GB: archivo de 30,7 GB (unos 28,3 y 29,5 GiB de 32 o 36 GiB por defecto) o 26,8 GB (unos 25,0 y 26,2 GiB). El de 36,3 GB requiere unos 33,3 y 34,5 GiB y supera el límite por defecto salvo que se eleve con `sudo sysctl iogpu.wired_limit_mb=<MB>`.
- Mac de 64 GB o más: archivo de 41,4 GB, unos 38,3 GiB a 32K y 39,4 GiB a 128K.
- Despliegue: llama.cpp mainline (release b13445 o superior), llama-server; compatibilidad con endpoints.
- Rendimiento medido: unos 22 tokens por segundo generando en un Mac de 48 GB con M5 Pro (versión previa del archivo de 30,7 GB, flash attention activada, caché F16, un slot). En RTX PRO 6000 con llama.cpp b13448 (3ea58b12) y todas las capas en GPU el autor midió el consumo de memoria tras la carga, no el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (este, GGUF) | 95B totales, 6,7B activos | 32K/128K | mistral-5-ecosystem-open-weight-license | GGUF en llama.cpp |
| Unsloth UD-IQ2_XXS (mismo modelo base) | 95B totales, 6,7B activos | 32K/128K | mistral-5-ecosystem-open-weight-license | GGUF; KL 0,168 frente a 0,127 del archivo de 26,8 GB |
| Unsloth UD-IQ3_XXS (mismo modelo base) | 95B totales, 6,7B activos | 32K/128K | mistral-5-ecosystem-open-weight-license | GGUF; KL 0,0537 y 0,32 GB más de VRAM que el archivo de 41,4 GB |
| Qwen4-35B-A3B (repositorio hermano de Me-Daniel) | 35B totales, 3B activos | no disponible | no disponible | GGUF de 20 GB para GPU de 24 GB o Mac de 32 GB |

El autor menciona que el repositorio incluye una sección "Results" que compara los cuatro archivos con otros ocho públicos, pero los datos de esa comparación no aparecen en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: no hay soporte multimodal en esta versión.
- El archivo de 26,8 GB pierde 0,040 puntos en IFEval frente al original, una diferencia detectable por el test; no es adecuado para tareas estrictas de seguimiento de instrucciones.
- El archivo de 30,7 GB queda cerca del umbral de detección en IFEval (-0,035, IC 95% de -0,075 a +0,005); no puede afirmarse que no haya pérdida.
- La licencia `mistral-5-ecosystem-open-weight-license` no es open source estándar; revisar sus términos antes de uso comercial.
- En GPU de 24 GB con parte de los expertos en RAM del sistema, el rendimiento es más lento que en GPU completa, sin medición publicada.
- En Mac de 48 GB, el archivo de 36,3 GB no cabe con el límite de memoria GPU por defecto y requiere ajustar `iogpu.wired_limit_mb`.
- El modelo es una preview; no hay información sobre idiomas soportados ni sobre sesgos o tasa de alucinación.
- Riesgo de alucinación: no evaluado en la información disponible.
- Requiere llama.cpp release b13445 o superior; versiones anteriores no son compatibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio hermano Qwen4-35B-A3B: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Licencia: https://huggingface.co/Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/LICENSE.md
