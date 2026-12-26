# ml-intern-internal/gpt2-350m-fineweb-edu-pilot

## Resumen

`gpt2-350m-fineweb-edu-pilot` es un modelo de lenguaje de tipo decoder-only con arquitectura GPT-2 clásica, entrenado desde cero por la organización `ml-intern-internal` sobre el conjunto de datos FineWeb-Edu (configuración `sample-10BT`). Cuenta con aproximadamente 356 millones de parámetros (embeddings atados), 24 capas, dimensión de modelo 1024 y una ventana de contexto de 2048 tokens. El tokenizador es el de GPT-2 original (vocabulario de 50.257 tokens).

Se trata explícitamente de una ejecución piloto: el autor indica que cubre aproximadamente el 1 % del objetivo original de 20.000 millones de tokens y que el modelo no se espera que genere texto utilizable. Su propósito es validar el pipeline completo de entrenamiento (pre-tokenización en streaming, empaquetado, entrenamiento en bf16 y sincronización de checkpoints con el Hub) y medir el rendimiento del proceso.

Por su carácter de piloto y su nula tracción en el Hub (0 descargas, 0 likes al momento de la consulta), su relevancia es experimental y de ingeniería más que de aplicación práctica. Sirve como referencia reproducible para comparar configuraciones de entrenamiento desde cero con FineWeb-Edu a escala reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (24 capas, d_model 1024, 16 cabezas de atención) |
| Parametros totales | ~356 millones (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | ODC-BY |
| Formato de pesos | no disponible (no se especifica en la información disponible) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional de estilo GPT-2: 24 capas, dimensión de modelo 1024, 16 cabezas de atención, vocabulario de 50.257 tokens (tokenizador de `openai-community/gpt2`), embeddings atados y dropout 0.0. El contexto máximo es de 2048 tokens.

El entrenamiento se realizó sobre la partición `train` de `HuggingFaceFW/fineweb-edu` en su configuración `sample-10BT`, con flujo en streaming, mezcla aleatoria con un búfer de 10.000 documentos y empaquetado en bloques no solapados de 2048 tokens separados por `<|endoftext|>` (id 50256). Se usó el optimizador AdamW fusionado con betas (0,9, 0,95), weight decay 0,1, tasa de aprendizaje máxima 3e-4, 200 pasos de calentamiento y decaimiento coseno hasta el 10 % del pico. El tamaño efectivo de lote fue de 32 secuencias de 2048 tokens (65.536 tokens por paso), con precisión bf16 y recorte de gradiente de 1,0. La ejecución cubre aproximadamente el 1 % del objetivo de 20.000 millones de tokens, por lo que se trata de una prueba de humo a escala de pipeline y no de un entrenamiento completo.

## Capacidades

- Generación de texto autoregresiva básica, limitada por el carácter piloto del entrenamiento (el autor advierte de que no se espera texto utilizable).
- Modelado de lenguaje sobre dominio educativo en inglés (según la procedencia de FineWeb-Edu), aunque el idioma no está declarado explícitamente en la ficha.
- Capacidad de continuación y perplejidad medible en corpus educativos, útil para tareas de evaluación de pipelines.
- No dispone de tool calling, function calling, modo de razonamiento, visión, audio ni capacidades de agente.
- No hay ajuste por instrucciones (no se menciona SFT, RLHF ni DPO en la información disponible).

## Casos de uso

- Validación de pipelines de entrenamiento: el modelo sirve como caso de prueba reproducible para verificar pre-tokenización en streaming, empaquetado de secuencias de 2048 tokens y sincronización de checkpoints con el Hub antes de lanzar entrenamientos a mayor escala.
- Medición de throughput y comparación de infraestructura: al fijar un lote efectivo de 65.536 tokens por paso en bf16, permite comparar rendimiento entre distintas GPU o frameworks de entrenamiento.
- Referencias base para experimentos desde cero: investigadores pueden usarlo como línea base de 356 M de parámetros entrenada con FineWeb-Edu `sample-10BT` para comparar variantes de datos, optimizador o curricula.
- Estudios de escalado de datos: al conocer que cubre ~1 % del objetivo de 20 B de tokens, sirve para extrapolar curvas de pérdida frente a tokens vistos en configuraciones de ese orden de magnitud.
- Pruebas de cuantización y despliegue: aunque no se especifican cuantizaciones, sus 356 M de parámetros permiten probar flujos de conversión a formatos de inferencia como caso de bajo coste.
- Generación de texto de dominio educativo en inglés a muy baja calidad: útil únicamente como prueba de concepto de continuación de texto muy acotada, no en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16 aproximadamente 0,7-1,0 GB para pesos (356 M × 2 bytes ≈ 712 MB) más caché KV y overhead; en cuantización de 8 bits en torno a 0,4-0,6 GB; en 4 bits en torno a 0,3-0,5 GB (estimaciones orientativas, no publicadas en la ficha).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en bf16; para entrenamiento del piloto se empleó bf16, aunque no se especifica el hardware utilizado.
- Compatible con GPU de consumo: cabe holgadamente en tarjetas como RTX 3060, RTX 4060 o superiores; también puede ejecutarse en CPU con bajo throughput.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI serían aplicables en principio, pero no hay confirmación de formatos de pesos disponibles (safetensors, GGUF) en la información proporcionada.
- Latencia y throughput estimados: no disponible.
- Entrenamiento: el script `train.py` emplea bf16, lote efectivo de 32 × 2048 tokens y `PUSH_EVERY` de 400 pasos para volcado de checkpoints; no se reportan tiempos por paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| gpt2-350m-fineweb-edu-pilot | ~356 M | 2048 | ODC-BY | Piloto (~1 % del objetivo de tokens), 0 descargas |
| openai-community/gpt2-medium | 355 M | 1024 | MIT (según el repositorio de GPT-2) | Entrenado sobre WebText, ampliamente utilizado |
| EleutherAI/pythia-410m | 410 M | 2048 | Apache-2.0 | Entrenado sobre The Pile, con checkpoints intermedios |

La comparación muestra que el tamaño es similar a GPT-2 medium y que el contexto de 2048 tokens lo alinea con Pythia-410m. A diferencia de ambos, el modelo piloto se entrenó sobre una fracción mínima de datos (~1 % de 20 B de tokens), por lo que su rendimiento en tareas de lenguaje no es comparable al de modelos entrenados a escala completa. No hay benchmarks publicados para confirmar esto numéricamente.

## Limitaciones y advertencias

- Modelo piloto con entrenamiento parcial (~1 % del objetivo de 20.000 millones de tokens): el autor advierte explícitamente de que no se espera que produzca texto utilizable.
- Riesgo muy alto de generación incoherente, repetitiva y alucinaciones, dada la baja cantidad de entrenamiento.
- No hay ajuste por instrucciones ni por preferencias humanas (no se reporta SFT, RLHF ni DPO), por lo que no responde a formatos de chat convencionales.
- Idiomas soportados no declarados; la procedencia de los datos (FineWeb-Edu) apunta a inglés, con cobertura muy limitada de otros idiomas.
- Ventana de contexto de 2048 tokens, adecuada para experimentos pero reducida para tareas de documentos largos.
- Licencia ODC-BY: permite uso comercial con atribución; debe revisarse el cumplimiento de atribución sobre el dataset y los términos del tokenizador de GPT-2.
- No se documentan sesgos; al entrenarse sobre FineWeb-Edu filtrado por criterios educativos, los sesgos dependerán del filtrado del dataset y del bajo número de tokens vistos.
- No se especifican formatos de pesos ni cuantizaciones, lo que complica la integración directa en frameworks de producción.
- 0 descargas y 0 likes: modelo interno de la organización `ml-intern-internal`, sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ml-intern-internal/gpt2-350m-fineweb-edu-pilot
- Dataset FineWeb-Edu: https://hf.co/datasets/HuggingFaceFW/fineweb-edu
- Artículo FineWeb-Edu (Penedo et al., 2024): https://arxiv.org/abs/2406.17557
- Tokenizador GPT-2: https://hf.co/openai-community/gpt2
- Seguimiento del entrenamiento (Trackio): https://trackio.hf.co/GuillaumeSalouHF/gpt2-350m-fineweb-edu-pilot-trackio
- ML Intern: https://hf.co/chat?mode=ml-intern
