# keyvox/speak-voices

## Resumen

KeyVox Speak Voices es un repositorio de voces (voice prompts) para KeyVox Speak, la función de síntesis de voz (text-to-speech) que se ejecuta en el propio dispositivo dentro de la aplicación KeyVox. No se trata de un modelo de lenguaje ni de un modelo TTS completo, sino de un conjunto de ficheros de acondicionamiento de voz que condicionan el modelo Pocket TTS de Kyutai sobre un hablante concreto. Cada voz se publica junto a la grabación de origen exacta que se codificó para generarla, lo que permite reproducir el fichero byte a byte.

El repositorio lo mantiene keyvox y se apoya en la conversión Core ML de Pocket TTS realizada por FluidInference (modelo base `FluidInference/pocket-tts-coreml`, revisión `b51c4854305532b182026259092cc53e4b600f49`). En el momento de la consulta incluye una única voz, Keaton, con un prompt de 105 frames (8,4 s de audio a 24 kHz) y 430.080 bytes. El tamaño del repositorio es de 0,0 GB.

Su relevancia es práctica: ofrece un formato de voice prompt documentado y reproducible (floats de 32 bits little-endian, sin cabecera, forma `[frames, 1024]`) que cualquier desarrollador puede regenerar a partir de una grabación de referencia, y una licencia permisiva CC BY 4.0 que facilita la integración en aplicaciones. La información disponible no incluye parámetros del modelo subyacente, contexto ni datos de entrenamiento, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Voice prompt para Pocket TTS (modelo TTS de Kyutai); codificador Mimi (`mimi_encoder.mlmodelc`) en la conversión Core ML de FluidInference |
| Parametros totales | no disponible (el repositorio contiene ficheros de voz, no pesos de un modelo completo) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible; el prompt de voz admite como máximo 250 frames (20 s a 80 ms por frame) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.bin` con floats de 32 bits little-endian sin cabecera, forma `[frames, 1024]`, un frame por cada 80 ms de audio a 24 kHz; grabaciones de origen en WAV mono a 24 kHz y 32 bits float |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio: publica voice prompts, es decir, la representación codificada de una grabación corta de referencia que condiciona al modelo Pocket TTS sobre la voz de un hablante. El proceso de codificación utiliza `mimi_encoder.mlmodelc`, procedente de la conversión Core ML de Pocket TTS de FluidInference, ejecutándose en CPU. La entrada es la señal de audio con forma `[1, 1, samples]` y la salida es `conditioning`, con forma `[1, frames, 1024]`, que se serializa en orden row-major como floats little-endian de 32 bits.

El procedimiento de reproducción está documentado de forma explícita: se rellena la grabación con silencio hasta un número entero de frames de 80 ms (1.920 muestras cada uno), se ejecuta el codificador Mimi y se escribe la salida. La model card afirma que el resultado coincide byte a byte con el prompt publicado. Las grabaciones de origen son audio mono a 24 kHz en WAV de 32 bits float, normalizadas a −19 LUFS, con el silencio inicial recortado y terminando en una pausa corta. No se dispone de información sobre el entrenamiento de Pocket TTS ni sobre el dataset utilizado.

## Capacidades

- Condicionamiento de voz para síntesis de voz: cada fichero permite que Pocket TTS genere habla con la identidad vocal de la grabación de referencia.
- Reproducibilidad verificable: el prompt puede regenerarse a partir de la grabación de origen y compararse por SHA-256.
- Formato abierto y documentado: floats de 32 bits little-endian sin cabecera, con forma `[frames, 1024]` y límite de 250 frames.
- Integración en aplicaciones: pensado para descarga fijada a un commit concreto y verificación de integridad.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües declaradas; su alcance es exclusivamente TTS sobre el modelo base.

## Casos de uso

- Síntesis de voz en el dispositivo: una aplicación integra KeyVox Speak y carga el prompt de Keaton para generar habla con esa voz sin depender de servicios en la nube, gracias a que el modelo subyacente se ejecuta localmente.
- Lectura por voz de contenido en apps móviles o de escritorio: el prompt condiciona Pocket TTS para narrar textos con una voz consistente entre sesiones, ya que la identidad vocal queda fijada en el fichero.
- Audiolibros y contenido narrado de corta duración: la voz Keaton puede emplearse para locuciones reproducibles, verificando el fichero por SHA-256 antes de su uso.
- Accesibilidad: lectura en voz alta de interfaces y documentos para usuarios con dificultades visuales, aprovechando la ejecución on-device y la licencia permisiva.
- Creación de nuevas voces a partir de grabaciones propias: siguiendo el procedimiento documentado (padding a frames de 80 ms, codificación con Mimi), un desarrollador puede generar sus propios prompts compatibles con la misma revisión del modelo.
- Distribución controlada de voces en pipelines de build: la práctica recomendada de fijar la descarga a un commit concreto permite que una app instalada no cambie de voz bajo sus pies.
- Pruebas de regresión de TTS: al ser el prompt determinista y reproducible byte a byte, sirve como fixture para validar que una actualización del runtime no altera la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base; los voice prompts son ficheros de 430.080 bytes (voz Keaton) y no requieren VRAM por sí mismos.
- GPU recomendadas: no disponible. La codificación de prompts se ejecuta en CPU con `mimi_encoder.mlmodelc`.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime de Pocket TTS de Kyutai y la conversión Core ML de FluidInference (`pocket-tts-coreml`); la model card no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con otros repositorios de voice prompts o modelos TTS comparables en parámetros, contexto y rendimiento. Los datos de la model card no incluyen métricas que permitan una comparación rigurosa.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keyvox/speak-voices | Voice prompts para Pocket TTS | no disponible | no disponible (máx. 250 frames por prompt) | CC BY 4.0 | Hugging Face |
| FluidInference/pocket-tts-coreml | Conversión Core ML de Pocket TTS (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| kyutai/pocket-tts | Modelo TTS de Kyutai | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autónomo: los voice prompts solo funcionan con el modelo y la revisión para los que fueron codificados (`b51c4854305532b182026259092cc53e4b600f49`); usarlos con otra revisión puede producir resultados incorrectos.
- Alcance limitado: el repositorio contiene una única voz (Keaton); no hay catálogo amplio ni idiomas declarados.
- Sin datos de rendimiento: no hay benchmarks, métricas de naturalidad ni evaluaciones de calidad publicadas.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución a KeyVox (por ejemplo, "Keaton voice by KeyVox, licensed under CC BY 4.0").
- Integridad: se recomienda fijar la descarga a un commit y verificar el SHA-256 de cada fichero; la model card advierte de que un fichero podría cambiar si no se fija la revisión.
- Sesgos y alucinaciones: no hay información sobre sesgos de la voz ni sobre riesgos de alucinación; al tratarse de TTS, el riesgo relevante es de pronunciación y prosodia, no evaluado en la información disponible.
- Dependencia de la plataforma: la codificación de prompts se documenta con Core ML, lo que puede condicionar el flujo de trabajo fuera del ecosistema Apple.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keyvox/speak-voices
- Modelo base (conversión Core ML de Pocket TTS): https://huggingface.co/FluidInference/pocket-tts-coreml
- Pocket TTS de Kyutai: https://huggingface.co/kyutai/pocket-tts
- KeyVox Speak: https://keyvox.app/speak
- Repositorio de KeyVox en GitHub: https://github.com/macmixing/keyvox
