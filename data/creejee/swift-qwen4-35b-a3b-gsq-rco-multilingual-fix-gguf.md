# CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF es una cuantizacion GGUF de la familia Qwen4-35B-A3B, un modelo MoE (Mixture of Experts) multimodal de aproximadamente 56.400 millones de parametros totales y unos 3.000 millones activos por token segun la nomenclatura A3B. La ficha la publica el usuario CreeJee y construye un merge de cuatro linajes: el modelo base ukisai/Swift-Qwen4-35B-A3B, la matriz GSQ-RCO de ISTA-DASLab, el LoRA langleak-fix de Baguvics y el LoRA Multilingual-Fix v3.2 de LPFchan. El resultado se empaqueta en cuatro niveles de cuantizacion (IQ2_S, Q2_K_XL, IQ3_XXS e IQ3_S) con un shard separado para los embeddings por capa (PLE/Engram).

El objetivo practico es ofrecer un MoE de ~35B activos en un espacio de 24-27 GiB, apto para GPUs de 16-24 GB combinadas con RAM del sistema, manteniendo la capacidad multimodal (vision) y el bloque de decodificacion especulativa MTP del checkpoint de diciembre. La relevancia actual radica en que combina correcciones de fuga de contexto (langleak) y multilingues con una cuantizacion calibrada por expertos (GSQ-RCO) que reduce el dano tipico de los formatos de 2-3 bits.

La licencia es Apache 2.0, el pipeline declarado es image-text-to-text y el repo ocupa 96,9 GB en total (sumando todas las variantes y ficheros auxiliares).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrida con proyecciones GDN/attention y bloque MTP de decodificacion especulativa (blk.40) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | ~3B (segun la nomenclatura A3B; no se detalla el ratio exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (tronco y expertos); IQ4_NL o Q8_0 para el shard PLE; Q8_0 en tensores criticos del tronco y output.weight |
| Idiomas soportados | no disponible en la ficha; incluye un LoRA Multilingual-Fix con etiqueta "korean" |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj BF16 para vision |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con 35B de parametros activos y ~56,4B totales, e incorpora proyecciones GDN (gated delta network) en lugar de attention clasica en parte del tronco, ademas de un bloque MTP (multi-token prediction) identificado como blk.40 que permite decodificacion especulativa. Esta ficha no entrena el modelo desde cero: hace un merge en una sola pasada en FP32 de cuatro componentes sobre el checkpoint base en BF16:

- ukisai/Swift-Qwen4-35B-A3B (modelo base y su variante GSQ-RCO).
- ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (asignacion calibrada por expertos, GSQ-RCO).
- Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA (scale=1.0, 190 modulos del tronco).
- LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (rank=37, scale=0.80, aplicado sobre lm_head).

La innovacion tecnica principal es la cuantizacion directa a Q8_0 de los 130 tensores del tronco afectados y de output.weight tras el merge en FP32, evitando la doble cuantizacion que introduciria deriva en formatos de 2-3 bits. El informe de fidelidad del autor reporta un coseno medio de 0,999977 (minimo 0,999943) frente al objetivo FP32 en los 130 tensores del tronco, y un coseno de 0,999984 en output.weight. Los expertos se cuantizan con asignacion RCO (rate-controlled) por niveles, de modo que los expertos mas criticos reciben bits adicionales (por ejemplo, Q2_K_XL combina Q2 con Q4_K/IQ3_S en expertos criticos).

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Capacidad multimodal image-text-to-text mediante el fichero mmproj-Qwen4-35B-A3B-BF16.gguf (0,84 GiB).
- Soporte de decodificacion especulativa mediante el bloque MTP (blk.40) preservado en el shard 1.
- Capacidades multilingues mejoradas por el LoRA Multilingual-Fix v3.2 (con enfasis declarado en coreano).
- Correccion de fuga de contexto (langleak-fix) sobre 190 modulos del tronco.
- Compatibilidad con tool calling y function calling: no se documenta explicitamente en la ficha, pero el pipeline es conversacional y compatible con llama.cpp/Ollama/LM Studio, que soportan plantillas de herramientas.
- Compatibilidad con agentes multi-paso: no disponible de forma explicita; depende del runtime y de la plantilla de chat.
- Vision: si, via mmproj BF16.
- Audio: no disponible.

## Casos de uso

- Asistente conversacional multimodal en local: con el mmproj BF16 y el shard 1 en GPU de 16 GB, el modelo puede gestionar dialogos con imagenes en un portatil con RTX 4080 y 32 GB de RAM, manteniendo el shard PLE en RAM del host.
- Generacion de codigo asistida en IDE: la variante IQ3_S maximiza la precision en tareas de codigo y razonamiento dentro de 16 GB de VRAM, integrable en flujos tipo Continue o Cline via llama.cpp server.
- Analisis de documentos con imagenes (capturas, diagramas, tablas escaneadas): el pipeline image-text-to-text permite extraer texto y razonar sobre el contenido visual sin depender de APIs externas.
- Despliegue en estaciones de trabajo con 24 GB de VRAM: con IQ3_S (26,75 GiB totales) y offload parcial del shard PLE a RAM, se obtiene un asistente de proposito general con decodificacion especulativa activada.
- Atencion al cliente multilingue: el LoRA Multilingual-Fix reduce las fugas de idioma en respuestas; util en entornos con usuarios en castellano, ingles y coreano.
- Prototipado de agentes con contexto largo: la correccion langleak-fix mitiga el olvido de instrucciones en prompts extensos, relevante en pipelines de agentes con system prompts largos.
- Evaluacion comparativa de cuantizaciones: las cuatro variantes (IQ2_S a IQ3_S) permiten medir en la misma maquina el trade-off entre huella (23,91-26,75 GiB) y calidad en tareas de codigo y matematica.
- Inferencia en servidor con Ollama o LM Studio: el formato GGUF y la etiqueta endpoints_compatible facilitan el despliegue en entornos con API compatible con OpenAI.

## Benchmarks y rendimiento

La ficha remite a la evaluacion upstream de ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF mediante una imagen de barras (`assets/plots/Qwen4-35B-A3B-benchmarks_bars.png`), pero los valores numericos no estan transcritos en el texto disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

Los unicos datos cuantitativos de rendimiento son las metricas de fidelidad del merge:

| Ambito | Metrica | Valor |
|---|---|---|
| 130 tensores del tronco | Coseno de pesos vs objetivo FP32 | medio 0,999977 / minimo 0,999943 |
| 130 tensores del tronco | Ratio de proyeccion direccional | medio 1,000207 / minimo 0,985433 |
| Capas muestreadas (blk.0, 3, 20, 39) | Coseno del subespacio de entrada LoRA | minimo 0,970685 |
| output.weight (248.320 x 2.048) | Coseno de pesos / ratio de proyeccion | 0,999984 / 0,999999 |
| output.weight (223.789 filas activas) | Coseno de delta por fila | medio 0,999490 |

## Requisitos de hardware

- Huella total por variante (excluyendo vision): IQ2_S 23,91 GiB; Q2_K_XL 24,85 GiB; IQ3_XXS 25,81 GiB; IQ3_S 26,75 GiB. El mmproj de vision anade 0,84 GiB.
- Shard 1 (tronco + expertos + MTP): 13,19 GiB (IQ2_S), 14,12 GiB (Q2_K_XL), 15,08 GiB (IQ3_XXS), 16,02 GiB (IQ3_S).
- Shard 2 (PLE): 10,73 GiB en IQ4_NL por defecto; opcional 20,27 GiB en Q8_0 para hosts con 64 GB+ de RAM.
- GPU recomendadas segun el autor: 8-12 GB de VRAM con 32 GB de RAM del sistema para IQ2_S/Q2_K_XL; 16 GB (RTX 4060 Ti, 4080, 5070 Ti) para IQ3_XXS/IQ3_S; 20-24 GB (RTX 3090, 4090, 5090 laptop) como punto dulce.
- Cabe en GPU de consumo: si, en RTX 4080/5070 Ti con shard PLE en RAM, y en RTX 3090/4090 con la variante IQ2_S o Q2_K_XL mayoritariamente en VRAM.
- Opciones de despliegue: llama.cpp, Unsloth, LM Studio, Ollama, Strata (v0.2.29+) y Basalt. La ficha no menciona vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles; el bloque MTP (blk.40) esta preservado para habilitar decodificacion especulativa, pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix (esta ficha) | 56,4B / ~3B | no disponible | Apache 2.0 | GGUF (2-3 bits) | Merge de 4 linajes, vision, MTP, correcciones langleak y multilingue |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible | safetensors / GGUF | Modelo base sin los LoRA de correccion |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | GGUF | Cuantizacion calibrada GSQ-RCO sin los LoRA de fix |
| Qwen4-35B-A3B (upstream) | ~56B / ~3B | no disponible | no disponible | safetensors | Modelo original de Qwen; esta ficha no reproduce sus cifras |

## Limitaciones y advertencias

- Las cuantizaciones de 2-3 bits (IQ2_S, Q2_K_XL) degradan calidad en tareas de razonamiento y codigo frente a IQ3_S; el autor recomienda IQ3_S para maximizar precision en 16 GB.
- El shard PLE en IQ4_NL (10,73 GiB) debe residir en RAM del sistema si no cabe en VRAM; con menos de 32 GB de RAM el modelo puede no cargar.
- La variante Q8_0 del PLE (20,27 GiB) exige 64 GB+ de RAM y no es un reemplazo automatico: hay que renombrar el fichero para que coincida con el nombre del shard 1.
- Riesgo de alucinacion: no se documenta evaluacion especifica; los modelos MoE cuantizados a baja precision suelen aumentar la tasa de alucinacion en prompts largos.
- Idiomas: la ficha no lista los idiomas soportados; la mejora multilingue se apoya en un LoRA con enfasis coreano y no hay garantia de cobertura completa en castellano.
- Licencia Apache 2.0: permite uso comercial, pero al ser un merge de varios modelos base y LoRA conviene verificar que los linajes intermedios (ukisai, ISTA-DASLab, Baguvics, LPFchan) no impongan restricciones adicionales.
- La ficha no proporciona datos de longitud de contexto ni de rendimiento en benchmarks; cualquier decision de produccion basada en contexto o calidad deberia validarse con pruebas propias.
- Es una publicacion de un usuario individual (CreeJee) con 1 like y 5.782 descargas en el momento de la consulta; el soporte y mantenimiento no estan garantizados.
- El bloque MTP (blk.40) solo aporta aceleracion si el runtime activa decodificacion especulativa; en runtimes que lo ignoren no habra ganancia.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante GSQ-RCO del base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizacion GSQ-RCO upstream: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Informe de fidelidad del merge (referenciado en la ficha): ./verification/fidelity_report.json
- Asignacion por niveles RCO (referenciado en la ficha): ./tensor-allocation/
