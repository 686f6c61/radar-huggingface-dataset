# Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-OpenVINO

## Resumen

Ultimate-OCR-4-Autocorrect-OpenVINO es la distribución en formato OpenVINO IR del modelo Ultimate-OCR-4-Autocorrect, desarrollado por Lucasgitguy-co. El modelo original lee texto manuscrito a partir de imágenes y devuelve la transcripción con la ortografía y la gramática corregidas, combinando OCR y corrección lingüística en un único paso de inferencia. Esta variante ha sido exportada con optimum-intel para la tarea image-text-to-text y comprimida con NNCF, de modo que puede ejecutarse en CPU, GPU y NPU de Intel, así como en CPU de Apple silicon.

El interés de esta publicación es la eficiencia de despliegue: se ofrecen dos carpetas de pesos cuantizados, int4 (868 MiB) e int8 (1.096 MiB), frente al BF16 original. Según la model card, la versión int8 alcanza 84,4 de chrF en 100 bloques de test de GNHK y un 3,20 % de CER en 200 campos de FUNSD, cifras muy próximas a las del BF16 (85,0 chrF y 3,34 % CER). El modelo base declara linaje Qwen3.5 según las etiquetas del repositorio, aunque la model card no detalla la arquitectura interna ni el número de parámetros.

La licencia es Apache 2.0, lo que facilita el uso comercial. El repositorio tiene 23 descargas y ningún like en el momento de la consulta, y no se han publicado detalles sobre idiomas soportados ni sobre el proceso de entrenamiento en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); linaje Qwen3.5 según etiquetas; detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 (asimétrica, group size 128, data-free) e int8; BF16 como referencia original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (exportado con optimum-intel), subcarpetas int4/ e int8/ |

## Arquitectura y entrenamiento

El modelo es un sistema multimodal de imagen a texto que integra lectura de manuscrito y corrección ortográfica y gramatical en una sola pasada. La model card indica que el checkpoint original incluye una capa de multi-token-prediction en su configuración, pero los pesos entrenados no la contienen; para la exportación con optimum-intel se usó una copia de la configuración con `mtp_num_hidden_layers: 0` para evitar exportar esa cabeza con pesos aleatorios. El resto de pesos y ajustes se mantiene sin cambios respecto al modelo base.

La model card cita tres conjuntos de datos: radhakrishnadeshpande/gnhk-pagelevel, vklinhhh/iam_paragraph y nielsr/funsd. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO. La compresión se realizó con NNCF: la variante int4 es data-free (no requiere calibración), mientras que el repositorio incluye una carpeta `calibration/` con el conjunto de calibración, el conjunto de validación, resultados y comandos para las cuantizaciones dinámicas GGUF. La carpeta `training/` explica cómo se entrenó el modelo y cómo afinarlo.

## Capacidades

- Lectura de texto manuscrito a partir de imágenes, con salida de transcripción.
- Corrección ortográfica y gramatical integrada en la misma respuesta.
- Procesamiento de campos impresos y formularios (evaluado sobre FUNSD).
- Procesamiento de bloques de notas manuscritas (evaluado sobre GNHK).
- Inferencia multimodal de imagen a texto mediante el pipeline image-text-to-text.
- Ejecución en CPU, GPU y NPU de Intel, y en CPU de Apple silicon, gracias al backend OpenVINO.
- Soporte de decodificación greedy para resultados deterministas.
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking en la información disponible.

## Casos de uso

- Digitalización de notas manuscritas: el modelo transcribe bloques de escritura a mano y devuelve el texto ya corregido, lo que reduce el trabajo de post-edición en entornos de archivo y documentación.
- Procesamiento de formularios escaneados: con un CER del 3,20 % en los campos de FUNSD con int8, resulta adecuado para extraer datos de formularios administrativos y volcarlos a sistemas estructurados.
- Despliegue en equipos sin GPU dedicada: al ejecutarse en CPU y NPU de Intel, permite integrar OCR en portátiles y estaciones de trabajo convencionales sin infraestructura aceleradora.
- Aplicaciones de accesibilidad: transcripción de notas manuscritas a texto limpio para usuarios con dificultades de lectura o para convertir apuntes en contenido digital accesible.
- Preprocesado en pipelines documentales: la salida corregida puede alimentar motores de búsqueda, sistemas de gestión documental o bases de conocimiento sin una etapa separada de corrección ortográfica.
- Edición y revisión de manuscritos: el modelo devuelve el texto con la ortografía y gramática ajustadas, lo que sirve como primera pasada de revisión en flujos editoriales.
- Procesamiento en el borde (edge computing): el tamaño reducido de la variante int4 (868 MiB) facilita el despliegue en dispositivos con memoria limitada, siempre que se acepte la pérdida de precisión asociada.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en CPU con decodificación greedy:

| Versión | Tamaño | Compresión | chrF (100 bloques GNHK test) | CER (200 campos FUNSD) |
|---|---:|---|---:|---:|
| int4 | 868 MiB | pesos int4, data-free (asimétrica, group size 128) | 82,8 | 3,53 % |
| int8 | 1.096 MiB | pesos int8 | 84,4 | 3,20 % |
| BF16 original (referencia) | no disponible | sin compresión | 85,0 | 3,34 % |
| Cascada (Ultimate-OCR-4 + Qwen3.5-9B, referencia) | no disponible | no aplica | 83,3 | no disponible |

El chrF se mide frente a las referencias corregidas descritas en la model card principal (mayor es mejor). Los 100 bloques son una mitad con semilla fija de los 200 bloques de test de GNHK de la model card principal, y los campos de FUNSD son los usados desde la v2. La puntuación de int8 se obtuvo el 2026-12-08 en una CPU Apple M4 con el mismo script (782 s para GNHK, 180 s para FUNSD). La model card señala que int4 pierde 2,2 puntos de chrF en notas manuscritas y comete 5 errores de carácter más en campos impresos (96 frente a 91), por lo que recomienda usar int8 cuando sea posible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 868 MiB para int4 y 1.096 MiB para int8, según los tamaños de carpeta publicados; el BF16 original ocupa más y su tamaño exacto no está disponible.
- GPU recomendadas: no se especifican modelos concretos; el backend OpenVINO está orientado a CPU, GPU integrada y NPU de Intel, además de CPU de Apple silicon.
- GPU de consumo: el modelo está pensado para ejecutarse en CPU y NPU; no se documenta compatibilidad con GPU NVIDIA de consumo en esta variante.
- Opciones de despliegue: OpenVINO mediante optimum-intel (`OVModelForVisualCausalLM`), con selección de dispositivo CPU/GPU/NPU; también existen variantes GGUF (llama.cpp) y MLX en repositorios separados.
- Latencia y throughput: la model card reporta 782 s para la evaluación de GNHK y 180 s para FUNSD en una CPU Apple M4 con int8, pero no ofrece cifras de latencia por imagen ni de throughput en producción.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | chrF (GNHK) | CER (FUNSD) | Licencia |
|---|---|---:|---:|---:|---|
| Ultimate-OCR-4-Autocorrect-OpenVINO int8 | OpenVINO IR | 1.096 MiB | 84,4 | 3,20 % | Apache 2.0 |
| Ultimate-OCR-4-Autocorrect-OpenVINO int4 | OpenVINO IR | 868 MiB | 82,8 | 3,53 % | Apache 2.0 |
| Ultimate-OCR-4-Autocorrect (BF16 original) | safetensors | no disponible | 85,0 | 3,34 % | Apache 2.0 |
| Cascada Ultimate-OCR-4 + Qwen3.5-9B | no disponible | no disponible | 83,3 | no disponible | no disponible |

No se dispone de datos de otros modelos OCR comparables en la información proporcionada.

## Limitaciones y advertencias

- La variante int4 pierde precisión de forma medible: 2,2 puntos de chrF en manuscrito y 5 errores de carácter adicionales en campos impresos frente a int8.
- La model card recomienda int8 para producción; int4 queda por debajo de la cascada de dos modelos en notas manuscritas.
- La puntuación de int8 se obtuvo en una sola ejecución y la model card advierte que el proceso de evaluación se interrumpió por falta de memoria en la máquina de compilación, por lo que la cobertura de la evaluación puede ser parcial.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- No se detalla el número de parámetros ni la longitud de contexto, lo que dificulta estimar el comportamiento en documentos largos.
- La capa de multi-token-prediction del checkpoint original no está presente en los pesos entrenados; la exportación se hizo con una configuración modificada para no incluir pesos aleatorios.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los datasets de entrenamiento citados antes de un uso comercial a gran escala.
- El modelo está orientado a OpenVINO; para otros backends deben usarse los repositorios GGUF o MLX del mismo autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-OpenVINO
- Modelo original: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-MLX
- Lector literal Ultimate-OCR-4: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/ultimate-ocr-v4
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
