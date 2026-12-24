# Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-OpenVINO

## Resumen

Ultimate-OCR-4-Autocorrect-OpenVINO es la variante en formato OpenVINO IR del modelo Ultimate-OCR-4-Autocorrect, desarrollado por Lucasgitguy-co. Se trata de un modelo de visión-lenguaje (pipeline `image-text-to-text`) especializado en reconocimiento óptico de caracteres sobre escritura manuscrita e impresa, con corrección ortográfica y gramatical integrada en la propia salida. El modelo base está construido sobre Qwen3.5 y se distribuye aquí exportado con optimum-intel y comprimido con NNCF en dos cuantizaciones (int8 e int4).

Su relevancia práctica radica en que permite ejecutar la tarea completa de OCR más autocorrección en hardware Intel (CPU, GPU y NPU) y en CPU de Apple silicon, sin necesidad de GPU dedicada. El repositorio ocupa 1,7 GB y contiene las carpetas `int4/` (868 MiB) e `int8/` (1.096 MiB). Está orientado exclusivamente al idioma inglés según las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en Qwen3.5 (pipeline `image-text-to-text`), exportada a OpenVINO IR |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos int8) e int4 (pesos int4, data-free, asimetrica, group size 128) |
| Idiomas soportados | Ingles (etiqueta `language: en` en el repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (exportado con optimum-intel, comprimido con NNCF) |

## Arquitectura y entrenamiento

El modelo es un vision-language de tipo imagen-texto que toma una imagen de documento y genera texto. Según la model card, el checkpoint base declara una capa de multi-token prediction, pero los pesos entrenados no la contienen: la exportación se realizó con una copia de la configuración con `mtp_num_hidden_layers: 0` para evitar exportar esa cabeza con pesos aleatorios. El resto de pesos y ajustes se mantienen sin cambios.

Los datasets citados en las etiquetas son `radhakrishnadeshpande/gnhk-pagelevel`, `vklinhhh/iam_paragraph` y `nielsr/funsd`, orientados a escritura manuscrita y a campos de formularios. No se detalla el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La compresión se realizó con NNCF: int4 con cuantización data-free, asimétrica y con group size 128; int8 con pesos en int8. La model card menciona además que la carpeta `calibration/` del repositorio contiene el conjunto de calibración y los comandos usados para los cuantizados dinámicos de GGUF.

## Capacidades

- Reconocimiento de escritura manual e impresa a partir de imágenes de documentos.
- Corrección ortográfica y gramatical integrada en la transcripción de salida.
- Procesamiento de bloques de página (GNHK) y de campos de formulario (FUNSD).
- Prompting estructurado mediante utilidades del repositorio (`PROMPTS`, `prepare_image`, `raw_prompt`).
- Inferencia en CPU, GPU y NPU de Intel, y en CPU de Apple silicon.
- Generación determinista con decodificación greedy en las evaluaciones publicadas.
- No se documentan capacidades de tool calling, agentes o multimodalidad de audio.

## Casos de uso

- Digitalización de notas manuscritas: procesar páginas escaneadas y obtener texto corregido directamente, evitando un paso posterior de corrección ortográfica.
- Extracción de campos de formularios: aplicar el modelo a formularios escaneados (tipo FUNSD) para recuperar valores de campos con tolerancia a errores de reconocimiento (CER del 3,20 % en int8 sobre 200 campos).
- Archivado documental en entornos sin GPU: desplegar la variante int8 en servidores con CPU Intel o Apple silicon, donde el formato OpenVINO ofrece aceleración nativa.
- Aplicaciones de accesibilidad: transcribir anotaciones manuscritas en dispositivos con NPU Intel integrada.
- Preprocesado para pipelines RAG: convertir documentos escaneados en texto limpio y corregido antes de indexarlo.
- Digitalización de libretas y apuntes con cuantización int4: usar la variante de 868 MiB cuando el espacio en disco o en memoria es crítico, aceptando la pérdida de calidad documentada.

## Benchmarks y rendimiento

| Variante | Tamano | chrF (100 bloques GNHK test) | CER (200 campos FUNSD) |
|---|---:|---:|---:|
| `int4/` | 868 MiB | 82,8 | 3,53 % |
| `int8/` | 1.096 MiB | 84,4 | 3,20 % |
| BF16 original | no disponible | 85,0 | 3,34 % |
| Cascada (Ultimate-OCR-4 + Qwen3.5-9B) | no disponible | 83,3 | no disponible |

Los datos provienen de `ov-eval.json` y de la model card, evaluados en CPU con decodificación greedy. La evaluación de int8 se ejecutó el 2026-12-08 en una CPU Apple M4 (782 s para GNHK y 180 s para FUNSD). La model card señala una contradicción interna: por un lado indica que int4 pierde 2,2 puntos de chrF respecto al BF16 y queda ligeramente por debajo de la cascada de dos modelos; por otro, que la ejecución de evaluación de int8 se detuvo por falta de memoria y que int8 no tiene puntuación en ese punto, pese a figurar en la tabla. Para Ultimate-OCR-4 (modelo base), int8 igualó al original en escritura (2,99 % frente a 2,98 % CER) e int4 empeoró 0,33 puntos.

## Requisitos de hardware

- Inferencia en CPU Intel (x86), GPU y NPU Intel a través de OpenVINO, y en CPU de Apple silicon.
- Tamaño en disco de los pesos: 868 MiB (int4) y 1.096 MiB (int8); el repo completo ocupa 1,7 GB.
- VRAM/RAM estimada en inferencia: no disponible de forma explícita; la model card indica que una ejecución de evaluación de int8 se detuvo por falta de memoria, lo que sugiere requisitos de memoria superiores a los disponibles en la máquina de evaluación.
- No requiere GPU dedicada; no se publican recomendaciones de GPU concretas (A100, H100, RTX 4090).
- Tiempos medidos en Apple M4: 782 s para 100 bloques GNHK y 180 s para 200 campos FUNSD con int8.
- Despliegue mediante `optimum.intel.OVModelForVisualCausalLM` con `subfolder="int8"` o `"int4"` y `device="CPU"`; existen además variantes GGUF y MLX en repositorios separados.

## Comparativa con modelos similares

| Variante | Formato | Tamano | Calidad (chrF GNHK / CER FUNSD) |
|---|---|---:|---|
| Ultimate-OCR-4-Autocorrect-OpenVINO int8 | OpenVINO IR | 1.096 MiB | 84,4 / 3,20 % |
| Ultimate-OCR-4-Autocorrect-OpenVINO int4 | OpenVINO IR | 868 MiB | 82,8 / 3,53 % |
| Cascade (Ultimate-OCR-4 + Qwen3.5-9B) | no disponible | no disponible | 83,3 / no disponible |
| Ultimate-OCR-4 (lector literal) | no disponible | no disponible | no disponible |

Las variantes GGUF y MLX del mismo modelo base existen en repositorios separados, pero no se aportan métricas comparativas para ellas en la información disponible.

## Limitaciones y advertencias

- El int4 presenta una pérdida de 2,2 puntos de chrF en escritura manuscrita y 5 errores de carácter adicionales en campos impresos (96 frente a 91) respecto a int8; la model card recomienda usar int8 cuando sea posible.
- La información sobre la evaluación de int8 es contradictoria: aparece en la tabla de resultados y, a la vez, se indica que la ejecución se detuvo por falta de memoria.
- El soporte de idiomas se limita al inglés según las etiquetas del repositorio.
- No se detallan sesgos conocidos, riesgo de alucinación ni tamaño de contexto.
- Licencia Apache 2.0, sin restricciones adicionales documentadas para uso comercial.
- La exportación emplea una configuración modificada (`mtp_num_hidden_layers: 0`) respecto al checkpoint base.
- El repositorio tiene un uso muy bajo (43 descargas, 0 likes), por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-MLX
- Lector literal Ultimate-OCR-4: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Repositorio de código y evaluación: https://github.com/Gitguy268/ultimate-ocr-v4
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
