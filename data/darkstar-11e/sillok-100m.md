# darkstar-11e/sillok-100m

## Resumen

Sillok-LM 100M es un modelo de lenguaje causal decoder-only entrenado desde cero por Gyungmin Jo (Academia de Estudios Coreanos, AKS-DHLAB) sobre el corpus completo de los *Anales de la Dinastía Joseon* (조선왕조실록), la crónica histórica oficial que cubre el periodo 1392-1863. El modelo, publicado bajo el identificador `darkstar-11e/sillok-100m`, está diseñado específicamente para humanidades digitales, imputación de texto histórico y generación estilística de historiografía en chino clásico.

Con 100,7 millones de parámetros y una arquitectura tipo Llama-3 (RoPE, GQA, SwiGLU, RMSNorm), el modelo emplea un tokenizador BPE a nivel de byte de 32.768 entradas especializado en hanja (caracteres chinos) y hangul. Su innovación principal es el modelado bidireccional entre el chino clásico de los anales y los títulos modernos en coreano añadidos por el Instituto Nacional de Historia de Corea (NIKH), lo que permite tanto la redacción directa de entradas históricas como la summarización inversa de texto clásico a titulares académicos.

El modelo es relevante ahora porque digitaliza y hace accesible un corpus de 67,7 millones de caracteres en chino clásico (381.701 artículos, 673 volúmenes XML, 30 monarcas) para investigación computacional, con licencia Apache 2.0 y un estudio web interactivo disponible. Es un caso poco habitual de modelo pequeño entrenado desde cero para un dominio histórico muy específico, con control tokens para estructuras historiográficas como los comentarios editoriales de los cronistas (史論).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-3 style decoder-only Transformer (RoPE, GQA, SwiGLU, RMSNorm) |
| Parametros totales | 125.848.320 (según safetensors); 100.682.496 según model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | FP16 / BF16 (safetensors); no se documentan cuantizaciones GGUF/INT8 |
| Idiomas soportados | Coreano (ko), chino clásico/literario (lzh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP16/BF16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only al estilo Llama-3 con 12 capas, dimensión oculta de 768, dimensión intermedia de 2.048, 12 cabezas de atención y 4 cabezas clave-valor (Grouped-Query Attention), con una frecuencia base de RoPE de 500.000,0. El tokenizador es un BPE a nivel de byte de 32.768 entradas personalizado para hanja y hangul.

El entrenamiento se realizó desde cero durante 4.400 pasos, lo que equivale a aproximadamente 12,1 épocas sobre 760 millones de tokens del corpus de los Anales. La pérdida de validación final fue de 2,9128 (perplejidad 18,41, precisión top-1 del 48,71%). El corpus fuente son 673 volúmenes XML, 30 monarcas y 381.701 artículos del NIKH, con 67,7 millones de caracteres en chino clásico. Destacan tres innovaciones: el modelado bidireccional entre títulos modernos y texto clásico, el entrenamiento con el token de control `<|postscript|>` sobre 5.873 instancias de comentarios editoriales de cronistas (史論), y una herencia de contexto cronológico basada en árbol DOM para evitar contaminación de fechas entre días.

## Capacidades

- Generación de texto en chino clásico con estilo historiográfico de los Anales de Joseon.
- Redacción directa de entradas cronológicas: dado un monarca, fecha y título moderno, genera el texto en hanja correspondiente.
- Summarización inversa: dado texto en chino clásico, extrae un título moderno en coreano de grado académico.
- Generación de comentarios editoriales de cronistas (史論) mediante el token `<|postscript|>`.
- Modelado bidireccional coreano moderno ↔ chino clásico.
- Soporte de control tokens estructurales: `<|bos|>`, `<|king|>`, `<|date|>`, `<|subject|>`, `<|title|>`, `<|hanja|>`, `<|postscript|>`.
- Generación de texto causal estándar compatible con `LlamaForCausalLM`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en humanidades digitales: el modelo permite analizar estilométricamente los Anales, generar variantes de entradas históricas y estudiar la evolución del chino clásico administrativo entre los siglos XIV y XIX con un modelo entrenado exclusivamente en ese dominio.
- Imputación de texto histórico dañado: dado un fragmento incompleto de un artículo de los Anales, el modelo puede completar el texto en hanja respetando el estilo y la estructura cronológica del corpus original.
- Generación de titulares archivísticos: a partir de texto en chino clásico extraído de fuentes primarias, el modelo produce títulos modernos en coreano con formato académico, útil para catalogación y bases de datos históricas.
- Creación de material didáctico: el modelo puede generar entradas sintéticas de los Anales para ejercicios de traducción de chino clásico a coreano moderno en cursos universitarios de historia coreana.
- Reconstrucción de comentarios editoriales: mediante el token `<|postscript|>`, se pueden generar o completar los comentarios morales de los cronistas (史論) que acompañaban a ciertos artículos, útiles para estudiar la retórica confuciana en la historiografía oficial.
- Estudio de la estructura cronológica: el modelo, entrenado con herencia de contexto de árbol DOM, sirve para experimentar con la generación de entradas que respeten la jerarquía año-mes-día-artículo y los marcadores cíclicos de 60 días (ganji).
- Prototipado de asistentes para archivos históricos: con solo 100,7M de parámetros y licencia Apache 2.0, puede desplegarse en entornos con recursos limitados para consultas sobre el corpus Sillok.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Pérdida de validación | 2,9128 |
| Perplejidad | 18,41 |
| Precisión top-1 | 48,71% |
| Pasos de entrenamiento | 4.400 |
| Tokens de entrenamiento | ~760M (12,1 épocas) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas de validación del propio corpus.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 250 MB para los pesos (100,7M parámetros × 2 bytes), más overhead de activaciones y contexto.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1660, RTX 3060, RTX 4090, así como en CPU y Apple Silicon (el modelo hermano de 350M se entrenó en MPS de Apple Silicon).
- GPU recomendadas: no se requieren GPU de datacenter (A100, H100); cualquier GPU con al menos 1-2 GB de VRAM es suficiente.
- Opciones de despliegue: transformers (compatible con `LlamaForCausalLM`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte explícito de llama.cpp, Ollama o vLLM, aunque al ser arquitectura Llama-3 deberían ser adaptables.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Sillok-LM 100M | 100,7M | 1.024 | Apache 2.0 | Chino clásico histórico coreano |
| Sillok-LM 350M | 347,1M | no disponible | Apache 2.0 | Chino clásico histórico coreano (escala superior) |
| Modelos generalistas pequeños (p. ej. Qwen2.5-0.5B) | ~500M | 32.768 | Apache 2.0 | Multilingüe general, no especializado en chino clásico |

El modelo hermano Sillok-LM 350M (26 capas, dimensión 1.024, FFN 3.072, 16/4 cabezas) presenta una pérdida de validación de 3,2509 (perplejidad 25,81) sobre 5.000 pasos, lo que sugiere que el 100M, pese a ser más pequeño, logra mejor perplejidad en su configuración de entrenamiento multi-época. No se dispone de comparativas con modelos especializados en chino clásico de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado: solo 1.024 tokens, insuficiente para artículos largos o conversaciones multi-turno.
- Entrenado exclusivamente sobre los Anales de Joseon: el conocimiento fuera de ese dominio es prácticamente nulo y el riesgo de alucinación en temas generales es alto.
- No es un modelo de instrucciones: no se documenta ajuste por RLHF, DPO o instruction tuning, por lo que no sigue instrucciones de forma fiable.
- Idiomas: aunque la model card declara ko, lzh y en, el inglés probablemente tiene un soporte muy marginal al no formar parte del corpus de entrenamiento principal.
- Sesgos: el corpus refleja la perspectiva confuciana oficial de la corte Joseon, con sesgos de género, clase y legitimidad dinástica inherentes a la historiografía oficial.
- Licencia Apache 2.0 permite uso comercial, pero la fuente de datos (NIKH) está bajo KOGL Type 1 / AI License, lo que conviene verificar para redistribuciones del corpus.
- Discrepancia en el recuento de parámetros: safetensors reporta 125.848.320 frente a los 100.682.496 de la model card; conviene validar el checkpoint antes de producción.
- No apto para tareas de razonamiento, código, matemáticas o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/darkstar-11e/sillok-100m
- Modelo hermano 350M: https://huggingface.co/darkstar-11e/sillok-350m
- Repositorio GitHub: https://github.com/tsarkr/sillok
- Estudio web interactivo: https://sillok.tsar.kr
- Espejo del estudio web: https://sillok-blue.vercel.app/
- Resumen legible por IA: https://sillok.tsar.kr/llms.txt
- Fuente de datos (NIKH): Instituto Nacional de Historia de Corea (국사편찬위원회)
