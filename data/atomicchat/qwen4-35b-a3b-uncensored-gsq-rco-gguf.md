# AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF

## Resumen
AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF es un repositorio de cuantizaciones GGUF derivadas del modelo base AtomicChat/Qwen4-35B-A3B-Uncensored-BF16, una variante "uncensored" de la familia Qwen4 con arquitectura de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token. El autor, AtomicChat, publica en este repositorio 24 archivos GGUF repartidos en dos esquemas de cuantización propietarios denominados GSQ y RCO, cubriendo desde IQ1_S hasta Q4_K_M, junto con un LoRA de reparación (Repair LoRA, rango 8) compartido entre todas las builds y distribuido como archivo GGUF independiente.

El modelo está orientado a ejecución local con llama.cpp y a despliegues donde el usuario necesita un modelo sin capas de rechazo (uncensored), manteniendo un tamaño manejable gracias a que solo se activan 3B parámetros por token. La relevancia actual del repositorio radica en su amplia matriz de cuantizaciones con métricas de fidelidad publicadas (top-1 agreement y KL medio frente a la versión Repair-merged) y en su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales.

El repositorio acumula 174.709 descargas y 54 likes, con un tamaño total de 765,1 GB y actualización el 18 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; detalles internos no disponibles |
| Parámetros totales | 35B (según denominación del modelo; recuento no verificado) |
| Parámetros activos | 3B (según denominación del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K_M (variantes GSQ y RCO); el listado completo de las 24 builds no está disponible en la información proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base está en BF16 (safetensors) |

## Arquitectura y entrenamiento
El modelo base es una variante "uncensored" de Qwen4-35B-A3B, es decir, una arquitectura de mezcla de expertos con 35B parámetros totales y 3B activos por token. No se han publicado en la información disponible detalles sobre el número de expertos, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO en el modelo base.

La innovación técnica destacable de este repositorio no está en el modelo base sino en el proceso de cuantización: AtomicChat aplica dos esquemas propios, GSQ y RCO, y publica métricas de fidelidad frente a la versión Repair-merged (top-1 agreement y KL medio sobre 42.987 tokens reservados). Además, distribuye un Repair LoRA de rango 8 en formato GGUF que puede cargarse junto con cualquier build en llama.cpp para corregir degradaciones introducidas por la cuantización agresiva. En el panel de tareas de 300 preguntas, la build IQ3_S-GSQ con Repair respondió correctamente 260 de 300.

## Capacidades
- Generación de texto en formato GGUF compatible con llama.cpp.
- Razonamiento y respuesta a preguntas: el panel de evaluación de 300 preguntas del autor mide aciertos en tareas de QA.
- Mezcla de expertos con 3B parámetros activos, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Modo "uncensored": el modelo base está modificado para eliminar capas de rechazo, orientado a usos sin filtros editoriales.
- Soporte de cuantizaciones de muy baja precisión (hasta IQ1_S) con métricas de fidelidad publicadas.
- Compatibilidad con el Repair LoRA externo para recuperar calidad en builds agresivas.
- Tool calling, function calling, agentes, visión, audio y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Ejecución local en estaciones de trabajo con GPU de consumo: las builds IQ2_XXS (24,12 GB) e IQ3_S (28,13 GB) permiten cargar el modelo en GPUs de 24-32 GB de VRAM usando llama.cpp, con top-1 agreement del 92,03% y 93,10% respectivamente frente a la versión Repair-merged.
- Despliegue en servidores con VRAM limitada: la build IQ1_S-GSQ ocupa 21,48 GB y mantiene un 86,07% de top-1 agreement, adecuada para entornos donde el espacio es crítico y se acepta una pérdida de fidelidad mayor.
- Investigación sobre cuantización extrema: el repositorio publica métricas comparativas GSQ frente a RCO para cada nivel, lo que permite estudiar el impacto de ambos esquemas en la fidelidad del modelo.
- Generación de contenido sin restricciones editoriales: el carácter uncensored del modelo base lo hace adecuado para aplicaciones creativas o de investigación donde los modelos alineados rechazan peticiones legítimas.
- Integración en pipelines de llama.cpp: los archivos GGUF son directamente cargables con el binario llama-cli o llama-server, y el Repair LoRA puede añadirse como adaptador externo en la misma invocación.
- Evaluación comparativa de cuantizaciones: los datos de top-1 agreement y KL medio permiten seleccionar la build óptima según el presupuesto de VRAM y la tolerancia a degradación.
- Fine-tuning ligero sobre el modelo base: el modelo base BF16 (AtomicChat/Qwen4-35B-A3B-Uncensored-BF16) está disponible en safetensors para entrenamiento, y las builds GGUF sirven para validar el resultado cuantizado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas internas de fidelidad de cuantización sobre 42.987 tokens reservados:

| Build GGUF | Tamaño | Top-1 agreement | KL medio |
|---|---:|---:|---:|
| IQ1_S-GSQ | 21,48 GB | 86,07% | 0,11498 |
| IQ1_S-RCO | 21,48 GB | 86,06% | 0,11501 |
| IQ2_XXS-GSQ | 24,12 GB | 92,03% | 0,04470 |
| IQ2_XXS-RCO | 24,12 GB | 92,02% | 0,04470 |
| IQ2_XS-GSQ | 26,09 GB | 93,00% | 0,03774 |
| IQ2_XS-RCO | 26,09 GB | 92,94% | 0,03774 |
| IQ2_S-GSQ | 24,91 GB | 92,19% | 0,04444 |
| IQ2_S-RCO | 24,91 GB | 92,23% | 0,04439 |
| Q2_K_XL-GSQ | 25,98 GB | 92,69% | 0,04057 |
| Q2_K_XL-RCO | 25,98 GB | 92,63% | 0,04060 |
| IQ3_XXS-GSQ | 27,06 GB | 93,05% | 0,03755 |
| IQ3_XXS-RCO | 27,06 GB | 93,10% | 0,03756 |
| IQ3_S-GSQ | 28,13 GB | 93,10% | 0,03634 |
| IQ3_S-RCO | 28,13 GB | 93,09% | 0,03635 |
| IQ4_XS-GSQ | 34,01 GB | 94,42% | 0,02337 |
| IQ4_XS-RCO | 34,01 GB | 94,45% | 0,02337 |
| Q4_K_M-GSQ | 36,24 GB | 94,43% | 0,02390 |

Además, en el panel de tareas de 300 preguntas, la build IQ3_S-GSQ con Repair LoRA respondió correctamente 260 de 300.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 21,48 GB (IQ1_S) y 36,24 GB (Q4_K_M) solo para pesos; hay que añadir el espacio de la caché KV, que depende del contexto configurado y no está cuantificado en la información disponible.
- GPU recomendadas: RTX 3090/4090 (24 GB) pueden ejecutar builds IQ1_S e IQ2_XXS con margen limitado; A6000, RTX A6000 Ada (48 GB) o A100 40 GB permiten builds IQ3_S, IQ4_XS y Q4_K_M con holgura para contexto.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB con las builds IQ1_S e IQ2_XXS, y en GPUs de 32 GB o superiores con builds IQ3.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); el Repair LoRA se carga como adaptador externo en la misma invocación. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF | 35B totales / 3B activos | No disponible | Top-1 agreement 86-94% según build; 260/300 en panel QA (IQ3_S-GSQ + Repair) | Apache 2.0 | GGUF en Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-BF16 | 35B totales / 3B activos | No disponible | Modelo base de referencia | Apache 2.0 (según repositorio derivado) | BF16 en Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO | 35B totales / 3B activos | No disponible | Build con Repair ya incluido | No disponible | GGUF en Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt (v6) | 35B totales / 3B activos | No disponible | Build alternativa v6 | No disponible | GGUF en Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias
- Al tratarse de una variante "uncensored", el modelo puede generar contenido que otros modelos alineados rechazarían; el despliegue en producción requiere filtros y políticas de uso adecuadas.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ2_XXS) introducen degradación medible: top-1 agreement del 86,07% y 92,03% respectivamente, con KL medio de 0,115 y 0,045.
- El Repair LoRA es necesario para recuperar calidad en builds agresivas; sin él, el rendimiento puede ser inferior al indicado en la tabla de fidelidad.
- No se han publicado datos sobre sesgos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad para tareas multilingües o de contexto largo.
- El recuento de parámetros (35B totales / 3B activos) no está verificado por Hugging Face y procede de la denominación del modelo.
- El tamaño del repositorio (765,1 GB) implica descargas muy pesadas si se quiere disponer de todas las builds; conviene descargar solo la cuantización necesaria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base modificado ("uncensored") puede estar sujeto a las condiciones de la licencia original de Qwen4, no detalladas en la información disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Modelo base BF16: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-BF16
- Repair LoRA: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF/resolve/main/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- Release Strata: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- Release Basalt v6: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Sitio de Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
