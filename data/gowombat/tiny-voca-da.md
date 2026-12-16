# gowombat/tiny-voca-da

## Resumen

tiny-voca-da es un modelo de síntesis de voz (text-to-speech) en danés desarrollado por el usuario gowombat, derivado del modelo en inglés n4ze3m/tiny-voca y adaptado al danés mediante ajuste fino sobre el conjunto de datos CoRal-tts. Su característica principal es su tamaño extremadamente reducido: 6,8 millones de parámetros en total, que combinan un modelo de voz de 4,56 M y un vocoder neuronal de 2,22 M, ambos integrados en un único grafo ONNX.

El modelo está diseñado para ejecutarse en CPU y en dispositivos de borde (edge), con un peso de solo 9,3 MB en cuantización int8 (28 MB en fp32). Según el autor, alcanza una velocidad de aproximadamente 60 veces tiempo real usando 2 hilos de CPU, lo que lo hace apto para despliegues locales sin GPU ni conexión a internet.

Se trata de una versión 0.1 (preview de investigación) publicada el 27 de noviembre de 2026. El propio autor advierte de que todavía no ha sido revisada por un hablante nativo de danés y que la corrección se ha verificado únicamente mediante reconocimiento automático del habla. Solo dispone de una voz (`DA1`) a 24 kHz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de voz (4,56 M) + vocoder neuronal (2,22 M) en un único grafo ONNX |
| Parámetros totales | 6,8 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (solo pesos MatMul/Gemm), fp32 |
| Idiomas soportados | Danés (da) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch (`voice.pt`, `vocoder.pt`) |

## Arquitectura y entrenamiento

El modelo combina dos componentes en un único grafo ONNX: un modelo de voz de 4,56 M de parámetros y un vocoder neuronal de 2,22 M. La entrada no es texto directo, sino identificadores de fonemas, por lo que requiere un frontend de conversión texto-a-fonema (G2P) específico para danés denominado `da_g2p_nst_v1` (versión v4). El modelo genera audio a 24 kHz con una única voz (`DA1`).

El entrenamiento parte de los pesos del modelo inglés n4ze3m/tiny-voca (revisión `5fe0664`) y del código de tiny-voca-it (commit `3af29ad`) con parches específicos para danés (`danish.patch` y `danish-v4.patch`). Los datos de ajuste provienen del conjunto CoRal-tts, con grabaciones reales en danés. El repositorio incluye la receta completa de entrenamiento (`recipe/`), con Dockerfiles, scripts y el kit de entrenamiento. No se especifican en la información disponible el número de tokens ni detalles sobre RLHF/DPO.

## Capacidades

- Síntesis de voz en danés con una voz femenina o neutra identificada como `DA1` a 24 kHz.
- Lectura correcta de números como palabras (`129 kroner`, `12 minutter`).
- Expansión de horas (`14.30`, `16`).
- Expansión de fechas y años (`27. november 2026`).
- Expansión de abreviaturas danesas (`f.eks.` → `for eksempel`, `bl.a.` → `blandt andet`).
- Manejo del stød danés (golpe glotal), diferenciando pares como `hun`/`hund` y `bønder`/`bønner`.
- Ejecución completamente local en CPU, sin conexión a internet.
- Inferencia aproximada de 60 veces tiempo real con 2 hilos de CPU.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (es un modelo TTS puro).

## Casos de uso

- Asistentes de voz locales en dispositivos de borde: el modelo cabe en 9,3 MB y funciona en CPU sin GPU, por lo que puede integrarse en altavoces inteligentes, sistemas empotrados o aplicaciones de escritorio que necesiten leer texto en danés sin enviar datos a la nube.
- Lectura de notificaciones y avisos del sistema: con soporte para números, horas, fechas y abreviaturas danesas, puede leer notificaciones de calendario, recordatorios o mensajes del sistema operativo de forma natural.
- Accesibilidad para personas con discapacidad visual: permite convertir texto en pantalla o documentos en audio en tiempo real en un equipo modesto, sin depender de servicios externos.
- Anuncios en transporte público o sistemas de megafonía: la velocidad de 60× tiempo real en CPU permite generar avisos dinámicos (horarios, andenes, precios) con baja latencia en hardware barato.
- Prototipado de interfaces conversacionales en danés: al ser un modelo pequeño y con licencia Apache 2.0, es adecuado para pruebas de concepto de IVR o chatbots con salida de voz antes de invertir en modelos mayores.
- Generación de audio para contenido educativo o pruebas automatizadas: permite sintetizar frases de prueba en danés para evaluar sistemas de reconocimiento del habla o para crear material didáctico de pronunciación.
- Integración en pipelines de CI/CD para pruebas de audio: su peso reducido y su formato ONNX facilitan incluirlo en entornos de integración continua para verificar que las tuberías de síntesis producen audio válido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente indica que el modelo corre aproximadamente 60 veces más rápido que tiempo real con 2 hilos de CPU y que la corrección del danés se ha verificado mediante reconocimiento automático del habla, sin evaluación por hablantes nativos.

## Requisitos de hardware

- VRAM estimada: 0 MB en GPU; el modelo está pensado para CPU. En GPU sería despreciable (menos de 100 MB).
- GPU recomendadas: no aplica; el modelo está optimizado para CPU y dispositivos de borde.
- Cabe en cualquier GPU de consumo, aunque no es su caso de uso principal.
- Despliegue: ONNX Runtime (ruta principal), Docker (imagen de unos 14 GB por incluir CUDA para entrenamiento), o ejecución manual con `speak.py` y las dependencias `deep-phonemizer==0.0.19`, `lingua-language-detector==2.1.1`, `onnxruntime` y eSpeak NG 1.52.0.
- Latencia y throughput: aproximadamente 60× tiempo real con 2 hilos de CPU usando el modelo int8 de 9,3 MB. No se especifican cifras para fp32 ni para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| tiny-voca-da | 6,8 M | No disponible | Danés | Apache 2.0 | ONNX, PyTorch | Hugging Face (0 descargas) |
| n4ze3m/tiny-voca | No disponible | No disponible | Inglés | No disponible | No disponible | Hugging Face (modelo base) |
| tiny-voca-it | No disponible | No disponible | Italiano | No disponible | No disponible | GitHub (código base) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una versión 0.1 de preview de investigación; no ha sido revisada por un hablante nativo de danés.
- La corrección del danés se ha validado únicamente con reconocimiento automático del habla, lo que puede pasar por alto errores de pronunciación o prosodia.
- Solo dispone de una voz (`DA1`); no hay variedad de hablantes ni control de estilo.
- Requiere un frontend G2P específico (`da_g2p_nst_v1`, versión v4) y el modelo comprueba su huella en los metadatos ONNX; usar otro frontend puede degradar la calidad o romper la inferencia.
- La ruta de ejecución manual fuera de Docker no ha sido probada según el propio autor.
- La imagen Docker recomendada pesa unos 14 GB por incluir CUDA, aunque el modelo en sí ocupe 9,3 MB.
- El modelo solo habla danés; no soporta otros idiomas ni cambio de idioma.
- Licencia Apache 2.0: permite uso comercial, pero al ser un preview de investigación conviene validar la calidad antes de usarlo en producción.
- Riesgo de artefactos o errores en textos complejos, abreviaturas no contempladas o nombres propios, dado el reducido tamaño del modelo y la falta de evaluación humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gowombat/tiny-voca-da
- Modelo base (inglés): https://huggingface.co/n4ze3m/tiny-voca
- Código base (tiny-voca-it): https://github.com/carbogninalberto/tiny-voca-it
- Conjunto de datos CoRal-tts: https://huggingface.co/datasets/CoRal-project/coral-tts
- Muestras de audio: https://huggingface.co/gowombat/tiny-voca-da/resolve/main/samples/showcase_welcome.wav (y el resto de archivos en `samples/`)
