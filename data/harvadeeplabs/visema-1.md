# harvadeeplabs/Visema-1

## Resumen

Visema-1 es un modelo de reconocimiento visual del habla (VSR, *visual speech recognition*) de extremo a extremo, con 250,4 millones de parámetros (`250,383,410`), desarrollado por Asimov Super Intelligence Lab y publicado por el usuario harvadeeplabs en Hugging Face. Su tarea es transcribir vídeo silencioso de un único hablante a texto a partir exclusivamente de los movimientos de labios y boca, sin ninguna dependencia de audio. El modelo se distribuye con licencia Apache-2.0 y está orientado a la accesibilidad, al procesamiento offline y a la privacidad.

Técnicamente combina un frontend visual de tipo ResNet 3D/2D, un encoder Conformer de 12 bloques (`d=768`, 12 cabezas) y un decodificador híbrido formado por un Transformer de 6 bloques más un prefix scorer CTC, con un vocabulario de subpalabras de 5.049 entradas. El pipeline incluye alineamiento afín de la boca en una sola pasada: detecta puntos clave faciales con MediaPipe, interpola y suaviza trayectorias entre fotogramas y deforma directamente a recortes de boca en escala de grises de 96×96 (entrada normalizada de 88×88).

Es relevante ahora porque propone un modelo pequeño (250 M de parámetros), ejecutable offline, con pesos en `safetensors` y verificación de metadatos, más una aplicación de escritorio Windows autocontenida (`Visema-Studio.exe`) que incluye el runtime de Python 3.11 y FFmpeg. Está en fase Public Beta y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Frontend visual ResNet 3D/2D + encoder Conformer de 12 bloques (d=768, 12 cabezas) + decodificador Transformer híbrido de 6 bloques con prefix scorer CTC |
| Parametros totales | 250,4 millones (250,383,410) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 1,0 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con comprobacion de metadatos strict=True y model_name == "Visema-1") |

## Arquitectura y entrenamiento

Visema-1 es un modelo VSR de extremo a extremo que no consume audio en ningún punto del pipeline: nunca decodifica flujos de audio. La entrada visual se procesa mediante un frontend ResNet 3D/2D que alimenta un encoder Conformer de 12 bloques con dimensión de modelo 768 y 12 cabezas de atención. La salida del encoder pasa a un decodificador híbrido de 6 bloques Transformer combinado con un prefix scorer CTC sobre un vocabulario de 5.049 subpalabras, lo que permite generar transcripciones sin necesidad de un modelo de lenguaje externo.

El preprocesado se basa en alineamiento afín de la boca en una sola pasada: detección de puntos clave faciales con MediaPipe, interpolación y suavizado de trayectorias entre fotogramas y warping a recortes de boca en escala de grises de 96×96 (normalizados a 88×88). El modelo incorpora además una modalidad opcional de late fusion con doble decodificador, que re-puntúa hipótesis candidatas entre dos checkpoints o plugins de decodificador personalizados, y una CLI `visema-dataset` para evaluación de WER con particiones disjuntas por hablante y adaptación rápida de la proyección de salida.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento, ni sobre si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla el procedimiento de cuantización ni la disponibilidad de versiones GGUF.

## Capacidades

- Reconocimiento visual del habla (lectura de labios) de extremo a extremo en vídeo silencioso de un único hablante.
- Transcripción de vídeo a texto sin audio (zero audio dependency).
- Alineamiento y seguimiento de labios mediante puntos clave faciales (MediaPipe) con interpolación y suavizado temporal.
- Decodificación híbrida CTC + Transformer con vocabulario de 5.049 subpalabras.
- Modo opcional de late fusion con doble decodificador para re-puntuación de hipótesis.
- Evaluación de WER con particiones disjuntas por hablante mediante la CLI `visema-dataset`.
- Adaptación rápida de la proyección de salida, guardable en `safetensors`.
- Capacidades multilingües: solo inglés.
- Soporte de tool calling, agentes y razonamiento multi-paso: no aplica (modelo de visión, no de lenguaje general).
- Compatibilidad con formato `safetensors` y verificación estricta de metadatos.

## Casos de uso

- Accesibilidad para personas con discapacidad auditiva: transcribir vídeos silenciosos a texto en tiempo offline, gracias a un modelo de 250 M de parámetros que puede ejecutarse localmente sin enviar contenido a servicios externos.
- Transcripción de vídeo en entornos con privacidad reforzada: el modelo nunca decodifica audio ni envía telemetría, por lo que es apto para material clínico, jurídico o de seguridad donde el audio no debe procesarse.
- Análisis de archivo y forense: transcripción de grabaciones sin pista de audio o con audio dañado, usando solo la información visual de los labios.
- Investigación en VSR: benchmark reproductible con evaluación de WER entre hablantes disjuntos mediante `visema-dataset`, y experimentación con late fusion de doble decodificador.
- Aplicaciones de escritorio sin conectividad: la app `Visema-Studio.exe` permite a usuarios no técnicos transcribir vídeo en Windows con seguimiento de labios y exportación de subtítulos.
- Integración en pipelines de vídeo-to-text: aprovechar el formato `safetensors` y la verificación de metadatos para desplegar inferencia en servidores sin conexión a internet.
- Generación de subtítulos para contenido mudo o con audio no fiable: el modelo funciona con vídeo de un solo hablante y genera transcripción local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,0 GB, coherente con un modelo de 250 M de parámetros en `safetensors` (fp32/fp16 según el fichero almacenado).
- GPU recomendadas: no disponible; por tamaño, un modelo de 250 M de parámetros es compatible con GPU de consumo, aunque el frontend ResNet 3D/2D y el encoder Conformer añaden carga computacional de vídeo.
- ¿Cabe en GPU de consumo?: sí, por tamaño de parámetros; no se especifican requisitos concretos de VRAM.
- Opciones de despliegue: app de escritorio Windows autocontenida (`Visema-Studio.exe` con WebView2, runtime Python 3.11, FFmpeg y tokenizer incluidos); pipeline en Python con `snapshot_download` de Hugging Face y carga con la librería `visema-1`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay información sobre modelos comparables en la documentación disponible. Visema-1 pertenece a la categoría de VSR (lectura de labios) y no a la de modelos de lenguaje; las alternativas de la misma categoría no se detallan en la ficha.

| Modelo | Parámetros | Contexto | Benchmarks VSR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Visema-1 (harvadeeplabs) | 250,4 M | no disponible | no disponible | Apache-2.0 | Hugging Face + app Windows |
| Alternativas VSR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo entrenado y soportado exclusivamente en inglés.
- Diseñado para vídeo de un único hablante; no se documenta soporte para múltiples hablantes.
- Sin datos de benchmarks ni de rendimiento (WER) publicados en la información disponible, lo que impide valorar su precisión frente a otros modelos.
- No se dispone de información sobre sesgos conocidos, pero al ser un modelo de visión sobre caras y puntos clave faciales es previsible que dependa de condiciones de iluminación, resolución y calidad del vídeo.
- Riesgo de alucinación: no se documenta; el decodificador CTC con prefix scorer es determinista, pero no hay métricas que cuantifiquen errores.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se indican restricciones adicionales.
- Estado Public Beta: el proyecto no está declarado estable y los pesos o la API pueden cambiar.
- No se documenta cuantización ni formatos GGUF, por lo que el despliegue en CPU o con herramientas como llama.cpp no está confirmado.
- La aplicación de escritorio publicada es solo para Windows; no se documenta soporte oficial para Linux o macOS.

## Enlaces

- Hugging Face: https://huggingface.co/harvadeeplabs/Visema-1
- Repositorio GitHub: https://github.com/harvatechs/Visema-1
- Release de la aplicación Windows: https://github.com/harvatechs/Visema-1/releases/tag/v1.0.0
- Documentación de arquitectura: docs/architecture.md (dentro del repositorio)
- Documentación de runtime assets: docs/assets.md
- Documentación de late fusion: docs/fusion.md
- Documentación de reproducción y evaluación: docs/reproducing.md
- Licencia: LICENSE (Apache-2.0)
