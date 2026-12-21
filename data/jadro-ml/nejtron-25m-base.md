# Jadro-ML/Nejtron-25M-Base

## Resumen

Nejtron-25M-Base es un modelo de lenguaje de 24,6 millones de parámetros entrenado desde cero por Jadro ML sobre el conjunto de datos TinyStories, una colección de cuentos infantiles sencillos en inglés. Se trata de un modelo base puro: su única función es continuar texto, no mantener conversaciones ni seguir instrucciones. La arquitectura es de tipo Llama (`LlamaForCausalLM`) con 6 capas, dimensión oculta de 512, 8 cabezas de atención, tamaño feed-forward de 1536, RMSNorm, RoPE, SwiGLU y embeddings de entrada y salida atados.

Su relevancia radica en ser un ejemplo de libro de entrenamiento eficiente y reproducible: 500 millones de tokens procesados en una sola pasada sobre los datos, 61.035 pasos de optimización y un coste de cómputo de 2,9 horas en una única GPU de consumo (AMD Radeon RX 6800 con ROCm). Con una pérdida de validación final de 1,192 (perplejidad 3,3), el modelo demuestra que un entrenamiento bien ajustado con datos de calidad puede producir cuentos coherentes con un presupuesto mínimo.

La ventana de contexto es de 512 tokens, el tokenizador es un SentencePiece BPE propio de 8.192 tokens entrenado sobre TinyStories, y los pesos se distribuyen en fp32 (99 MB) en formato safetensors. El modelo está orientado exclusivamente al inglés y su conocimiento del mundo real es muy limitado: fuera del dominio de los cuentos infantiles, los resultados son inconsistentes o directamente incorrectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): 6 capas, 512 de dimensión oculta, 8 cabezas de atención, 1536 de tamaño feed-forward, RMSNorm, RoPE, SwiGLU, embeddings atados |
| Parametros totales | 24.648.192 (24,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF (disponible en el repositorio `Jadro-ML/Nejtron-1-25M-Base-GGUF`; el autor cita Q4_K_M en sus mediciones de velocidad) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 99 MB); GGUF en repositorio aparte |

Datos adicionales del tokenizador: SentencePiece BPE propio, 8.192 tokens, entrenado sobre TinyStories. Fecha de creación del repositorio: diciembre de 2026.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo Llama, con 6 capas, dimensión oculta de 512, 8 cabezas de atención, tamaño intermedio de 1536, normalización RMSNorm, codificación posicional rotatoria (RoPE), activación SwiGLU y embeddings de entrada y salida compartidos. El tokenizador es un SentencePiece BPE de 8.192 tokens entrenado específicamente sobre TinyStories.

El entrenamiento se realizó sobre el split de entrenamiento de TinyStoriesV2-GPT4 (2,7 millones de cuentos, 532 millones de tokens), viendo 500 millones de tokens en aproximadamente una pasada sobre los datos (unos 20 tokens por parámetro). El proceso duró 61.035 pasos con un batch de 16 secuencias de 512 tokens, optimizador AdamW con weight decay 0,1, tasa de aprendizaje de 5e-4 con 600 pasos de calentamiento y decaimiento coseno hasta 5e-5, recorte de gradiente de 1,0 y precisión mixta fp16. Todo el entrenamiento se ejecutó en 2,9 horas sobre una única AMD Radeon RX 6800 con ROCm. La pérdida de validación final fue de 1,192 (perplejidad 3,3) en el split de validación de TinyStoriesV2-GPT4. No se aplicaron técnicas de RLHF, DPO ni ajuste por instrucciones: es un modelo base puro.

## Capacidades

- Generación y continuación de texto en inglés, específicamente cuentos infantiles sencillos con vocabulario básico.
- Cierre autónomo de la historia mediante el token `<|endoftext|>`.
- Generación de texto con muestreo configurable (temperatura, top-k) y decodificación autoregresiva estándar.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta modo de razonamiento (etiquetas think) ni capacidades de visión o audio.
- Capacidad multilingüe: no disponible; solo inglés.
- No es un modelo instructivo: no responde preguntas ni sigue instrucciones.

## Casos de uso

- Generación de cuentos infantiles: dado un inicio como "Once upon a time", el modelo continúa la historia de forma coherente y la cierra por sí mismo con el token de fin. Es adecuado porque fue entrenado exclusivamente sobre cuentos de estructura simple.
- Prototipado educativo y de investigación: sirve para estudiar el comportamiento de modelos pequeños, el efecto del tamaño y de los datos en la calidad del lenguaje, y para reproducir experimentos de entrenamiento con recursos mínimos.
- Experimentos de ajuste fino (fine-tuning): su tamaño de 24,6 M de parámetros y su licencia Apache 2.0 permiten ajustarlo en una GPU de consumo para tareas de generación de texto muy acotadas.
- Evaluación de infraestructura de inferencia: por su velocidad (unos 2.900 tokens por segundo con Q4_K_M en un procesador de escritorio i5-12600K), es útil para validar pipelines de despliegue con llama.cpp, LM Studio u Ollama antes de escalar a modelos mayores.
- Generación de datos sintéticos simples: puede producir grandes volúmenes de cuentos cortos en inglés para aumentar datasets de entrenamiento de modelos más pequeños o para pruebas de estrés de pipelines de datos.
- Demostraciones interactivas en navegador: el autor lo ofrece en chat.jadroml.com para que los usuarios prueben la continuación de historias sin infraestructura local.
- Benchmarking comparativo de modelos pequeños: sirve como línea base para comparar calidad de generación de historias frente a otros modelos entrenados en TinyStories o modelos base pequeños como GPT-2.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card incluye gráficas (HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA para modelos base pequeños; calidad de historias evaluada a ciegas; velocidad de salida en RX 6800 e i5-12600K) pero no tablas con valores concretos. El autor indica cualitativamente que los modelos Base escriben historias simples "aproximadamente igual de bien que otros modelos entrenados con historias, y mejor que GPT-2", y que en la mayoría de benchmarks estándar puntúan cerca del azar.

Datos de entrenamiento disponibles: pérdida de validación final de 1,192 (perplejidad 3,3) en el split de validación de TinyStoriesV2-GPT4. Velocidad de salida citada: aproximadamente 2.900 tokens por segundo con cuantización Q4_K_M en un Intel i5-12600K.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (99 MB de pesos más overhead de activaciones y KV cache para 512 tokens de contexto); en cuantización Q4_K_M, del orden de decenas de megabytes.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el autor entrenó el modelo en una AMD Radeon RX 6800 (ROCm) y midió velocidad de salida en esa misma GPU y en un i5-12600K.
- Cabe en cualquier GPU de consumo, incluidas integradas, y funciona en CPU sin problemas.
- Opciones de despliegue: `transformers` con `sentencepiece`, llama.cpp, LM Studio, Ollama y cualquier runtime compatible con GGUF (repositorio `Jadro-ML/Nejtron-1-25M-Base-GGUF`). El tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints del Hub.
- Latencia y throughput estimados: unos 2.900 tokens por segundo con Q4_K_M en un i5-12600K según el autor; no se proporcionan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-25M-Base | 24,6 M | 512 tokens | TinyStoriesV2-GPT4 (500 M tokens) | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| GPT-2 (small) | 124 M | 1.024 tokens | WebText (datos generales) | MIT | Hugging Face |
| SmolLM2-135M | 135 M | no disponible en la información | Datos generales (no detallado) | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B | no disponible en la información | Datos generales (no detallado) | Apache 2.0 | Hugging Face |

La model card menciona comparaciones cualitativas con GPT-2, SmolLM2-135M y TinyLlama-1.1B: en calidad de historias el Nejtron-25M se sitúa a la altura de otros modelos entrenados en historias y por encima de GPT-2; en chat, los modelos Instruct de la familia Nejtron quedan por detrás de SmolLM2-135M y TinyLlama-1.1B (evaluación ciega de 30 preguntas por modelo, margen de 12 a 16 puntos). No hay datos numéricos de benchmarks para completar la comparativa.

## Limitaciones y advertencias

- Dominio muy restringido: solo conoce el mundo de los cuentos infantiles simples (cosas cotidianas, animales, emociones, palabras sencillas). Cualquier prompt fuera de ese dominio (datos reales, matemáticas, código, otros idiomas) se convierte en un cuento infantil o en texto sin sentido.
- No responde preguntas ni sigue instrucciones: es un modelo base, no instructivo.
- Riesgo de alucinación alto fuera del dominio de entrenamiento; incluso dentro del dominio, los hechos del mundo real no son fiables.
- Solo inglés; no hay soporte multilingüe.
- Ventana de contexto limitada a 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- El tokenizador no espera un token `<s>` al inicio (el modelo nunca lo vio durante el entrenamiento), lo que debe tenerse en cuenta al integrarlo.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el modelo no está pensado para aplicaciones de producción reales por su calidad y alcance limitados.
- En benchmarks estándar (HellaSwag, ARC-Easy, PIQA, BLiMP, LAMBADA) puntúa cerca del azar, según el propio autor.
- El repositorio tiene muy poca tracción (133 descargas, 1 like en el momento de la consulta), por lo que no hay una comunidad amplia que haya validado su comportamiento en distintos entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-25M-Base
- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base-GGUF
- Demostración en navegador: https://chat.jadroml.com
- Página de la familia Nejtron (resultados y metodología): https://jadroml.com/nejtron
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper de TinyStories (arXiv:2305.07759): https://arxiv.org/abs/2305.07759
- Paper de LLaMA (arXiv:2302.13971): https://arxiv.org/abs/2302.13971
