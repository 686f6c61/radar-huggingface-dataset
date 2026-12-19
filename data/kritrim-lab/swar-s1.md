# Kritrim-lab/swar-s1

## Resumen

Swar S 1 es un modelo de síntesis de voz (text-to-speech) en nepalí desarrollado por Kritrim-lab, presentado como el primer modelo de la familia Swar. Se trata de un sistema experimental entrenado desde cero en PyTorch, sin pesos preentrenados, que convierte texto en escritura devanagari en audio mono de 22.050 Hz. El modelo consta de dos componentes: un modelo acústico de 16,9 millones de parámetros y un vocoder de 13,5 millones de parámetros.

La arquitectura sigue un esquema encoder, alineamiento y duraciones, decodificador flow matching, espectrograma mel y vocoder Vocos. El entrenamiento se realizó sobre el conjunto de datos AI4Bharat Rasa en nepalí, con una voz femenina y aproximadamente 28,7 horas de audio (21,2 horas neutras y 7,5 horas en seis emociones). Su relevancia radica en ser una alternativa ligera y de código abierto para TTS en nepalí, un idioma con escasa cobertura en sistemas de voz comerciales, y en que puede ejecutarse en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder + alineamiento/duraciones + decodificador flow matching + vocoder Vocos |
| Parametros totales | 16,9 M (modelo acustico) + 13,5 M (vocoder) = 30,4 M en total |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | Nepalí (ne) |
| Licencia | CC BY 4.0 (pesos); MIT (codigo) |
| Formato de pesos | PyTorch (`.pt`): `swar_acoustic.pt` (68 MB) y `swar_vocoder.pt` (54 MB) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline de síntesis neuronal con decodificación por flow matching. El texto en devanagari pasa por un encoder, se calculan alineamientos y duraciones, y un decodificador de flow matching genera el espectrograma mel, que finalmente se convierte en audio mediante un vocoder Vocos. El modelo acústico se entrenó durante 295.000 pasos y el vocoder durante 220.000 pasos. Los archivos publicados son únicamente de inferencia ("speaking-only"): no incluyen estado del optimizador ni discriminadores, por lo que no permiten reanudar el entrenamiento.

El entrenamiento se realizó desde cero (sin pesos preentrenados) sobre el conjunto AI4Bharat Rasa, en nepalí, con una única voz femenina y aproximadamente 28,7 horas de audio: 21,2 horas neutras y 7,5 horas repartidas en seis emociones. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo TTS. La innovación principal es la combinación de flow matching con Vocos en un modelo muy compacto (30,4 M de parámetros en total) que funciona en CPU.

## Capacidades

- Síntesis de voz en nepalí a partir de texto en escritura devanagari.
- Siete estilos de habla: neutro (sin etiqueta) y seis emociones controladas mediante etiquetas `[angry]`, `[disgusted]`, `[fearful]`, `[happy]`, `[sad]` y `[surprised]`.
- Control de velocidad mediante el parámetro `--speed` (valores mayores que 1 aceleran la locución).
- Control de pasos del decodificador mediante `--steps` (por defecto 32; menos pasos implican mayor rapidez y menor calidad).
- Control de variación mediante `--temperature` (por defecto 1,0; valores menores producen una voz más plana y robótica).
- Lectura de dígitos como palabras en nepalí.
- Reproducción de líneas escritas en voz alta mediante el script `say.py` (Linux con PipeWire).
- No dispone de tool calling, capacidades de agente, visión ni audio de entrada.

## Casos de uso

- Audiolibros y narración en nepalí: el modelo puede generar locuciones de texto en devanagari con una voz femenina consistente, usando `--speed` para ajustar el ritmo de lectura y `--steps` para equilibrar calidad y tiempo de generación.
- Sistemas de accesibilidad para personas con discapacidad visual: al ejecutarse en CPU, puede integrarse en aplicaciones locales que lean en voz alta contenido en nepalí sin depender de servicios en la nube.
- Avisos y mensajes automatizados en nepalí: la ligereza del modelo (30,4 M de parámetros) permite generar mensajes de voz en dispositivos con recursos limitados para notificaciones o anuncios.
- Prototipado de asistentes de voz en nepalí: el soporte de seis etiquetas emocionales permite experimentar con respuestas con matices de tristeza, alegría o sorpresa en diálogos sintéticos.
- Investigación en TTS de bajos recursos: al estar entrenado desde cero con código PyTorch propio y licencia permisiva, sirve como base reproducible para estudiar flow matching y vocoders en idiomas con pocos datos.
- Generación de contenido educativo en nepalí: lectura de materiales didácticos con control de velocidad para adaptar la locución a distintos niveles de comprensión.
- Doblaje experimental y pruebas de sonido: útil para generar borradores de locución en nepalí antes de una grabación profesional, siempre que se informe de que el audio es sintético.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 30,4 M de parámetros en total y pesos de 68 MB y 54 MB, el modelo cabe holgadamente en memoria de cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU, por lo que cualquier GPU (incluidas RTX 4090, A100 o H100) sería sobrada.
- Cabe en GPU consumer: sí, con enorme margen, dado su tamaño (0,1 GB de repositorio).
- Opciones de despliegue: scripts propios del repositorio (`synth.py`, `say.py`) con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el parámetro `--steps` (por defecto 32) permite reducir el coste del decodificador a costa de calidad.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, los sistemas TTS comerciales multilingües suelen cubrir decenas de idiomas con modelos de cientos de millones de parámetros, mientras que Swar S 1 es un modelo específico de nepalí de 30,4 M de parámetros con licencia CC BY 4.0; no se dispone de datos de benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Palabras poco o nunca vistas en entrenamiento (por ejemplo, préstamos del inglés como "CLI") pueden pronunciarse mal; reescribirlas en devanagari según su sonido suele ayudar.
- Las preguntas muestran menos elevación de tono que la hablante real.
- Pueden aparecer momentos puntuales con volumen alto o timbre robótico.
- Las emociones son sutiles y no existe control de intensidad emocional.
- La entrada debe estar en devanagari; no se expanden abreviaturas, decimales ni símbolos, y se rechazan caracteres fuera de devanagari y puntuación básica.
- Los archivos publicados no incluyen estado del optimizador ni discriminadores, por lo que no se puede reanudar el entrenamiento.
- Es una voz sintética modelada sobre grabaciones de una persona real: no debe usarse para suplantar identidad, engañar sobre quién habla ni atribuir contenido a la hablante original; debe indicarse que el audio es sintético.
- Licencia de pesos CC BY 4.0 (permite uso comercial con atribución); el código es MIT. El conjunto de datos AI4Bharat Rasa también es CC BY 4.0.
- El modelo es experimental y de un solo idioma; no hay garantías de calidad en producción sin evaluación previa.

## Enlaces

- Hugging Face: https://huggingface.co/Kritrim-lab/swar-s1
- Repositorio de código: https://github.com/kritrim-lab/Swar-S1
- Conjunto de datos AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
