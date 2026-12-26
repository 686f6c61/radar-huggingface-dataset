# AmnaTalat77/Voice-to-Story-Generator

## Resumen

Voice-to-Story-Generator es una aplicación en Python, publicada en Hugging Face por el usuario AmnaTalat77 bajo el identificador `AmnaTalat77/Voice-to-Story-Generator`, que convierte una idea dictada o subida en audio en una historia escrita en inglés. No es un modelo entrenado desde cero, sino una tubería de dos etapas que combina reconocimiento automático del habla mediante `openai/whisper-base` y generación de texto mediante `Qwen/Qwen3-0.6B`, con una interfaz web servida localmente en el puerto 7860 (compatible con Gradio).

La relevancia del espacio es limitada desde el punto de vista de la investigación: se trata de un proyecto personal con 0 descargas y 0 likes en el momento de la consulta, sin model card técnica ni licencia declarada. Su interés es práctico, como ejemplo mínimo de integración de ASR y un LLM pequeño (0,6 mil millones de parámetros en el caso de Qwen3-0.6B) en una aplicación local que funciona en CPU, aunque con mayor latencia.

El flujo de uso es: grabar o subir audio (o escribir una idea), revisar la transcripción, elegir género, audiencia, longitud y nivel de creatividad, y generar la historia, que puede copiarse o descargarse. La aplicación está declarada explícitamente como solo en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Aplicación Python (interfaz Gradio en el puerto 7860) que orquesta dos modelos: ASR `openai/whisper-base` y LLM `Qwen/Qwen3-0.6B` |
| Parámetros totales | No disponible para el conjunto; el componente de generación Qwen3-0.6B tiene 0,6 mil millones de parámetros. Whisper-base: no disponible en la información |
| Parámetros activos | No aplica (no se describe un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés únicamente (otros idiomas no soportados, según la model card) |
| Licencia | No disponible |
| Formato de pesos | No disponible (los pesos se descargan de Hugging Face en el primer arranque) |

## Arquitectura y entrenamiento

El espacio no entrena modelos propios: es una aplicación que encadena dos componentes preentrenados. La etapa de reconocimiento del habla utiliza `openai/whisper-base`, un modelo encoder-decoder de Whisper para transcripción de audio. La etapa de generación utiliza `Qwen/Qwen3-0.6B`, un LLM de 0,6 mil millones de parámetros de la familia Qwen3, invocado con parámetros de control expuestos en la interfaz: género, audiencia, longitud y creatividad.

En la model card no se aportan detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo ajuste fino, RLHF o DPO sobre los modelos base. Tampoco se describe ninguna innovación técnica propia más allá de la orquestación de la tubería y de la dependencia de FFmpeg para decodificar formatos de audio como M4A. Los requisitos declarados son Python 3.10 a 3.12, aproximadamente 5 GB de espacio libre en disco, 8 GB de RAM, conexión a internet para la instalación y el primer arranque, y FFmpeg para subidas en formatos que no sean WAV.

## Capacidades

- Reconocimiento de voz en inglés a partir de micrófono o de archivo de audio subido, con soporte de formatos que requieren FFmpeg (por ejemplo, M4A) y de WAV sin dependencias adicionales.
- Aceptación de ideas escritas manualmente como alternativa al audio, además de ejemplos predefinidos seleccionables.
- Edición y revisión de la transcripción antes de la generación de la historia.
- Generación de texto en inglés controlada por género narrativo, audiencia, longitud y nivel de creatividad.
- Exportación del resultado: copiar o descargar la historia generada.
- Interfaz web local con controles nativos del navegador; se recomienda que el navegador esté en inglés porque los controles integrados, como el cuadro de subida, siguen el idioma del navegador.
- Sin soporte declarado de tool calling, function calling, razonamiento multi-step, visión, audio generativo ni agentes.

## Casos de uso

- Prototipado rápido de aplicaciones de dictado creativo: un desarrollador puede usar la tubería como punto de partida para convertir ideas habladas en borradores narrativos, revisando la transcripción antes de generar el texto.
- Generación de cuentos para talleres educativos en inglés: estudiantes dictan una idea y obtienen una historia con longitud y audiencia ajustables, lo que permite adaptar la salida a niveles de lectura concretos.
- Banco de pruebas de integración ASR más LLM: sirve para medir en local la latencia conjunta de Whisper-base y Qwen3-0.6B con 8 GB de RAM y sin GPU obligatoria.
- Escritura de borradores de guiones o relatos cortos en inglés a partir de notas de voz: el control de creatividad permite generar variantes de una misma idea y quedarse con la más útil.
- Creación de historias para juegos de mesa o actividades de narración oral: el usuario dicta el concepto y el sistema produce el texto exportable que después puede imprimirse o compartirse.
- Pruebas de escritorio en entornos sin GPU: al indicarse que un equipo sin GPU funciona aunque más lento, el espacio es adecuado para validar el flujo completo en portátiles con CPU antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- RAM: 8 GB declarados como necesario.
- Disco: aproximadamente 5 GB libres, necesarios principalmente para las dependencias y los pesos descargados en el primer arranque.
- GPU: no se especifica ninguna GPU recomendada. La model card indica que un equipo sin GPU funciona, pero que la generación es más lenta.
- Opciones de despliegue: ejecución local con `python app.py` tras crear un entorno virtual e instalar `requirements.txt`; la interfaz queda accesible en `http://127.0.0.1:7860`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la única referencia cuantitativa es que sin GPU el proceso es más lento.
- Dependencias del sistema: FFmpeg para formatos de audio distintos de WAV (por ejemplo, M4A).
- Conectividad: internet necesaria para la instalación y para el primer arranque, que descarga los modelos.

## Comparativa con modelos similares

No se dispone de benchmarks ni de especificaciones detalladas en la información proporcionada, por lo que la comparativa cuantitativa con alternativas de la misma categoría no está disponible. Como referencia estructural, el espacio se apoya en `openai/whisper-base` para ASR y en `Qwen/Qwen3-0.6B` para generación; cualquier alternativa de tubería voz-a-texto usaría modelos de las mismas familias o similares, pero no hay datos comparativos verificables en la documentación del espacio.

| Aspecto | Voice-to-Story-Generator | Alternativas de tubería voz-a-texto |
|---|---|---|
| Componentes | Whisper-base + Qwen3-0.6B | No disponible |
| Tamaño del LLM | 0,6 mil millones de parámetros | No disponible |
| Contexto | No disponible | No disponible |
| Licencia | No disponible | No disponible |
| Benchmarks | No disponibles | No disponibles |

## Limitaciones y advertencias

- Solo admite inglés: la model card advierte explícitamente de que otros idiomas no están soportados, tanto en la voz como en el texto escrito.
- Los controles integrados de la interfaz, como el cuadro de subida, siguen el idioma del navegador; si no está en inglés puede haber textos no traducidos o comportamientos confusos.
- Licencia no declarada: sin licencia explícita, no está claro el régimen de uso comercial del espacio en sí, ni se detalla la licencia de los modelos subyacentes (`openai/whisper-base` y `Qwen/Qwen3-0.6B`), por lo que hay que consultar sus respectivas páginas antes de usarlos en producción.
- Riesgo de alucinación en la generación: las historias las produce un LLM pequeño de 0,6 mil millones de parámetros, lo que implica menor coherencia narrativa y mayor probabilidad de divagaciones o inconsistencias que con modelos de mayor tamaño.
- Riesgo de error en la transcripción: la etapa ASR usa Whisper-base, la variante más pequeña de la familia; en audio con ruido, acentos marcados o vocabulario específico es esperable una tasa de error mayor que con variantes más grandes.
- Sin benchmarks, evaluaciones ni métricas publicadas: no hay evidencia cuantitativa de calidad de transcripción ni de calidad narrativa.
- Revisión manual necesaria: el flujo exige comprobar la transcripción antes de generar, lo que indica que los errores de ASR no se corrigen automáticamente.
- Dependencia de FFmpeg para formatos como M4A; sin él, solo se pueden subir archivos WAV.
- Proyecto personal sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin mantenimiento ni versionado documentado.
- Rendimiento sin GPU: funciona, pero la generación es más lenta, lo que puede afectar a la experiencia interactiva.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmnaTalat77/Voice-to-Story-Generator
- Modelo de reconocimiento del habla: https://huggingface.co/openai/whisper-base
- Modelo de generación de texto: https://huggingface.co/Qwen/Qwen3-0.6B
