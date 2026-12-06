# BlivionIaG/Vektor-1-132M

## Resumen

Vektor-1-132M es un modelo de lenguaje causal de 132.471.389 parámetros entrenado desde cero por el desarrollador independiente BlivionIaG mediante su propio framework en C11/HIP llamado chipsterl. El entrenamiento se realizó íntegramente en una única GPU AMD Radeon RX Vega 56 (gfx900, 8 GiB de HBM2) conectada como eGPU a un Mac, lo que lo convierte en un caso poco habitual de modelo from-scratch con recursos de consumo. Emplea una arquitectura transformer de 12 capas, 12 cabezas y 768 dimensiones ocultas, con atención híbrida local/global, ventana deslizante de 1024 tokens en 9 capas y atención global cada cuarta capa.

La relevancia del modelo reside en su contexto extendido: parte de una ventana original de 1024 posiciones y se amplía hasta 32.768 mediante YaRN (rope_scale = 32.0), algo poco frecuente en modelos de este tamaño. El preentrenamiento cubrió 2.431 millones de tokens en dominios diversos (educativo, código, matemáticas, agéntico y web filtrada) y el ajuste de contexto se realizó en dos fases adicionales. Se distribuye con licencia Apache-2.0 y pesos en safetensors de 265,9 MB.

No debe confundirse con sus variantes: el autor publica por separado un modelo ajustado para chat y tool calling (Vektor-1-132M-Instruct) y una cuantización de 8 bpw para RDNA2 (Vektor-1-132M-HI2-v5-8bpw). Esta ficha cubre únicamente el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención híbrida SWA-1024 (9 capas) y atención global cada 4.ª capa (capas 3, 7 y 11); pre-norm RMSNorm; MLP SwiGLU |
| Parámetros totales | 132.471.389 (embeddings de entrada/salida atados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 posiciones (original 1024, extendido con YaRN rope_scale = 32.0) |
| Tipos de cuantización | No se publican cuantizaciones oficiales del modelo base; existe una release separada de 8 bpw para RDNA2 (gfx1030) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (F16 en matrices 2D y wte; F32 en normas, sesgos y escalares) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con innovaciones estructurales poco comunes para su tamaño: convolución depthwise Canon-4 sobre qkvom, QK-Norm, Value Residual con SkipV1, Attention Gate, X0-Mix y conexiones U-Net entre capas. La atención combina ventana deslizante de 1024 tokens en 9 de las 12 capas con atención global en las capas 3, 7 y 11, usando attn_scale = 0.125 y softcap = 15.0. La codificación posicional es RoPE (theta = 10000, sin wpe) ampliada con YaRN. El tokenizador es un BPE a nivel de byte con vocabulario de 65.536 entradas.

El preentrenamiento consumió 2.419.998.720 tokens en 49.235 pasos (101,71 horas a 6.609 tok/s de media), con un esquema de learning rate WSD en dos fases (70 % pico, 30 % decaimiento), batch de 8 y acumulación de 6. La optimización usó NorMuon-Polar (headwise Q/K, decay 0.0125) más AdamW para la cola auxiliar. Posteriormente se aplicó un checkpoint soup con EMA-60 (val loss 2,8055 → 2,7954) y una extensión YaRN en dos etapas (4k y 16k) con 11.010.048 tokens adicionales en 36,5 minutos. El total asciende a 2.431.008.768 tokens y 49.459 pasos. Los datos provienen de fineweb-edu, fineweb10B-gpt2, smollm-corpus, finemath, opc-fineweb-code-corpus, the-stack-smol-xl/xs, Magicoder-Evol-Instruct-110K, hermes-function-calling-v1, glaive-function-calling-v2 y MetaMathQA.

## Capacidades

- Generación de texto causal en inglés, con preentrenamiento en dominios educativo, código, matemáticas, web filtrada y datos de tipo agéntico.
- Razonamiento básico y respuesta a preguntas de opción múltiple (ver benchmarks).
- Generación y compleción de código, dado el peso de los corpus de código en el entrenamiento.
- Razonamiento matemático elemental por la inclusión de finemath y MetaMathQA.
- Capacidad potencial de seguir instrucciones y tool calling, ya que los datos de hermes-function-calling y glaive-function-calling formaron parte del preentrenamiento; no obstante, el ajuste específico de chat y herramientas se publica en el modelo Instruct.
- Contexto largo de hasta 32.768 posiciones gracias a YaRN, útil para documentos extensos.
- Soporte multilingüe limitado: solo inglés declarado.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Investigación en arquitecturas eficientes: el modelo sirve como banco de pruebas reproducible de atención híbrida SWA/global, QK-Norm, U-Net skips y NorMuon, al estar entrenado con código abierto y pesos F16/F32 documentados.
- Fine-tuning de bajo coste: con 132 M de parámetros y 265,9 MB en safetensors, cabe en una GPU de consumo y permite ajustar tareas específicas (clasificación, extracción, resumen) sin infraestructura dedicada.
- Generación de texto en dispositivos con recursos limitados: su tamaño permite ejecución en CPU o GPU integrada para autocompletado, redacción asistida o generación de descripciones en aplicaciones locales.
- Procesamiento de documentos largos: la ventana de 32k posiciones permite resumir o extraer información de contratos, artículos o informes sin truncar en exceso, aunque con la calidad esperable de un modelo de 132 M.
- Base para modelos de código pequeños: los corpus de The Stack y Magicoder en el preentrenamiento lo hacen adecuado como punto de partida para asistentes de autocompletado de código en IDE con fine-tuning posterior.
- Educación y demos: útil para experimentar con prompting, evaluación de contextos largos y comparación de estrategias de decodificación en entornos docentes.
- Prototipado de agentes con tool calling: tras el fine-tuning correspondiente (o usando la variante Instruct), puede integrarse en pipelines ligeros de llamadas a funciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| ARC-Easy (test) | Accuracy | 46,51 |
| ARC-Easy (test) | Normalized Accuracy | 42,97 |
| ARC-Challenge (test) | Accuracy | 20,22 |
| ARC-Challenge (test) | Normalized Accuracy | 24,40 |
| HellaSwag (validation) | Accuracy | 29,28 |
| HellaSwag (validation) | Normalized Accuracy | 32,11 |
| PIQA (validation) | Accuracy | 62,84 |
| PIQA (validation) | Normalized Accuracy | 61,59 |
| WinoGrande (xl validation) | Accuracy | 51,54 |
| BoolQ (validation) | Accuracy | 54,68 |
| SciQ (test) | Accuracy | 75,20 |
| SciQ (test) | Normalized Accuracy | 69,50 |
| LAMBADA OpenAI (test) | Accuracy | 24,74 |
| LAMBADA OpenAI (test) | Perplexity | 146,26 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en F16 (pesos de 265,9 MB más caché KV y activaciones); en cuantizaciones de 8 bits o 4 bits bajaría de 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor entrenó en una Radeon RX Vega 56 de 8 GiB, por lo que GPUs de consumo como GTX 1650, RTX 3050 o superiores son suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU con llama.cpp u Ollama.
- Opciones de despliegue: safetensors nativo con transformers; conversión a GGUF para llama.cpp y Ollama; vLLM y TGI son viables aunque el tamaño no aprovecha su escalado. La variante HI2-v5-8bpw está pensada para RDNA2 (gfx1030).
- Latencia y throughput: no se publican cifras de inferencia. Como referencia, el entrenamiento alcanzó 6.609 tok/s en una Vega 56; la inferencia en GPUs modernas debería ser sustancialmente más rápida, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Vektor-1-132M | 132 M | 32.768 | Apache-2.0 | Atención híbrida SWA/global, YaRN, entrenado en una Vega 56 |
| SmolLM-135M | 135 M | 2.048 | Apache-2.0 | Transformer estándar, entrenado sobre smollm-corpus; contexto mucho menor |
| GPT-2 small | 124 M | 1.024 | MIT | Referencia clásica; sin contexto extendido ni atención híbrida |
| Pythia-160M | 160 M | 2.048 | Apache-2.0 | Suite de investigación con checkpoints intermedios; contexto corto |

La ventaja diferencial de Vektor-1-132M frente a estos modelos es su contexto de 32k y su arquitectura híbrida; su desventaja es la falta de verificación independiente de los benchmarks y su limitación al inglés.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en castellano u otros idiomas será deficiente.
- Riesgo elevado de alucinación y errores factuales por su tamaño reducido (132 M); no es adecuado para tareas que requieran precisión factual sin verificación.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; tómense como orientativos.
- El contexto de 32k se obtuvo por extensión YaRN sobre una ventana original de 1024; la calidad en posiciones muy lejanas puede degradarse respecto a modelos entrenados nativamente con contexto largo.
- No es un modelo ajustado para chat ni instrucciones; para conversación debe usarse la variante Instruct.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo base no está alineado ni filtrado, por lo que puede generar contenido sesgado o inapropiado.
- Sin datos publicados sobre sesgos específicos, composición exacta del dataset ni evaluación de seguridad.
- El autor y el modelo tienen muy poca tracción (0 descargas, 0 likes en el momento de la consulta), lo que limita el soporte comunitario y la validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlivionIaG/Vektor-1-132M
- Framework chipsterl: https://github.com/BlivionIaG/chipsterl
- Perfil del autor en GitHub: https://github.com/BlivionIaG
- Variante Instruct: https://huggingface.co/BlivionIaG/Vektor-1-132M-Instruct
- Variante cuantizada 8 bpw para RDNA2: https://huggingface.co/BlivionIaG/Vektor-1-132M-HI2-v5-8bpw
