# Arabic-Quiz-Team/Arabic-Quiz-Generator-Model

## Resumen
Arabic-Quiz-Generator-Model es un sistema de generación de preguntas de examen en árabe desarrollado por el equipo Arabic-Quiz-Team (modelo original de Safaa Yaseer Seif Qaed). No es un transformer generativo al uso, sino una arquitectura secuencial en PyTorch compuesta por un GRU con atención y mecanismo de copia (1,58 M de parámetros) para formular preguntas, más un selector de respuesta basado en CNN (0,54 M de parámetros) y reglas externas que restringen y validan la salida. Genera tres formatos: elección múltiple, respuesta corta y verdadero/falso, siempre anclando la respuesta y la evidencia en el texto de entrada.

El problema que resuelve es acotado y específico: convertir una o varias frases informativas en árabes en preguntas de evaluación para uso educativo, sin depender de infraestructura de servidor. Por su tamaño reduce (poco más de 2 M de parámetros en total, vocabulario de 22.004 entradas) puede ejecutarse en navegador sobre CPU, lo que lo hace relevante para entornos escolares con recursos limitados o conectividad pobre.

La versión publicada es la variante GPU con los mismos pesos que el repositorio original. Se entrenó sobre ARQGData más 600 preguntas propias del equipo (57.211 de entrenamiento, 7.123 de validación y 7.149 de prueba). Su licencia está sin determinar a la espera de confirmar las condiciones de ARQGData, por lo que el uso comercial queda en suspenso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU con atención y mecanismo de copia (generador) + CNN de tres capas Conv1D (selector de respuesta) + reglas de validación |
| Parametros totales | 2.119.548 (1.581.633 generador + 537.915 selector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 44 tokens de entrada alrededor de la respuesta; hasta 22 tokens de salida generados |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe (ar) |
| Licencia | no disponible (pendiente de confirmar las condiciones de ARQGData; publicación con fines educativos) |
| Formato de pesos | PyTorch (`.pt`: `model/base.pt`, `model/adapt.pt`, `model/span.pt`); no compatible con `AutoModel` de Transformers |

## Arquitectura y entrenamiento
El generador combina embeddings de palabra, rol y posición con una capa Conv1D y un GRU de tamaño oculto 64 dotado de atención. En cada paso de decodificación una puerta elige entre emitir una palabra de un vocabulario de salida de 768 entradas o copiar un token directamente del texto fuente; esa compuerta de copia es la que permite reproducir nombres, cifras y entidades fuera del vocabulario de salida. El vocabulario completo del modelo tiene 22.004 entradas derivadas exclusivamente de los datos de entrenamiento. El selector de respuesta aplica tres capas Conv1D y asigna a cada token una puntuación de inicio, interior y fin de la respuesta candidata. La formulación final de la pregunta, las opciones de elección múltiple y las comprobaciones de forma las realiza el módulo de reglas `quiz_safaa.py`, no el GRU en modo libre.

Los datos de entrenamiento proceden mayoritariamente de ARQGData, más 600 preguntas propias del equipo (480 de entrenamiento, 60 de validación y 60 de prueba). No hay duplicados literales entre particiones tras normalizar la escritura, aunque alrededor del 1 % de las preguntas de prueba presentan coincidencia parcial con párrafos de entrenamiento. El entrenamiento se hizo en una Tesla T4 de Google Colab con AdamW, weight decay 0,002, recorte de gradiente 1,0, dropout 0,16 y semilla 42. El entrenamiento base duró 15 épocas con tasa de aprendizaje 0,004 y decaimiento ×0,82 desde la época 3; el ajuste fino sobre preguntas propias, 12 épocas con 2.400 ejemplos externos por vuelta y tasa 0,0018; el selector de respuesta, 4 épocas con tasa 0,006. No se emplearon RLHF ni DPO.

## Capacidades
- Generación de preguntas de elección múltiple con cuatro opciones y respuesta correcta identificada.
- Generación de preguntas de respuesta corta con la respuesta anclada a un fragmento del texto.
- Generación de enunciados de verdadero/falso a partir de afirmaciones del texto.
- Mecanismo de copia para reproducir nombres propios, cifras y términos ausentes del vocabulario de salida.
- Restricción de la salida mediante reglas y selector de respuesta, con formato de salida controlado.
- Ejecución en navegador sobre CPU, sin servidor.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni visión o audio.
- No es compatible con la API `AutoModel` de Transformers; requiere el código propio del repositorio.

## Casos de uso
- Generación de cuestionarios escolares a partir de textos de ciencias o geografía en árabe: se introduce un párrafo informativo y el modelo devuelve preguntas de los tres formatos con su evidencia en el texto, lo que facilita la revisión por el profesor.
- Herramientas de autoestudio en el navegador: al ejecutarse en CPU y sin servidor, puede integrarse en una página web para que el alumno pegue un texto y practique al instante.
- Desarrollo de ítems para bancos de preguntas docentes: útil como generador de borradores que luego se filtran y editan, no como fuente final.
- Creación de material en árabe para entornos con poca conectividad, donde no se puede asumir acceso a modelos grandes alojados en la nube.
- Etiquetado auxiliar de pares pregunta-respuesta con spaCy: se genera la pregunta y el campo de respuesta, y el selector de span acota la evidencia en el texto original, lo que permite comprobar la trazabilidad.
- Experimentación académica: base pequeña y reproducible para estudiar mecanismos de copia y selección de spans en lenguas morfológicamente ricas.
- Despliegue dentro de un corrector de textos árabes de cara a alumnos: dado que exige un párrafo suficientemente informativo, funciona mejor en pasajes largos que en frases sueltas.

## Benchmarks y rendimiento
Resultados en prueba (recalculados el 25 de diciembre de 2026 desde los pesos publicados):

| Etapa | Partición | Ejemplos | Token F1 | ROUGE-L |
|---|---|---:|---:|---:|
| Antes del ajuste | Prueba completa | 7.149 | 26,66 % | 25,92 % |
| Después del ajuste | Prueba completa | 7.149 | 26,20 % | 25,48 % |
| Antes del ajuste | Preguntas del equipo | 60 | 12,02 % | 11,16 % |
| Después del ajuste | Preguntas del equipo | 60 | 19,74 % | 18,70 % |

Selector de respuesta (2.707 contextos):

| Métrica | Resultado |
|---|---:|
| Acierto top-1 | 19,65 % |
| Acierto top-5 | 39,42 % |

Comparación con la versión CPU anterior:

| Métrica | CPU | GPU |
|---|---:|---:|
| Token F1, prueba completa | 25,50 % | 26,20 % |
| Token F1, preguntas del equipo | 20,11 % | 19,74 % |
| ROUGE-L, preguntas del equipo | 17,96 % | 18,70 % |

El ajuste fino mejora la partición propia (12,02 % a 19,74 % de Token F1) a costa de un retroceso leve en la prueba completa. Las 60 de 60 muestras restringidas superan la comprobación estructural, que evalúa la forma de la pregunta, no su corrección. La comparación entre versiones es exploratoria y no cuenta con validación independiente tras la selección del modelo.

## Requisitos de hardware
- VRAM: inferior a 1 GB en inferencia; los pesos suman 2,12 M de parámetros en tres ficheros `.pt`.
- GPU recomendadas: no se requiere GPU; la versión original se entrenó en una Tesla T4 de Google Colab. En inferencia puede ejecutarse en CPU sin problemas.
- Cabe en cualquier GPU de consumo, incluso integradas, y funciona en navegador sobre el procesador del cliente.
- Opciones de despliegue: inferencia PyTorch local (`quiz_safaa.py`), aplicación web en Hugging Face Spaces; no hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no usa el formato de pesos estándar de Transformers.
- Latencia y throughput: no disponibles; no se han publicado mediciones sistemáticas.

## Comparativa con modelos similares
No disponible. En la información proporcionada no se incluye comparación con sistemas de generación de preguntas en árabe ni con modelos transformers de pequeño tamaño de la misma lengua. La única comparación existente en la model card es con la propia versión CPU previa del proyecto.

## Limitaciones y advertencias
- La formulación libre de las preguntas presenta debilidades ocasionales y el nivel de dificultad es aproximado.
- Requiere un párrafo rico en información; con textos muy cortos el sistema solicita un texto más completo en lugar de generar preguntas.
- Las preguntas deben revisarse antes de darlas a estudiantes.
- La licencia está pendiente de confirmación por las condiciones de uso de ARQGData; no se autoriza reutilización sin consultar al equipo. El uso comercial no está garantizado.
- Límites estrictos de longitud: 44 tokens de entrada alrededor de la respuesta y 22 tokens de salida; textos fuera de esa ventana se ignoran.
- Selector de respuesta con alto margen de error: top-1 del 19,65 % y top-5 del 39,42 %.
- Riesgo de duplicación parcial respecto al entrenamiento: alrededor del 1 % de las preguntas de prueba comparten fragmentos con párrafos de entrenamiento.
- No es compatible con la API `AutoModel` de Transformers, lo que limita la integración en pipelines estándar del ecosistema.
- Solo árabe; cualquier entrada en otra lengua queda fuera de su ámbito.

## Enlaces
- [Arabic-Quiz-Team/Arabic-Quiz-Generator-Model (Hugging Face)](https://huggingface.co/Arabic-Quiz-Team/Arabic-Quiz-Generator-Model)
- [Dataset Arabic-Quiz-Team/Arabic-Quiz-Generator-Dataset](https://huggingface.co/datasets/Arabic-Quiz-Team/Arabic-Quiz-Generator-Dataset)
- [Aplicación en Hugging Face Spaces](https://huggingface.co/spaces/Arabic-Quiz-Team/Arabic-Quiz-Generator)
- [Repositorio original de Safaa Yaseer](https://huggingface.co/SafaaYaseer/Arabic-Quiz-Generator-Model)
- [Perfil del equipo Arabic-Quiz-Team](https://huggingface.co/Arabic-Quiz-Team)
- [Arabic Keyboard](https://arabic-keyboard.org/)
- [Arabic — Wikipedia](https://en.wikipedia.org/wiki/Arabic)
- [Arabic Keyboard Online — Lexilogos](https://www.lexilogos.com/keyboard/arabic.htm)
