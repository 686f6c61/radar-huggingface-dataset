# mouthfool/wav2vec2-large-lv60-greek-phone

## Resumen

`mouthfool/wav2vec2-large-lv60-greek-phone` es un modelo de reconocimiento de fonemas (phone recognition) para griego moderno, desarrollado por el usuario mouthfool. Se trata de un fine-tuning de `facebook/wav2vec2-lv-60-espeak-cv-ft`, un modelo wav2vec2-large preentrenado con representaciones fonéticas basadas en IPA (espeak). El modelo se utiliza en el juego de pronunciación Mouthful para identificar qué sonidos produce el jugador.

El modelo emplea la misma taxonomía de tokens IPA que su modelo base, lo que facilita la integración con pipelines de reconocimiento fonético existentes. Con 315,8 millones de parámetros y un tamaño de repositorio de 1,3 GB, está diseñado para tareas de reconocimiento de fonemas en griego moderno, no para transcripción de texto completo ni para generación de lenguaje.

Su relevancia radica en que ofrece un recurso abierto (Apache-2.0) para reconocimiento fonético en griego, un idioma con relativamente pocos modelos especializados disponibles en el ecosistema open source. El fine-tuning se realizó exclusivamente con datos de licencia abierta (FLEURS y Common Voice), lo que simplifica su uso comercial y su redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder sobre representaciones convolucionales de audio) |
| Parametros totales | 315.840.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada dependiente de la arquitectura wav2vec2, no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego moderno (código `el`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2-large, un encoder transformer que procesa representaciones de audio extraídas mediante una pila convolucional. El modelo base, `facebook/wav2vec2-lv-60-espeak-cv-ft`, fue preentrenado con Libri-Light y ajustado con Common Voice (CC0), utilizando una cabeza de clasificación de tokens fonéticos en IPA generados con espeak. El fine-tuning de mouthfool conserva exactamente el mismo vocabulario de tokens IPA que el modelo base.

El ajuste fino se realizó con aproximadamente 12 horas de audio de licencia abierta: FLEURS griego (CC BY 4.0, de Google) y Common Voice griego (CC0, de Mozilla). El autor indica explícitamente que no se utilizó ningún corpus privado ni de solo investigación. El error de fonemas (phone error rate) en clips de FLEURS en validación es del 10,97 %. No se especifica en la model card si se aplicaron técnicas de aumentación de datos, regularización o ajuste de hiperparámetros concretos.

## Capacidades

- Reconocimiento de fonemas en griego moderno con salida en tokens IPA (mismo vocabulario que el modelo base).
- Procesamiento de audio de voz en bruto para identificar la secuencia de sonidos pronunciados.
- Integración en aplicaciones de evaluación de pronunciación y juegos de fonética.
- No es un modelo de generación de texto ni de transcripción ortográfica: su salida son tokens fonéticos, no palabras escritas.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio de entrada.
- Capacidad multilingüe limitada al griego moderno (`el`); no se documentan otros idiomas.

## Casos de uso

- Evaluación de pronunciación en aplicaciones de aprendizaje de griego: el modelo convierte el audio del estudiante en una secuencia de fonemas IPA que puede compararse con la pronunciación de referencia para detectar errores concretos (vocales, consonantes, diptongos).
- Juegos de fonética y gamificación (como Mouthful): identificación en tiempo real de los sonidos emitidos por el jugador para validar si ha pronunciado el fonema objetivo.
- Investigación en fonética computacional del griego: generación de alineamientos fonéticos y análisis de variación dialectal o de habla no nativa a partir de corpus de audio.
- Herramientas de accesibilidad para logopedas: apoyo en el análisis de producción de sonidos en pacientes, comparando la salida del modelo con el inventario fonético esperado.
- Etiquetado automático de corpus de audio griego a nivel fonético: preanotación de grabaciones para construir datasets de fonética con menor esfuerzo manual.
- Sistemas de búsqueda por similitud fonética: indexación de clips de audio griego por su representación fonética para recuperar pronunciaciones parecidas.
- Validación de pipelines de TTS en griego: comparar los fonemas sintetizados por un sistema de texto-a-voz con los fonemas esperados para detectar errores de síntesis.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Phone error rate (held-out) | 10,97 % | FLEURS griego (clips) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos o métricas por fonema) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB de pesos más overhead de activaciones; en fp16/bf16 se reduce a unos 0,65 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16; modelos como RTX 3060, RTX 4090, A100 o H100 son suficientes y sobrados.
- Cabe en GPU de consumo: sí, en GPUs consumer con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) en fp16.
- Opciones de despliegue: `transformers` (PyTorch) con la clase `Wav2Vec2ForCTC` o similar; exportación a ONNX; integración en servidores de inferencia con soporte de audio. No se documenta soporte específico en vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. Al tratarse de un modelo de 315 M de parámetros, la inferencia por clip de audio de pocos segundos es del orden de decenas de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthfool/wav2vec2-large-lv60-greek-phone | 315,8 M | audio (wav2vec2) | PER 10,97 % en FLEURS griego | Apache-2.0 | Hugging Face |
| facebook/wav2vec2-lv-60-espeak-cv-ft (modelo base) | ~315 M | audio (wav2vec2) | no disponible en la informacion | Apache-2.0 | Hugging Face |
| Otros modelos de phone recognition para griego | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables específicos de reconocimiento fonético en griego en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con FLEURS y Common Voice, puede heredar los sesgos de acento, género y calidad de grabación de esos corpus.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir secuencias de fonemas incorrectas en audio ruidoso, con acentos no representados o en condiciones de grabación adversas.
- Limitaciones de contexto o idioma: entrenado únicamente para griego moderno; no se garantiza su funcionamiento en griego antiguo, dialectos poco representados ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial y redistribución, pero obliga a mantener el aviso de licencia y las atribuciones del autor y del modelo base. El autor pide conservar los créditos de FLEURS (CC BY 4.0) y Common Voice (CC0) al redistribuir.
- Caveats para producción: el modelo tiene solo 17 descargas y 0 likes en el momento de la ficha, lo que indica un uso muy limitado y poca validación comunitaria. El PER del 10,97 % en FLEURS es una métrica agregada; no hay desglose por fonema ni evaluación en dominios distintos. No se documentan pruebas en audio de telefonía, ruido de fondo o habla espontánea.
- El modelo no realiza transcripción ortográfica ni puntuación; si se necesita texto escrito, debe combinarse con un sistema adicional de conversión de fonemas a grafemas o con un modelo ASR completo.

## Enlaces

- Hugging Face: https://huggingface.co/mouthfool/wav2vec2-large-lv60-greek-phone
- Modelo base: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
