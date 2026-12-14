# ml-intern-internal/fineweb-edu-gpt-pilot

## Resumen

fineweb-edu-gpt-pilot es un modelo de lenguaje de tipo GPT-2 entrenado desde cero por el usuario ml-intern-internal sobre el dataset HuggingFaceFW/fineweb-edu (configuración `sample-10BT`). Se trata de un piloto de bajo presupuesto de un entrenamiento mayor planificado de 350M de parámetros por 20B de tokens: reutiliza exactamente el mismo pipeline (script `train.py` en PyTorch puro) pero consume aproximadamente 1/60 de los tokens, con unos 500M de tokens en una sola pasada.

El modelo tiene una arquitectura transformer decoder-only de estilo GPT-2 con pre-LN, atención causal implementada mediante `F.scaled_dot_product_attention`, embeddings atados y sin sesgos. Cuenta con 10 capas, 8 cabezas de atención, dimensión de modelo 512 y una ventana de contexto de 1024 tokens, con el tokenizador de GPT-2 (50.257 tokens de vocabulario). El total de parámetros es de aproximadamente 31M sin embeddings y unos 57M incluyéndolos.

Su relevancia es fundamentalmente metodológica y educativa: sirve como verificación de que el pipeline de preentrenamiento funciona de extremo a extremo antes de escalar, y como referencia reproducible para quien quiera ejecutar un preentrenamiento completo en una sola GPU. No es un modelo destinado a producción ni a tareas de razonamiento complejo, sino un artefacto de investigación con resultados aún pendientes de publicar en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 style: transformer decoder-only, pre-LN, atención causal con `F.scaled_dot_product_attention`, embeddings atados, sin sesgos |
| Parametros totales | ~57M incluyendo embeddings (~31M sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (solo se menciona `model.safetensors` en bf16 durante el entrenamiento) |
| Idiomas soportados | no disponible (el dataset fineweb-edu es mayoritariamente inglés, pero la model card no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clásica: transformer decoder-only con normalización previa a cada subcapa (pre-LN), atención causal multi-cabeza implementada con la función escalada de PyTorch, embeddings de entrada y de salida atados y ausencia de términos de sesgo en las capas lineales. La configuración concreta es de 10 capas, 8 cabezas de atención y dimensión de modelo 512, con un vocabulario de 50.257 tokens correspondiente al tokenizador `openai-community/gpt2`.

El entrenamiento se realizó con el script `train.py` en PyTorch puro sobre el split `train` de `HuggingFaceFW/fineweb-edu` (config `sample-10BT`, 9,7M de filas y ~10B de tokens), del cual se consumió aproximadamente el 5% en una única pasada en streaming con un buffer de shuffle de 10.000 documentos. Los documentos se concatenan con separadores EOS y se empaquetan en bloques de 1024 tokens. El batch efectivo es de 32 secuencias × 16 pasos de acumulación × 1024 tokens de contexto = 524k tokens por paso, con unas 950 iteraciones totales. Se usó AdamW (betas 0.9 y 0.95) con learning rate 2e-3 con decaimiento coseno hasta 2e-4, 20 pasos de warmup, weight decay 0.1 y clipping de gradiente 1.0, todo en autocast bf16. El conjunto de evaluación es de 64 bloques reservados generados con un shuffle sembrado independiente. No se menciona RLHF, DPO ni ninguna fase de ajuste fino posterior al preentrenamiento.

## Capacidades

- Generación de texto autoregresiva básica, limitada por el tamaño del modelo (~31M parámetros no-embedding) y por los ~500M tokens de entrenamiento.
- Modelado de lenguaje causal: continuación de texto y estimación de probabilidad de secuencias.
- Capacidad multilingüe: no disponible; el dataset de origen es mayoritariamente inglés y la model card no declara idiomas.
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso y uso como agente: no soportado de forma fiable por el tamaño y el régimen de entrenamiento.
- Modo thinking, visión o audio: no disponible.
- Capacidad de servir como base para experimentos de ajuste fino y como referencia reproducible de pipeline de preentrenamiento.

## Casos de uso

- Verificación de pipelines de preentrenamiento: el modelo y su script permiten comprobar de extremo a extremo que la tokenización, el empaquetado en bloques de 1024 tokens, el streaming del dataset y el guardado de checkpoints funcionan antes de lanzar un run mayor de 350M × 20B.
- Reproducción educativa de un preentrenamiento completo: con una sola GPU de 24 GB y entre 75 y 100 minutos en una L4 o A10G se puede ejecutar el entrenamiento entero de 500M de tokens, lo que lo hace adecuado para cursos y talleres.
- Pruebas de integración de infraestructura: sirve para validar el logging con TrackIO, el push de checkpoints cada 200 pasos al Hub y el flujo de credenciales `HF_TOKEN`/`HUB_REPO` sin coste elevado.
- Benchmarking de throughput y precisión: al ser un run pequeño y determinista en configuración, permite medir tokens/s y pérdida de validación en distintas GPUs y comparar configuraciones de bf16 y acumulación de gradiente.
- Generación de texto de baja exigencia en entornos de prueba: puede usarse para poblar fixtures y tests de sistemas que consumen salidas de modelos de lenguaje, sin pretensión de calidad.
- Base para experimentos de ajuste fino a pequeña escala: su tamaño (~57M parámetros incluyendo embeddings) permite iterar rápidamente en tareas de clasificación o generación restringida con recursos mínimos.
- Estudio de dinámicas de escalado: la model card documenta la relación entre parámetros, tokens y FLOPs (≈6·N·D), lo que facilita comparar el piloto con el run objetivo de 350M × 20B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que la sección de resultados está pendiente de la primera ejecución ("To be filled by the first run") y que el script registra pérdida de entrenamiento, pérdida/perplejidad de validación y tokens/s cada 10 y 50 pasos, respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño (~57M parámetros), la inferencia en bf16 requeriría del orden de 0,1 GB de pesos, holgadamente por debajo de cualquier GPU consumer.
- VRAM para entrenamiento: la model card indica que 24 GB son "ample" (suficientes de sobra) para el run completo de 500M de tokens con batch efectivo de 524k tokens por paso.
- GPU recomendadas para entrenamiento: L4 o A10G según la model card (75–100 minutos para el run completo); cualquier GPU CUDA con 24 GB o más es válida.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del modelo y del batch.
- Opciones de despliegue: no se especifican en la model card; el artefacto publicado es `model.safetensors` en formato PyTorch, por lo que sería necesario convertirlo para usarlo con llama.cpp, Ollama, vLLM o TGI si se desea servir.
- Latencia y throughput: no disponibles; la model card menciona que el script registra tokens/s pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fineweb-edu-gpt-pilot | ~57M (incl. embeddings) | 1024 | ~500M tokens de fineweb-edu | no disponible | Hugging Face (repo `ml-intern-internal/fineweb-edu-gpt-pilot`) |
| GPT-2 small (referencia de arquitectura) | 124M | 1024 | ~40B tokens de WebText | MIT (pesos originales de OpenAI) | Ampliamente disponible |
| Modelos de ~50–100M de parámetros de la familia Pythia | 70M–160M | 2048 | 300B tokens de The Pile | Apache 2.0 | Hugging Face (EleutherAI) |

La comparación es aproximada: el piloto comparte arquitectura con GPT-2 small pero tiene menos de la mitad de parámetros y ha visto del orden de 80 veces menos tokens que GPT-2 small y cientos de veces menos que los modelos Pythia de tamaño similar. No se dispone de benchmarks publicados que permitan comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Modelo de investigación de muy pequeño tamaño (~31M parámetros no-embedding) y entrenado con solo ~500M tokens: la calidad de generación será muy limitada y no es apta para uso en producción.
- Riesgo elevado de alucinación y de generar texto incoherente o repetitivo, especialmente en secuencias largas.
- Ventana de contexto de solo 1024 tokens, insuficiente para tareas que requieran contexto largo.
- Idiomas soportados no declarados; el corpus de origen es mayoritariamente inglés, por lo que el rendimiento en castellano será previsiblemente pobre.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene contactar con el autor antes de cualquier uso más allá de la experimentación.
- Sesgos heredados de fineweb-edu: el dataset filtra contenido educativo pero no elimina sesgos sociales, de género o culturales presentes en la web.
- No se han publicado resultados de evaluación, por lo que no existe evidencia empírica de su rendimiento más allá de la pérdida de entrenamiento y validación.
- El repositorio no incluye pipeline declarado ni idiomas, y no se han publicado conversiones a GGUF ni integraciones con frameworks de servicio.
- El estado del modelo corresponde a un piloto; el run objetivo de 350M × 20B tokens aún no se ha ejecutado según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/fineweb-edu-gpt-pilot
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de FineWeb: https://arxiv.org/abs/2406.17557
- Tokenizador GPT-2: https://huggingface.co/openai-community/gpt2
- Script de entrenamiento: `train.py` dentro del repositorio del modelo
- Lanzamiento del piloto vía ML Intern: https://hf.co/chat?mode=ml-intern&prompt=Run%20the%20pilot%20pretraining%20in%20ml-intern-internal%2Ffineweb-edu-gpt-pilot
- Escalado a 350M × 20B vía ML Intern: https://hf.co/chat?mode=ml-intern&prompt=Scale%20ml-intern-internal%2Ffineweb-edu-gpt-pilot%20to%20350M%20params%20on%2020B%20tokens
