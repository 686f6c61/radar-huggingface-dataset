# Catmeow233/6767-Model

## Resumen

TLC-2B es un modelo de lenguaje causal bilingüe (chino e inglés) desarrollado por el usuario Catmeow233 bajo el paraguas de "TLC-Research". Se trata de un modelo de tipo mixture-of-experts (MoE) con dos expertos lingüísticos independientes: uno para chino y otro para inglés. El modelo almacena 2.021.754.880 parámetros totales, de los cuales aproximadamente 1.153.533.952 se activan por ruta de inferencia, sin contar la tabla de enrutamiento ni el calibrador de salida. La ventana de contexto efectiva es de 1.024 tokens (prompt más continuación).

El modelo se ha entrenado desde inicialización aleatoria sobre un objetivo de continuación de texto (causal LM) y acumula 1.000 millones de posiciones objetivo de entrenamiento (500 millones por idioma). Es un checkpoint de tipo base, sin ajuste por instrucciones, pensado para reproducir entrenamiento en una sola GPU, estudiar el aislamiento entre expertos y comparar estrategias de enrutamiento. El autor indica que hay un entrenamiento continuado de 5,70B tokens en curso y que el checkpoint publicado corresponde al hito de 1B.

La relevancia actual es limitada pero concreta: se trata de un experimento de investigación abierto (licencia MIT) sobre arquitecturas MoE con expertos por idioma y enrutamiento por prefijo, entrenado en hardware de consumo (una RTX 5090). No es un modelo de producción: el propio autor documenta repetición severa, errores factuales y fallos aritméticos en las pruebas de generación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mixture-of-experts (dos expertos SwiGLU, uno por idioma) |
| Parámetros totales | 2.021.754.880 (sin tabla de enrutamiento ni calibrador de salida) |
| Parámetros activos | 1.153.533.952 por ruta de inferencia (sin enrutamiento ni calibrador) |
| Longitud de contexto | 1.024 tokens (prompt + continuación) |
| Tipos de cuantización | No disponible (pesos publicados en BF16; matrices en BF16, RMSNorm/frecuencias rotatorias/routing en FP32) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (con código custom vía `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con anchura 2.048, 16 cabezas de consulta y 4 cabezas KV (GQA), y una dimensión intermedia de 5.888 por experto SwiGLU. La matriz de embeddings de entrada y salida está compartida y tiene un vocabulario de 16.384 tokens. La innovación principal es la separación en dos expertos lingüísticos con enrutamiento por prefijo: el módulo CREST selecciona el experto (chino o inglés) usando hasta 32 tokens no relleno del inicio del prompt y mantiene esa elección durante toda la generación. También incorpora un calibrador de salida llamado SPARC, activable o desactivable en inferencia.

El entrenamiento se realizó en una única RTX 5090 con un pico de memoria asignada de 24,569 GiB y un total de 11,601 horas de actualización (13,004 horas contando evaluación, checkpoints y recuperación). El proceso fue: 500M de pasos de entrenamiento conjunto alternando chino e inglés, seguido de congelación del tronco y 250M adicionales para cada experto por separado. Se usó el optimizador Muon para las matrices y AdamW para embeddings y parámetros de normalización durante la fase conjunta. El autor menciona un experimento de control independiente de 20M donde una arquitectura densa con Muon obtuvo menor NLL en ambos paneles lingüísticos, lo que sugiere que la ventaja del MoE no está demostrada a esa escala.

## Capacidades

- Generación de texto por continuación causal en chino e inglés.
- Enrutamiento explícito por experto mediante el parámetro `expert_id` (0 para chino, 1 para inglés) o enrutamiento automático por prefijo (CREST).
- Cálculo de pérdida por token con enrutamiento ciego (solo se puntúan los tokens posteriores a los primeros 32 válidos).
- Generación en lote con padding por la izquierda, limitada a 1.024 tokens totales.
- Inferencia en CPU en FP32 o BF16 (según el autor, el entorno validado es PyTorch 2.11.0, Transformers 5.18.0, Tokenizers 0.23.2 y Safetensors 0.8.0).
- No dispone de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No es un modelo instruido: no sigue instrucciones ni mantiene diálogo estructurado de forma fiable.

## Casos de uso

- Reproducción de entrenamiento en una sola GPU: el checkpoint permite replicar el pipeline de entrenamiento (fase conjunta más especialización por experto) en una RTX 5090, con métricas de NLL y curvas de pérdida documentadas por el autor.
- Estudio de aislamiento entre expertos: comparar el comportamiento del experto chino frente al inglés con el mismo prompt y medir la degradación al forzar el experto equivocado mediante `expert_id`.
- Evaluación de estrategias de enrutamiento: comparar el enrutamiento automático por prefijo (CREST) con el enrutamiento fijo por experto en tareas de continuación bilingüe controladas.
- Investigación sobre calibración de salida: activar y desactivar SPARC (`apply_sparc=False`) para medir el efecto del calibrador en la distribución de logits y en la repetición de n-gramas.
- Generación de texto de dominio restringido en chino o inglés: útil en entornos de investigación donde se acepta baja calidad y se busca un modelo pequeño (2B parámetros totales, 1,15B activos) con licencia MIT para experimentación.
- Docencia y experimentación con arquitecturas MoE: servir como ejemplo didáctico de MoE con expertos por idioma, GQA y embeddings compartidos, con código de carga reproducible y pesos abiertos.
- Benchmarking de eficiencia en hardware de consumo: medir latencia y throughput en una sola GPU consumer con un modelo de 2B parámetros y comparar con alternativas densas del mismo tamaño.

## Benchmarks y rendimiento

El autor publica métricas de NLL (nat por token objetivo) sobre paneles de evaluación propios: 64 documentos por idioma, prefijo de 32 tokens y 97 tokens objetivo por documento, promediados por documento.

| Checkpoint | NLL chino ↓ | NLL inglés ↓ | Acierto de enrutamiento ciego (zh / en) |
|---|---:|---:|---|
| 250M | 3,79998 | 3,55608 | 64/64 · 64/64 |
| 500M | 3,41512 | 3,23744 | 64/64 · 64/64 |
| 750M | 3,10931 | 3,23744 | 64/64 · 64/64 |
| 1B (publicado) | 3,10931 | 3,03038 | 64/64 · 64/64 |

Métricas de repetición en generación (16 prompts por idioma, hasta 128 tokens nuevos): proporción de cuádruplas repetidas del 70,6% en chino con decodificación greedy y 47,1% con muestreo por núcleo; en inglés, 82,7% greedy y 30,2% con muestreo por núcleo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,1 GB de pesos (tamaño del repo) más overhead de activaciones y caché KV; el autor reporta un pico de 24,569 GiB durante el entrenamiento, no durante la inferencia.
- GPU recomendadas: RTX 5090 (entorno de entrenamiento validado), RTX 4090, A100 y H100 para inferencia; el modelo cabe en GPUs consumer con al menos 8 GB de VRAM en BF16.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en BF16; en FP32 se necesitan aproximadamente 8,1 GB solo para pesos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (único método documentado por el autor); no hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI, y el uso de código custom dificulta su integración en estos runtimes.
- Latencia y throughput: no disponibles. El autor no publica mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Idiomas |
|---|---:|---:|---:|---|---|
| TLC-2B (este modelo) | 2,02B | 1,15B | 1.024 | MIT | zh, en |
| Qwen2.5-1.5B | 1,54B | denso | 32.768 | Apache 2.0 | multilingüe |
| Gemma-2-2B | 2,61B | denso | 8.192 | Gemma Terms | multilingüe |
| SmolLM2-1.7B | 1,71B | denso | 8.192 | Apache 2.0 | en (principalmente) |

La comparación es desfavorable en contexto y madurez: los modelos densos de tamaño similar ofrecen ventanas de contexto de 8K a 32K frente a los 1.024 tokens de TLC-2B, y cuentan con ajuste por instrucciones y ecosistema de despliegue amplio. TLC-2B solo es competitivo como objeto de estudio de arquitecturas MoE con expertos por idioma, no como modelo de propósito general.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene conversaciones coherentes de forma fiable.
- Repetición severa documentada por el autor: 70,6% de cuádruplas repetidas en chino y 82,7% en inglés con decodificación greedy.
- Errores factuales y aritméticos reconocidos explícitamente en la model card (por ejemplo, fallo al comparar horas de llegada en un problema de trenes).
- Ventana de contexto muy corta (1.024 tokens), insuficiente para la mayoría de aplicaciones de producción.
- Solo dos idiomas (chino e inglés); sin capacidades multilingües más allá de estos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del autor; riesgo de seguridad en entornos no auditados.
- Licencia MIT permite uso comercial, pero la calidad del modelo hace inviable su uso en producción sin un ajuste fino extenso.
- El autor reconoce que un control denso de 20M con el mismo optimizador superó al MoE en NLL en ambos idiomas, lo que cuestiona la ventaja de la arquitectura a esta escala.
- Entrenamiento continuado de 5,70B tokens en curso: el checkpoint publicado puede quedar obsoleto y las métricas no son comparables con versiones futuras.
- Sin benchmarks estándar publicados (MMLU, HumanEval, GSM8K), lo que impide una evaluación objetiva frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Catmeow233/6767-Model
- Repositorio de investigación del autor (referenciado en la model card): Catmeow233/TLC-Research
- Documento técnico citado por el autor: TECHNICAL_DRAFT.md (incluido en el repositorio del modelo)
- Licencia MIT: archivo LICENSE incluido en el repositorio del modelo
