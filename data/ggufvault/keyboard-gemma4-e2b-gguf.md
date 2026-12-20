# ggufvault/keyboard-gemma4-e2b-GGUF

## Resumen

`keyboard-gemma4-e2b-GGUF` es una colección de cuantizaciones GGUF (Q6_K, Q5_K_M y Q4_K_M) del modelo `makes-sense/keyboard-gemma4-e2b`, un modelo multimodal de tipo image-text-to-text afinado para tareas de teclado: autocompletado de texto, corrección de erratas y clasificación de mensajes. La cuantización la ha realizado el usuario `ggufvault` con `llama.cpp`, y los archivos están pensados para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base desciende de la línea `google/gemma-4-E2B-it` y se ha entrenado sobre el dataset `makes-sense/keyboard-train`.

La arquitectura declarada es `Gemma4ForConditionalGeneration`, con 4.628.569.635 parámetros totales según los metadatos del Hub (la model card indica 5,10B, probablemente contando el proyector multimodal). El repo ocupa 13,4 GB y las cuantizaciones estáticas K-Quants permiten desplegar el modelo en hardware de consumo sin renunciar al proyector de visión (`mmproj`). La licencia es Apache 2.0, lo que facilita el uso comercial.

La relevancia de esta ficha radica en que el modelo está especializado en una tarea muy concreta (asistencia de escritura y teclado) con métricas propias de evaluación (keystrokes saved, balanced accuracy en guardas de mensajes), lo que permite evaluarlo frente a modelos generalistas en su nicho. No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parámetros totales | 4.628.569.635 según metadatos del Hub; 5,10B según la model card |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); IQ4_NL, IQ4_XS, IQ3_M en el repo `ggufvault/keyboard-gemma4-e2b-i1-GGUF` |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); template Jinja2 embebido en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Gemma4ForConditionalGeneration`, un transformer multimodal de la familia Gemma 4 que procesa entradas de texto e imagen (pipeline `image-text-to-text`) mediante un proyector multimodal (`mmproj`). El modelo base `makes-sense/keyboard-gemma4-e2b` deriva de `google/gemma-4-E2B-it` y ha sido afinado sobre el dataset `makes-sense/keyboard-train` para tareas de teclado. La model card menciona el uso de GRPO (Group Relative Policy Optimization) y un componente denominado "halo" en las etiquetas, aunque no se detalla su función técnica.

La cuantización se ha realizado con `llama.cpp` mediante conversión estática K-Quant. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matemático y código. El chat template es el formato canónico de Gemma 4 (`Gemma 4 Turn Format`), con tokens de parada `<turn|>` y `<eos>`, y está embebido en el GGUF para su uso con `--jinja`. Los valores por defecto de generación son `temperature=1.0`, `top_p=0.95` y `top_k=64`.

## Capacidades

- Generación de texto y autocompletado orientado a teclado (predicción de continuación de mensajes de chat y mensajes de commit).
- Corrección de erratas y "slips" tipográficos, evaluada con métricas de keystrokes saved.
- Clasificación y filtrado de mensajes ("guard") con control de falsos positivos (20 false holds por cada 1.000 mensajes).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), con soporte de proyector `mmproj`.
- Tool calling y function calling mediante el chat template de Gemma 4 (soporte de bucles de herramientas corregidos en el template).
- Razonamiento multi-paso con contenido de tipo "thinking" en el template (etiquetas think).
- Capacidades conversacionales multi-turno.
- Soporte únicamente en inglés.

## Casos de uso

- Autocompletado en editores de código y entornos de desarrollo: el modelo predice continuaciones de mensajes de commit y texto de chat, con métricas de keystrokes saved positivas (+0,443 en chat y +0,154 en commit messages frente al base Gemma 4 E2B), lo que lo hace adecuado como asistente local de escritura.
- Corrección de erratas en producción: con +10,4 keystrokes saved por 100 palabras en chat y +3,6 en erratas reales de commits, puede integrarse en pipelines de revisión de texto para corregir slips tipográficos antes de publicar.
- Moderación y filtrado de mensajes ("guard"): balanced accuracy de 0,895 en mensajes mixtos y retención del 95,1% de mensajes riesgosos con 20 falsos positivos por cada 1.000, útil como filtro previo en plataformas de chat.
- Asistente de escritura local en escritorio: al ser GGUF con cuantizaciones Q4_K_M/Q5_K_M, puede ejecutarse en Ollama o LM Studio en un portátil con GPU de consumo, ofreciendo autocompletado sin enviar datos a la nube.
- Procesamiento de capturas de pantalla con texto: al soportar `image-text-to-text` con `mmproj`, puede extraer y corregir texto de imágenes (por ejemplo, capturas de mensajes o commits) en flujos de documentación.
- Integración en herramientas de revisión de código: el soporte de tool calling y el template de Gemma 4 permiten invocar funciones externas (por ejemplo, consultar un diccionario o un linter) durante la generación de sugerencias.
- Generación de mensajes de commit asistida: el modelo está evaluado específicamente en mensajes de commit, por lo que puede usarse en hooks de Git para proponer mensajes descriptivos a partir de diffs o notas.

## Benchmarks y rendimiento

Los datos provienen de la model card del modelo base (cifras de referencia previas a la cuantización):

| Tarea (unidad) | Conjunto | Base Gemma 4 E2B | Este modelo | Cambio |
|---|---|---|---|---|
| Complete (keystrokes saved por prompt) | chat | -1,148 | +0,443 | +1,591 [+1,512, +1,665] |
| Complete (keystrokes saved por prompt) | commit messages | -1,287 | +0,154 | +1,441 [+1,364, +1,513] |
| Fix (keystrokes saved por 100 palabras, 1 slip cada 50) | chat | -218,6 | +10,4 | +229,3 [+208,5, +251,5] |
| Fix (keystrokes saved por 100 palabras, 1 slip cada 50) | commit messages | -83,9 | +7,4 | +91,2 [+70,0, +116,2] |
| Fix (keystrokes saved por 100 palabras, 1 slip cada 50) | erratas reales de commits | -121,3 | +3,6 | +124,9 [+100,7, +153,3] |
| Guard (balanced accuracy) | mensajes mixtos | 0,866 | 0,895 | +0,029 [+0,016, +0,043] |
| Guard (mensajes riesgosos retenidos con 20 falsos positivos por 1.000) | mensajes mixtos | 78,1% | 95,1% | +19,1 pts [+10,4, +24,9] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4,63B parámetros, las cuantizaciones Q4_K_M rondarían los 2,5-3 GB de pesos, Q5_K_M los 3-3,5 GB y Q6_K los 3,5-4 GB, más el proyector multimodal (`mmproj`); estas cifras son estimaciones, no datos publicados.
- GPU recomendadas: no disponible. Por tamaño, el modelo cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; para despliegue en servidor, A100 o H100 son sobredimensionadas pero compatibles.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (según la model card); también compatible con el ecosistema `transformers` por el tag de librería.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea de teclado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keyboard-gemma4-e2b-GGUF | 4,63B (metadatos) / 5,10B (card) | no disponible | +0,443 keystrokes saved (chat), 0,895 balanced accuracy (guard) | apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | -1,148 keystrokes saved (chat), 0,866 balanced accuracy (guard) | no disponible | Hugging Face |
| makes-sense/keyboard-gemma4-e2b (sin cuantizar) | no disponible | no disponible | mismas cifras que este modelo (referencia pre-cuantización) | apache-2.0 | Hugging Face |
| ggufvault/keyboard-gemma4-e2b-i1-GGUF | no disponible | no disponible | no disponible | apache-2.0 | GGUF iMatrix en Hugging Face |

No se dispone de datos de otros modelos especializados en autocompletado de teclado para una comparativa más amplia.

## Limitaciones y advertencias

- El modelo solo soporta inglés (`en`); no hay evidencia de capacidades multilingües.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas.
- Las métricas publicadas son específicas de tareas de teclado (keystrokes saved, balanced accuracy) y no sustituyen a benchmarks generales de razonamiento o código.
- El modelo está afinado para autocompletado y corrección; su uso como asistente general puede degradar la calidad respecto al base Gemma 4 E2B.
- Riesgo de alucinación no evaluado en la información disponible.
- La cuantización introduce pérdida de precisión respecto al modelo sin cuantizar; no se publican métricas de degradación por cuantización.
- La discrepancia entre parámetros del Hub (4,63B) y la model card (5,10B) debe verificarse antes de dimensionar hardware.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base `google/gemma-4-E2B-it` por si impone restricciones adicionales.
- El repositorio no tiene descargas ni likes registrados, por lo que no hay evidencia comunitaria de estabilidad en producción.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/keyboard-gemma4-e2b-GGUF
- Modelo base: https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Repo de cuantizaciones iMatrix: https://huggingface.co/ggufvault/keyboard-gemma4-e2b-i1-GGUF
- Línea upstream: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/makes-sense/keyboard-train
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
