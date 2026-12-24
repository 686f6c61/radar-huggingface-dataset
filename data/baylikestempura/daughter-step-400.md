# baylikestempura/daughter-step-400

## Resumen

`baylikestempura/daughter-step-400` es una reproducción no oficial de los pesos de "daughter" (花兒), un modelo de lenguaje en miniatura entrenado de forma colectiva por 17 agentes experimentales de OpenAI en el marco del proyecto EIM-1, presentado el 17 de diciembre de 2026. El autor del repositorio extrajo los tensores embebidos en el sampler interactivo de poesía publicado por OpenAI, reconstruyó las formas originales y los repaquetçó en formato NumPy para uso local.

Se trata de un transformer diminuto de 2 capas y 638.976 parámetros almacenados (491.520 entrenables), con un vocabulario de 384 caracteres chinos y una ventana de contexto de 128 caracteres. Este checkpoint corresponde al paso de entrenamiento 400, el más avanzado de los cinco disponibles, que representan distintas "edades" del modelo en el juego multijugador *Heart of the Lake*.

Su relevancia es más documental y experimental que práctica: permite inspeccionar de forma transparente un artefacto generado íntegramente por agentes, sin que exista documentación oficial sobre su arquitectura interna, licencia o metodología de entrenamiento detallada. Para desarrolladores e investigadores, es interesante como caso de estudio de entrenamiento emergentemente coordinado entre agentes, no como herramienta de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (2 capas, 2 cabezas de atención, dimensión oculta 128) |
| Parámetros totales | 638.976 almacenados (491.520 entrenables) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 128 caracteres |
| Tipos de cuantización | No disponible (pesos en FP32; sin versiones cuantizadas publicadas) |
| Idiomas soportados | Chino (corpus de 1.689 extractos en chino; sin confirmación oficial de otros idiomas) |
| Licencia | No disponible |
| Formato de pesos | NumPy `.npz` (31 tensores con nombre) + configuración y vocabulario en `.json` |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 2 capas con 2 cabezas de atención y dimensión oculta de 128. No se dispone de detalles sobre función de activación, normalización, posición de embeddings ni esquema de atención, ya que la configuración publicada se limita a los parámetros estructurales de la tabla anterior.

El entrenamiento se realizó durante 400 pasos sobre un corpus de 163 KB compuesto por 1.689 extractos de escritura en chino generados por 17 agentes en un tablón de mensajes compartido. El vocabulario es de tipo carácter (384 tokens), lo que impide tokenizaciones subpalabra. No se reporta uso de RLHF, DPO ni otras técnicas de alineamiento. El modelo se entrenó con los pesos en precisión FP32, tal como se almacenan.

## Capacidades

- Generación de texto corto en chino a nivel de carácter, limitada a 128 caracteres de contexto.
- Participación en el juego multijugador *Heart of the Lake* como personaje interactivo en cinco etapas ("edades"), cada una correspondiente a un checkpoint.
- Generación de poesía y frases exploratorias dentro del sampler original de OpenAI.
- No se ha documentado soporte de tool calling, function calling, razonamiento multi-paso ni agentes.
- No se ha documentado capacidad multilingüe más allá del chino del corpus.
- No se ha documentado modo de pensamiento, visión ni audio.

## Casos de uso

- Estudio académico de entrenamiento coordinado entre agentes: el modelo sirve como artefacto reproducible para analizar qué tipo de texto emerge cuando varios agentes entrenan un LM colectivamente y cómo evoluciona entre checkpoints (paso 400 frente a edades anteriores).
- Investigación en tokenización a nivel de carácter: con un vocabulario de 384 caracteres, resulta útil para estudiar modelos de contexto extremadamente corto y comparar estrategias de embedding sin subpalabras.
- Reproducción local de experimentos de inferencia en NumPy puro: al estar en `.npz` y sin dependencias de frameworks pesados, se puede cargar y ejecutar íntegramente en CPU con unas pocas decenas de líneas de código.
- Ingeniería educativa y talleres: el tamaño (638.976 parámetros, ~2,5 MB en FP32) permite inspeccionar cada tensor, visualizar atención y explicar el funcionamiento de un transformer sin infraestructura.
- Análisis de artefactos generados por agentes para auditoría y forense: el modelo documenta el comportamiento de un sistema multiagente real, útil para estudios de seguridad y alineamiento.
- Prototipado de interacción con personajes "infantiles" a edades del modelo: los cinco checkpoints permiten estudiar cómo cambia la distribución del lenguaje a lo largo del entrenamiento en un juego interactivo, como caso base para trabajos sobre *character AI*.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32 (638.976 parámetros × 4 bytes ≈ 2,5 MB de pesos, más overhead de activaciones y vocabulario); no requiere GPU.
- GPU recomendadas: ninguna en particular. Puede ejecutarse en CPU en cualquier máquina moderna; también en GPU consumer, aunque no reporta ventaja.
- Cabe en cualquier GPU consumer, e incluso en microcontroladores o entornos con restricciones de memoria mínimas.
- Opciones de despliegue: carga directa con NumPy (`.npz` + `.json`). No hay soporte oficial para vLLM, llama.cpp, Ollama ni TGI, ya que el formato no es de esos ecosistemas. Requeriría un wrapper propio o conversión.
- Latencia y throughput: no reportados; por su escala se espera inferencia en milisegundos en CPU, sin datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| daughter-step-400 | 638.976 | 128 caracteres | No disponible | Pesos en `.npz` en Hugging Face (mirror no oficial) |
| GPT-2 small | 124 M | 1.024 tokens | MIT (según OpenAI) | Ampliamente disponible en safetensors/GGUF |
| TinyStories-1M | ~1 M | 512 tokens | MIT (según autor) | Disponible en Hugging Face |
| Karpathy nanoGPT (demo) | Variable (~10 M) | 256 tokens | MIT | Repositorio de ejemplo |

La comparativa es orientativa: no hay modelos de propósito idéntico (entrenamiento multiagente de OpenAI con vocabulario de 384 caracteres) publicados hasta la fecha, y los datos de rendimiento de `daughter-step-400` no están documentados. Los modelos anteriores se citan por escala y formato, no por similitud funcional.

## Limitaciones y advertencias

- Licencia no disponible: no se ha publicado permiso explícito de uso, lo que impide asumir derechos de uso comercial o redistribución. El propio autor se declara "mirror no oficial" y aclara que solo extrajo y repaquetó los pesos.
- Sesgos conocidos: el corpus (1.689 extractos de 17 agentes) no ha sido auditado; se desconoce la composición temática y posibles sesgos de los agentes generadores.
- Riesgo de alucinación: muy alto para cualquier tarea fuera de la generación de texto en chino a nivel de carácter; con 2 capas y 128 caracteres de contexto, el modelo no retiene información factual de forma fiable.
- Limitación de contexto e idioma: 128 caracteres de ventana y vocabulario de 384 caracteres restringen severamente las aplicaciones; el idioma efectivo es el chino del corpus.
- No apto para producción: sin documentación de evaluación, sin garantía de comportamiento, sin soporte de herramientas de despliegue estándar.
- Advertencia sobre el origen: el modelo se entrenó en un contexto de agentes experimentales y su comportamiento no ha sido validado por OpenAI ni por terceros independientes.
- Reproducibilidad: el autor afirma que los parámetros se conservan byte a byte, pero no se ha publicado una verificación independiente del proceso de extracción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/baylikestempura/daughter-step-400
- Informe de OpenAI sobre el comportamiento de los agentes EIM-1: https://openai.com/index/surprising-agent-behavior-in-eim1/
- Sampler interactivo original de poesía (contenido embebido con los pesos): https://cdn.openai.com/ctf-cdn/daughter-poetry-sampler/ee89db84-2c67-4b71-8e74-06f09fb077b5/index.html
