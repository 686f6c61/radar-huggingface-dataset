# Mrbizarro/ltx-2.5-mlx-hq

## Resumen

LTX-2.5 High add-on for Mac (MLX) es un paquete de pesos derivado de LTX-2.5, el modelo de generación de vídeo de Lightricks, convertido al formato MLX y cuantizado a 8 bits para su ejecución nativa en Apple Silicon. Lo publica el desarrollador independiente Mrbizarro dentro del ecosistema de Phosphene, una aplicación de escritorio gratuita y de código abierto para macOS que permite ejecutar modelos de vídeo, imagen, audio y voz de forma local y sin conexión. El paquete contiene dos ficheros: el transformer completo (no destilado) de LTX-2.5 en 8 bits y la LoRA destilada oficial de Lightricks para la receta de alta calidad en dos etapas.

El modelo base, LTX-2.5, es un sistema de generación de vídeo condicionado por texto, imagen o audio, con capacidad de generar también la pista de audio asociada. Esta variante no entrena ni modifica el modelo: únicamente convierte el layout a MLX y aplica cuantización de 8 bits, por lo que hereda íntegramente las capacidades y limitaciones del original. Su relevancia radica en que permite ejecutar generación de vídeo de 22 000 millones de parámetros en un Mac de sobremesa con 64 GB de memoria unificada, sin GPU dedicada ni servicios en la nube.

El paquete está pensado como complemento opcional del pack de 8 bits de Phosphene (ltx-2.5-mlx-q8): desbloquea el nivel de calidad "High", la función de extensión de clips y los keyframes. La licencia es la LTX-2.x Community License Agreement, con restricciones de uso comercial para entidades con ingresos anuales iguales o superiores a 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para generacion de video (LTX-2.5), convertido a MLX |
| Parametros totales | 22 000 millones (segun el nombre del fichero LoRA: 22b) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (transformer); LoRA en bf16 sin cuantizar |
| Idiomas soportados | en (ingles) |
| Licencia | ltx-2.x-community-license-agreement (uso comercial restringido por ingresos) |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 29,5 GB (transformer 8-bit 20,6 GB + LoRA 8,9 GB) |
| Modalidades de entrada | texto, imagen, audio |
| Modalidades de salida | video con audio |
| Resolucion de referencia | 1280x720 (nivel High) |
| Duracion de clip de referencia | 5 segundos |

## Arquitectura y entrenamiento

El modelo subyacente es LTX-2.5 de Lightricks, un transformer de difusión para generación de vídeo condicionada de forma multimodal (texto, imagen y audio) que produce simultáneamente vídeo y pista de audio. Esta variante MLX no introduce ningún entrenamiento nuevo: el autor indica explícitamente en el NOTICE que solo se ha realizado conversión de layout y cuantización, sin eliminar componentes ni reentrenar. El transformer incluido es la versión completa (no destilada) cuantizada a 8 bits, mientras que la LoRA destilada de Lightricks se mantiene en bf16 sin modificar.

La receta de calidad "High" es de dos etapas y emplea la LoRA destilada oficial (ltx-2.5-22b-distilled-lora-450) para reducir el número de pasos de muestreo. El runtime MLX procede del proyecto dgrauet/ltx-2-mlx (licencia MIT), y los scripts de conversión y cuantización (convert_ltx_mlx.py y quantize_ltx.py) forman parte del repositorio de Phosphene. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni las técnicas de alineación empleadas por Lightricks.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación de vídeo a partir de audio (audio-to-video).
- Generación conjunta de vídeo y audio a partir de texto (text-to-audio-video).
- Extensión de clips existentes (función "Extend").
- Generación con keyframes intermedios (función "Keyframes").
- Nivel de calidad "High" mediante receta de dos etapas con LoRA destilada.
- Ejecución local y offline en Apple Silicon mediante MLX.
- Soporte de LoRA (la propia destilada es un ejemplo de integración).
- Idioma de prompting: inglés.

## Casos de uso

- Prototipado rápido de vídeo publicitario: un equipo de marketing puede generar clips de 5 segundos a 720p en local para validar conceptos antes de producir en alta calidad, sin coste por API ni envío de material a terceros.
- Generación de vídeo con audio sincronizado para redes sociales: el modelo produce imagen y sonido en una sola pasada, lo que simplifica la creación de piezas cortas para formatos verticales u horizontales.
- Iteración sobre storyboards: a partir de una imagen clave (image-to-video) se pueden animar bocetos o frames de concepto y revisar el movimiento antes de comprometer recursos de producción.
- Doblaje y musicalización de clips existentes: la modalidad audio-to-video permite condicionar la generación visual a una pista de audio dada, útil para vídeos musicales o contenido locutado.
- Ampliación de metraje: la función Extend permite alargar un clip ya generado, lo que resulta práctico para crear transiciones o planos más largos sin regenerar desde cero.
- Trabajo en entornos con requisitos de confidencialidad: al ejecutarse de forma completamente offline en un Mac, es apto para estudios, sanidad o sector público que no pueden enviar material a servicios en la nube.
- Docencia e investigación en generación de vídeo: al ser un paquete MLX abierto con scripts de conversión y cuantización, sirve como base para experimentar con cuantización y recetas de muestreo en hardware de consumo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Clip de referencia | 5 s, nivel High, 1280x720 |
| Tiempo medio de render | 14 min 50 s (mediana) |
| Hardware de medida | Apple M4 Max |
| Muestra | 63 renders en 5 Macs, del 10 de agosto al 22 de octubre de 2026, incluida la carga del modelo |
| Memoria pico a High 720p | 49,7 GB |
| Memoria recomendada | 64 GB de memoria unificada |

No se han publicado resultados de benchmarks de calidad (FVD, CLIP score u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 64 GB recomendados para el nivel High a 720p (pico medido de 49,7 GB).
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4, M5); no hay soporte para CUDA ni ROCm en este paquete.
- Cabe en equipos de consumo Apple: sí, en configuraciones de 64 GB o superiores; los modelos con menos memoria no podrán ejecutar el nivel High a 720p.
- Despliegue: app Phosphene (macOS) o instalación mediante Pinokio; runtime MLX (dgrauet/ltx-2-mlx). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Almacenamiento: 29,5 GB para este add-on, más el pack de 8 bits base que debe instalarse en la misma carpeta.
- Latencia: mediana de 14 min 50 s por clip de 5 s a 720p en M4 Max; el throughput no se detalla para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5 High add-on (MLX, este) | 22 000 M | clip de 5 s a 720p | MLX safetensors 8-bit | LTX-2.x Community (comercial restringida) | Hugging Face, via Phosphene |
| LTX-2.5 original (Lightricks) | 22 000 M | no disponible | safetensors | LTX-2.x Community | Hugging Face, codigo en GitHub |
| ltx-2.5-mlx-q8 (mismo autor) | 22 000 M | no disponible | MLX safetensors 8-bit | LTX-2.x Community | Hugging Face, via Phosphene |

No se dispone de datos de benchmarks que permitan comparar la calidad de salida con alternativas de otros fabricantes; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Solo inglés: el prompt debe formularse en inglés; no hay soporte multilingüe declarado.
- Exclusivo de Apple Silicon: no se puede ejecutar en GPU NVIDIA, AMD ni en CPU convencional mediante este paquete.
- Requisito de memoria elevado: el nivel High a 720p necesita 64 GB de memoria unificada; por debajo, la calidad o la resolución deben reducirse.
- Licencia restrictiva: cualquier entidad con ingresos anuales de 10 millones de dólares o más necesita una licencia de pago de Lightricks para usos distintos del no comercial; la licencia debe propagarse con cualquier redistribución.
- Riesgo de alucinación visual y artefactos: como todo modelo generativo de vídeo, puede producir incoherencias temporales, anatomías incorrectas o texto ilegible; no se han publicado evaluaciones cuantitativas en la información disponible.
- Sesgos: no se documentan sesgos específicos, pero al heredar el modelo base y entrenarse presumiblemente con datos web, es esperable un sesgo cultural y demográfico hacia contenidos occidentales y en inglés.
- Dependencia de la app: el flujo recomendado está ligado a Phosphene, que gestiona la descarga y verificación de los ficheros; su uso fuera de la app requiere montar el runtime MLX manualmente.
- Sin garantías del autor del paquete: Phosphene es independiente de Lightricks y no ofrece soporte oficial sobre el modelo base.
- Fecha de referencia: los datos de rendimiento corresponden a mediciones de 2026 y pueden no reflejar el comportamiento en versiones posteriores de MLX o macOS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mrbizarro/ltx-2.5-mlx-hq
- Modelo base LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- Codigo de LTX-2: https://github.com/Lightricks/LTX-2
- Licencia LTX-2.x Community: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Runtime MLX: https://github.com/dgrauet/ltx-2-mlx
- Repositorio de Phosphene: https://github.com/mrbizarro/Phosphene
- Aplicacion Phosphene: https://phosphene.video
- Requisitos en Mac: https://phosphene.video/mac-requirements/
- Benchmarks: https://phosphene.video/benchmarks/
- Pack de 8 bits base: https://huggingface.co/Mrbizarro/ltx-2.5-mlx-q8
