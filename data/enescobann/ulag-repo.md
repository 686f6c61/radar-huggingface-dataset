# enescobann/ulag-repo

## Resumen

`enescobann/ulag-repo` no es un modelo entrenado, sino un banco de modelos (model bank) empaquetado para que la biblioteca `ulag` —un asistente de voz turco full-duplex— pueda descargar todas sus dependencias en un solo paso mediante el comando `ulag kur`. El repositorio agrupa pesos de terceros publicados bajo licencias abiertas, sin que el autor haya entrenado ni modificado sustancialmente ninguno de ellos. Ocupa 2,89 GB en total y declara 4.326.350.848 parámetros en safetensors, cifra que corresponde al modelo de lenguaje incluido (Qwen3.5-4B) y no a un modelo único del repositorio.

El componente principal es `beyin/qwen35-4b-Q4_K_M.gguf`, una conversión a GGUF del modelo Qwen/Qwen3.5-4B de Qwen Team, cuantizada en Q4_K_M con llama.cpp b11972. Le acompañan `kulak/seda/`, un reconocedor de voz turco en streaming basado en un transducer Zipformer2 (configuración c32) con formateador de puntuación y mayúsculas, procedente de atasoglu/seda-v0.2; y `vad/silero_vad.onnx`, el detector de actividad de voz de Silero. Un `manifest.json` propio define la lista de ficheros, sus sumas de comprobación, los ajustes del gestor de turnos y el system prompt.

Su relevancia es práctica más que arquitectónica: ilustra el patrón de distribuir una pila de voz completa (VAD, ASR y LLM) como un paquete reproducible con verificación de integridad, en lugar de obligar al usuario a resolver a mano tres o cuatro dependencias con licencias distintas. Para desarrolladores que evalúan modelos, conviene tratarlo como un artefacto de empaquetado y no como un checkpoint sobre el que hacer fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio agregado: LLM transformer denso (Qwen3.5-4B) + ASR Zipformer2 transducer c32 (seda-v0.2) + VAD (Silero) |
| Parametros totales | 4.326.350.848 (safetensors declarados; corresponden al LLM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF) para el LLM; el ASR y el VAD se distribuyen sin cuantizar |
| Idiomas soportados | Turco (tr) |
| Licencia | Mixta ("other"/mixed): Apache-2.0 (Qwen3.5-4B y manifest), CC BY-SA 4.0 (seda-v0.2), MIT (Silero VAD) |
| Formato de pesos | GGUF (LLM), ONNX (VAD), ficheros del modelo ASR en formato nativo de sherpa-onnx |
| Tamano del repositorio | 2,9 GB (2,89 GB segun la model card) |
| Pipeline declarado | No disponible |
| Descargas / likes | 50 / 0 |

## Arquitectura y entrenamiento

El repositorio no entrena nada: es un contenedor de artefactos de inferencia. El LLM es Qwen3.5-4B, un transformer denso de 4B parámetros convertido a GGUF con llama.cpp b11972 y cuantizado a Q4_K_M; la model card afirma explícitamente que los pesos no se modificaron de otro modo. El ASR es un transducer Zipformer2 en configuración c32 de atasoglu/seda-v0.2, pensado para reconocimiento de turco en streaming, y se acompaña de un formateador de puntuación y mayúsculas. El VAD es el modelo ONNX de Silero, empleado para segmentar el audio de entrada y gestionar los turnos de la conversación.

La innovación está en la orquestación, no en el aprendizaje: el `manifest.json` define la lista de ficheros con sumas de comprobación, los parámetros del gestor de turnos y el system prompt, de forma que `ulag kur` descarga el paquete completo (~2,9 GB, con confirmación previa) y verifica su integridad. La síntesis de voz (Piper `tr_TR-dfki-medium`) queda fuera del repositorio deliberadamente, porque su licencia CC BY-NC-SA 4.0 es de uso no comercial, y se descarga en tiempo de instalación desde rhasspy/piper-voices. No se documentan en la información disponible datos de entrenamiento, número de tokens, composición del corpus ni etapas de RLHF o DPO para ninguno de los componentes.

## Capacidades

- Conversación de voz full-duplex en turco: el sistema encadena VAD, ASR y LLM para mantener un diálogo hablado por turnos.
- Reconocimiento de voz en streaming de turco con el transducer Zipformer2, con puntuación y capitalización automáticas de la salida.
- Detección de actividad de voz para cortar el audio en segmentos y gestionar interrupciones y turnos.
- Generación de texto y razonamiento conversacional heredados de Qwen3.5-4B, limitados a la escala de 4B parámetros.
- Instalación reproducible con verificación de sumas de comprobación mediante `ulag kur` y modo manual con `huggingface-cli download`.
- Soporte de tool calling, agentes, visión, audio nativo del LLM o modo thinking: no disponible en la información proporcionada para este paquete.
- Capacidades multilingües: no disponibles; el paquete está declarado únicamente para turco.

## Casos de uso

- Asistente de voz local en turco: desplegar un pipeline completo de VAD, ASR y LLM en una sola máquina con `pip install "ulag[cuda]" ulag-piper` y `ulag kur`, útil para prototipos de interfaz hablada sin depender de APIs externas.
- Evaluación de pilas de voz: usar el paquete como referencia reproducible para medir latencia extremo a extremo y calidad de transcripción, aprovechando que las sumas de comprobación garantizan que todos los evaluadores ejecutan exactamente los mismos ficheros.
- Transcripción de audio turco con formato: emplear únicamente `kulak/seda/` para convertir grabaciones en texto con puntuación y mayúsculas, por ejemplo en la generación de actas o subtítulos.
- Segmentación previa de audio: reutilizar `vad/silero_vad.onnx` en cualquier pipeline propio que necesite recortar silencios antes de enviar audio a un ASR, dado que es un componente independiente bajo licencia MIT.
- Base para un asistente de atención al cliente en turco: sustituir el LLM por un modelo mayor manteniendo el ASR y el VAD del paquete, ya que el manifest separa claramente cerebro, oído y detección de voz.
- Docencia y demostraciones de sistemas conversacionales: el tamaño de 2,9 GB y la instalación en un comando facilitan reproducir una arquitectura de voz completa en aulas o talleres sin preparar manualmente cada dependencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el LLM: el fichero Q4_K_M de un modelo de 4B parámetros ronda los 2,5-3 GB de pesos; con overhead de contexto en llama.cpp, un presupuesto de 4-6 GB de VRAM es realista, aunque no se documenta en la información proporcionada.
- El ASR Zipformer2 y el VAD de Silero son ligeros y pueden ejecutarse en CPU; el paquete ofrece extra `ulag[cuda]` para aceleración por GPU.
- GPU de consumo: el LLM cuantizado cabe previsiblemente en tarjetas de 8 GB o más (RTX 3060, 4060, 4070); no hay cifras oficiales de latencia ni throughput.
- GPU de datacenter (A100, H100) innecesarias para este paquete por su escala; resultarían sobredimensionadas salvo para servir muchas sesiones concurrentes.
- Opciones de despliegue: llama.cpp (formato nativo del GGUF), sherpa-onnx para el ASR y el VAD, y la propia biblioteca `ulag` como orquestador. vLLM, TGI u Ollama no están documentados para este paquete.
- Almacenamiento: 2,9 GB para el paquete, más la voz Piper si se instala `ulag-piper`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| enescobann/ulag-repo (este) | 4,3B (LLM) | No disponible | Turco | Mixta (Apache-2.0, CC BY-SA 4.0, MIT) | Paquete de voz completo (VAD + ASR + LLM) |
| Qwen/Qwen3.5-4B | 4B | No disponible | Multilingue | Apache-2.0 | LLM denso de proposito general |
| atasoglu/seda-v0.2 | No disponible | No disponible | Turco | CC BY-SA 4.0 | ASR en streaming para turco |
| snakers4/silero-vad | No disponible | No aplica | Independiente del idioma | MIT | Detector de actividad de voz |

La comparación directa no es homogénea: este repositorio agrega tres modelos de categorías distintas, por lo que solo es comparable con Qwen3.5-4B en el componente de lenguaje y con seda-v0.2 en el de reconocimiento de voz.

## Limitaciones y advertencias

- No es un modelo entrenado: no debe citarse como un checkpoint propio ni usarse como base para fine-tuning; los pesos son de terceros.
- Licencia mixta: cada fichero conserva su licencia. El ASR está bajo CC BY-SA 4.0, lo que obliga a compartir bajo la misma licencia cualquier modelo derivado; el LLM es Apache-2.0 y el VAD MIT. La licencia del repositorio ("other"/mixed) no unifica las condiciones.
- La voz Piper incluida en el ecosistema `ulag` es CC BY-NC-SA 4.0, es decir, no comercial, y por eso se descarga aparte; conviene revisarla antes de cualquier despliegue comercial.
- Idioma limitado al turco: el ASR y el VAD están orientados a turco, y el paquete no declara soporte de otras lenguas.
- El LLM de 4B puede producir errores de contenido a esa escala, tal como advierte la propia model card; el ASR puede fallar en palabras cortas y poco frecuentes.
- Riesgo de alucinación inherente al componente de lenguaje, sin que se documenten mecanismos de mitigación específicos en el paquete.
- Sin datos publicados de benchmarks, latencia ni throughput: cualquier cifra de rendimiento debe medirse en el entorno objetivo.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/enescobann/ulag-repo
- Biblioteca `ulag` en PyPI: https://pypi.org/project/ulag/
- Modelo base del LLM: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo ASR de origen: https://huggingface.co/atasoglu/seda-v0.2
- Silero VAD (repositorio): https://github.com/snakers4/silero-vad
- Voces Piper: https://huggingface.co/rhasspy/piper-voices
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
