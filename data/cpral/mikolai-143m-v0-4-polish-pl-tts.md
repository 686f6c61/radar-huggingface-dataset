# cpral/MikolAI-143M-v0.4-Polish-PL-TTS

## Resumen

MikołAI 143M v0.4 es un modelo de síntesis de voz (text-to-speech) en polaco desarrollado por el usuario cpral. Con 143.078.869 parámetros, es un modelo compacto entrenado desde cero para leer texto polaco en bruto con una única voz masculina sintética. Emplea una arquitectura de flow matching denominada BlueTTS / Supertonic, que combina un codificador de texto basado en ConvNeXt y atención, un campo vectorial con cross-attention y un decodificador de códec que produce audio a 48 kHz.

El modelo se entrenó sobre voz generada por el modelo VoxCPM2, es decir, sobre datos sintéticos derivados de tres conjuntos de datos publicados por RockTheBoat. Esto lo convierte en un caso interesante de destilación de TTS mediante datos sintéticos, con un tamaño de repositorio de solo 0,6 GB y pesos en safetensors de 572,4 MB. La generación está limitada a clips de aproximadamente 25 segundos, por lo que la biblioteca de inferencia recomendada se encarga de dividir y unir fragmentos de texto largo.

Su relevancia radica en que ofrece una alternativa ligera y de código abierto (licencia OpenMDW-1.1) para TTS en polaco, un idioma con menos recursos que el inglés. No obstante, se trata de un modelo de autor individual, sin benchmarks publicados y con cero descargas en el momento de redactar esta ficha, lo que limita su validación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BlueTTS / Supertonic (flow matching con encoder ConvNeXt + atención y decoder de códec) |
| Parametros totales | 143.078.869 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generación limitada a clips de ~25 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en la model card) |
| Formato de pesos | safetensors (model.safetensors, 572,4 MB) |

## Arquitectura y entrenamiento

La arquitectura se desglosa en cuatro componentes según la model card: un codificador de texto de 7,2 M de parámetros que procesa letras en bruto mediante 6 bloques ConvNeXt y 4 capas de atención; un campo vectorial de 64,0 M de parámetros con 4 bloques ConvNeXt de dilataciones 1/4/16/48, condicionamiento por tiempo de flujo y estilo, y cross-attention al texto con RoPE; un predictor de longitud de 0,35 M que estima la duración de la emisión a partir del texto y el estilo de voz; y un decodificador de códec de 71,5 M que transforma latentes de 24 dimensiones a 93,75 fotogramas/s mediante 8 capas de atención en un prenet y un decodificador ConvNeXt. El audio resultante es de 48 kHz.

El entrenamiento se realizó desde cero sobre voz generada por VoxCPM2, usando tres conjuntos de datos de RockTheBoat (partia1, partia2 y liczby-slownie). No se especifican el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. La innovación principal es el uso de flow matching con condicionamiento de estilo y un predictor de longitud, junto con la generación de audio a 48 kHz desde un modelo de solo 143 M de parámetros.

## Capacidades

- Síntesis de voz en polaco a partir de texto en bruto, con una única voz masculina sintética.
- Salida de audio a 48 kHz, exportable en Opus 64 kbit/s, WAV o FLAC.
- Control de la fidelidad mediante CFG (classifier-free guidance) y del número de pasos de muestreo (por ejemplo, 8 pasos para mayor velocidad).
- Predicción automática de la duración de la emisión a partir del texto y el estilo.
- Lectura de textos largos mediante división y unión de fragmentos, con el texto previo como contexto.
- No soporta tool calling, function calling, agentes, visión, audio de entrada ni razonamiento multi-paso.
- Capacidad multilingüe limitada al polaco.

## Casos de uso

- Audiolibros y lectura de ficción: el modelo puede narrar textos largos (se han probado fragmentos de 21.309 a 55.743 caracteres) gracias a la división automática y al contexto del fragmento previo, con una voz consistente.
- Atención al cliente telefónica: permite generar mensajes de voz pregrabados en polaco para confirmaciones de citas o avisos, como el ejemplo de la model card sobre una cita de peluquería.
- Accesibilidad para personas con discapacidad visual: convierte texto polaco en audio a 48 kHz para lectores de pantalla y aplicaciones de asistencia.
- Locución para vídeos y pódcast: genera narraciones en polaco con control de CFG y pasos para ajustar calidad y latencia.
- Sistemas de megafonía y avisos automáticos: produce anuncios de voz en comercios, transporte o edificios públicos con un modelo ligero que cabe en hardware modesto.
- Pruebas de integración en pipelines de TTS: sirve como modelo de referencia para evaluar la biblioteca mikolai y comparar arquitecturas de flow matching en un idioma de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 143 M de parámetros y pesos de 572,4 MB, la inferencia en fp32 requiere aproximadamente 0,6 GB de pesos más memoria para activaciones.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en modelos como GTX 1650, RTX 3050 o superiores, aunque no se confirma en la model card.
- Opciones de despliegue: biblioteca mikolai (recomendada por el autor, versión v0.3.0), con soporte de CLI y API Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card menciona que 8 pasos producen un resultado "más rápido pero algo peor", sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MikołAI 143M v0.4 | 143 M | no disponible (clips ~25 s) | pl | OpenMDW-1.1 | Hugging Face |
| VoxCPM2 | no disponible | no disponible | no disponible | no disponible | usado como generador de datos |
| MikołAI 109M v0.1 (Preview) | 109 M | no disponible | pl | no disponible | Hugging Face (referenciado) |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse sobre una única voz sintética, la diversidad de hablantes es nula.
- Riesgo de alucinación: no aplica en el sentido de texto, pero el modelo puede producir pronunciaciones incorrectas en palabras fuera de dominio o en números, aunque existe un dataset específico de números leídos.
- Limitaciones de contexto: la generación está limitada a clips de aproximadamente 25 segundos, lo que obliga a dividir y unir fragmentos para textos largos.
- Limitaciones de idioma: solo polaco; no se ha validado para otros idiomas.
- Restricciones de licencia: OpenMDW-1.1, etiquetada como "other" en la model card; es necesario revisar el archivo LICENSE para confirmar las condiciones de uso comercial.
- Caveat para producción: cero descargas y cero likes en el momento de la ficha, sin benchmarks publicados ni validación externa; el repositorio de entrenamiento se describe como desordenado.
- Dependencia de una biblioteca concreta (mikolai) para la inferencia recomendada.

## Enlaces

- Hugging Face: https://huggingface.co/cpral/MikolAI-143M-v0.4-Polish-PL-TTS
- Biblioteca de inferencia: https://github.com/adamo1139/mikolai
- Repositorio de entrenamiento y experimentos: https://github.com/adamo1139/syntezujemy_polska_mowe
- Dataset partia1: https://huggingface.co/datasets/RockTheBoat/VoxCPM2-pol-one-voice-partia1-czyste
- Dataset partia2: https://huggingface.co/datasets/RockTheBoat/VoxCPM2-pol-one-voice-partia2-czyste
- Dataset números: https://huggingface.co/datasets/RockTheBoat/VoxCPM2-pol-one-voice-liczby-slownie-czyste2
- Texto de ejemplo "Moje sny": https://www.wattpad.com/story/184317072
- Texto de ejemplo "Moja Wspaniała Przygoda Pokemon": https://www.wattpad.com/story/146673104
- Texto de ejemplo "The Ghost": https://www.wattpad.com/story/90155243
