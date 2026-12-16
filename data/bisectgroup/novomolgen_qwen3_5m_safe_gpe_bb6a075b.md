# bisectgroup/NovoMolGen_qwen3_5m_safe_gpe_bb6a075b

## Resumen

NovoMolGen_qwen3_5m_safe_gpe_bb6a075b es un checkpoint de un modelo de lenguaje químico de tipo causal (arquitectura Qwen3) desarrollado por bisectgroup, orientado a la generación de moléculas representadas como cadenas de texto (SMILES o notación equivalente). Con 4.922.304 parámetros totales y una anchura de modelo (`d_model`) de 192, se trata de un modelo muy pequeño, diseñado para tareas específicas de química computacional más que para propósito general.

El checkpoint se ha entrenado bajo la parametrización muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que implica que la lectura de logits requiere un multiplicador explícito (`logit_mult = 384 / 192 = 2`) para mantener la temperatura efectiva correcta. Este detalle es crítico: usar `AutoModelForCausalLM` sin aplicar el escalado produce muestras con temperatura incorrecta. El autor proporciona una función `load_novomolgen` que instala el hook de escalado automáticamente.

Su relevancia radica en que ejemplifica una tendencia de modelos de dominio estrecho y bajo coste computacional (menos de 5 millones de parámetros, repo de 0,3 GB) que pueden ejecutarse en hardware muy modesto, incluso CPU, para tareas de generación molecular dentro de pipelines de descubrimiento de fármacos o materiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer causal decoder-only), entrenado con muP |
| Parametros totales | 4.922.304 (~4,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (el dominio es quimica, no lenguaje natural general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (`d_model`) | 192 (base muP `d_base = 384`) |
| Multiplicador de logits (muP) | 2 (`384 / 192`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, pero a una escala muy reducida: `d_model = 192` y aproximadamente 4,9 millones de parámetros. Está entrenado bajo maximal-update parameterization (muP), una técnica que permite transferir hiperparámetros óptimos entre anchuras de modelo distintas; en concreto, la lectura de logits debe escalarse por `384 / d_model` para que la temperatura efectiva coincida con la del modelo base de anchura 384.

El checkpoint pertenece a la familia NovoMolGen y se etiqueta como `safe_gpe_bb6a075b`, lo que sugiere una variante entrenada con algún criterio de seguridad o filtrado (posiblemente "safe") y un identificador de ejecución o configuración (`bb6a075b`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset molecular, ni si se aplicaron fases de RLHF, DPO o ajuste fino supervisado. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en el dominio de la química: producción de representaciones moleculares (presumiblemente SMILES u otra notación lineal de moléculas).
- Modelado de lenguaje causal autorregresivo sobre secuencias químicas.
- Compatible con el ecosistema `transformers` y con `text-generation-inference` (según los tags del Hub).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües en lenguaje natural: no disponibles; el modelo está especializado en notación química.

## Casos de uso

- Generación de moléculas candidatas en cribado virtual: el modelo puede muestrear SMILES válidos como punto de partida para pipelines de docking molecular o filtrado por propiedades (Lipinski, QED), aprovechando su bajo coste de inferencia.
- Aumento de datos para modelos de propiedades moleculares: generar moléculas sintéticas que amplíen un dataset de entrenamiento de regresores de solubilidad, toxicidad o afinidad.
- Exploración de espacio químico en entornos con recursos limitados: al tener menos de 5 M de parámetros, puede ejecutarse en CPU o en GPUs de gama baja para experimentos exploratorios o prototipado rápido.
- Integración en pipelines de CI/CD de quimioinformática: como generador ligero dentro de tests de regresión que verifiquen la validez sintáctica de SMILES generados.
- Filtrado de seguridad molecular: la variante `safe` sugiere un uso orientado a generar moléculas que eviten subestructuras peligrosas o restringidas, útil en entornos regulados.
- Educación e investigación en modelado de lenguaje aplicado a química: por su tamaño reducido, sirve como banco de pruebas para estudiar muP, escalado de logits y dinámicas de entrenamiento en dominios científicos.
- Generación condicionada por prefijo: al ser un modelo causal, puede completarse un prefijo con fragmentos moleculares (scaffolds) para explorar derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~20 MB para pesos (4,9 M × 4 bytes), más overhead de activaciones y KV cache; en la práctica cabe holgadamente en cualquier GPU.
- VRAM estimada en fp16/bf16: ~10 MB para pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es sobrada.
- Cabe en GPU consumer: sí, en todas las gamas, incluidas GPUs integradas.
- Opciones de despliegue: `transformers` (con la función `load_novomolgen` del autor para aplicar el escalado muP), `text-generation-inference` (según tags), endpoints compatibles del Hub. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles; por el tamaño, se espera inferencia en milisegundos por token en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_5m_safe_gpe_bb6a075b | ~4,9 M | no disponible | Quimica (generacion molecular) | Apache 2.0 | Hugging Face |
| Modelos quimicos tipo ChemGPT / MolGPT (referencia general) | decenas a cientos de M | no disponible | Quimica | variable | Hugging Face / repos academicos |
| Qwen3 base (familia generalista) | desde ~0,6 B | hasta 32K en variantes mayores | Lenguaje general | Apache 2.0 (segun variante) | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento cuantitativo con alternativas. La principal diferencia frente a modelos químicos típicos es el tamaño extremadamente reducido y el uso explícito de muP con escalado de logits, lo que exige cargar el modelo mediante la utilidad del autor.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: usar `AutoModelForCausalLM` directamente sin aplicar `logit_mult = 384 / 192 = 2` produce logits con temperatura efectiva incorrecta. Es imprescindible cargar con `load_novomolgen`.
- Tamaño muy reducido (4,9 M de parámetros): la calidad y diversidad de las moléculas generadas será limitada en comparación con modelos químicos de mayor escala.
- Riesgo de generar SMILES inválidos o moléculas no sintetizables; se recomienda validación con RDKit u otra herramienta quimioinformática antes de uso downstream.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre la composición del mismo.
- No se documenta la longitud de contexto soportada, lo que limita el diseño de prompts largos o generación condicionada por scaffolds extensos.
- La etiqueta `safe` sugiere filtrado de seguridad, pero no se detalla el criterio aplicado; no debe asumirse que el modelo garantice ausencia de moléculas peligrosas.
- Licencia Apache 2.0: permite uso comercial con atribución y sin obligación de compartir derivados, pero conviene revisar si el dataset de entrenamiento impone restricciones adicionales (no documentadas).
- Idiomas soportados no disponibles: no debe esperarse capacidad de conversación en lenguaje natural.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_safe_gpe_bb6a075b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
