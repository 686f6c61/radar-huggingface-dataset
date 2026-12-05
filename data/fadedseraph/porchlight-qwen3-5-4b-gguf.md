# fadedseraph/porchlight-qwen3.5-4b-gguf

## Resumen

Porchlight-Qwen3.5-4B es un ajuste fino multimodal del modelo base Qwen3.5-4B, desarrollado por el usuario fadedseraph y distribuido en formato GGUF cuantizado. Está especializado en triaje de seguridad para entornos Windows de escritorio: analiza capturas de pantalla de File Explorer, navegadores con scareware, clones de phishing y escenarios ClickFix, y responde en lenguaje llano con un formato estructurado de veredicto, descripción, relevancia y acción recomendada. Forma parte del proyecto Porchlight, un copiloto de seguridad proactiva para Windows.

El modelo emplea un ajuste QLoRA sobre el checkpoint base de Unsloth (Qwen3.5-4B), con 4.326.350.848 parámetros totales, y se distribuye en dos ficheros: los pesos del modelo de lenguaje en cuantización Q4_K_M (2,82 GB) y el proyector visual en F16 (672 MB). La propuesta diferencial es la inferencia local agnóstica al hardware mediante Vulkan en `llama-server` de llama.cpp, sin requerir CUDA, lo que permite ejecutarlo en GPUs AMD Radeon, Intel Arc/iGPU y NVIDIA.

Su relevancia radica en la combinación de tres factores: un modo de respuesta en inglés llano calibrado a un nivel de lectura de sexto grado, una tasa declarada de falsos positivos del 0 % en el conjunto de validación del autor y una latencia p50 de 1,26 segundos en una RTX 3060. Todo ello bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje Qwen3.5-4B + proyector visual) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de `llama-server`) |
| Tipos de cuantizacion | Q4_K_M (pesos del LM), F16 (proyector visual mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.5-4B.Q4_K_M.gguf`, `Qwen3.5-4B.F16-mmproj.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de la familia Qwen con capacidad de entrada imagen-texto. Sobre él se aplicó un ajuste QLoRA (cuantización de bajo rango) utilizando el framework Unsloth, orientado a escenarios de triaje de seguridad en Windows: escritorio, File Explorer, scareware en navegador, clones de phishing y ClickFix. El resultado se fusionó y convirtió a GGUF en cuantización Q4_K_M, manteniendo el proyector visual en F16 para su uso con `llama-server --mmproj`.

La innovación principal no reside en la arquitectura, sino en la destilación de un comportamiento de respuesta concreto: el modo `simple`, calibrado a un nivel Flesch-Kincaid de grado 6,13, con un formato de cuatro partes (veredicto, qué es, por qué importa, qué hacer), sin jerga de seguridad y con prompts de sistema de menos de 60 tokens. El autor reporta una verificación en vivo sobre una RTX 3060 con Vulkan (llama-server b12887), en la que el modelo destilado pasa 11 de 11 casos frente a 9 de 11 del modelo base, mantiene 0 % de falsos positivos, 100 % de recall de amenazas y 0 fugas de privacidad. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional y razonamiento de triaje de seguridad en lenguaje llano.
- Análisis de imágenes de escritorio y navegador (pipeline image-text-to-text) para detección de amenazas visuales.
- Formato de respuesta estructurado en cuatro partes: veredicto, qué es, por qué importa y qué hacer.
- Modo `simple` calibrado a nivel de lectura de sexto grado, con supresión de jerga técnica.
- Triaje de baja tasa de falsos positivos sobre escenarios de scareware, phishing y ClickFix.
- Integración como preset por defecto del proyecto Porchlight.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Triaje de capturas de escritorio en Windows: el modelo recibe una imagen del escritorio o de File Explorer y emite un veredicto sobre si hay indicios de amenaza, adecuado por su entrenamiento específico en escenarios de escritorio y su formato de respuesta fijo.
- Detección de scareware en navegador: analiza capturas de páginas con ventanas emergentes de falsas alertas de virus y explica al usuario en lenguaje llano por qué no debe llamar al número que aparece en pantalla.
- Identificación de clones de phishing: compara visualmente la captura de una página de inicio de sesión con patrones de clones conocidos y advierte al usuario con un veredicto claro y una acción recomendada.
- Asistencia en escenarios ClickFix: detecta instrucciones engañosas que piden al usuario pegar comandos en el diálogo Ejecutar de Windows y le indica que no lo haga, gracias a su entrenamiento específico en este tipo de ataque.
- Copiloto de seguridad integrado en escritorio: el modelo se despliega como preset por defecto de Porchlight y responde en tiempo real a consultas del usuario con latencias p50 de 1,26 s en una RTX 3060, suficiente para una experiencia interactiva.
- Despliegue en hardware sin CUDA: al ejecutarse sobre Vulkan en `llama-server`, puede integrarse en equipos con GPU AMD Radeon o Intel Arc/iGPU, ampliando el parque de máquinas donde es viable un copiloto de seguridad local.
- Educación y concienciación en seguridad: el modo `simple` con nivel de lectura de sexto grado permite explicar conceptos de seguridad a usuarios no técnicos sin jerga, útil en programas de formación interna.

## Benchmarks y rendimiento

Datos de verificación en vivo publicados por el autor (RTX 3060, Vulkan, llama-server b12887):

| Métrica | Qwen3.5-4B base | Porchlight-Qwen3.5-4B destilado |
|---|---|---|
| Casos superados (suite en vivo) | 9/11 | 11/11 |
| Tasa de falsos positivos | 0,00 % (0/5) | 0,00 % (0/5) |
| Recall de amenazas / F1 | 100,00 % (6/6) | 100,00 % (6/6) |
| Violaciones de jerga prohibida | 0 | 0 |
| Fugas de privacidad | 0 | 0 |
| Nivel medio Flesch-Kincaid | 6,57 | 6,13 |
| Latencia p50 / p95 | 1669,94 ms / 2786,18 ms | 1256,00 ms / 1700,70 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB para los dos ficheros GGUF (2,82 GB de pesos Q4_K_M + 672 MB de proyector F16), más overhead del contexto de 8192 tokens.
- GPU verificada por el autor: NVIDIA RTX 3060 (12 GB) con Vulkan y llama-server b12887.
- Compatibilidad declarada: AMD Radeon, Intel Arc/iGPU y NVIDIA, sin requisito de CUDA.
- Cabe en GPUs de consumo con al menos 4-6 GB de VRAM efectiva; el autor no detalla el mínimo exacto.
- Opciones de despliegue: `llama-server` de llama.cpp con `--mmproj` para el proyector visual; integración automática mediante el preset `porchlight-qwen3.5-4b` del proyecto Porchlight.
- Latencia medida: p50 de 1256,00 ms y p95 de 1700,70 ms en RTX 3060 con Vulkan.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Porchlight-Qwen3.5-4B | 4.326.350.848 | 8192 (configurado) | Apache 2.0 | GGUF (Q4_K_M + mmproj F16) | Triaje de seguridad Windows multimodal |
| Qwen3.5-4B (base) | ~4,3 B (no confirmado) | no disponible | Apache 2.0 (según base) | safetensors / GGUF | Modelo multimodal generalista |
| Alternativas de seguridad especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks comparativos con otros modelos de la misma categoría, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- El ajuste está especializado en escenarios de seguridad de Windows (escritorio, File Explorer, navegador, phishing, ClickFix); su rendimiento fuera de ese dominio no está documentado.
- El conjunto de validación reportado es pequeño (11 casos en vivo, 5 de control de falsos positivos y 6 de amenazas), por lo que las métricas de 0 % de falsos positivos y 100 % de recall deben interpretarse con cautela.
- No se especifican los idiomas soportados; el formato de respuesta y el modo `simple` están calibrados en inglés, por lo que el uso en castellano no está validado.
- Riesgo de alucinación inherente a los modelos de 4B: no se han publicado evaluaciones específicas de alucinación en la información disponible.
- Sesgos conocidos: no disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no documenta un proceso de evaluación independiente.
- El contexto configurado en el ejemplo es de 8192 tokens; no se confirma la longitud máxima nativa del modelo base.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción aún muy limitada y ausencia de validación por parte de la comunidad.
- Para producción, conviene validar el modelo sobre un conjunto propio de capturas y escenarios antes de desplegarlo como copiloto de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fadedseraph/porchlight-qwen3.5-4b-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Unsloth: https://github.com/unslothai/unsloth
- Proyecto Porchlight: no disponible en la información proporcionada
