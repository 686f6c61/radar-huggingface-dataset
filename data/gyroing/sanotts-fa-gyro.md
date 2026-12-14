# gyroing/sanoTTS-fa-gyro

## Resumen

sanoTTS-fa-gyro es un modelo de síntesis de voz (text-to-speech) para persa (farsi) desarrollado por el usuario gyroing. Se trata de una destilación del modelo Piper/VITS propio del autor, `fa_IR-gyro-medium`, aplicando la receta de destilación sanoTTS. El resultado es un modelo extremadamente compacto: 1,57 millones de parámetros y aproximadamente 3,1 MB en fp16, lo que lo sitúa entre los modelos TTS más ligeros disponibles para este idioma.

La relevancia del modelo reside en su eficiencia extrema: puede ejecutarse sin PyTorch ni ONNX, lo que facilita su despliegue en entornos con recursos muy limitados, como dispositivos embebidos o aplicaciones de navegador. El repositorio incluye pesos en tres precisiones (fp32, fp16 y q8) junto con artefactos binarios del front-end (duración y encoder/acústico) y del decoder, lo que permite una inferencia directa y rápida.

El modelo está etiquetado con la librería piper y utiliza la configuración de fonemas de Piper con la voz espeak "fa". Su licencia es GPL-3.0, lo que condiciona su uso en productos comerciales. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS destilado (Piper), con front-end (duración + encoder/acústico) y decoder separados |
| Parametros totales | 1,57 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | fp32, fp16, q8 |
| Idiomas soportados | persa (farsi, código `fa`) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors/raw (fp32, fp16), binarios `.bin` para front y decoder, configuración de fonemas Piper en JSON |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Piper/VITS, un modelo generativo de voz de extremo a extremo que combina un encoder acústico, un predictor de duración y un decoder basado en flujos y un vocoder integrado. En este caso, el autor ha aplicado una receta de destilación (sanoTTS) sobre su propio modelo Piper `fa_IR-gyro-medium`, reduciendo drásticamente el número de parámetros hasta 1,57 M. El repositorio separa explícitamente los componentes de front-end (duración y encoder/acústico) y el decoder en archivos binarios independientes, lo que sugiere una optimización para inferencia de baja latencia sin dependencias de PyTorch u ONNX.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona únicamente el proceso de destilación a partir del modelo Piper original y la inclusión de pesos en fp32, fp16 y q8, junto con la configuración compartida de fonemas Piper (`piper-phoneme-config.json`) que define el mapa de fonemas, la frecuencia de muestreo y la voz espeak "fa".

## Capacidades

- Síntesis de voz (text-to-speech) en persa (farsi) a partir de texto de entrada.
- Generación de audio con calidad de voz media, heredada del modelo Piper original `fa_IR-gyro-medium`.
- Ejecución sin PyTorch ni ONNX, gracias a los artefactos binarios del front-end y decoder.
- Soporte de cuantización q8 para reducir aún más el tamaño y los requisitos de cómputo.
- Integración con la librería Piper y su configuración de fonemas (espeak voz "fa").
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del persa.

## Casos de uso

- Síntesis de voz en dispositivos embebidos: el modelo de 1,57 M de parámetros y ~3,1 MB en fp16 cabe en microcontroladores o placas de bajo consumo, permitiendo generar voz persa localmente sin conexión a internet.
- Aplicaciones de accesibilidad: lectura de texto en pantalla para usuarios con discapacidad visual en persa, con latencia baja gracias a la ausencia de dependencias pesadas como PyTorch.
- Asistentes de voz offline: integración en asistentes personales o domóticos que necesiten respuestas habladas en farsi sin enviar datos a la nube.
- Sistemas de navegación o automoción: anuncios de voz en persa para GPS o vehículos, donde el reducido tamaño del modelo permite ejecutarlo en la unidad de infoentretenimiento.
- Aplicaciones educativas de aprendizaje de idiomas: generación de pronunciaciones de ejemplo en persa para herramientas de estudio, con la ventaja de un despliegue ligero en navegador o móvil.
- Prototipado rápido de interfaces de voz: gracias a los formatos fp32, fp16 y q8 y a los binarios separados, los desarrolladores pueden integrar el modelo en pipelines de prueba sin necesidad de infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las precisiones; en fp16 el modelo ocupa ~3,1 MB, y en q8 aún menos, por lo que la memoria necesaria es mínima.
- GPU recomendadas: no se requieren GPU dedicadas; el modelo puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, GTX 1050, RTX 2060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en la mayoría de dispositivos embebidos, dado su tamaño de unos pocos megabytes.
- Opciones de despliegue: al estar basado en Piper, puede usarse con la librería Piper; los binarios `.bin` del front-end y decoder permiten inferencia directa sin PyTorch ni ONNX. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tamaño extremadamente reducido sugiere latencias muy bajas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanoTTS-fa-gyro | 1,57 M | no aplica | no disponible | GPL-3.0 | Hugging Face |
| Piper fa_IR-gyro-medium (modelo origen) | no disponible | no aplica | no disponible | no disponible | no disponible |
| Otros modelos TTS persa (p. ej., Piper fa_IR) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al ser un modelo destilado de un único hablante, la voz generada estará limitada a las características de ese hablante.
- Riesgo de alucinación: en TTS, puede producirse una pronunciación incorrecta o unnatural de palabras fuera del dominio de entrenamiento; no se aportan métricas de inteligibilidad.
- Limitaciones de contexto o idioma: el modelo solo soporta persa (farsi); no se indica soporte para otros idiomas ni para cambios de voz.
- Restricciones de licencia: la licencia GPL-3.0 implica que cualquier distribución del modelo o de obras derivadas debe hacerse bajo la misma licencia, lo que puede limitar su uso en productos comerciales propietarios.
- Caveats para producción: el repositorio tiene 0 descargas y 1 like, lo que sugiere poca validación externa; la documentación es escasa y no se han publicado benchmarks ni pruebas de calidad. La fecha de creación (2026) y la ausencia de datos de entrenamiento dificultan evaluar su robustez.

## Enlaces

- [Hugging Face: gyroing/sanoTTS-fa-gyro](https://huggingface.co/gyroing/sanoTTS-fa-gyro)
- [Repositorio sanoTTS (receta de destilación)](https://github.com/Ampixa/sanoTTS)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
