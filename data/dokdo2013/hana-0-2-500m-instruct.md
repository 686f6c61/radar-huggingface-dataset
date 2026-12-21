# dokdo2013/Hana-0.2-500M-Instruct

## Resumen

Hana-0.2-500M-Instruct es un modelo de lenguaje de 499,19 millones de parámetros desarrollado por dokdo2013 (Hana Labs), ajustado por instrucciones sobre el modelo base Hana-0.2-500M-Base, entrenado con 16.000 millones de tokens. Está orientado a conversación en coreano e inglés y soporta tool calling, con una arquitectura derivada de Qwen3 según las etiquetas del repositorio y pesos en formato safetensors.

El modelo se libera bajo licencia Apache-2.0 como pesos abiertos (OpenWeight), aunque el corpus de preentrenamiento y las listas detalladas de fuentes permanecen privados. Entre tres candidatos de post-entrenamiento (SFT controlado v4.1, SFT ampliado de 46K y SimPO de dos ejes), se promovió el checkpoint v4.1 por su fiabilidad conversacional, con 11/17 en dev17, 3/3 de precisión en tool calling y un 55,73% en la plantilla de chat KO3_chat.

Su relevancia radica en que demuestra que un modelo de 500M parámetros puede superar a referencias del mismo tamaño como Qwen2.5-0.5B-Instruct en tareas en coreano (KO3 +2,70 puntos porcentuales con p=0,0234) y en perplejidad BPB sobre Wikipedia coreana y código, con un coste de inferencia muy bajo y despliegue viable en GPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3 (etiqueta `qwen3`); transformer decoder-only |
| Parámetros totales | 499.192.832 (499,19M) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF disponible en repositorio separado (`Hana-0.2-500M-Instruct-GGUF`); cuantizaciones específicas no detalladas |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only derivada de Qwen3, con 499,19M de parámetros totales en configuración densa. El preentrenamiento del modelo base Hana-0.2-500M-Base utilizó 16.000 millones de tokens. La model card menciona pesos con residual-folded en proporción 1/32, motivo por el que recomienda cargar en `bfloat16` o `float32` y evitar `float16`.

El post-entrenamiento se realizó mediante SFT controlado (checkpoint v4.1), seleccionado frente a un SFT ampliado de 46K (descartado por regresiones de formato y filtrado de datos) y frente a un ajuste SimPO de dos ejes (rechazado por regresiones de seguridad y de BPB). La model card documenta un hallazgo técnico relevante sobre tool calling: en la serialización de turnos previos `<|tool_call|>`, el espaciado del JSON (estilo Python `": "` y `", "` frente a JSON compacto) desplaza la probabilidad del siguiente token en el token fusionado 11953 (`' {"'`) de un 0,016% a un 98,68%, elevando la precisión exacta de argumentos del 0-20% al 100% en un ablation controlado de 10 ciudades. También se realizó una auditoría de memorización con resultado de 0/150 (0,0%) en continuaciones literales de 50 caracteres.

## Capacidades

- Generación de texto y conversación multi-turno en coreano e inglés.
- Razonamiento y tareas de comprensión en coreano (evaluado en KO5, KO4, KO3 y COPA).
- Generación de código (evaluado mediante Code BPB con 0,3384).
- Tool calling y function calling con precisión 3/3 en las pruebas del autor.
- Soporte de plantilla de chat (`apply_chat_template`) con tokens especiales `<|im_start|>`, `<|im_end|>` y `<|eos|>`.
- Capacidades multilingües limitadas a coreano e inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional en coreano en producción: la ventana de contexto no está publicada, pero el modelo está entrenado sobre 16B tokens y ajustado con SFT para diálogo; puede servir como chatbot ligero en aplicaciones web o móviles con latencia baja.
- Agentes con tool calling: el modelo soporta invocación de herramientas con precisión 3/3 en las pruebas del autor; es adecuado para pipelines que necesiten llamadas a APIs externas con JSON, siempre que se serialice el historial con espaciado Python-style según la nota técnica del autor.
- Clasificación y respuestas cortas en coreano: con 500M parámetros puede desplegarse en entornos con recursos limitados para tareas de moderación, etiquetado o respuesta a preguntas frecuentes.
- Generación de código asistida en inglés y coreano: el BPB de código (0,3384) lo sitúa cerca de Qwen2.5-0.5B-Instruct (0,3680), por lo que puede usarse en autocompletado o sugerencias de código ligeras.
- Investigación sobre eficiencia de modelos pequeños: el repositorio incluye evaluación pública y código en GitHub, útil para estudios de post-entrenamiento (SFT frente a SimPO) y de cuantización.
- Despliegue en borde o dispositivos con poca VRAM: al ser un modelo de 500M con GGUF disponible, puede ejecutarse en CPU o en GPU de consumo mediante llama.cpp u Ollama para aplicaciones de bajo coste.

## Benchmarks y rendimiento

| Modelo | KO5 (%) | KO4 (sin BoolQ) | KO3 | EN2 (%) | Ko Wiki BPB | Code BPB | KO3_chat (n=200) |
|---|---|---|---|---|---|---|---|
| Hana-0.2-500M-Instruct (v4.1) | 46,76 | 46,03 | 42,31 | 40,80 | 0,8320 | 0,3384 | 55,73 |
| Hana-0.2-500M-Instruct-46K | 50,33 | 50,48 | 43,05 | 40,55 | 0,8241 | 0,3357 | 51,57 |
| Hana-0.2-500M-Instruct-SimPO | 48,00 | 47,57 | 41,68 | 41,35 | 0,8463 | 0,3514 | 55,08 |
| Hana-0.1-500M-Instruct | 44,06 | 42,64 | 40,32 | 39,35 | 0,9173 | 0,6683 | 50,90 |
| Qwen2.5-0.5B-Instruct | 45,90 | 44,95 | 39,61 | 44,75 | 1,1202 | 0,3680 | 47,43 |

Frente a Hana-0.1-500M-Instruct: KO5 +2,71 puntos porcentuales (IC 95% [+1,35, +4,09], p=0,0001) y Code BPB -0,3299 (p=0,0001). Frente a Qwen2.5-0.5B-Instruct: KO5 +0,87 (p=0,4426, no significativo), KO3 +2,70 (p=0,0234), COPA +8,90 (p=1,49e-7), Ko Wiki BPB -0,2882 (p=0,0001) y Code BPB -0,0296 (p=0,0002); Qwen lidera EN2 (-3,95, p=0,0006) y math BPB. En BoolQ con normalización por longitud de bytes y tokens todos los modelos colapsan a "아니오" (49,70%); con raw_nll sin normalizar, Hana-0.2-Instruct obtiene 55,30% frente a 60,30% de Qwen2.5-0.5B-Instruct.

## Requisitos de hardware

- VRAM estimada: en bfloat16, alrededor de 1 GB para los pesos (499M parámetros) más overhead de activaciones y KV cache; en cuantización GGUF Q4 el peso se reduce aproximadamente a 0,3 GB (estimación basada en el tamaño del repositorio de 1,0 GB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM en bfloat16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles sin problemas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles, llama.cpp y Ollama mediante el repositorio GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Hana-0.2-500M-Instruct | 499,19M | No disponible | Apache-2.0 | Hugging Face, GGUF, demo web | KO3 42,31%, KO3_chat 55,73% |
| Qwen2.5-0.5B-Instruct | ~500M | No disponible | Apache-2.0 | Hugging Face | EN2 44,75%, math BPB superior |
| Hana-0.1-500M-Instruct | ~500M | No disponible | Apache-2.0 | Hugging Face | KO3 40,32%, KO3_chat 50,90% |

Hana-0.2-500M-Instruct supera a Qwen2.5-0.5B-Instruct en coreano y en BPB de Wikipedia coreana y código, pero Qwen mantiene ventaja en inglés y matemáticas. Frente a su versión anterior (Hana-0.1), mejora de forma significativa en KO5 y Code BPB.

## Limitaciones y advertencias

- Modelos de 500M pueden alucinar hechos, calcular mal comparaciones decimales sin asistencia (por ejemplo, `2.5 - 2.45`) y fallar en rechazos de seguridad en casos límite; se recomienda validación a nivel de aplicación y filtros de seguridad externos.
- La ventana de contexto no está publicada; no se debe asumir un contexto largo.
- El soporte multilingüe se limita a coreano e inglés; el rendimiento en otros idiomas no está evaluado.
- La licencia Apache-2.0 permite uso comercial, pero el corpus de preentrenamiento y las listas de fuentes permanecen privados, lo que limita la reproducibilidad completa del entrenamiento.
- La auditoría de memorización (0/150) aplica estrictamente a la condición de prueba descrita y no constituye una garantía general de derechos de autor.
- Los experimentos exploratorios de QAT con STE Q4_0 se realizaron sobre el candidato 46K descartado y no están incluidos en esta versión.
- Para tool calling en multi-turno es necesario serializar el JSON con espaciado Python-style; el JSON compacto degrada la precisión de argumentos.
- Cargar en float16 puede producir inestabilidad por los pesos con residual-folded 1/32; usar bfloat16 o float32.

## Enlaces

- Hugging Face: https://huggingface.co/dokdo2013/Hana-0.2-500M-Instruct
- Modelo base: https://huggingface.co/dokdo2013/Hana-0.2-500M-Base
- GGUF: https://huggingface.co/dokdo2013/Hana-0.2-500M-Instruct-GGUF
- Demo web: https://try.hanalabs.kr
- Informe técnico (EN): https://hanalabs.kr/en/research/hana-0-2-500m-technical-report
- Informe técnico (KO): https://hanalabs.kr/ko/research/hana-0-2-500m-technical-report
- Nota técnica de tool calling (EN): https://hanalabs.kr/en/research/hana-0-2-500m-tool-calling-postmortem
- Nota técnica de tool calling (KO): https://hanalabs.kr/ko/research/hana-0-2-500m-tool-calling-postmortem
- Código y evaluación pública: https://github.com/dokdo2013/hana
