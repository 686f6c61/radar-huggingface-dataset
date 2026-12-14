# ammiellewb/medgemma-2-e4b-policy-compilation

## Resumen

MedGemma 2 E4B for policy compilation es un ajuste fino del modelo `google/medgemma-2-E4B-it` de Google, publicado por el usuario ammiellewb. El modelo se ha post-entrenado con la herramienta Halo para actuar como asistente de admisión en gestión de utilización sanitaria (utilization management): recibe una política de cobertura médica real (por ejemplo, de Medicare) y o bien la compila en un verificador ejecutable en Python, o bien la aplica a una solicitud concreta registrando la determinación que respaldan los datos del expediente, o pidiendo el único dato que falta y que la política exige. Es, por tanto, una herramienta de apoyo a la decisión para un revisor humano, nunca un sistema que emite determinaciones por sí mismo.

El modelo parte de la arquitectura Gemma 4 en su variante E4B (etiquetada como `gemma4` en los tags), con el modelo base entrenado para uso médico. El ajuste se realiza mediante LoRA de rango 64 sobre las capas de atención y MLP de la torre de texto, en dos rondas de SFT por muestreo de rechazo seguidas de DPO sobre las propias respuestas del modelo. El checkpoint publicado es el modelo fusionado en bf16, de modo que se carga en transformers y vLLM igual que el modelo base.

La relevancia del modelo radica en su enfoque de dominio muy específico: la compilación de políticas de cobertura en código ejecutable y la aplicación controlada de dichas políticas a casos reales. Los resultados reportados por el autor muestran mejoras sustanciales frente al modelo base, tanto en precisión de compilación (0,261 a 0,559 en casos ocultos) como en la tasa de verificadores que se ejecutan correctamente (29% a 65%), con una reducción del consumo de tokens de salida. El modelo se publicó como entrada para la White Circle Halo Competition.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, variante E4B) con ajuste LoRA fusionado |
| Parametros totales | no disponible (el autor indica que el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuración de servicio de vLLM usa `--max-model-len 16384`) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations (health-ai-developer-foundations) |
| Formato de pesos | safetensors |
| Modelo base | google/medgemma-2-E4B-it |
| Tamano del repositorio | 25,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un derivado de MedGemma 2 E4B, un transformer de la familia Gemma 4 orientado a texto y conversación. El post-entrenamiento se realizó con LoRA de rango 64 aplicado a las capas de atención y MLP de la torre de texto, sobre una única GPU, fusionando cada etapa antes de la siguiente. El proceso consta de dos rondas: en la primera se muestrearon 8 respuestas por prompt de entrenamiento del modelo base y se conservó la más corta correcta (855 filas de políticas y 445 anclas de GSM8K, dos épocas), seguido de DPO sobre 575 pares correcto-incorrecto (dos épocas, beta 0,1). En la segunda ronda se muestrearon 8 respuestas por prompt del modelo resultante y se realizaron 160 pasos de SFT sobre las mejores respuestas de ambas rondas (5.020 filas), seguido de DPO sobre 627 pares en los que se había registrado una determinación en un caso al que le faltaba un dato necesario.

Las recompensas fueron basadas en reglas: la precisión de un verificador sobre casos ocultos ejecutado en un entorno aislado (sandbox), y la coincidencia de una llamada a herramienta con el movimiento esperado. El autor señala que un GRPO offline sobre los mismos rollouts igualó estos números en un checkpoint temprano pero colapsó después. Los datos de entrenamiento están en el dataset `ammiellewb/medicare-policy-compilation` y el código y las recetas en el repositorio de la entrada, en `competition/policy/`. El entrenamiento incluye etiquetas think para el razonamiento y soporte de tool calling con parsers específicos de Gemma 4.

## Capacidades

- Compilación de políticas de cobertura médica en verificadores ejecutables en Python, con precisión medida sobre casos ocultos.
- Aplicación de políticas a solicitudes concretas: registro de la determinación respaldada por el expediente o solicitud del dato faltante.
- Tool calling y function calling, con parser `gemma4` en vLLM y plantilla de chat específica para el esfuerzo de razonamiento.
- Razonamiento multi-paso y modo de razonamiento (etiquetas think) gestionado mediante el parser de razonamiento de vLLM.
- Generación de texto conversacional multi-turno.
- Razonamiento matemático (evaluado con GSM8K, 300 ítems de test).
- Capacidades multilingües: no disponibles según la información proporcionada.

## Casos de uso

- **Compilación de políticas de cobertura en código ejecutable**: dado el texto de una política de Medicare o Medicaid, el modelo genera un verificador en Python que puede ejecutarse en un sandbox para validar solicitudes; es adecuado porque el entrenamiento se basó en recompensas de precisión de verificadores sobre casos ocultos.
- **Asistencia a la admisión en gestión de utilización**: el modelo recibe una solicitud y una política y registra la determinación que respaldan los datos del expediente, o pide el dato faltante; encaja en flujos de revisión humana donde se necesita apoyo documental, no decisiones automáticas.
- **Extracción y estructuración de criterios de cobertura**: a partir de políticas extensas, el modelo puede transformar criterios en lógica ejecutable, lo que facilita su integración en sistemas de verificación previa (prior authorization).
- **Generación de preguntas de aclaración**: cuando el expediente carece de un dato que la política exige, el modelo formula la pregunta concreta necesaria; útil en interfaces de intake que guían al solicitante.
- **Evaluación de consistencia de políticas**: los verificadores generados pueden usarse para probar políticas contra casos sintéticos y detectar ambigüedades o lagunas en su redacción.
- **Prototipado de asistentes de revisor humano**: el modelo sirve como base para herramientas internas de apoyo a la decisión, con la salvedad de que la licencia prohíbe decisiones automatizadas en salud y exige revisión humana.
- **Investigación en post-entrenamiento con recompensas basadas en reglas**: las recetas y datos publicados permiten reproducir el pipeline de SFT por muestreo de rechazo y DPO en dominios con verificación automática.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 95 políticas de Medicare retenidas, muestreo a temperatura 1, tres repeticiones por lado, servido con vLLM 0.32.0 y los parsers `gemma4` de tool-call y razonamiento:

| Métrica | Base | Este modelo |
|---|---|---|
| Compilación: verificadores que se ejecutan | 29% | 65% |
| Compilación: precisión en casos ocultos | 0,261 | 0,559 |
| Compilación: tokens de salida medios | 5.534 | 4.560 |
| Aplicación: precisión / macro-F1 | 0,747 / 0,812 | 0,789 / 0,832 |
| Aplicación: determinación registrada en caso con dato faltante | 31% | 26% |
| Aplicación: tokens de salida medios | 2.337 | 1.476 |
| Respuestas que agotaron tokens | 12,6% | 5,2% |
| GSM8K, 300 ítems de test | 0,863 | 0,861 |

Sobre 52 criterios de cobertura de fármacos de Washington Medicaid extraídos después del entrenamiento: precisión de compilación de 0,279 a 0,666, verificadores que se ejecutan del 30% al 74%, precisión de aplicación de 0,802 a 0,834 y tokens medios de aplicación de 2.390 a 1.444.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 25,9 GB en bf16, por lo que la inferencia en bf16 requiere al menos esa cantidad de memoria más overhead.
- GPU recomendadas: no disponibles explícitamente; el autor menciona entrenamiento en una única GPU y servicio con vLLM 0.32.0.
- Cabe en GPU de consumo: no disponible; el tamaño del checkpoint en bf16 (25,9 GB) supera la VRAM de la mayoría de GPU de consumo actuales, aunque no se confirma el dato.
- Opciones de despliegue: vLLM, con el comando de servicio proporcionado (`--max-model-len 16384 --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4` y plantilla de chat `gemma4-reasoning-effort.jinja`). También se indica que se carga en transformers como el modelo base.
- Latencia y throughput: no disponibles; solo se reportan medias de tokens de salida (4.560 en compilación, 1.476 en aplicación) y la tasa de respuestas que agotan tokens (5,2%).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Compilación (precisión) | Aplicación (precisión) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MedGemma 2 E4B policy compilation (este) | no disponible | no disponible (servicio a 16.384) | 0,559 | 0,789 | Health AI Developer Foundations | Hugging Face |
| google/medgemma-2-E4B-it (base) | no disponible | no disponible | 0,261 | 0,747 | Health AI Developer Foundations | Hugging Face |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de compilación de políticas o asistentes de gestión de utilización en la documentación proporcionada.

## Limitaciones y advertencias

- El comportamiento que menos mejoró es la decisión de cuándo preguntar: 26% de los casos con dato faltante frente al 31% del base, es decir, el modelo tiende ligeramente más a registrar determinaciones cuando debería solicitar información.
- Alrededor de un tercio de los intentos de compilación superan los 6.000 tokens de salida.
- Los casos retenidos provienen del mismo generador que los de entrenamiento, aplicados a otras políticas, lo que limita la generalización a datos de distribución distinta.
- La licencia Health AI Developer Foundations impone restricciones: prohíbe decisiones automatizadas en atención sanitaria, el uso como dispositivo médico o dentro de uno, y cualquier afirmación de experiencia clínica.
- Las salidas no están destinadas a informar diagnósticos clínicos ni determinaciones de cobertura sin revisión humana.
- Riesgo de alucinación: no cuantificado en la información disponible, pero relevante en un dominio donde las determinaciones deben respaldarse en el expediente.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: no disponibles.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño ni la VRAM a partir de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ammiellewb/medgemma-2-e4b-policy-compilation
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/ammiellewb/medicare-policy-compilation
- Repositorio de Halo: https://github.com/whitecircle/halo
- Términos de la licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio de la entrada (recetas en `competition/policy/`): no disponible como URL directa en la información proporcionada
