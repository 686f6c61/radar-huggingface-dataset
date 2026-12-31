# langrad/langrad-tiny

## Resumen

Langrad Tiny es un modelo de lenguaje de 5.246.208 parámetros entrenado desde cero por Langrad, sin partir de ningún modelo preexistente. Se distribuye como un único archivo safetensors en BF16 de 10,5 MB y emplea una arquitectura de tipo Llama con 6 capas, anchura 256, 4 cabezas de atención (2 para claves y valores) y tablas de entrada y salida compartidas. Su vocabulario es de 2.048 piezas BPE a nivel de byte, aprendido de sus propios datos de entrenamiento.

El modelo está diseñado para ejecutarse en el dispositivo (móvil, navegador o CPU de escritorio) sin GPU, y es el que incorpora la aplicación Langrad para responder antes de cualquier descarga. Resuelve tareas acotadas: hechos sencillos, sumas con pasos intermedios y explicaciones de términos básicos de criptomonedas, todo en inglés y en formato ChatML de un solo turno.

Su relevancia es sobre todo pedagógica y de ingeniería: demuestra que un transformer completo puede entrenarse y distribuirse en 10 MB, sirve como caso de estudio reproducible (todo el pipeline de datos está en el repositorio) y permite al usuario reentrenarlo en el navegador con sus propios ejemplos. La versión actual es la 4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama, 6 capas, anchura 256, 4 cabezas de atención (2 para K/V), anchura interna 768, embeddings de entrada y salida compartidos |
| Parámetros totales | 5.246.208 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible (pesos publicados en BF16 safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 10,5 MB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Llama con 6 capas, dimensión de modelo 256, 4 cabezas de atención de las cuales 2 se usan para claves y valores (GQA), dimensión feed-forward interna de 768 y pesos compartidos entre la matriz de embeddings de entrada y la proyección de salida. El tokenizador es un BPE a nivel de byte con 2.048 tokens, aprendido exclusivamente sobre el corpus propio. No se emplean mecanismos híbridos ni atención lineal; el contexto máximo es de 512 tokens.

El entrenamiento se realizó desde cero, sin inicialización desde otro modelo, con 141.032 ejemplos escritos por pequeños programas del repositorio de Langrad (`tools/tiny-*.py`), sin copiar de datasets externos. El corpus se compone de tres bloques: hechos cotidianos escritos a mano y repetidos con múltiples formulaciones, matemáticas generadas programáticamente con los pasos intermedios escritos antes de la respuesta, y términos y datos de criptomonedas verificados contra fuentes públicas el 29 de diciembre de 2026 (para precios el modelo aprendió a responder que no puede consultarlos). El formato de conversación es ChatML con un único turno de usuario y uno de asistente, sin mensaje de sistema. No se documenta en la información disponible si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto en inglés en formato chat de un solo turno (ChatML con `apply_chat_template`).
- Respuesta a hechos cotidianos simples presentes en su corpus de entrenamiento.
- Aritmética básica con descomposición por posiciones y pasos intermedios (sumas de varios dígitos, porcentajes).
- Explicación de conceptos básicos de criptomonedas y blockchain aprendidos del corpus.
- Reconocimiento explícito de límites: para precios en tiempo real responde que no puede verlos.
- Ejecución en CPU y sin GPU; el modelo cabe en 10 MB de memoria de pesos en BF16.
- Reentrenamiento o ajuste en el navegador mediante la página langrad.com/teach, incluyendo la carga de ejemplos propios.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio, modo de razonamiento con etiquetas think ni multilingüismo más allá del inglés.

## Casos de uso

- Respuesta offline en aplicaciones de escritorio y móviles: la app Langrad lo embebe para contestar al instante antes de cualquier descarga; con 10,5 MB y ejecución en CPU es adecuado para entornos sin red.
- Demostración educativa de entrenamiento de un transformer: su tamaño y la publicación del pipeline de datos permiten recorrer tokenización, entrenamiento e inferencia en un portátil o en un navegador.
- Asistente aritmético para operaciones simples con trazas: muestra el desglose por centenas, decenas y unidades, útil para entornos donde se requiere razonamiento verificable en problemas de suma.
- Explicador de conceptos de criptomonedas en aplicaciones financieras didácticas: responde definiciones básicas de términos como Bitcoin o blockchain sin depender de servicios externos.
- Personalización local con ejemplos propios: desde langrad.com/teach se corrigen respuestas o se sube un archivo de ejemplos y se descarga el modelo ajustado, útil para prototipos de dominio muy estrecho sin enviar datos a terceros.
- Pruebas de integración de servidores de inferencia: al ser compatible con endpoints TGI y transformers, sirve como modelo mínimo de humo para validar pipelines de despliegue y manifiestos locales (`langrad models import`).
- Baseline de investigación para comparar arquitecturas pequeñas: fija una referencia reproducible de 5,2M parámetros y 512 tokens de contexto para medir el efecto de ampliar vocabulario o corpus.

## Benchmarks y rendimiento

El autor informa de un único dato agregado: 730 de 772 preguntas de examen respondidas correctamente (94,6 %), según la figura del repositorio. No se desglosan resultados por benchmark estándar (MMLU, HumanEval, GSM8K) ni se proporciona comparación con otros modelos.

| Evaluación | Resultado |
|---|---|
| Conjunto de examen propio | 730 / 772 correctas (94,6 %) |
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |

Ejemplos cualitativos citados por el autor: "What is the capital of France?" → "The capital of France is Paris."; "What is 394 + 70?" → respuesta con desglose por centenas, decenas y unidades (464); "Write a poem about the sea." → "A pig oinks."; "Who is the president of the United States?" → "George Washington."

## Requisitos de hardware

- VRAM estimada: 10,5 MB para los pesos en BF16; menos de 50 MB de RAM total contando tokenizador y estado de la clave/valor (512 tokens, 6 capas, anchura 256 ≈ 1,5 MB en BF16).
- GPU: no se requiere ninguna; el autor indica que funciona en procesador. Cabe en cualquier CPU de escritorio, móvil o incluso en un navegador.
- GPU de consumo: cualquier tarjeta con más de 1 GB de VRAM puede alojarlo, aunque su uso no aporta ventaja práctica frente a CPU.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM`), text-generation-inference (compatible con endpoints), la aplicación Langrad con `langrad models import` y `langrad worker create tiny`, y el entorno de entrenamiento en navegador de langrad.com/teach. No se documenta soporte oficial de llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles de forma numérica; el autor solo indica que "corre en el procesador" y que la ejecución más fiable es con `do_sample=False`.

## Comparativa con modelos similares

No hay tablas comparativas publicadas por el autor. Por rango de parámetros y orientación on-device, las alternativas comparables en el ecosistema son modelos diminutos de código abierto; la siguiente tabla recoge únicamente datos de ficha pública y marca como no disponible lo que el autor de Langrad Tiny no compara.

| Modelo | Parámetros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| Langrad Tiny | 5,2 M | 512 | Inglés | Apache-2.0 | Entrenado desde cero, corpus sintético propio, ejecución en CPU y navegador |
| SmolLM2-135M | 135 M | 8192 | Inglés | Apache-2.0 | Modelo preentrenado a gran escala, con post-entrenamiento |
| Qwen2.5-0.5B | 0,5 B | 32768 | Multilingüe | Apache-2.0 | Capacidades generales y de herramienta |
| TinyStories (variantes) | 1-33 M | 512 | Inglés | Según repositorio | Enfoque en historias infantiles sintéticas |

La diferencia clave es el corpus: Langrad Tiny no persigue cobertura general, sino un subconjunto de hechos, aritmética y criptomonedas con alta precisión dentro de dominio y fallos evidentes fuera de él. No había resultados de benchmarks comparables disponibles en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento muy acotado: fuera del dominio de entrenamiento las respuestas son incorrectas o sin sentido ("Write a poem about the sea." → "A pig oinks.").
- Alucinación en hechos ausentes del corpus: responde "George Washington" a quién es el presidente de Estados Unidos en 2026.
- Solo inglés y solo un turno de conversación; no mantiene diálogos multi-turno y no admite mensaje de sistema.
- Contexto máximo de 512 tokens, insuficiente para documentos largos, pocos-shot extensos o razonamiento encadenado prolongado.
- Datos sensibles a fecha: los hechos y explicaciones se verificaron el 29 de diciembre de 2026; queda obsoleto a partir de ese momento salvo reentrenamiento.
- Licencia Apache-2.0: permite uso comercial, redistribución y modificación, con las obligaciones estándar de atribución y aviso de cambios.
- Calidad sensible a la decodificación: el autor recomienda `do_sample=False`; el muestreo aleatorio puede degradar las respuestas.
- Tamaño mínimo de seguridad insuficiente: no debe usarse como sustituto de un modelo generalista en producción, sino como componente embebido o caso de estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/langrad/langrad-tiny
- Sitio web: https://langrad.com
- Entrenamiento en el navegador: https://langrad.com/teach/
- Demostración interactiva: https://langrad.com/try/
- Aplicación de escritorio: https://uselangrad.github.io/langrad-app/
- Código fuente: https://github.com/useLangrad/langrad
- Pipeline de datos de Tiny: https://github.com/useLangrad/langrad/tree/main/tools
- Imagen de portada: https://huggingface.co/langrad/langrad-tiny/resolve/main/assets/hero.png
- Figura de métricas: https://huggingface.co/langrad/langrad-tiny/resolve/main/assets/figures.png
