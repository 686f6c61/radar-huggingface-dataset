# MarkovEfim/Qwen2.5-7B-Instruct-V-CORE-L1-E8

## Resumen

Qwen2.5-7B-Instruct-V-CORE-L1-E8 es una versión cuantizada del modelo Qwen2.5-7B-Instruct de Alibaba, publicada por el autor independiente E. S. Markov (MarkovEfim) bajo el marco que denomina "V-CORE (L1)-Certified" y "Optimus v6". El modelo parte del checkpoint original en BF16 y aplica una cuantización de grupo de 32 elementos con mediana L1, empaquetando pesos en INT4 y en un formato de 1,58 bits (2 bits por peso con escalas por grupo). El resultado declarado es una compresión de 3,56 veces frente a BF16 y de 7,12 veces frente a FP32, con un tamaño de repositorio de 7,1 GB y 4.045.953.304 parámetros en los metadatos del Hub.

La propuesta del autor va más allá de la cuantización al uso: afirma que el proceso está "formalmente verificado" mediante 100 módulos en Lean 4 sin `sorry`, y etiqueta el modelo como `l1-certified`. Es relevante ahora porque combina dos tendencias activas en el ecosistema open source: la compresión agresiva de pesos para reducir requisitos de VRAM y la verificación formal de pipelines de cuantización como garantía de calidad. No obstante, se trata de una publicación de un único autor, sin descargas ni likes en el momento de la consulta, y sin resultados de benchmarks publicados, por lo que debe evaluarse con cautela.

Arquitectónicamente hereda la estructura del Qwen2.5-7B-Instruct original (transformer decoder-only con atención de múltiples cabezas y RoPE), pero los pesos se almacenan en un formato empaquetado propio que requiere un cargador personalizado en PyTorch descrito en la model card. La licencia no está declarada en la información disponible, lo que es un punto crítico para uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct), pesos empaquetados con cuantización de grupo 32 y mediana L1 |
| Parametros totales | 4.045.953.304 (metadatos del Hub); el modelo base Qwen2.5-7B-Instruct declara 7,6 mil millones en su model card original |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens, pero esta ficha no lo confirma para la versión cuantizada) |
| Tipos de cuantizacion | INT4 con escalas por grupo de 32; formato de 1,58 bits (2 bits por peso empaquetado); BF16 para capas no cuantizadas |
| Idiomas soportados | No disponibles oficialmente; la model card menciona pruebas de generación coherente en ruso e inglés |
| Licencia | No disponible |
| Formato de pesos | safetensors con tensores empaquetados (`.vp`, `.vs`, `.meta`) que requieren cargador personalizado `VCoreLin4` / `VCoreEmb4` |

## Arquitectura y entrenamiento

El modelo no introduce una arquitectura nueva: reutiliza el transformer decoder-only de Qwen2.5-7B-Instruct, con atención estándar, RoPE y las capas lineales y de embedding originales. La innovación está en el esquema de compresión. Cada matriz de pesos se divide en grupos de 32 elementos; cada grupo se cuantiza a 4 bits (o a 2 bits en el modo de 1,58 bits) y se le asigna una escala calculada mediante una mediana L1 en lugar de un máximo absoluto. El autor denomina a este paso "Optimus v6 Decade Resonant Micro-Clipping" con un umbral `Le₀ = 0.024`, y afirma que el pipeline está verificado con 100 módulos Lean 4 sin `sorry` (`0 sorry`), lo que según él garantiza que la transformación de pesos es correcta formalmente.

No se especifican datos de entrenamiento adicionales ni fases de RLHF o DPO posteriores a la cuantización: el modelo hereda el ajuste de instrucciones del Qwen2.5-7B-Instruct original. Tampoco se detalla el número de tokens de calibración usados para las escalas, ni si hubo fine-tuning tras la compresión. La model card solo reporta una "prueba de generación verificada" cualitativa con razonamiento coherente en ruso e inglés, sin métricas cuantitativas. El cargador personalizado que se incluye en la model card realiza una carga en streaming con `init_empty_weights` de Accelerate y `safetensors.torch.load_file`, reconstruyendo las matrices en FP16 en el dispositivo de destino, lo que permite cargar el modelo sin duplicar el uso de RAM.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste de instrucciones de Qwen2.5-7B-Instruct.
- Razonamiento y matemáticas de nivel medio, según las capacidades del modelo base (no verificadas de forma independiente en esta versión cuantizada).
- Generación de código y soporte de tool calling / function calling, presumiblemente heredados del modelo base.
- Capacidades multilingües: la model card solo menciona explícitamente ruso e inglés; el modelo base Qwen2.5 cubre decenas de idiomas, pero no se confirma para esta versión.
- Modo de razonamiento paso a paso (multi-step reasoning) por herencia del modelo base.
- No se declaran capacidades de visión, audio ni thinking mode explícito en la información disponible.
- El formato de pesos empaquetado requiere el cargador `VCoreLin4`/`VCoreEmb4` incluido en la model card; no es compatible con `transformers` estándar sin ese código.

## Casos de uso

- Despliegue en GPU de consumo con VRAM limitada: gracias a la compresión de 3,56 veces frente a BF16 (4,28 GB de pesos empaquetados), el modelo puede cargarse en tarjetas de 8-12 GB, algo imposible con el checkpoint BF16 original de 15,23 GB.
- Investigación en cuantización extrema: útil como caso de estudio para comparar esquemas de cuantización con mediana L1 frente a max-abs, y para reproducir el pipeline de verificación Lean 4 descrito por el autor.
- Experimentación con formatos de pesos personalizados: sirve para validar cargadores en streaming y técnicas de reconstrucción de pesos en FP16 en el dispositivo.
- Chat conversacional de bajo coste en entornos con recursos restringidos: el modelo puede gestionar diálogos multi-turno con el contexto heredado del base, aunque la longitud exacta no está confirmada.
- Prototipado de asistentes en ruso e inglés: la model card reporta generación coherente en ambos idiomas, lo que lo hace apto para demos y pruebas de concepto en esos idiomas.
- Evaluación de robustez de modelos cuantizados: permite estudiar la degradación de calidad frente al Qwen2.5-7B-Instruct original en tareas de razonamiento y código.
- Educación y experimentación académica: el tamaño reducido y el cargador autocontenido facilitan su uso en cursos y laboratorios con hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una prueba cualitativa de generación coherente en ruso e inglés, sin métricas numéricas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,3 GB para los pesos empaquetados en INT4/1,58 bits; en la práctica, el cargador reconstruye matrices en FP16, por lo que el pico de VRAM durante la carga puede ser mayor y depende de la implementación.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modo empaquetado; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 son suficientes. El modelo base sin comprimir requeriría 16 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas de 8-12 GB, siempre que se use el cargador personalizado de la model card.
- Opciones de despliegue: el autor solo documenta carga en PyTorch con `transformers`, `accelerate` y `safetensors`. No se confirma compatibilidad con vLLM, llama.cpp, Ollama, TGI ni GGUF, dado el formato de pesos empaquetado no estándar.
- Latencia y throughput: no disponibles. La reconstrucción de pesos en FP16 en cada `forward` de las capas lineales puede añadir sobrecarga frente a un modelo cuantizado nativo con kernels optimizados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-V-CORE-L1-E8 | 4,05 mil millones (metadatos Hub); base de 7,6 mil millones | No disponible | No disponible | safetensors empaquetado con cargador propio | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6 mil millones | 131.072 tokens | Apache 2.0 | safetensors BF16 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-7B-Instruct-GGUF (versiones comunitarias) | 7,6 mil millones | 131.072 tokens | Apache 2.0 | GGUF (Q4_K_M, Q5_K_M, etc.) | Hugging Face, ecosistema llama.cpp |
| Qwen/Qwen2.5-7B-Instruct-AWQ | 7,6 mil millones | 131.072 tokens | Apache 2.0 | safetensors AWQ INT4 | Hugging Face, compatible con vLLM |

La comparativa muestra que la propuesta de MarkovEfim compite con cuantizaciones estándar (AWQ, GGUF) en tamaño, pero carece de la compatibilidad de ecosistema, la licencia clara y los benchmarks que sí ofrecen las alternativas oficiales.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; el modelo base Qwen2.5-7B-Instruct es Apache 2.0, pero la versión cuantizada no especifica licencia.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la degradación de calidad frente al modelo base; la única validación es cualitativa.
- Formato de pesos no estándar: requiere el cargador personalizado de la model card; no es compatible con `transformers` estándar, vLLM, llama.cpp, Ollama ni TGI sin adaptación.
- Riesgo de alucinación: heredado del modelo base, sin evaluación específica en esta versión.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del Qwen2.5-7B-Instruct original.
- Idiomas: solo se confirman pruebas en ruso e inglés; el resto de idiomas del modelo base no está verificado.
- Longitud de contexto: no confirmada para la versión cuantizada, aunque el base soporta 131.072 tokens.
- Madurez del proyecto: publicación de un único autor, sin descargas ni likes, creada y actualizada el mismo día (2026-12-14); no hay historial de mantenimiento.
- Verificación formal: la afirmación de "100 módulos Lean 4 sin `sorry`" no es verificable de forma independiente a partir de la información proporcionada.
- Sobrecarga de rendimiento: la reconstrucción de pesos en FP16 en cada `forward` puede reducir el throughput frente a cuantizaciones nativas con kernels optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarkovEfim/Qwen2.5-7B-Instruct-V-CORE-L1-E8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- ORCID del autor: https://orcid.org/0009-0005-2235-5464
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
