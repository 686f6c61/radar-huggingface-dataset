# cwt114/LFM3-1.7B-Heretic-Abliterated-Thai

## Resumen

LFM3-1.7B-Heretic-Abliterated-Thai es un ajuste fino en tailandés de Vortecks/LFM3-1.7B-Heretic-Abliterated, que a su vez deriva de LiquidAI/LFM3-1.7B. Lo publica el usuario cwt114 en Hugging Face y está pensado para ejecutarse en local en dispositivos de borde, portátiles y GPU de 4–8 GB. Su objetivo principal es corregir los problemas de contaminación de escritura detectados en el modelo base cuando genera tailandés: caracteres CJK u otras escrituras extranjeras, palabras en inglés entre paréntesis y expresiones de traducción poco naturales.

El modelo conserva el ajuste de inglés, código, JSON, tool calling y recuperación en contexto largo del modelo base, además de la condición de abliterated (sin barreras de rechazo internas). Con unos 1,73B de parámetros reportados en la model card, se distribuye en safetensors BF16 (3,22 GiB) y cuatro cuantizaciones GGUF (Q4_K_M de 1,02 GiB hasta Q8_0 de 1,72 GiB). Es relevante porque combina una arquitectura híbrida pequeña de Liquid AI con una afinación lingüística verificada mediante evaluación A/B, y porque el repositorio está listo para desplegarse con llama.cpp, Ollama y LM Studio.

La ficha se publica el 31 de diciembre de 2026 con 0 descargas y 0 likes. La licencia es lfm1.0 (marcada como "other" en Hugging Face), y los idiomas declarados son tailandés (th) e inglés (en).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM3 tri-híbrida de Liquid AI (`Lfm3ForCausalLM`, código personalizado) |
| Parámetros totales | ~1,73B (según la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los ejemplos de uso emplean `-c 8192` |
| Tipos de cuantización | BF16 (safetensors), Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | th, en |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (BF16) y GGUF |
| Librería | transformers (con `trust_remote_code=True`) |
| Tamaño del repositorio | 9,1 GB |
| Modelo base | Vortecks/LFM3-1.7B-Heretic-Abliterated (finetune) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura tri-híbrida de Liquid AI para la familia LFM3, implementada en la clase `Lfm3ForCausalLM` con código personalizado (`custom_code`). La model card no detalla la composición interna de los tres mecanismos híbridos, por lo que ese desglose figura como no disponible. Los pesos base proceden de Vortecks/LFM3-1.7B-Heretic-Abliterated, un derivado "heretic-abliterated" de LiquidAI/LFM3-1.7B al que se le han eliminado los mecanismos de rechazo de seguridad.

Sobre esa base, el autor realizó un ajuste fino adicional con datos de replay mixtos para preservar inglés, código, matemáticas, tool calling y el comportamiento abliterated, mientras corregía la contaminación de escritura en tailandés. La model card no indica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO; todo ello figura como no disponible. Las GGUF se cuantizaron directamente desde el checkpoint BF16 fusionado (`model.safetensors`) con `llama.cpp`. El modelo admite la etiqueta think en su plantilla de chat (`enable_thinking`), desactivada en los ejemplos recomendados.

## Capacidades

- Generación de texto conversacional en tailandés con prosa fluida y sin contaminación de escrituras extranjeras según la evaluación del autor (0 % de CJK y 0 % de escrituras extranjeras frente al 40 % y 65 % del modelo base).
- Generación en inglés, con capacidades de código, JSON, matemáticas y tool calling conservadas mediante datos de replay.
- Soporte de tool calling y function calling, según la model card.
- Recuperación en contexto largo, mencionada en la descripción del autor; los ejemplos de despliegue usan una ventana de 8192 tokens.
- Modo de razonamiento controlable mediante la etiqueta think de la plantilla de chat (`enable_thinking`), desactivado por defecto en los ejemplos recomendados.
- Comportamiento abliterated: no aplica rechazos de seguridad internos heredados del modelo base.
- Compatible con API OpenAI a través de `llama-server` y con endpoints compatibles según las etiquetas del repositorio.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Atención al cliente en tailandés: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 8192 tokens y produce tailandés sin caracteres CJK ni palabras en inglés entre paréntesis, lo que reduce la edición posterior en respuestas automáticas.
- Generación de contenido editorial en tailandés: con temperatura de 0,6–0,7 y top_p 0,95, el autor recomienda su uso para escritura creativa y narración en tailandés con prosa más natural que la del modelo base.
- Asistentes locales en dispositivos de borde: las GGUF Q4_K_M (1,02 GiB) y Q5_K_M (1,17 GiB) permiten ejecutar el modelo en portátiles, CPU y GPU de 4–8 GB con llama.cpp u Ollama, sin depender de la nube.
- Integración en pipelines de código y JSON: conserva el soporte de tool calling y salida estructurada del modelo base, por lo que puede usarse como generador de llamadas a funciones o de respuestas JSON en aplicaciones pequeñas.
- Servidor compatible con OpenAI: `llama-server` expone la API `/v1/chat/completions`, lo que permite sustituir un endpoint remoto por el modelo local en aplicaciones existentes.
- Ajuste fino posterior: el checkpoint BF16 en safetensors (3,22 GiB) sirve como punto de partida para nuevos ajustes con `transformers` y `trust_remote_code=True`.
- Evaluación de modelos sin censura: al heredar los pesos abliterated, se puede usar en investigación sobre el comportamiento de modelos sin rechazos, siempre con moderación propia.

## Benchmarks y rendimiento

El autor publica una evaluación de calidad de salida en tailandés con 20 indicaciones retenidas sobre la cuantización Q8_0:

| Métrica | Base Q8_0 | Este modelo (Q8_0) |
|---|---|---|
| Tasa de contaminación CJK | 40,0 % | 0,0 % |
| Tasa de escrituras extranjeras | 65,0 % | 0,0 % |
| Inglés entre paréntesis | 45,0 % | 0,0 % |
| Latín no deseado | 80,0 % | 10,0 % |
| Introducciones/cierres artificiales | 5,0 % | 0,0 % |
| Fugas de tokens especiales o think | 0 | 0 |
| Ratio medio de caracteres tailandeses | 0,9705 | 0,9997 |
| Repetición media de 12-gramas | 0,0237 | 0,0454 |

Evaluación A/B con orden doble (Gemma-4 como juez, 40 llamadas): este modelo gana 14 veces, el base 2 y hay 4 empates. Puntuaciones medias: naturalidad de 2,52 a 3,17; vocabulario de 2,40 a 2,98; limpieza de 4,25 a 4,80; adherencia de 4,58 a 4,60.

La model card incluye también una comprobación de regresión multi-habilidad sobre 97 indicaciones (semilla 42, Q8_0), pero la tabla aparece truncada en la información disponible, por lo que no se muestran sus valores.

Rendimiento de inferencia reportado: aproximadamente 157 tok/s con Q8_0 en una RTX 5060.

## Requisitos de hardware

- VRAM estimada: el autor indica compatibilidad con GPU de 4–8 GB. Con Q4_K_M (1,02 GiB), Q5_K_M (1,17 GiB), Q6_K (1,33 GiB) y Q8_0 (1,72 GiB), más la memoria de la caché KV para 8192 tokens, el modelo cabe en GPU de gama de entrada.
- GPU recomendadas: el autor cita una RTX 5060 como referencia (unos 157 tok/s con Q8_0). También se mencionan Apple Silicon y CPU para las cuantizaciones más pequeñas.
- Compatibilidad con GPU de consumo: sí, en tarjetas de 4–8 GB o superiores con las cuantizaciones GGUF; el BF16 requiere más memoria (pesos de 3,22 GiB más caché).
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server` con API compatible con OpenAI), Ollama (`hf.co/cwt114/...`), LM Studio y `transformers` con `trust_remote_code=True`. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: ~157 tok/s con Q8_0 en RTX 5060 según el autor. No hay datos para el resto de configuraciones.
- Nota: las GGUF requieren una compilación reciente de `llama.cpp` con soporte de LFM3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Heretic-Abliterated-Thai (este) | ~1,73B | Ejemplos con 8192 | 0 % de contaminación de escrituras en tailandés; 14–2 frente al base en A/B | lfm1.0 | Hugging Face, GGUF |
| Vortecks/LFM3-1.7B-Heretic-Abliterated | no disponible | no disponible | 40 % de contaminación CJK en tailandés en la evaluación del autor | no disponible | Hugging Face |
| LiquidAI/LFM3-1.7B | no disponible en esta ficha | no disponible | Serviría como referencia upstream; sin datos en la información disponible | no disponible | Hugging Face |

No hay en la información proporcionada datos de modelos comparables de otro autor (tamaño, contexto o rendimiento), por lo que la comparativa con alternativas externas figura como no disponible.

## Limitaciones y advertencias

- Modelo abliterated: hereda los pesos sin barreras de rechazo del modelo base. Requiere moderación y salvaguardas adicionales en cualquier despliegue en producción.
- Riesgo de alucinación: no se publican evaluaciones de verdad o fidelidad factual; los datos disponibles solo cubren calidad lingüística en tailandés y la comprobación de regresión (truncada).
- Repetición ligeramente superior al base: el ratio de repetición de 12-gramas sube de 0,0237 a 0,0454; conviene aplicar repeat_penalty de 1,1.
- 10 % de latín no deseado persiste en la evaluación de Q8_0 pese a la mejora desde el 80 %.
- Idiomas: solo th y en; no se recomienda su uso fuera de esos idiomas.
- Licencia lfm1.0 (etiquetada como "other"): consultar los términos de uso comercial antes de desplegarlo; no se detallan restricciones en la información disponible.
- Código personalizado: requiere `trust_remote_code=True` en `transformers` y una versión reciente de `llama.cpp` con soporte de LFM3.
- Repositorio con 0 descargas y 0 likes: no hay evidencia externa de uso en producción.
- Se recomienda `enable_thinking=False` con temperatura 0,1 para QA, código y tool calling; el modo de pensamiento puede degradar la salida en esos casos.
- Arquitectura interna no documentada en la model card: no se detalla la composición de los tres mecanismos híbridos ni la longitud máxima de contexto garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/cwt114/LFM3-1.7B-Heretic-Abliterated-Thai
- Modelo base: https://huggingface.co/Vortecks/LFM3-1.7B-Heretic-Abliterated
- Modelo upstream: https://huggingface.co/LiquidAI/LFM3-1.7B
