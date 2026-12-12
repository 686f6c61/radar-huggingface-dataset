# babihoba/supertonic3-optimization

## Resumen

Supertonic 3 F1200 es un modelo de síntesis de voz (text-to-speech) en coreano desarrollado por el usuario babihoba como derivado optimizado del modelo original Supertone Supertonic 3. Se trata de un estudiante destilado por conocimiento que aproxima la trayectoria de muestreo de 50 pasos del profesor FP32 original mediante solo ocho iteraciones reales de denoising, con el objetivo de reducir drásticamente el coste computacional en CPU.

El modelo emplea componentes FP32 sin modificar para duración, texto y vocoder, mientras que el estimador vectorial usa INT8 dinámico de rango reducido. Está empaquetado en formato ONNX estándar y diseñado para inferencia en un único hilo de CPU, lo que lo hace apto para entornos con recursos muy limitados. El repositorio incluye además una variante opcional con retiming latente interno que genera habla a velocidad 2x sin filtros de tempo ni cabezas aprendidas adicionales.

La relevancia de este modelo radica en su enfoque de despliegue en hardware modesto: los datos medidos en un servidor EPYC 7551 con un solo núcleo lógico y aproximadamente 1 GB de memoria muestran un RTF de 1,05 en coreano y 1,07 en inglés para frases cortas fijas. No obstante, el propio autor advierte que se trata de una selección basada en escucha limitada, no en métricas MOS ni en tests independientes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS con componentes separados de duración, texto y vocoder (FP32) más estimador vectorial cuantizado INT8 dinámico |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 dinámico de rango reducido en el estimador vectorial; resto de componentes en FP32 |
| Idiomas soportados | Coreano (principal) e inglés (evaluado en WER) |
| Licencia | bigscience-openrail-m (etiquetada como "other" en los tags) |
| Formato de pesos | ONNX (runtime onnxruntime) |
| Tamaño del repositorio | 1,4 GB |
| Pasos de denoising | 8 iteraciones reales (frente a 50 del profesor) |
| Hilos de inferencia | 1 hilo de CPU |

## Arquitectura y entrenamiento

El modelo sigue un esquema de destilación de conocimiento sobre el modelo profesor Supertone Supertonic 3 en FP32 con CFG4 y 50 pasos. La trayectoria de 50 pasos del profesor se interpola sobre la rejilla temporal de ocho pasos del estudiante, y el objetivo final es el latente final exacto del profesor original. El estudiante es una aproximación aprendida, no matemáticamente idéntica al modelo original ni a CFG4.

El entrenamiento consistió en 1.200 actualizaciones (checkpoint F1200) sobre un conjunto de datos de 640 pares de entrenamiento y 128 de validación, derivados de 80 y 16 frases únicas respectivamente, todas generadas exclusivamente por el profesor de 50 pasos. No se recogieron trayectorias de test. La inicialización reutiliza pesos de estudiante existentes. El fichero vectorial tiene 48.903.928 bytes y su SHA256 es `7c81ab7f0ddcc4266743701599a8708d2edd1be04285770f996e84a8bb5f4447`.

La variante opcional `round8-latent-retime-g135` conserva todos los pesos aprendidos de F1200 y ejecuta ocho llamadas de denoising a duración interna 1,35, redimensionando fotogramas latentes finos de 24 canales dentro del vocoder original para producir habla a 2x. No emplea filtros de tempo/pitch ni cabezas aprendidas adicionales.

## Capacidades

- Generación de voz a partir de texto en coreano, con soporte evaluado también en inglés.
- Síntesis en un único hilo de CPU con ocho iteraciones de denoising, orientada a entornos de bajos recursos.
- Variante opcional de habla a velocidad 2x mediante retiming latente interno, sin filtros de tempo ni pitch.
- Selección de voz (por ejemplo, `M1` en los ejemplos de la model card).
- Control de velocidad de habla en la variante opcional (parámetro `--speed 2`).
- Ejecución mediante runtime ONNX estándar, con kernel AVX2 opcional para Linux que debe compilarse por separado.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz embebida en dispositivos de bajos recursos: el modelo funciona en un solo hilo de CPU con aproximadamente 1 GB de memoria, lo que permite integrarlo en sistemas empotrados o servidores compartidos sin GPU.
- Lectura de contenidos en coreano para aplicaciones de accesibilidad: puede convertir texto a voz en tiempo cercano al real (RTF ~1,05) en hardware modesto, adecuado para lectores de pantalla o asistentes locales.
- Generación de audio para pruebas y prototipos: al ser un paquete ONNX estándar, se integra fácilmente en pipelines de CI/CD para generar muestras de audio en tests automatizados.
- Síntesis a velocidad 2x para resúmenes o podcasts: la variante `round8-latent-retime-g135` produce habla acelerada sin filtros de tempo, útil para previsualizaciones rápidas de contenido largo.
- Despliegue en servidores sin GPU: el RTF medido en un EPYC 7551 de un núcleo lógico permite servir peticiones de TTS en infraestructura CPU-only.
- Investigación en destilación de modelos TTS: los checkpoints de reproducción (`original50-initial.pt`, `original50-step-01200.pt`) y los registros de entrenamiento permiten reproducir el proceso de destilación de 50 a 8 pasos.
- Evaluación comparativa de cuantización INT8 en TTS: el uso de INT8 dinámico solo en el estimador vectorial sirve como caso de estudio de compromiso precisión/rendimiento.

## Benchmarks y rendimiento

| Métrica | F1200 nativo 2x | F1200 normal 1,05 | Original 50 pasos |
|---|---|---|---|
| KO CER (16 contextos) | 51/193 (26,42 %) | 5/193 | 0/44 (piloto 4 frases) |
| EN WER (16 contextos) | 1/96 (1,04 %) | 0/96 | 0/20 (piloto 4 frases) |
| RTF coreano (EPYC 7551, 1 core) | no disponible | 1,0515 | no disponible |
| RTF inglés (EPYC 7551, 1 core) | no disponible | 1,0702 | no disponible |
| Aceleración engine v4 vs v2 | 1,042x KO / 1,047x EN | — | — |

El piloto de desarrollo de cuatro frases (2 KO, 2 EN) mostró 0/44 errores de carácter en coreano y 0/20 errores de palabra en inglés para original50, B, E400 y F1200, pero el autor advierte que es demasiado pequeño para conclusiones amplias. No se ha evaluado un test independiente fresco de F1200.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU.
- Memoria: aproximadamente 1 GB en el host de medición (EPYC 7551, un núcleo lógico).
- GPU recomendadas: no se documentan; el modelo es CPU-only por diseño.
- ¿Cabe en GPU consumer? No es el objetivo; el paquete es ONNX para CPU.
- Opciones de despliegue: runtime del proyecto en GitHub (`synthesize.py`, `download_artifacts.py`), onnxruntime estándar; kernel AVX2 opcional para Linux compilado desde fuente.
- Latencia: mediana de 5,594 s (RTF 1,0515) en coreano y 5,280 s (RTF 1,0702) en inglés para frases cortas fijas, excluyendo carga y escritura de ficheros.
- Throughput: no disponible más allá del RTF medido.
- Los datos de velocidad no predicen rendimiento en ARM; el PR histórico de ARM mide el modelo B, no F1200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supertonic 3 F1200 (este) | no disponible | no disponible | RTF ~1,05 KO; CER 26,42 % en 2x | bigscience-openrail-m | ONNX, CPU |
| Supertonic 3 original 50 pasos | no disponible | no disponible | 0/44 CER en piloto de 4 frases | bigscience-openrail-m | Profesor FP32 |
| Supertonic 3 E400 (preview) | no disponible | no disponible | 0/44 CER en piloto de 4 frases | bigscience-openrail-m | ONNX, comparación |
| Supertonic 3 B (histórico) | no disponible | no disponible | 0/44 CER en piloto de 4 frases | bigscience-openrail-m | ONNX, comparación |

No se dispone de datos de benchmarks frente a modelos TTS de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una aproximación aprendida del profesor, no matemáticamente idéntica a CFG4 ni al original de 50 pasos.
- La selección de F1200 se basó en escucha limitada de muestras de desarrollo en coreano, no en MOS ni en similitud perceptual porcentual.
- Persisten errores sustanciales en coreano: CER de 26,42 % en la variante 2x sobre 16 contextos consumidos.
- No se ha evaluado un test independiente fresco; los conjuntos de test existentes ya se han consumido.
- El piloto de calidad de cuatro frases es demasiado pequeño para afirmaciones amplias.
- Las mediciones de velocidad no predicen rendimiento en ARM; el PR histórico de ARM mide el modelo B, no F1200.
- El monitor de memoria de 50 ms muestreado no es un límite de cgroup.
- No hay garantía de tiempo real.
- El kernel AVX2 opcional para Linux debe compilarse por separado desde el código fuente de GitHub y no se distribuye en el paquete.
- La licencia bigscience-openrail-m incluye restricciones de uso; debe revisarse el fichero LICENSE antes de uso comercial.
- No se documentan sesgos específicos, pero al ser un modelo entrenado principalmente en coreano, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí de pronunciación incorrecta o artefactos mecánicos en el audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/babihoba/supertonic3-optimization
- Proyecto en GitHub: https://github.com/8954sood/supertonic3-optimization
- Revisión fuente: https://github.com/8954sood/supertonic3-optimization/tree/13fb103
- Dataset de reproducción: https://huggingface.co/datasets/babihoba/supertonic3-optimization-data/tree/main/round5
- Dataset (revisión fija): https://huggingface.co/datasets/babihoba/supertonic3-optimization-data/tree/e56d93c9959647c850b639a614e629e4e4ac1593/round5
