# Enntity/Qwen4-35B-A3B-NVFP4-Sparkle

## Resumen

Qwen4-35B-A3B-NVFP4-Sparkle es un empaquetado cuantizado del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, preparado por Enntity para ejecutarse en Glitter, un motor de inferencia propio, sobre una única unidad NVIDIA DGX Spark. El paquete incluye el modelo en formato NVFP4 (con la torre de visión y la cabeza de salida en FP8), un drafter DFlash2 de RadixArk para decodificación especulativa, la tabla de n-gramas del modelo y el tokenizador original sin modificar.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según se deduce de la nomenclatura A3B. Está orientado a tareas image-text-to-text, es decir, comprensión y generación conjunta de texto e imágenes. La cuantización NVFP4 reduce el peso del repositorio a 44,1 GB, lo que permite su despliegue en hardware de una sola caja como el DGX Spark.

La relevancia de este paquete es operativa: no introduce un modelo nuevo, sino una distribución reproducible con manifiesto `sparkle.json` que incluye checksums SHA-256 por archivo, instalación mediante `glitter install qwen4` y ausencia de dependencia de TensorRT. Está pensado como el motor cognitivo por defecto de SparkLive en su perfil de una sola máquina cuando no se apunta a un modelo remoto. La licencia es Apache 2.0, igual que el modelo base y el drafter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con torre de visión; decodificación especulativa mediante drafter DFlash2 |
| Parámetros totales | 35.000 millones (según nomenclatura del modelo base) |
| Parámetros activos | aproximadamente 3.000 millones por token (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 para el cuerpo del modelo; FP8 para la cabeza de salida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.glit` (formato propietario de Glitter), `dflash2.safetensors` para el drafter, `ple_ngram.bin` para la tabla de n-gramas, tokenizador `tiktoken.model` |
| Tamaño del repositorio | 44,1 GB |
| Pipeline | image-text-to-text |
| Hardware objetivo | una NVIDIA DGX Spark |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, con capacidades multimodales de entrada imagen y texto. Este paquete no reentrena el modelo: conserva los pesos del modelo base cuantizados a NVFP4 y mantiene la torre de visión, mientras que la cabeza de salida se guarda en FP8. El tokenizador y la configuración de generación se incluyen sin cambios respecto al original.

La innovación técnica del paquete es la integración de un drafter DFlash2 de RadixArk para decodificación especulativa, que acelera la generación al proponer tokens que el modelo principal verifica en paralelo. Además, se incluye la tabla de n-gramas del modelo (`ple_ngram.bin`) leída desde disco, lo que sugiere un mecanismo de predicción o decodificación asistida por n-gramas. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se detalla si el drafter fue entrenado específicamente para esta cuantización o se reutiliza sin cambios, aunque la model card indica que se incluye "unchanged".

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Comprensión de imágenes mediante la torre de visión conservada en el paquete.
- Decodificación especulativa con el drafter DFlash2, orientada a reducir la latencia de generación.
- Decodificación asistida por tabla de n-gramas (`ple_ngram.bin`), cuyo funcionamiento exacto no se detalla.
- Ejecución en una sola unidad DGX Spark mediante el motor Glitter, sin dependencia de TensorRT.
- Instalación reproducible con verificación de checksums SHA-256 por archivo a través de `sparkle.json`.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la información proporcionada.

## Casos de uso

- Avatar conversacional en SparkLive: el paquete está diseñado como el "motor cognitivo" del avatar en el perfil de una sola máquina de SparkLive cuando no se configura un modelo remoto, combinando entrada de imagen y texto para interacción en tiempo real.
- Despliegue en una DGX Spark: al ocupar 44,1 GB y estar cuantizado a NVFP4, permite servir un MoE multimodal de 35.000 millones de parámetros en una única caja sin clúster multi-GPU.
- Inferencia de baja latencia con decodificación especulativa: el drafter DFlash2 permite generar respuestas más rápido en escenarios interactivos donde la latencia percibida es crítica, como asistentes por voz o chat en vivo.
- Procesamiento de documentos con imágenes: al aceptar image-text-to-text, puede extraer y razonar sobre contenido de capturas, formularios o diagramas en pipelines de automatización documental.
- Prototipado reproducible en investigación: el manifiesto con checksums y la instalación de un solo comando facilitan reproducir experimentos con una versión exacta de pesos y tokenizador.
- Evaluación de cuantización NVFP4: sirve como referencia para medir la degradación de calidad de un MoE multimodal al pasar a 4 bits en hardware Blackwell, comparándolo con la variante para el motor Atlas del mismo autor.
- Integración en herramientas propias mediante Glitter: al no depender de TensorRT, el paquete puede cargarse en el motor Glitter y usarse desde aplicaciones que ya lo integran, evitando fijar una versión concreta del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 44,1 GB en NVFP4 con cabeza en FP8; se necesita al menos esa cantidad de memoria unificada o de vídeo para cargar el paquete completo, más margen para el contexto y el drafter.
- GPU recomendada: NVIDIA DGX Spark (hardware objetivo declarado). El formato NVFP4 requiere soporte de esa precisión, propio de arquitecturas Blackwell.
- ¿Cabe en GPU de consumo? No hay información que confirme compatibilidad con RTX 4090 u otras GPU consumer; el formato NVFP4 y el tamaño de 44,1 GB apuntan a hardware profesional Blackwell.
- Opciones de despliegue: motor Glitter mediante `glitter install qwen4`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El paquete no incluye motores TensorRT.
- Latencia y throughput: no disponibles. La presencia del drafter DFlash2 sugiere una mejora de latencia frente a decodificación autoregresiva estándar, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Sparkle (este) | 35B totales, ~3B activos | no disponible | NVFP4 + FP8 | Apache 2.0 | Hugging Face, motor Glitter |
| Enntity/Qwen4-35B-A3B-NVFP4 | 35B totales, ~3B activos | no disponible | NVFP4 | Apache 2.0 | Hugging Face, motor Atlas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | pesos originales | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | safetensors | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y su drafter, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto que permitan contrastarlo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El paquete está atado al motor Glitter y al formato `.glit`; no es un checkpoint estándar de safetensors ni GGUF y no se puede cargar directamente en vLLM, llama.cpp u otros runtimes convencionales.
- El formato NVFP4 limita el hardware compatible; no hay evidencia de que funcione en GPU consumer o en arquitecturas anteriores a Blackwell.
- No se publican datos de benchmarks, por lo que no se puede cuantificar la pérdida de calidad frente al modelo base en FP16/BF16.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que impide planificar su uso en escenarios multilingües o de contexto largo sin pruebas propias.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; al ser un modelo multimodal, conviene validar sus salidas en producción, especialmente en tareas de OCR y razonamiento sobre imágenes.
- La licencia Apache 2.0 permite uso comercial, pero el archivo `NOTICE` recoge los avisos de los componentes upstream y las modificaciones de Enntity; conviene revisarlo antes de redistribuir.
- El drafter DFlash2 se incluye sin cambios y su licencia es Apache 2.0, pero no se detalla si su entrenamiento cubre los mismos idiomas o dominios que el modelo principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Enntity/Qwen4-35B-A3B-NVFP4-Sparkle
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante para el motor Atlas: https://huggingface.co/Enntity/Qwen4-35B-A3B-NVFP4
- Motor Glitter: https://github.com/Enntity/glitter
- Proyecto SparkLive: https://github.com/Enntity/sparklive
