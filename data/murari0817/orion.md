# Murari0817/Orion

## Resumen

Orion es un modelo de lenguaje de tipo decoder-only con 113,3 millones de parámetros, publicado por el usuario Murari0817 en Hugging Face y entrenado desde cero (sin fine-tuning, sin merging y sin destilación de otro checkpoint). Emplea una arquitectura transformer pre-norm con RMSNorm, atención con GQA (12 cabezas de consulta y 4 de clave/valor), RoPE con theta 500000, QK-norm, activación SwiGLU y sin sesgos, almacenada en el formato del módulo `Qwen3` de la librería `transformers`. El vocabulario es de 32768 tokens y la longitud de contexto es de 4096 tokens, aunque el entrenamiento se realizó con 1024 tokens y solo el último 15 % de los tokens se procesó a 4096.

El modelo se entrenó sobre 2.000 millones de tokens con el optimizador Muon (Muon para matrices más AdamW) y un esquema de learning rate WSD. Su interés radica en ser un experimento reproducible de preentrenamiento a pequeña escala: el autor publica el código de entrenamiento (`model.py`, `train.py`, `run_cfg.json`) y el checkpoint crudo en el directorio `training/`, lo que permite auditar el proceso completo. La licencia es Apache 2.0 y el repositorio ocupa 0,7 GB.

Se trata de un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, orientado a investigación y experimentación con modelos de lenguaje pequeños (SLM) más que a despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only pre-norm; RMSNorm, GQA, RoPE (theta 500000), QK-norm, SwiGLU, sin sesgos; layout `Qwen3` de `transformers` |
| Parametros totales | 113.270.272 (113,3 M, con embeddings atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (entrenado a 1024; último 15 % de tokens a 4096) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también checkpoint crudo en `training/`) |

## Arquitectura y entrenamiento

Orion es un transformer decoder-only de 14 capas, anchura 768, 12 cabezas de atención y 4 cabezas KV (GQA), con embeddings atados. Usa normalización pre-norm con RMSNorm, RoPE con theta 500000, QK-norm para estabilizar la atención y SwiGLU como activación, todo sin términos de sesgo. La implementación reutiliza el layout de `Qwen3` de `transformers`, de modo que puede cargarse con `AutoModelForCausalLM`.

El preentrenamiento cubrió 2.000 millones de tokens con el optimizador Muon (Muon para matrices y AdamW para el resto de parámetros) y un schedule WSD. La ventana de entrenamiento fue de 1024 tokens durante la mayor parte del proceso, ampliándose a 4096 en el último 15 % de los tokens. No se documenta en la model card la composición del dataset (el campo de mezcla de datos queda como TODO), ni si hubo fases de RLHF, DPO o SFT; el autor indica explícitamente que no hay fine-tuning, merging ni destilación. El vocabulario es de 32768 tokens.

## Capacidades

- Generación de texto autoregresiva en inglés (la model card solo incluye un ejemplo en inglés; no se declaran idiomas soportados).
- Razonamiento y conocimiento general limitados por el tamaño (113 M de parámetros) y por el volumen de entrenamiento (2 B de tokens).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documenta modo de razonamiento con etiquetas think, visión, audio ni otras modalidades.
- Contexto efectivo de 4096 tokens, aunque el modelo solo vio secuencias de 4096 en el último 15 % del entrenamiento, por lo que el rendimiento en contextos largos es incierto.
- Reproducibilidad: se publican el código de entrenamiento y el checkpoint crudo, lo que permite reentrenar o auditar el proceso.

## Casos de uso

- Investigación en preentrenamiento a pequeña escala: Orion sirve como referencia reproducible para estudiar el efecto del optimizador Muon y del schedule WSD en modelos de ~100 M de parámetros, comparando curvas de pérdida con configuraciones alternativas.
- Experimentos de escalado de contexto: al haberse entrenado con 1024 tokens y ampliado a 4096 en el tramo final, es un caso de estudio útil para medir la degradación de perplejidad al extrapolar la ventana de contexto.
- Prototipado de pipelines de `transformers`: su carga directa con `AutoModelForCausalLM` y su licencia Apache 2.0 lo hacen adecuado para probar integraciones de inferencia (por ejemplo, servidores TGI o endpoints compatibles) sin coste de licencia.
- Generación de texto corto en entornos con recursos muy limitados: con 113 M de parámetros en fp32 ocupa unos 450 MB de pesos, por lo que puede ejecutarse en CPU o en GPU de gama baja para tareas de relleno de texto o demostraciones.
- Educación y docencia: el código de entrenamiento incluido (`model.py`, `train.py`, `run_cfg.json`) permite ilustrar un ciclo completo de preentrenamiento desde cero con un presupuesto de cómputo reducido.
- Base para fine-tuning experimental: al ser un checkpoint preentrenado sin ajuste, puede servir como punto de partida para probar técnicas de instrucción o alineamiento en modelos pequeños, siempre que se valide su calidad base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 450 MB de pesos (113,3 M × 4 bytes) más la caché KV; en fp16/bf16, unos 230 MB. La caché KV con 14 capas, 4 cabezas KV y dimensión de cabeza 64 es pequeña (del orden de decenas de MB para contextos de 4096 tokens).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no requiere A100 ni H100. Funciona en RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (y en CPU).
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag `text-generation-inference` en el Hub) y `endpoints_compatible`. No se publican pesos GGUF, por lo que `llama.cpp` u `Ollama` requerirían conversión previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orion (Murari0817) | 113,3 M | 4096 | 2 B tokens, desde cero, Muon + WSD | Apache 2.0 | Hugging Face, safetensors |
| SmolLM-135M (HuggingFaceTB) | 135 M | 2048 | Preentrenamiento a gran escala (cientos de miles de millones de tokens) | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Qwen2.5-0.5B | ~494 M | 32768 | Preentrenamiento + SFT/alineamiento | Apache 2.0 | Hugging Face, múltiples formatos |
| GPT-2 small | 124 M | 1024 | 40 GB de texto (WebText) | MIT | Hugging Face, múltiples formatos |

No se dispone de datos de benchmarks de Orion que permitan comparar su rendimiento con estas alternativas; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; la composición del dataset de entrenamiento no se especifica (campo TODO en la model card), por lo que no es posible evaluar sesgos de datos.
- Riesgo de alucinación: alto, esperable en un modelo de 113 M de parámetros entrenado con solo 2 B de tokens; no debe usarse para tareas que requieran fiabilidad factual.
- Limitaciones de contexto: la ventana nominal es de 4096 tokens, pero el entrenamiento a esa longitud solo cubrió el último 15 % de los tokens, por lo que el rendimiento más allá de 1024 tokens puede degradarse.
- Limitaciones de idioma: no se declaran idiomas soportados; el único ejemplo de la model card está en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de evaluación de calidad desaconseja su uso en producción sin validación previa.
- Caveats para producción: 0 descargas y 0 likes en el Hub, sin benchmarks publicados, sin variantes cuantizadas y sin documentación de la mezcla de datos; el modelo debe considerarse experimental.
- La model card indica que el checkpoint se almacena en el layout `Qwen3` de `transformers`, lo que implica dependencia de una versión de `transformers` que soporte ese módulo.

## Enlaces

- Hugging Face: https://huggingface.co/Murari0817/Orion
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
