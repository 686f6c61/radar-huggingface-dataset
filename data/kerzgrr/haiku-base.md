# kerzgrr/Haiku-base

## Resumen

Haiku-base es un checkpoint de preentrenamiento de tipo base, con aproximadamente 655 millones de parámetros, desarrollado por el usuario kerzgrr como sucesor de la familia Tercet. Se trata de un modelo híbrido que combina capas recurrentes de Kimi Delta Attention (KDA) con capas de atención completa gated MLA, siguiendo un esquema de bloques donde cada cuarta capa es MLA y las tres restantes son KDA. El objetivo es explorar arquitecturas híbridas de memoria lineal que reduzcan el coste computacional de la atención tradicional manteniendo capacidad de modelado del lenguaje.

El modelo se distribuye como checkpoint base, entrenado exclusivamente con predicción del siguiente token sobre FineWeb-Edu, y no está ajustado para seguir instrucciones. Su relevancia radica en ser una implementación abierta y de pequeño tamaño de una arquitectura híbrida con attention lineal, útil para investigación sobre eficiencia y para experimentación en entornos con recursos limitados. Emplea un tokenizador BPE propio de 65.536 tokens y una ventana de contexto entrenada de 2.048 tokens, con embeddings posicionales máximos de 32.768.

Con licencia Apache 2.0 y pesos en safetensors de aproximadamente 1,22 GiB en bfloat16, el modelo está pensado para continuación de texto y experimentación arquitectónica más que para despliegue conversacional directo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Haiku: Kimi Delta Attention (KDA) + gated MLA (NoPE) |
| Parámetros totales | 655.270.488 (desplegables) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; embeddings posicionales máximos 32.768 |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, pesos EMA) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de decoder híbrido de 36 capas con un tamaño oculto de 1.024 y una capa intermedia MLP de 3.840. El esquema de bloques alterna tres capas KDA por cada capa gated MLA (proporción 3:1 recurrente-atención), resultando en 27 capas KDA y 9 capas MLA. Las capas KDA implementan memoria recurrente de tiempo lineal mediante la librería flash-linear-attention, con 8 cabezas de 128 dimensiones. Las capas MLA siguen el estilo de DeepSeek, con KV latente, consultas y claves basadas solo en contenido (NoPE) y puerta de salida de rango completo. El MLP usa SiTU-GLU, las residuales son de tipo block attention residual y la normalización es RMSNorm centrada en cero. Los embeddings de entrada y salida están atados. La atención usa 8 cabezas, con rango LoRA de 512 para las consultas y 256 para KV, y RoPE con theta de 1.000.000 (factor parcial 0,5, usado por KDA).

El preentrenamiento se realizó sobre FineWeb-Edu con 10,13 mil millones de tokens empaquetados en el conjunto de entrenamiento, de los cuales el modelo vio 4.404.019.200 tokens en secuencias de 2.048. El objetivo fue predicción del siguiente token, con multi-token prediction (MTP) durante el entrenamiento pero no usado en decodificación. Se empleó un optimizador híbrido Muon + AdamW (β₁=0,9, β₂=0,95), learning rate máximo de 2 × 10⁻⁴, warmup del 1 % de los pasos y grad clipping de 1,0. Los pesos publicados son los pesos EMA (Karras power EMA con γ=1,0, p=0,75 y decaimiento máximo 0,9999) del checkpoint en el paso de optimizador 8.400. La pérdida de validación EMA reportada es 3,6904 (perplejidad 40,06).

## Capacidades

- Generación de texto y continuación de texto libre en inglés: es la función principal del checkpoint base.
- Modelado del lenguaje autoregresivo con predicción del siguiente token.
- Razonamiento y código: no se declaran capacidades específicas ni ajuste para estas tareas.
- Tool calling / function calling: no disponible; el modelo no está ajustado para ello.
- Soporte de agentes y razonamiento multi-paso: no disponible en este checkpoint base.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: ninguna declarada (sin visión, audio ni modo de razonamiento). El entrenamiento usó MTP, pero no se emplea en decodificación.

## Casos de uso

- Investigación sobre arquitecturas híbridas: sirve como referencia reproducible para estudiar el comportamiento de capas KDA combinadas con MLA en un modelo pequeño, comparando perplejidad y estabilidad de entrenamiento con transformers densos equivalentes.
- Continuación de texto en inglés: puede emplearse para completar fragmentos, generar documentación técnica o prosa a partir de un prompt, usando el script de inferencia incluido con muestreo por temperatura, top-p y top-k.
- Experimentación con attention lineal: al usar flash-linear-attention y una proporción 3:1 recurrente-atención, es adecuado para medir throughput y consumo de memoria frente a atención cuadrática en secuencias de hasta 2.048 tokens.
- Base para fine-tuning posterior: al ser un checkpoint base con licencia Apache 2.0, puede servir de punto de partida para SFT o DPO en dominios concretos, como demuestra la existencia del modelo Haiku conversacional derivado de una versión posterior de este preentrenamiento.
- Evaluación de tokenizadores BPE de vocabulario amplio: con 65.536 tokens, permite analizar el impacto del vocabulario en la eficiencia de tokenización y en la calidad de la continuación sobre FineWeb-Edu.
- Docencia y prototipado en hardware modesto: sus 655 millones de parámetros y 1,22 GiB de pesos permiten ejecutarlo en GPU de consumo y estudiar el pipeline completo de tokenización, inferencia y decodificación con el script oficial.

## Benchmarks y rendimiento

El model-index de la model card declara una entrada para Haiku-base sin resultados asociados. No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento reportado por el autor es la pérdida de validación EMA de 3,6904 (perplejidad 40,06) en el paso de optimizador 8.400.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 1,22 GiB, por lo que la inferencia en precisión nativa requiere del orden de 2 a 3 GiB de VRAM incluyendo activaciones y caché para 2.048 tokens; en fp32 se duplicaría el peso de los parámetros.
- GPU recomendadas: cualquier GPU con al menos 4 GiB de VRAM para bfloat16; una RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer modernas con soporte de bfloat16; también puede ejecutarse en CPU, aunque el autor recomienda CUDA.
- Opciones de despliegue: el repositorio incluye un script `inference.py` propio que descarga pesos, tokenizador y el paquete `tiny_gdn`, e instala flash-linear-attention automáticamente. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El script soporta streaming de tokens y parámetros de muestreo configurables (temperatura 0,8, top-p 0,95, top-k 50, penalización de repetición 1,08, 256 tokens nuevos por defecto).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haiku-base | 655 M | 2.048 (entrenado) | Híbrida KDA + gated MLA | Apache 2.0 | Hugging Face |
| Tercet-base (kerzgrr) | ~502 M | No disponible | Base de la familia TinyGDN | No disponible en la información | Hugging Face |
| Haiku (kerzgrr) | No disponible | No disponible | Derivado con SFT + APO | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. Tercet-base es el predecesor directo del que Haiku-base escala, y Haiku es el modelo conversacional ajustado a partir de una versión posterior del preentrenamiento de esta arquitectura.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable y está pensado para continuación de texto y research.
- Ventana de contexto entrenada de solo 2.048 tokens; aunque los embeddings posicionales permiten hasta 32.768, no hay garantía de calidad más allá de la longitud entrenada.
- Entrenado únicamente con FineWeb-Edu en inglés, por lo que el soporte multilingüe es muy limitado y el dominio está sesgado hacia texto educativo web.
- Riesgo de alucinación y de generar contenido factualmente incorrecto, especialmente al no haber pasado por RLHF ni por ajuste conversacional.
- Sesgos heredados de FineWeb-Edu: posibles sesgos de representación, estilo y cobertura temática del corpus web filtrado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantías ni evaluación de seguridad; cualquier despliegue en producción requeriría ajuste y evaluación adicionales.
- Dependencia de la librería flash-linear-attention y del paquete `tiny_gdn` incluido en el repositorio; el script de inferencia instala dependencias automáticamente, lo que puede afectar a la reproducibilidad en entornos controlados.
- El entrenamiento usó MTP, pero la decodificación no lo emplea, por lo que el rendimiento en inferencia puede diferir del observado durante el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kerzgrr/Haiku-base
- Modelo conversacional derivado: https://huggingface.co/kerzgrr/Haiku
- Predecesor de la familia: https://huggingface.co/kerzgrr/Tercet-base
- Demo en Spaces: https://huggingface.co/spaces/kerzgrr/haiku-demo
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Script de inferencia: https://huggingface.co/kerzgrr/Haiku-base/resolve/main/inference.py
- PyTorch (instalación): https://pytorch.org
