# BricksDisplay/jevling-0.8b-v1-ONNX

## Resumen

Jevling-0.8B-v1-ONNX es la exportación a ONNX de [BricksDisplay/jevling-0.8b-v1](https://huggingface.co/BricksDisplay/jevling-0.8b-v1), un modelo de decisión de 0,8 mil millones de parámetros descrito por su autor como "System One". A diferencia de un modelo generativo al uso, no produce texto: recibe un estado (cualquier texto) y una o varias preguntas tipadas (`choice`, `noul` para sí/no y `score`) y devuelve, para cada una, una distribución de probabilidad calibrada sobre etiquetas de un solo token.

El modelo deriva del decodificador de texto Qwen3.5-0.8B: el grafo ONNX es el de [onnx-community/Qwen3.5-0.8B-Text-ONNX](https://huggingface.co/onnx-community/Qwen3.5-0.8B-Text-ONNX) con los pesos de Jevling. Está pensado para ejecutarse vía Transformers.js (extensión `@fugood/bricks-transformers`) en entornos ligeros, con casos de uso como enrutado de tickets, clasificación calibrada o decisiones en kiosco.

Su relevancia práctica está en el formato: ofrece tres niveles de precisión (fp32, fp16 y q8), un `decision.json` con la temperatura de calibración (T = 1,20) y una API tipada de decisiones, lo que permite sustituir generación de texto por probabilidades explícitas en pipelines de clasificación y enrutado con requisitos de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (grafo Qwen3.5-0.8B-Text) exportado a ONNX |
| Parametros totales | 0,8B (según nombre del modelo; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 (3,08 GB), fp16 (1,54 GB), q8 (0,94 GB, MatMulNBits/GatherBlockQuantized con bloque 32). No hay nivel de 4 bits |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (layout Transformers.js; `model.onnx` + ficheros `_data`) |

## Arquitectura y entrenamiento

La arquitectura es la de un decodificador transformer de Qwen3.5-0.8B, reutilizando el grafo ONNX de `onnx-community/Qwen3.5-0.8B-Text-ONNX` con los pesos ajustados de Jevling. El modelo funciona como clasificador de etiquetas de un solo token: la respuesta a cada pregunta se lee de los logits del siguiente token correspondientes a las etiquetas (`A`, `B`, … para `choice` y `score`; `A` = no, `B` = sí para `noul`) al final del prompt de esa pregunta. No se genera texto.

Un detalle técnico importante es que los pesos ONNX están "desplegados": la temperatura de calibración (T = 1,20) no está plegada en la norma final, como sí ocurre en las builds de safetensors y GGUF, sino que debe aplicarse desde `decision.json` (los logits se dividen por 1,2 antes del softmax). Sin ese ajuste, las probabilidades resultan demasiado afiladas. El repositorio incluye además una plantilla Jinja `systemone` en `decision.json` (tipo `nimble`, con prompts por pregunta que listan las anteriores) y la misma plantilla como entrada en `tokenizer_config.json`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificación calibrada mediante preguntas tipadas: `choice` (elección entre criterios), `noul` (probabilidad de sí/no) y `score` (nivel esperado sobre una escala de criterios).
- Respuesta a múltiples preguntas sobre un mismo estado en una sola petición, con prompts independientes por pregunta (extensión `nimble`).
- Salida como distribución de probabilidad calibrada, sin generación de texto.
- Soporte de etiquetas de un solo token (`A`, `B`, …) leídas de los logits del siguiente token.
- Capacidad multilingüe limitada a inglés y chino.
- No se documentan tool calling, razonamiento multi-paso, agentes, visión ni audio.

## Casos de uso

- Enrutado de tickets de soporte: con `type: 'choice'` y criterios como `billing`, `technical` o `account`, el modelo asigna cada ticket al equipo adecuado devolviendo una distribución de probabilidad, útil cuando se quiere umbralizar o derivar a revisión humana según la confianza.
- Detección de intención de reembolso: con `type: 'noul'` sobre el texto del cliente, se obtiene P(sí) para activar flujos de devolución o pedir confirmación adicional.
- Priorización por urgencia: con `type: 'score'` y una escala (`routine`, `soon`, `urgent`, `critical`), se calcula el nivel esperado para ordenar colas de atención.
- Clasificación calibrada en kioscos o dispositivos de borde: la build `q8` (0,94 GB) y el formato ONNX permiten ejecutar en entornos con Transformers.js y recursos moderados, sin servidor de generación de texto.
- Moderación o triaje de contenido: preguntas sí/no y de elección sobre un texto permiten construir filtros con probabilidades auditables en lugar de respuestas generativas.
- Pipelines de decisión reproducibles: la temperatura explícita en `decision.json` y la API tipada facilitan comparar resultados entre builds (fp32, fp16, q8, GGUF) con desviaciones máximas de probabilidad documentadas (por ejemplo, max |Δp| de 0,0347 en `noul` para q8 frente a BF16 GGUF).
- Enrutado de consultas en asistentes: decidir entre categorías de respuesta antes de invocar un modelo generativo mayor, reduciendo coste y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la concordancia con la build GGUF BF16 sobre 12 respuestas (choice, noul, score), con la temperatura de `decision.json`:

| Build | max \|Δp\| choice | max \|Δp\| noul | max \|Δp\| score | Cambios de argmax |
|---|---|---|---|---|
| ONNX `fp32` | 0,0014 | 0,0113 | 0,0077 | 0 |
| ONNX `fp16` | 0,0006 | 0,0137 | 0,0071 | 0 |
| ONNX `q8` | 0,0069 | 0,0347 | 0,0257 | 0 |
| GGUF `Q8_0` (referencia) | 0,0117 | 0,0300 | 0,0203 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,08 GB en fp32, 1,54 GB en fp16 y 0,94 GB en q8, solo para los pesos; hay que añadir la memoria de activaciones y del contexto.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM libre puede alojar la build q8 o fp16.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más (por ejemplo, GTX 1650, RTX 3050 en adelante); no hay validación oficial publicada.
- Opciones de despliegue: Transformers.js con la extensión `@fugood/bricks-transformers` (pipeline `decision`); el modelo base también tiene builds GGUF servibles con llama.cpp. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jevling-0.8B-v1-ONNX | 0,8B | No disponible | Decisiones tipadas calibradas (choice, noul, score) | Apache-2.0 | Hugging Face (ONNX, Transformers.js) |
| Jevling-0.8B-v1 (safetensors/GGUF) | 0,8B | No disponible | Igual, con temperatura plegada en pesos | Apache-2.0 | Hugging Face y GGUF para llama.cpp |
| Qwen3.5-0.8B-Text (base) | 0,8B | No disponible | Generación de texto general | No disponible en la información | Hugging Face (ONNX) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Jevling con alternativas de clasificación de tamaño similar.

## Limitaciones y advertencias

- Riesgo de alucinación: aunque no genera texto, las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento; no hay benchmarks públicos que lo cuantifiquen.
- Sesgos conocidos: no documentados; al derivar de un modelo base entrenado en inglés y chino, es previsible un sesgo hacia esos idiomas y sus datos de origen.
- Limitaciones de idioma: solo inglés y chino; el rendimiento en castellano no está evaluado.
- Restricción de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5 subyacente, no detalladas aquí.
- La build ONNX requiere aplicar la temperatura de `decision.json` (T = 1,20); omitirla produce probabilidades demasiado afiladas.
- No existe cuantización de 4 bits: el autor indica que con 4 bits una respuesta sí/no del conjunto de comprobación cambió de lado.
- La extensión `nimble` de `decision.json` no la interpretan cargadores que ignoran `type` (como transformers upstream): con varias preguntas solo se renderiza la primera.
- El repositorio ocupa 9,1 GB por incluir los tres niveles de precisión; conviene descargar solo el dtype necesario.
- No hay información sobre longitud de contexto máxima, throughput ni latencia.

## Enlaces

- Modelo ONNX: https://huggingface.co/BricksDisplay/jevling-0.8b-v1-ONNX
- Modelo base: https://huggingface.co/BricksDisplay/jevling-0.8b-v1
- Build GGUF: https://huggingface.co/BricksDisplay/jevling-0.8b-v1-GGUF
- Grafo ONNX de referencia: https://huggingface.co/onnx-community/Qwen3.5-0.8B-Text-ONNX
- Extensión Transformers.js: `@fugood/bricks-transformers` (no se proporciona URL en la información disponible)
