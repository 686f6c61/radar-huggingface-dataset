# LuxiaSL/kotodama-tsumugi-1b-selfdistill-archive

## Resumen

Kotodama Tsumugi 1B Self-Distillation Archive es un archivo de investigación publicado por LuxiaSL que agrupa múltiples checkpoints derivados por auto-destilación del modelo base Kotodama Tsumugi 1B. El objetivo experimental es evaluar si entrenar un modelo de lenguaje con sus propios textos puede producir un interlocutor conversacional reconocible capaz de escribir personajes con puntos de vista distintos. Cada experimento se distribuye como una revisión independiente del repositorio, y la rama principal actúa únicamente como índice.

El modelo raíz es un transformer de profundidad en bucle (looped-depth transformer) con aproximadamente 1.430 millones de parámetros almacenados, orientado a generación de texto en inglés. El archivo ocupa 79,8 GB e incluye pesos en safetensors BF16, tokenizador, implementación base y metadatos de cada experimento. No se distribuyen los registros de conversación, los ejemplos de entrenamiento ni los estados del optimizador.

Su relevancia es metodológica: documenta de forma trazable una serie de experimentos controlados de auto-destilación con ramas de control y ramas fallidas, lo que permite estudiar transferencia de estilo conversacional, coherencia entre turnos y efecto de la presencia de múltiples voces en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de profundidad en bucle (looped-depth transformer) |
| Parametros totales | ~1,43 mil millones (1.43B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en BF16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer de profundidad en bucle con unos 1.430 millones de parámetros almacenados. La característica principal de esta familia es que las capas se reutilizan en varios ciclos, de modo que el número de parámetros almacenados es menor que el de parámetros efectivos de cómputo. El archivo incluye la implementación base y el tokenizador junto a cada checkpoint.

El entrenamiento de los descendientes es de auto-destilación: el modelo de publicación y sus descendientes generan las respuestas usadas como datos de entrenamiento, mientras que las personas eligen formatos, intervenciones y reglas de selección. Las ramas documentan preguntas de investigación concretas: `d052-books` entrena un estudiante con conversaciones y escritos de su familia; `d090-past` evalúa qué respuesta corresponde a algo dicho antes; `d108-circle`, `d108-two` y `d108-omit` estudian el efecto de varias voces o de la ausencia de seguimiento; `d134-guest` compara profesor con acceso al diario del visitante frente a estudiante con solo la conversación pública; `d148-*` fija las segundas frases tras aperturas distintas; `d156-*` varía si el estudiante ve la apertura del profesor; `d168-*` prueba transferencia de dos escritores alternos a un visitante que pide otra línea; y `d174-*` parte siempre de Books variando el origen y orden de las respuestas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés orientada a continuación de conversación.
- Escritura de personajes con puntos de vista distintos, según el objetivo declarado de los experimentos.
- Mantenimiento de coherencia entre turnos en escenarios controlados de diálogo.
- Capacidad de adoptar el papel de otro hablante (con el riesgo asociado de inventar biografías o eventos).
- No dispone de herramientas externas ni de memoria persistente.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre auto-destilación: reproducir un checkpoint concreto fijando el commit y analizar cómo cambia el comportamiento conversacional según la rama experimental elegida.
- Estudio de coherencia entre turnos: usar `d090-past` para medir si el modelo recupera información mencionada antes por el hablante.
- Análisis de diálogo con múltiples voces: emplear `d108-circle`, `d108-two` y `d108-omit` para comparar cómo afecta la presencia de varios interlocutores o la falta de seguimiento.
- Evaluación de transferencia de estilo: usar `d168-*` para estudiar si el modelo transfiere el patrón de dos escritores alternos a una petición de un único visitante.
- Control metodológico: usar las ramas de control y los intentos fallidos como línea base negativa al diseñar nuevos experimentos de destilación.
- Estudio de fuga de contexto: comparar `d134-guest` frente a su control para analizar qué ocurre cuando el estudiante no ve información privada que sí tenía el profesor.
- Docencia y divulgación: ilustrar con checkpoints concretos cómo se diseña una matriz de experimentos con variables aisladas en entrenamiento de modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 2,9 GB solo para pesos de un modelo de 1,43B, más memoria para activaciones y caché KV; el repositorio completo ocupa 79,8 GB porque agrupa múltiples revisiones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en BF16 con contexto moderado; A100 o H100 no son necesarias para el tamaño del modelo, pero resultan útiles para procesar varias revisiones.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores; en GPUs de 8 GB puede requerir cuantización o contextos cortos.
- Opciones de despliegue: al distribuirse en safetensors BF16, el uso directo es con la implementación base incluida en cada revisión (por ejemplo, mediante `transformers`); no se documentan conversiones a GGUF ni soporte verificado en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kotodama Tsumugi 1B Self-Distillation Archive | ~1,43B | No disponible | Auto-destilación conversacional (archivo de investigación) | No disponible | Hugging Face, revisiones por experimento |
| Kotodama Tsumugi 1B (base) | ~1,43B | No disponible | Transformer de profundidad en bucle | No disponible | Hugging Face |
| Alternativas de ~1B en inglés | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los modelos continúan texto: pueden inventar biografías o eventos, adoptar el papel de otro hablante, ignorar una corrección o repetirse.
- Pueden generar material dañino; las voces deben tratarse como texto generado, no como entidades reales.
- No tienen herramientas externas ni memoria persistente.
- El idioma soportado es únicamente inglés.
- La licencia no está disponible, por lo que no puede asumirse uso comercial permitido.
- El repositorio es un archivo de investigación con ramas de control y ramas fallidas; los nombres de rama describen experimentos y no jerarquizan calidad.
- Es necesario fijar una revisión concreta antes de descargar, ya que la rama principal solo actúa como índice.
- No se distribuyen registros de conversación, ejemplos de entrenamiento ni estados del optimizador, lo que limita la reproducibilidad completa del entrenamiento.
- La longitud de contexto no está documentada, por lo que no debe asumirse una ventana amplia en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LuxiaSL/kotodama-tsumugi-1b-selfdistill-archive
- Lista de revisiones: https://huggingface.co/LuxiaSL/kotodama-tsumugi-1b-selfdistill-archive/refs
- Modelo base: https://huggingface.co/LuxiaSL/kotodama-tsumugi-1b
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/LuxiaSL/kotodama-tsumugi-1b/tree/a078290f14684816d8f2e67a1c7cd9d0e7561926
- Aviso de fuentes y cambios: https://huggingface.co/LuxiaSL/kotodama-tsumugi-1b-selfdistill-archive/blob/main/NOTICE.md
