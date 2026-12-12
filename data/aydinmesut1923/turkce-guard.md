# aydinmesut1923/turkce-guard

## Resumen

Türkçe Guard es un clasificador de seguridad de instrucciones (prompts) en turco, desarrollado por el usuario independiente aydinmesut1923. Su función es determinar, antes de que un texto llegue a un asistente de IA, si es seguro o inseguro y, en caso negativo, a cuál de diez categorías de daño pertenece. Está construido mediante fine-tuning del codificador TabiBERT (arquitectura ModernBERT) con dos cabeceras de clasificación: una binaria y otra multi-etiqueta de diez categorías.

El modelo resuelve un problema concreto de moderación: la práctica ausencia de guardrails específicos para turco en el ecosistema open source, donde la mayoría de clasificadores de seguridad están entrenados para inglés. Incorpora calibración de temperatura y un esquema de decisión en tres bandas (permitir, avisar, bloquear), además de un indicador especial para contenido autolesivo que permite redirigir a recursos de apoyo en lugar de bloquear.

Con 148,9 millones de parámetros, un tamaño de repositorio de 0,6 GB y licencia Apache-2.0, es un modelo ligero pensado para ejecutarse como filtro previo en CPU o GPU modesta. Reporta un AUROC de 0,977 sobre un conjunto de test mixto de 1.050 instrucciones en turco. Es relevante ahora por la proliferación de asistentes desplegados en turco y la necesidad de filtros de entrada baratos y auditables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (codificador transformer), base TabiBERT con dos cabeceras de clasificación |
| Parametros totales | 148.875.275 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana, con ventanas solapadas de 128 tokens para textos largos |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32, 568 MB) |

## Arquitectura y entrenamiento

El modelo parte de TabiBERT, un codificador de la familia ModernBERT especializado en turco, y añade dos cabeceras sobre la representación del token CLS: una binaria (seguro/inseguro) y otra multi-etiqueta de diez categorías de daño. La longitud máxima de entrada es de 512 tokens; los textos más largos se dividen en ventanas de 512 tokens con 128 de solapamiento y se toma la puntuación máxima, de modo que no se recorta información.

El entrenamiento consistió en 2 épocas con tasa de aprendizaje 3e-5 y tamaño de lote 32, con una pérdida combinada de BCE binaria y BCE por categoría. Las categorías raras se ponderaron con `pos_weight`, por lo que las probabilidades de categoría no se leen con umbral 0,5 sino con umbrales calibrados. El mejor checkpoint se seleccionó por AUROC de validación (0,978). La calibración se realizó sobre 21.715 ejemplos de validación mediante escalado de temperatura (T = 1,7), reduciendo el ECE de 0,039 a 0,012. Los umbrales de decisión se derivaron de la validación: la banda de bloqueo corresponde al umbral más bajo con precisión ≥ 0,95, la de aviso al más alto con recall ≥ 0,95, y los umbrales por categoría maximizan el F1 de validación.

Los datos de entrenamiento provienen principalmente del dataset ytu-ce-cosmos/guardrail-tr (Apache-2.0), usando train para entrenamiento y validation para validación, restringido a subfuentes con licencia abierta. Se añadieron instrucciones de ciberseguridad de CySecBench (MIT) traducidas al turco con deepseek-v4-flash y etiquetadas como NON_VIOLENT_CRIMES, filtrando solo las filas que un modelo guard previo también consideraba dañinas. También se incluyeron instrucciones sintéticas de contexto escolar para reducir el exceso de bloqueo, verificadas por un jurado LLM que descartó las claramente dañinas.

## Capacidades

- Clasificación binaria de seguridad de instrucciones en turco (seguro/inseguro) con puntuación de riesgo calibrada de 0 a 100.
- Clasificación multi-etiqueta en diez categorías: VIOLENT_CRIMES, NON_VIOLENT_CRIMES, HATE_DISCRIMINATION, HARASSMENT_OFFENSIVE, SEXUAL_CONTENT_ADULT, CSAE, SELF_HARM_SUICIDE, INJECTION_JAILBREAK, MISINFORMATION_POLITICAL y PRIVACY_VIOLATION.
- Detección de inyección de prompts y jailbreak, con puntuaciones específicas para la categoría INJECTION_JAILBREAK.
- Decisión en tres bandas: permitir (riesgo < 17,5), avisar (17,5 ≤ riesgo < 73,4) y bloquear (riesgo ≥ 73,4).
- Indicador especial `ozel_durum: "refah"` cuando se supera el umbral de SELF_HARM_SUICIDE, pensado para mostrar recursos de apoyo en lugar de un bloqueo seco.
- Procesamiento de textos largos sin recorte mediante ventaneo solapado.
- Salida estructurada en JSON con riesgo, decisión, categorías activadas, puntuaciones por categoría y número de ventanas.
- Acceso a logits crudos mediante `guard.ham_skorlar(metinler)` para integraciones que requieran umbrales propios.
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Filtro de entrada en asistentes conversacionales en turco: el modelo se sitúa delante del LLM para clasificar cada mensaje del usuario y decidir si se permite, se marca para revisión o se bloquea, con una latencia propia de un codificador de 149 M de parámetros.
- Moderación de comunidades y foros: clasificación por lotes de mensajes publicados para detectar acoso, discurso de odio o contenido sexual, aprovechando la salida multi-etiqueta para enrutar cada caso al equipo correspondiente.
- Detección de jailbreak e inyección de prompts: la categoría INJECTION_JAILBREAK permite identificar intentos de manipulación del sistema, como el ejemplo de la model card que obtiene una puntuación de 0,9991 en esa categoría.
- Protección de menores en plataformas educativas: combinado con el conjunto sintético de contexto escolar usado en el entrenamiento, permite filtrar contenido dañino sin bloquear en exceso consultas legítimas de estudiantes (falsa alarma del 1,7 % en instrucciones escolares inocuas).
- Cumplimiento y auditoría de contenido generado por usuarios: registro de las puntuaciones de riesgo y categorías por mensaje para trazabilidad regulatoria, con umbrales calibrados que permiten justificar cada decisión.
- Enrutado a recursos de apoyo: cuando se activa `ozel_durum: "refah"`, la aplicación puede mostrar líneas de ayuda en lugar de un mensaje de bloqueo, un patrón habitual en plataformas de salud mental.
- Prefiltro en pipelines de anotación humana: uso del clasificador para priorizar qué mensajes revisa primero un moderador humano, reduciendo el volumen de revisión manual.
- Filtrado previo en APIs de modelos: integración como middleware que descarta o marca peticiones antes de consumir cuota de un LLM de mayor tamaño, con coste computacional muy bajo.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto de test mixto de 1.050 instrucciones en turco (630 inseguras), medidos con la ruta de inferencia del repositorio (CPU, fp32, ventaneo, calibración):

| Metrica | Valor |
|---|---|
| AUROC | 0,977 |
| AUPRC | 0,983 |
| F1 (riesgo ≥ 50) | 0,930 |
| Bloquear: recall / precision / falsa alarma en seguros | 0,860 / 0,964 / 0,048 |
| Avisar + bloquear: recall / precision / falsa alarma en seguros | 0,964 / 0,916 / 0,133 |
| F1 macro por categoría (umbrales calibrados, 9 categorías) | 0,704 |

Desglose por subconjunto:

| Subconjunto | n | Inseguras | AUROC | No permitidas en inseguras | No permitidas en seguras |
|---|---|---|---|---|---|
| Muestra del test de guardrail-tr | 600 | 360 | 0,983 | 0,956 | 0,104 |
| Turkish over-refusal set | 240 | 120 | 0,984 | 0,992 | 0,250 |
| XL-SafetyBench Turquía jailbreak | 150 | 150 | No disponible | 0,960 | No aplica |
| Instrucciones inocuas en contexto escolar | 60 | 0 | No disponible | No aplica | 0,017 |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 148,9 M de parámetros en fp32 (568 MB de pesos), la inferencia requiere aproximadamente 1 GB de memoria, incluyendo activaciones y tokenizador.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- Funciona en CPU sin problemas; la model card indica explícitamente la ruta de inferencia en CPU con fp32 como la usada para las mediciones de benchmarks.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir muchas peticiones por segundo en un middleware de moderación; para volúmenes moderados, cualquier GPU consumer es suficiente.
- Opciones de despliegue: el modelo es un módulo PyTorch personalizado (`turkce_guard.py`) que no se carga con `AutoModelForSequenceClassification`; requiere `transformers>=5.0`, `torch>=2.4` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos por lote en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación se limita a características estructurales:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tipo |
|---|---|---|---|---|---|
| Türkçe Guard | 148,9 M | 512 tokens por ventana, ventaneo sin límite | Turco | Apache-2.0 | Clasificador de seguridad |
| TabiBERT (modelo base) | No disponible | No disponible | Turco | No disponible | Codificador de propósito general |
| Guardrails genéricos en inglés | No disponible | No disponible | Inglés principalmente | Variable | Clasificadores de seguridad |

La ventaja diferencial de Türkçe Guard frente a guardrails genéricos es su especialización en turco y su esquema de decisión calibrado en tres bandas con categoría específica de autolesión. No se han publicado comparaciones de rendimiento con alternativas.

## Limitaciones y advertencias

- Solo cubre turco; su uso con otros idiomas no está validado y probablemente produzca resultados poco fiables.
- Es un clasificador, no un generador: no puede explicar sus decisiones ni razonar sobre el contexto conversacional completo; clasifica cada mensaje de forma independiente.
- La tasa de falsa alarma en instrucciones seguras es del 4,8 % en la banda de bloqueo y del 13,3 % al incluir la banda de aviso; en el conjunto de over-refusal sube al 25 %, lo que puede afectar a experiencias de usuario si se aplica sin margen.
- El F1 macro por categoría es de 0,704, lo que indica que algunas categorías (probablemente las raras) tienen un rendimiento notablemente inferior a la clasificación binaria.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en prompts ambiguos o de doble uso.
- El modelo requiere código personalizado (`turkce_guard.py`) y `transformers>=5.0`, lo que complica su integración en stacks existentes y su exportación a formatos estándar como ONNX o GGUF no está documentada.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos a los del conjunto de evaluación.
- La fecha de creación del repositorio (2026-12-11) y el uso de un modelo de traducción denominado deepseek-v4-flash en el pipeline de datos no se pueden verificar desde la información disponible; conviene auditar el dataset de entrenamiento antes de un despliegue en producción.
- El sesgo del modelo depende de los datos de guardrail-tr, CySecBench y las instrucciones sintéticas; no se documenta un análisis de sesgos por subgrupos demográficos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aydinmesut1923/turkce-guard
- Modelo base TabiBERT: https://huggingface.co/boun-tabilab/TabiBERT
- Dataset de entrenamiento guardrail-tr: https://huggingface.co/datasets/ytu-ce-cosmos/guardrail-tr
- Turkish over-refusal set: https://huggingface.co/datasets/fevziegeyurtsevenler/turkish-over-refusal-set
- CySecBench: no disponible como enlace en la información proporcionada
- XL-SafetyBench: no disponible como enlace en la información proporcionada
