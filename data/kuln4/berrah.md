# kuln4/berrah

## Resumen

Berrah (البرّاح) es un modelo de texto a voz (TTS) especializado en dariya marroquí (árabe dialectal de Marruecos, código `ary`), desarrollado por el usuario kuln4 como un ajuste fino completo de VoxCPM2, el modelo de TTS de 2B parámetros de OpenBMB. Su rasgo diferencial es el manejo natural del code-switching entre dariya, árabe estándar y francés: el modelo lee en voz alta frases que cambian de idioma a mitad de oración, un fenómeno cotidiano en el habla marroquí que los TTS multilingües genéricos suelen degradar.

El modelo se entrenó sobre grabaciones conversacionales reales de múltiples hablantes, no sobre locuciones de estudio, y genera audio a 48 kHz. La versión publicada es una primera iteración funcional, con una evaluación preliminar que reporta preferencia sobre el VoxCPM2 original en 16 de 20 pares en una prueba de escucha ciega, además de tasas de control de tono del 78% al 97% según la dirección solicitada. Su licencia Apache 2.0 y su tamaño (unos 2,29 mil millones de parámetros) lo hacen desplegable en infraestructura de gama alta de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto a voz basado en VoxCPM2 (no se detalla la arquitectura interna en la información disponible) |
| Parametros totales | 2.290.004.544 (aproximadamente 2,29B) |
| Parametros activos | No aplica (no es MoE en la información disponible) |
| Longitud de contexto | No disponible (se recomienda mantener cada texto por debajo de unos 15 segundos de habla, aproximadamente 35 palabras) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | ary (dariya marroquí), ar (árabe), fr (francés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del Hub: tamaño del repositorio de 9,5 GB, librería `voxcpm`, pipeline `text-to-speech`, país `us`. Frecuencia de muestreo de salida: 48 kHz.

## Arquitectura y entrenamiento

Berrah es un ajuste fino completo (full fine-tune) de openbmb/VoxCPM2 (2B), un modelo de texto a voz publicado por OpenBMB bajo licencia Apache 2.0. La información disponible no detalla la arquitectura interna del backbone (transformer, difusión o híbrida), el número de tokens de entrenamiento ni si se aplicaron técnicas de alineación como RLHF o DPO.

El entrenamiento se realizó sobre grabaciones conversacionales de dariya con muchos hablantes, en lugar de grabaciones de estudio con actores de doblaje. Las transcripciones se generaron con Ziryab, el modelo de reconocimiento de voz del mismo autor, y solo se conservaron los clips que cumplían tres criterios: una única voz clara, poco ruido y una transcripción con alta confianza. El modelo soporta control de tono mediante etiquetas entre paréntesis al inicio del texto (`loud`, `quiet`, `high-pitched`, `low-pitched`) y permite fijar la voz mediante un audio de referencia.

## Capacidades

- Síntesis de voz en dariya marroquí escrita en alfabeto árabe, con salida a 48 kHz.
- Code-switching dariya-francés dentro de una misma oración (dariya en árabe, francés en latino), el formato con el que fue entrenado.
- Selección de voz sintética mediante cambiando la semilla (`seed`), para obtener locutores inventados por el modelo.
- Preservación de la voz entre oraciones pasando un clip generado previamente como `reference_wav_path`.
- Control de tono por etiqueta al inicio del texto: `loud`, `quiet`, `high-pitched` o `low-pitched`.
- No gestiona dígitos numéricos: los números deben escribirse con palabras.
- No se reportan capacidades de tool calling, agentes, visión ni razonamiento.

## Casos de uso

- Audiolibros y narración de contenido marroquí: el modelo lee texto en dariya con cambios naturales a francés, algo habitual en prensa y literatura digital marroquí, y su salida a 48 kHz es adecuada para publicación directa.
- Asistentes de voz para atención al cliente local: permite generar respuestas habladas de un asistente que atiende en dariya con préstamos en francés, fijando la voz con un clip de referencia para mantener la coherencia entre turnos.
- Accesibilidad y lectura de mensajes: conversión a voz de notificaciones, mensajes de texto o publicaciones para usuarios con discapacidad visual que se comunican en dariya.
- Doblaje y locución de bajo coste: generación de pistas de voz para vídeos cortos, anuncios locales o material formativo sin necesidad de contratar locutores.
- Prototipado de interfaces conversacionales: validación rápida de experiencias de voz en productos dirigidos al mercado marroquí antes de invertir en grabaciones profesionales.
- Generación de datos sintéticos de audio: creación de corpus de habla en dariya con múltiples voces y tonos para entrenar modelos de ASR o de diálogo, siempre que no se imite a personas reales sin consentimiento.
- Educación lingüística: material de escucha con pronunciación controlada y cambios de tono para prácticas de comprensión o expresión oral.

## Benchmarks y rendimiento

| Métrica | VoxCPM2 | Berrah |
|---|---|---|
| Preferencia en prueba de escucha ciega (20 pares, 4 voces fuera de entrenamiento) | Menos preferido | Preferido en 16 de 20 pares |
| Clips con habla extra tras la oración | 5,7% (15 de 264) | 2,3% (12 de 528) |

Detección de finales realizada con Ziryab (modelo ASR del autor); Berrah evaluado con dos semillas y VoxCPM2 con una.

Control de tono (porcentaje de clips que se mueven en la dirección solicitada):

| Loud | Quiet | High-pitched | Low-pitched |
|---|---|---|---|
| 91% | 97% | 78% | 78% |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales por tratarse de un modelo de síntesis de voz.

## Requisitos de hardware

- Con unos 2,29B parámetros y pesos de precisión completa en torno a 4,6 GB (el repositorio ocupa 9,5 GB), la inferencia en precisión completa requiere aproximadamente 6-8 GB de VRAM, incluyendo overhead.
- En cuantización a 8 bits o 16 bits la huella de memoria baja considerablemente; no se dispone de datos concretos de cuantizaciones soportadas en la información disponible.
- Puede ejecutarse en GPU de gama alta de consumo como la RTX 4090 (24 GB), con margen amplio, y previsiblemente en GPU de 8-12 GB.
- Para despliegue en producción se recomiendan GPU de centro de datos (A100, H100, L40S) orientadas a inferencia por lotes.
- Opciones de despliegue: librería `voxcpm` (probada con PyTorch 2.10) y `soundfile` para escritura de audio. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y rendimiento: no disponibles. Los parámetros de generación sugeridos son `cfg_value=2.0` e `inference_timesteps=10`.
- El modelo permite desactivar el denoiser (`load_denoiser=False`) para reducir carga.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Contexto/duración | Disponibilidad |
|---|---|---|---|---|---|
| Berrah | ~2,29B | ary, ar, fr | Apache 2.0 | Recomendado < 15 s de habla (~35 palabras) | Hugging Face (kuln4/berrah) |
| VoxCPM2 (OpenBMB) | 2B | No disponible en la información | Apache 2.0 | No disponible | Hugging Face (openbmb/VoxCPM2) |
| Ziryab | No disponible | Dariya (ASR) | No disponible | No disponible | Hugging Face (kuln4/ziryab) |

Berrah es un ajuste de VoxCPM2 orientado al dialecto marroquí; frente a su modelo base gana en preferencia humana en escucha ciega (16/20) y reduce a menos de la mitad los clips con habla residual (2,3% frente a 5,7%). Ziryab no es un TTS sino el modelo ASR del mismo autor usado para transcribir y evaluar, por lo que no compite directamente. No se dispone de comparación con otros TTS de dariya en la información proporcionada.

## Limitaciones y advertencias

- Los números son poco fiables, incluso cuando se escriben con palabras; los dígitos directamente no se manejan.
- Las voces inventadas varían según la semilla: sin referencia, algunas producen voces poco naturales. Conviene probar varias semillas.
- En esta iteración no se pueden seleccionar acentos regionales.
- El formato esperado es dariya en árabe y francés en latino; desviarse de esta convención degrada la calidad.
- Los textos largos deben dividirse: se recomienda mantener cada fragmento por debajo de unos 15 segundos de habla.
- Riesgo de imitación de voz: el modelo puede clonar una voz a partir de una grabación corta. Solo debe usarse con consentimiento explícito de la persona; está prohibido su uso para suplantación, engaño o atribuir a alguien frases que no dijo.
- Al publicar audio generado debe indicarse que ha sido producido por IA.
- Licencia Apache 2.0: uso comercial permitido con atribución y avisos de licencia; no hay restricciones adicionales documentadas para uso comercial.
- El modelo se publica como primera versión; la calidad varía entre semillas y el entrenamiento se basó en grabaciones conversacionales con ruido filtrado, no en locuciones profesionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kuln4/berrah
- Modelo base VoxCPM2 (OpenBMB): https://huggingface.co/openbmb/VoxCPM2
- Modelo ASR Ziryab: https://huggingface.co/kuln4/ziryab
