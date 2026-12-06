# masahiroid/roberta-base-go_emotions-coreai

## Resumen

`roberta-base-go_emotions-coreai` es una conversión de formato del modelo de clasificación de emociones `SamLowe/roberta-base-go_emotions`, publicada por el usuario masahiroid. No se trata de un modelo nuevo ni de un ajuste fino: es el mismo checkpoint de RoBERTa-base (revisión `d75048347613a25d77de8cf6412eaae9fa7b26be`) exportado al formato `.aimodel` de Apple Core AI, en precisión F32 y con una forma de entrada fija de `[1, 128]`.

El modelo original resuelve una tarea concreta de procesamiento de lenguaje natural: la clasificación multietiqueta de emociones en inglés con 28 categorías (GoEmotions). A diferencia de un clasificador softmax tradicional, cada etiqueta se evalúa de forma independiente mediante una sigmoide, de modo que un mismo texto puede recibir varias emociones simultáneas. Es relevante para desarrolladores que quieran ejecutar este clasificador dentro del ecosistema de Apple (Core AI) sin tener que convertir el checkpoint por su cuenta.

La conversión mantiene los pesos bajo licencia MIT y está pensada para ejecución en GPU sobre macOS. El repositorio ocupa aproximadamente 0,5 GB e incluye scripts de conversión, ficheros de procedencia y validación numérica. No añade entrenamiento, certificación de seguridad ni licencia comercial adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder) con cabeza de clasificación multietiqueta |
| Parámetros totales | no disponible (RoBERTa-base, del orden de 125 M en el modelo original; no confirmado en la información) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (forma de entrada fija `[1, 128]` en el export Core AI) |
| Tipos de cuantización | F32 (no es una cuantización de 4 bits); existen variantes MLX, Core ML y GGUF en otros repositorios |
| Idiomas soportados | inglés (el modelo original está entrenado para inglés; la model card menciona pruebas con texto en japonés, pero no implica soporte oficial) |
| Licencia | MIT |
| Formato de pesos | `.aimodel` (Apple Core AI); no es un `.mlpackage` de Core ML |

## Arquitectura y entrenamiento

La arquitectura subyacente es RoBERTa-base, un transformer encoder derivado de BERT con entrenamiento mejorado (más datos, eliminación de la tarea NSP, enmascarado dinámico). Sobre la representación del token `[CLS]` se aplica una cabeza lineal que produce 28 logits, uno por emoción, evaluados de forma independiente con sigmoide. Esto permite clasificación multietiqueta: varias emociones pueden activarse a la vez sobre el mismo texto.

Esta publicación concreta no entrena ni ajusta el modelo. Es una conversión de checkpoint: se toma el modelo original y se exporta a formato Core AI con `coreai-torch 0.4.3`, fijando batch 1 y longitud de secuencia 128. La validación numérica frente a la implementación original de PyTorch se realizó sobre 6 casos deterministas, con una diferencia absoluta máxima de 1,1444092e-05 y una similitud coseno mínima de 0,99999982. Estas cifras son comprobaciones de paridad de conversión, no benchmarks de calidad de tarea ni de latencia. El entorno probado incluye PyTorch 2.14.1, Transformers 4.57.3, MLX 0.32.4, NumPy 1.26.4, coremltools 9.0, coreai-core 1.0.0b3 y macOS 27.2.

## Capacidades

- Clasificación de emociones en inglés con 28 etiquetas (GoEmotions), con puntuaciones sigmoides independientes por etiqueta.
- Detección multietiqueta: un mismo texto puede recibir varias emociones simultáneas.
- Ejecución en GPU sobre macOS mediante el runtime Core AI (`ComputeUnitKind.gpu()`).
- Compatibilidad con el tokenizador estándar de Transformers (`AutoTokenizer`), con padding y truncado a 128 tokens.
- No soporta generación de texto, razonamiento, código ni matemáticas: es un clasificador, no un modelo generativo.
- No dispone de tool calling, function calling ni capacidades de agente.
- No tiene modo de razonamiento (thinking) ni capacidades de visión o audio.
- Capacidad multilingüe: no oficial; el modelo original está orientado a inglés.

## Casos de uso

- Moderación de comunidades y soporte al cliente: clasificar mensajes de usuarios en emociones (enfado, frustración, satisfacción) para enrutar tickets o priorizar respuestas, aprovechando la clasificación multietiqueta para capturar matices combinados.
- Análisis de sentimiento granular en reseñas de producto: sustituir un análisis binario positivo/negativo por 28 categorías emocionales que permitan informes más finos sobre la percepción de un producto.
- Monitorización de reputación en redes sociales: procesar lotes de textos cortos (tuits, comentarios) en un pipeline local en macOS, clasificando la carga emocional sin enviar datos a servicios externos.
- Investigación en psicología computacional: etiquetar corpus de texto con emociones GoEmotions para estudios de análisis del discurso, con la ventaja de ejecutar el modelo en un portátil Apple sin infraestructura de GPU dedicada.
- Enriquecimiento de datasets para entrenamiento: preetiquetar grandes volúmenes de texto en inglés con emociones para luego revisar manualmente o entrenar modelos posteriores.
- Filtrado de contenido en aplicaciones de mensajería: detectar mensajes con alta carga emocional negativa (ira, tristeza, miedo) para activar protocolos de escalado o respuestas de apoyo.
- Integración en apps nativas de macOS/iOS: al estar empaquetado como `.aimodel` de Core AI, puede incorporarse en aplicaciones Apple que necesiten clasificación emocional local con baja latencia y sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (F1, precisión, recall sobre GoEmotions) en la información disponible. La model card solo incluye métricas de paridad de conversión:

| Métrica de conversión | Valor |
|---|---|
| Casos de validación deterministas | 6 |
| Diferencia absoluta máxima frente a PyTorch | 1,1444092e-05 |
| Similitud coseno mínima | 0,99999982 |

Estas cifras verifican que la exportación reproduce el modelo original, no su calidad predictiva. No hay datos de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,5 GB y el modelo se exporta en F32, por lo que la huella en memoria es reducida (del orden de cientos de MB, coherente con un RoBERTa-base).
- GPU recomendadas: el autor probó ejecución en GPU sobre macOS 27.2 con el runtime Core AI; no se especifican modelos de GPU concretos.
- Cabe en hardware de consumo: sí, previsiblemente en cualquier Mac con GPU compatible con Core AI; no se confirma compatibilidad con GPU NVIDIA ni con hardware no Apple.
- Opciones de despliegue: runtime Core AI (`coreai-core==1.0.0b3`); existen variantes MLX, Core ML y GGUF en repositorios hermanos para otros entornos.
- Latencia y throughput: no disponibles; la model card indica explícitamente que la validación no es un benchmark de latencia.

## Comparativa con modelos similares

| Modelo | Tarea | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| masahiroid/roberta-base-go_emotions-coreai | Clasificación de emociones (28 etiquetas) | 128 tokens fijos | `.aimodel` (Core AI) | MIT | Hugging Face |
| SamLowe/roberta-base-go_emotions | Clasificación de emociones (28 etiquetas) | contexto original de RoBERTa | PyTorch/Transformers | MIT | Hugging Face |
| masahiroid/roberta-base-go_emotions-coreml | Clasificación de emociones | 128 tokens fijos | `.mlpackage` (Core ML) | MIT | Hugging Face |
| masahiroid/roberta-base-go_emotions-gguf | Clasificación de emociones | contexto original | GGUF | MIT | Hugging Face |

La comparación relevante es entre formatos del mismo modelo, no entre modelos distintos: la variante Core AI se diferencia de la original por el empaquetado y la forma de entrada fija, y de las variantes Core ML y GGUF por el runtime de destino. No se dispone de datos de rendimiento comparativo entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: hereda todos los sesgos y limitaciones del checkpoint original de GoEmotions.
- Longitud de entrada fija de 128 tokens: los textos más largos se truncan, lo que puede perder información emocional relevante.
- Orientado a inglés: el uso con otros idiomas (incluido el castellano) no está validado y probablemente degrade la calidad; la model card solo menciona pruebas con japonés, no soporte.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas o poco calibradas en textos ambiguos, irónicos o fuera de dominio.
- Las puntuaciones sigmoides son independientes: no suman 1 y requieren un umbral de decisión por etiqueta, que el usuario debe calibrar.
- Compatibilidad limitada al entorno probado (macOS 27.2, coreai-core 1.0.0b3); el autor advierte que no se garantiza el funcionamiento fuera de ese entorno.
- La licencia MIT permite uso comercial, pero no implica certificación de seguridad ni aval de los autores originales; los términos upstream están en el fichero `LICENSE`.
- No es un `.mlpackage` de Core ML: no puede cargarse con las herramientas estándar de Core ML.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/masahiroid/roberta-base-go_emotions-coreai
- Modelo original: https://huggingface.co/SamLowe/roberta-base-go_emotions
- Variante MLX: https://huggingface.co/masahiroid/roberta-base-go_emotions-mlx
- Variante Core ML: https://huggingface.co/masahiroid/roberta-base-go_emotions-coreml
- Variante GGUF: https://huggingface.co/masahiroid/roberta-base-go_emotions-gguf
