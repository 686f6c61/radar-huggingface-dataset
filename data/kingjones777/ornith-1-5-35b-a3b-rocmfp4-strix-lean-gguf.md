# kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-STRIX-LEAN-GGUF

## Resumen

Ornith-1.5-35B-A3B-ROCmFP4-STRIX-LEAN-GGUF es una cuantización de 4 bits del modelo multimodal Ornith-1.5-35B-A3B (ornith-ai), publicada por el usuario kingjones777. Se trata de un artefacto GGUF con tipos de tensor ROCmFP4/ROCmFPX propietarios de AMD, orientado específicamente a las GPU integradas Strix Halo (Radeon 8060S, gfx1151) dentro de la plataforma Ryzen AI Max+ 395 con ROCm. El modelo base es un MoE de 35,5 mil millones de parámetros totales, lo que da nombre al sufijo 35B-A3B.

La diferencia principal respecto a cuantizaciones GGUF estándar (Q4_K_M, Q4_0, etcétera) es doble: por un lado utiliza tipos de tensor AMD-nativos (4,25 o 4,5 bits por peso con escalas compartidas) que el llama.cpp principal no reconoce y que requieren un fork específico (ROCmFPX o Super ROC); por otro lado, incorpora protección de la cabeza de salida en Q6_K y un bloque MTP (multi-token prediction) conservado en Q8_0 para permitir decodificación especulativa en la propia GPU integrada.

El resultado son ficheros de unos 19,2-20,7 GB (4,32-4,67 BPW) que, según el autor, alcanzan 1773,7 tok/s de procesamiento de prompt y 74,6-96,4 tok/s de generación en una máquina Strix Halo de 128 GB de memoria unificada. Esta combinación es relevante porque permite ejecutar un modelo de 35B multimodal sobre hardware consumer AMD sin GPU dedicada de gama alta, algo limitado hasta ahora a soluciones de NVIDIA o a modelos mucho más pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos y capas recurrentes; «recurrent layers» y «shared experts» mencionados en la model card), con bloque MTP integrado |
| Parámetros totales | 35.505.251.456 (35,5 B) |
| Parámetros activos | No disponible en la información (el sufijo A3B sugiere ~3 B activos) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución del autor usa `--context 32768` |
| Tipos de cuantización | ROCmFP4 4,25 bits/peso (1 escala por 32 pesos) o 4,5 bits/peso (2 escalas por 32 pesos); Q6_K para head; Q8_0 para draft head y embeddings en la variante v1; Q5_K para `token_embd` en la variante LEAN original |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ftype 106 `Q4_0_ROCMFP4_STRIX_LEAN`; también `v1`); fichero `mmproj-Ornith-1.5-35B-BF16.gguf` en BF16 para el proyector visual |
| Pipeline declarado | image-text-to-text (multimodal) |
| Tamaño del repositorio | 40,8 GB |

## Arquitectura y entrenamiento

El modelo base, Ornith-1.5-35B-A3B, sigue una arquitectura de mezcla de expertos con capas recurrentes y expertos compartidos. La model card de esta cuantización menciona explícitamente «experts», «attention», «recurrent layers», «shared experts» y un bloque `blk.40` con pesos de draft (heredados de una estructura tipo qwen35moe, según la nomenclatura de la herramienta de cuantización). Los routers se mantienen en FP32 en todas las variantes para no degradar el enrutado.

El entrenamiento original del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no se detalla en la información disponible. Sí se documenta el proceso de cuantización: se parte del GGUF BF16 original de Ornith y se aplica la receta LEAN de la herramienta `superroc-quant`, con una matriz de importancia orientada a agentes (agentic imatrix) y una protección `qwen35moe-v1` de 15 reglas que fija `output.weight` y `token_embd.weight` en Q6_K, y los diez pesos del draft `blk.40`, `eh_proj`, `ssm_alpha` y `ssm_beta` en Q8_0. El resultado conserva un bloque MTP funcional que permite decodificación especulativa en profundidad 2 sin un drafter externo.

Los tipos de tensor ROCmFP4/ROCmFPX provienen del fork ROCmFPX de llama.cpp (github.com/charlie12345/ROCmFPX) y no existen en llama.cpp principal. En la variante v1 los archivos se generaron específicamente para que el bloque MTP embebido funcione sobre Super ROC (el runtime del autor), porque el fichero LEAN original no producía borradores válidos en ese entorno.

## Capacidades

- Generación de texto y conversación multi-turno, con soporte de plantilla conversacional (tag `conversational`).
- Comprensión multimodal de imagen y texto (pipeline `image-text-to-text`), gracias al proyector `mmproj` en BF16.
- Generación de código: el autor reporta 96,4 tok/s de media en generación de código sobre 6 prompts (rango 92,6-101,3).
- Tool calling / function calling: el autor reporta 7/7 aciertos en `tool_choice=required` y 7/7 en `tool_choice=auto`.
- Modo «think» controlable mediante `--think off` (etiquetas think, desactivables en la ejecución).
- Decodificación especulativa con MTP integrado en profundidad 2, con 933/1176 tokens de borrador aceptados según el autor.
- Capacidades multilingües: no disponibles en la información.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con Ryzen AI Max+ 395: el modelo cabe en memoria unificada (19-21 GB de pesos más overhead) y produce 62-96 tok/s de decodificación, suficiente para chat interactivo con contexto de 32K configurado manualmente, sin depender de GPU NVIDIA.
- Generación de código asistida en portátiles o mini-PC AMD Strix Halo: el modelo supera 90 tok/s en generación de código y admite prompts de hasta varios miles de tokens, lo que permite flujos de autocompletado y refactorización local.
- Agentes con tool calling en local: los 7/7 aciertos en `tool_choice=auto` y `required` indican que el modelo puede invocarse en orquestadores de agentes con llamadas deterministas sin necesidad de servidor en la nube.
- Procesamiento multimodal de bajo perfil (extracción de información de capturas, OCR-asistido, descripción de imágenes): el `mmproj` en BF16 añade 0,9 GB y habilita el pipeline image-text-to-text con el mismo runtime.
- Inferencia privada para datos sensibles: al ejecutarse completamente en local con licencia Apache-2.0, es apto para escenarios con requisitos de soberanía del dato o entornos sin conectividad externa.
- Evaluación e investigación en cuantizaciones AMD-nativas: el repositorio proporciona artefactos comparables (LEAN, v1) y métricas de perplejidad/KL, útil para reproducir estudios de cuantización sobre hardware AMD.

## Benchmarks y rendimiento

| Medición | Valor |
|---|---|
| Perplejidad (v1, corpus 96 chunks, contexto 512) | 10,2407 (1,01727× respecto a Unsloth UD-Q4_K_XL; IC 95 % 1,01073-1,02385) |
| KL divergencia frente a Q8_0 | 0,08350 |
| Top-1 agreement frente a Q8_0 | 85,83 % |
| Procesamiento de prompt, 1566 tokens | 1773,7 tok/s |
| Generación (hasta 256 tokens) | 74,6 tok/s |
| Generación de código (media de 6 prompts) | 96,4 tok/s (92,6-101,3) |
| Tokens de borrador aceptados (MTP, profundidad 2) | 933/1176 |
| Tool calls correctos (`required` / `auto`) | 7/7 / 7/7 |
| Decodificación sin MTP, variante LEAN original | 62,83 tok/s |
| Decodificación con MTP, variante LEAN original | 54,95 tok/s (0,87×) |

Todas las mediciones se realizaron en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB de memoria unificada, ROCm 7.13.0, una petición a la vez, temperatura 0 y caché de prompt fría. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: alrededor de 19,2-20,7 GB para los pesos, más overhead del runtime y 0,9 GB del proyector visual. En memoria unificada de Strix Halo no es necesario reservar VRAM dedicada.
- GPU objetivo principal: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 128 GB de memoria unificada, ROCm 7.2.4-7.13.0.
- Otras GPU AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); el autor indica que un buen número de capas pueden residir en memoria del sistema si la GPU tiene menos memoria, a costa de velocidad.
- GPU consumer NVIDIA: no aplica directamente, porque los tipos ROCmFP4 no se cargan en llama.cpp estándar; sería necesario buscar una cuantización Q4_K_M/Q5_K_M equivalente.
- Opciones de despliegue: Super ROC (`superroc serve ... llm -m ...gguf`), o el fork ROCmFPX de llama.cpp. No carga en llama.cpp principal, Ollama ni LM Studio con los tipos ROCmFP4.
- Latencia/throughput conocidos: 1773,7 tok/s de prompt y 62-96 tok/s de generación en Strix Halo, medidos por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B (ROCmFP4 STRIX LEAN, este repo) | 35,5 B totales (A3B) | No disponible (ejemplo con 32K) | ROCmFP4, Q6_K, Q8_0 | Apache-2.0 | HF + Super ROC/ROCmFPX |
| Ornith-1.5-35B-A3B (GGUF original) | 35,5 B | No disponible | GGUF estándar (BF16, cuantizaciones convencionales) | Apache-2.0 | HF (ornith-ai) |
| Ornith-1.5-35B-A3B UD-Q4_K_XL (Unsloth) | 35,5 B | No disponible | GGUF Q4_K_XL | Apache-2.0 | HF (referencia de perplejidad, PPL base 10,29) |
| Ornith-1.5-35B-A3B Q8_0 (referencia) | 35,5 B | No disponible | GGUF Q8_0 | Apache-2.0 | HF (KL 0,02707 frente a UD-Q4_K_XL) |

No se dispone de otros modelos comparables de la misma categoría (MoE 35B multimodal, cuantización AMD-nativa) en la información proporcionada.

## Limitaciones y advertencias

- No carga en llama.cpp principal, Ollama ni LM Studio: requiere un build ROCmFPX o Super ROC; si se intenta abrir con la librería estándar, los tipos `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` fallarán.
- Los tipos de tensor ROCmFP4/ROCmFPX solo están optimizados para GPUs AMD; en hardware NVIDIA no son utilizables y no hay traducción automática a formatos estándar.
- El ejemplo de ejecución del autor desactiva el modo think (`--think off`); no se ha documentado el rendimiento con etiquetas think activadas.
- La variante LEAN original no produce borradores útiles en Super ROC (su bloque MTP no funciona); para MTP se recomienda usar `v1`.
- El ejemplo de servidor usa contexto 32768; la longitud de contexto nativa del modelo base no aparece en la información disponible y debe confirmarse en la model card de ornith-ai.
- La perplejidad de la variante v1 es un 1,7 % superior a la de la referencia Unsloth UD-Q4_K_XL y el top-1 agreement con Q8_0 es 85,83 %, lo que implica una degradación medible frente a cuantizaciones más conservadoras.
- El repositorio tiene solo 3 likes y 1919 descargas en el momento de la consulta; no existe validación comunitaria amplia más allá de lo que reporta el autor.
- Idiomas soportados y sesgos conocidos: no disponibles en la información.
- La licencia Apache-2.0 permite uso comercial, pero el runtime necesario (Super ROC / ROCmFPX) tiene su propia licencia; verificar su compatibilidad antes de producción.
- Riesgo de alucinación estándar de un LLM de 35B; no se han publicado evaluaciones de fidelidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-STRIX-LEAN-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- GGUF base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Runtime Super ROC: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de hardware AMD: https://github.com/kingjones30/superroc/issues/4
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
