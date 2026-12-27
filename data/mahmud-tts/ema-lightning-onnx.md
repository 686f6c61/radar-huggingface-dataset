# mahmud-tts/ema-lightning-onnx

## Resumen

EMA Lightning (ONNX) es una conversión al formato ONNX del modelo de síntesis de voz canberkkkkkk/ema-lightning, publicada por el usuario mahmud-tts para su uso sin conexión en teléfonos Android. Se trata de un modelo de text-to-speech en turco con 8,6 millones de parámetros y una frecuencia de muestreo de salida de 48 kHz, pensado para aplicaciones móviles de lectura en voz alta (el autor menciona una app de TTS en tayiko como caso de consumo).

El modelo original está licenciado bajo Apache 2.0 y esta copia mantiene exactamente la misma licencia y los mismos pesos. La única modificación técnica es el propio proceso de exportación a ONNX, en el que los componentes `text_encoder` y `sound_stage` se exportaron con el script Hitabet-Turkce-TTS y el `decoder` con ConvTranspose1d estándar, con una diferencia numérica máxima de aproximadamente 2e-7 frente al original.

Su relevancia ahora es acotada pero práctica: ocupa un hueco muy concreto de TTS turco ligero (8,6M de parámetros) ejecutable en dispositivo, algo poco cubierto en el ecosistema open source. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0.0 GB, por lo que la publicación no contiene artefactos pesados o estos no están contabilizados en ese campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Text-to-speech neuronal con `text_encoder`, `sound_stage` y `decoder` (ConvTranspose1d); arquitectura interna no detallada en la model card |
| Parametros totales | 8,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (copia exportada a ONNX; no se especifican niveles de cuantizacion) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card describe la partición de componentes: `text_encoder` y `sound_stage` se exportaron a ONNX mediante el script Hitabet-Turkce-TTS, y el `decoder` se exportó con ConvTranspose1d estándar, con una diferencia numérica máxima de aproximadamente 2e-7 respecto al modelo original. La salida se genera a 48 kHz. No se detalla si el backbone es un transformer, un modelo convolucional, un GAN vocoder o un híbrido, ni se describen mecanismos de atención lineal, decodificación especulativa u otras innovaciones.

No hay información sobre el número de tokens o minutos de audio de entrenamiento, composición del dataset, ni si hubo fine-tuning con RLHF, DPO u otro tipo de refuerzo. Tampoco se indica si el idioma tayiko mencionado en la descripción de la app corresponde a datos de entrenamiento o solo al idioma de la interfaz de la aplicación.

## Capacidades

- Síntesis de voz en turco (text-to-speech) con salida a 48 kHz.
- Inferencia offline en Android mediante el runtime ONNX.
- Exportación numéricamente equivalente al original (diferencia máxima ≈ 2e-7).
- No se documenta control de prosodia, emoción, hablante o velocidad.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica en TTS).
- No se documenta capacidad multilingüe: el único idioma listado es `tr`.
- No se documenta thinking mode, visión, audio de entrada ni fusión multimodal más allá de la generación de audio.

## Casos de uso

- **Lectura de pantalla en Android sin conexión**: integración directa del modelo ONNX en una app nativa para leer en voz alta notificaciones, correos o textos seleccionados sin depender de servicios de red, algo coherente con el caso de uso declarado (app de TTS offline).
- **Aplicaciones de accesibilidad**: narrador para personas con discapacidad visual en dispositivos con recursos limitados, ya que el modelo tiene 8,6 M de parámetros y no requiere GPU dedicada.
- **Asistentes de voz embebidos en turco**: generación de respuestas habladas en asistentes locales para tareas de domótica o consulta rápida en dispositivos con Android.
- **Contenido educativo y audiolibros ligeros**: conversión por lotes de texto turco a audio de 48 kHz para materiales didácticos o de baja latencia en dispositivo.
- **Pruebas comparativas de pipeline TTS**: usar el modelo como baseline ligero frente a modelos TTS más grandes en turco para validar calidad subjetiva o latencia.
- **Punto de partida para fine-tuning**: al ser Apache 2.0 y un modelo compacto, puede servir como base para adaptar TTS a un hablante o dominio concreto (por ejemplo, locución de una app específica), aunque no se documentan recetas de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **Memoria**: no se indica VRAM exacta; con 8,6 M de parámetros el modelo ocupa del orden de decenas de MB en pesos sin cuantizar, por lo que debería caber en CPU y en cualquier GPU moderna. No hay cifras oficiales.
- **GPU recomendadas**: no se especifican. El objetivo declarado es CPU Android.
- **Cuantización**: no se listan opciones, pero el formato ONNX permite cuantización de 8 bits mediante las herramientas estándar de ONNX Runtime, aunque no está documentada por el autor.
- **Despliegue**: inferencia con ONNX Runtime (especialmente en Android). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un TTS ONNX ligero.
- **Latencia y throughput**: no disponible. Solo existe la afirmación de equivalencia numérica (≈2e-7) frente al modelo original.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de cifras de otros modelos TTS en turco en la información proporcionada, por lo que la comparativa no está disponible más allá de los propios atributos de modelo base y copia ONNX.

| Atributo | mahmud-tts/ema-lightning-onnx | canberkkkkkk/ema-lightning |
|---|---|---|
| Formato | ONNX | No disponible en la información proporcionada |
| Parámetros | 8,6 M | 8,6 M |
| Frecuencia de salida | 48 kHz | 48 kHz |
| Idioma | tr | tr |
| Licencia | Apache 2.0 | Apache 2.0 |
| Diferencia numérica | ≈2e-7 frente al original | — |

## Limitaciones y advertencias

- **Repositorio vacío o traslucido**: el tamaño del repo aparece como 0.0 GB y hay 0 descargas y 0 likes, lo que puede indicar que los archivos ONNX no están realmente subidos o que la publicación es muy reciente. Conviene verificar antes de integrarlo en producción.
- **Idioma único**: solo turco. La app descrita es de un desarrollador relacionado con tayiko; mezclar idiomas no está validado.
- **Documentación técnica escasa**: no se describe arquitectura interna, datos de entrenamiento, ni parámetros de inferencia (vocab, duración, alignment), lo que dificulta predecir calidad y comportamiento.
- **Riesgo de alucinación**: en TTS, errores de pronunciación, cortes de audio o artefactos en números, siglas y nombres propios no están evaluados por el autor.
- **Sin garantías sobre sesgos**: no se documenta variabilidad de hablantes, género o acento; un modelo de 8,6M entrenado con datos desconocidos puede sesgar prosodia o registro.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero conviene conservar los avisos de atribución y revisar la licencia del modelo base al distribuir aplicaciones derivadas.
- **Compatibilidad ONNX**: los requisitos de versión de ONNX Runtime para Android y la inclusión de operadores específicos de ConvTranspose1d no están especificados.

## Enlaces

- Hugging Face: https://huggingface.co/mahmud-tts/ema-lightning-onnx
- Modelo base: https://huggingface.co/canberkkkkkk/ema-lightning
