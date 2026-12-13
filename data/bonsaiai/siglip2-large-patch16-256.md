# bonsaiai/siglip2-large-patch16-256

## Resumen

SigLIP 2 Large (patch16-256) es un modelo de visión-lenguaje desarrollado originalmente por Google, diseñado para tareas de clasificación de imágenes zero-shot y alineamiento imagen-texto. Esta ficha concreta, publicada por bonsaiai, no es el modelo original en formato transformers, sino una conversión cuantizada de los pesos de `google/siglip2-large-patch16-256` para ejecutarse directamente sobre unidades de procesamiento neuronal (NPU) de AMD, Apple y Qualcomm.

El repositorio contiene exclusivamente los artefactos necesarios para que la herramienta bonsaiai ejecute el modelo en hardware NPU sin necesidad de conversión previa. No es un modelo transformers, ni llama.cpp, ni ONNX: el `config.json` incluido es la lista de contenidos de bonsaiai, no una configuración de transformers.

Su relevancia radica en que permite desplegar un modelo SigLIP 2 Large en aceleradores de consumo (Ryzen AI, Apple Neural Engine, Snapdragon X) con requisitos de memoria moderados (1,1-1,7 GB en ejecución) y descargas de entre 1,78 y 1,85 GB, lo que facilita la clasificación de imágenes zero-shot en el borde sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-lenguaje, transformer de doble torre); exportada para NPU |
| Parametros totales | no disponible (modelo base SigLIP 2 Large; el repositorio no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; resolución de entrada 256 x 256) |
| Tipos de cuantizacion | pesos cuantizados para NPU (export IRON para AMD, Core AI para Apple, QNN para Qualcomm); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | exportaciones propietarias de bonsaiai: `amd-xdna2` (IRON), `coreai` (Core AI), `qnn-v73` / `qnn-v81` (Qualcomm Hexagon); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es SigLIP 2 Large con parches de 16 píxeles y entrada de 256 x 256, una arquitectura de doble torre (imagen y texto) entrenada para alineamiento imagen-texto y clasificación zero-shot. La model card de este repositorio no aporta detalles sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO); esa información corresponde a la card de `google/siglip2-large-patch16-256`.

La innovación de esta publicación es la conversión: los pesos originales se han cuantizado y exportado a formatos específicos de NPU. Para AMD se ofrece una exportación IRON (`amd-xdna2`, 1,85 GB); para Apple, una exportación Core AI (1,78 GB) compilada en el Mac la primera vez o precompilada por chip (`coreai-<chip>`: h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d); para Qualcomm, paquetes QNN para Hexagon v73 (Snapdragon X) y v81 (Snapdragon X2), de 1,80 GB cada uno, con contextos ya compilados por el driver del HTP. El repositorio incluye también `original/OWNER/NAME` con los ficheros pequeños (configuraciones, tokenizadores) de los repositorios originales, no sus pesos.

## Capacidades

- Clasificación de imágenes zero-shot: asigna etiquetas de texto a imágenes sin entrenamiento específico, pipeline declarado del modelo.
- Alineamiento imagen-texto: genera embeddings de imagen y de texto en un espacio común, útiles para búsqueda y similitud.
- Etiquetado de imágenes mediante la orden `bonsaiai-image label -m siglip2-large-patch16-256`.
- Ejecución sobre NPU sin conversión previa: bonsaiai descarga solo la carpeta que corresponde al NPU de la máquina.
- Descarga selectiva por carpeta (por ejemplo, `hf download bonsaiai/siglip2-large-patch16-256 --include "amd-xdna2/*"`).
- No se documentan en esta card capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, audio ni modo thinking.

## Casos de uso

- Clasificación de imágenes zero-shot en el borde: usar el modelo para etiquetar imágenes con categorías definidas en texto sin reentrenar, aprovechando su ejecución en NPU de bajo consumo.
- Etiquetado automático de catálogos fotográficos: procesar lotes de imágenes en un portátil con Ryzen AI o Apple Silicon y asignar etiquetas descriptivas para organizar bibliotecas.
- Filtrado de contenido visual: clasificar imágenes entrantes en un pipeline local (por ejemplo, moderación o triaje) con categorías configurables por texto.
- Búsqueda semántica de imágenes: generar embeddings de imagen y texto para un índice de búsqueda por similitud en aplicaciones de escritorio.
- Prototipado en Windows on Arm: desplegar clasificación de imágenes en equipos Snapdragon X mediante los paquetes QNN v73/v81 sin compilar nada en la máquina.
- Investigación en eficiencia de NPU: comparar el mismo modelo SigLIP 2 Large ejecutado en XDNA2, Neural Engine y Hexagon empleando los distintos exports incluidos.
- Aplicaciones de accesibilidad o inventario visual en dispositivos sin GPU dedicada, donde los 1,1-1,7 GB de memoria en ejecución encajan en máquinas de 16 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria en ejecución: 1,7 GB en AMD Ryzen AI NPU (XDNA2) y Qualcomm Hexagon; 1,1 GB en Apple Neural Engine.
- Descarga: 1,85 GB en AMD y Qualcomm; 1,78 GB en Apple.
- Memoria mínima de máquina que bonsaiai considera para seleccionar el modelo: 16 GB.
- AMD: Ryzen AI NPU XDNA2 (Strix Point y posteriores); Linux comprobado, Windows mediante XRT aún no comprobado.
- Apple: cualquier Mac con Core AI y macOS 27 o posterior; carpetas por chip para M1 a M5 y variantes.
- Qualcomm: Hexagon NPU qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2) sobre Windows on Arm.
- No se especifican GPU dedicadas (A100, H100, RTX 4090): el modelo está pensado para NPU, no para CUDA.
- Despliegue: exclusivamente mediante la herramienta bonsaiai (no transformers, llama.cpp, Ollama, vLLM ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| bonsaiai/siglip2-large-patch16-256 | no disponible (SigLIP 2 Large) | imagen 256 x 256 | exports NPU bonsaiai | apache-2.0 | solo bonsaiai (NPU AMD/Apple/Qualcomm) |
| google/siglip2-large-patch16-256 | no disponible (SigLIP 2 Large) | imagen 256 x 256 | safetensors (transformers) | apache-2.0 | transformers, GPU/CPU |
| google/siglip2-base-patch16-256 | no disponible (SigLIP 2 Base) | imagen 256 x 256 | safetensors (transformers) | apache-2.0 | transformers, GPU/CPU |

La diferencia principal frente al modelo original es el formato y el destino de ejecución: esta versión solo funciona con bonsaiai sobre NPU, mientras que el original se ejecuta con transformers en GPU o CPU. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Los ficheros solo funcionan con la herramienta bonsaiai; no son compatibles con transformers, llama.cpp ni ONNX.
- El `config.json` incluido no es una configuración de transformers, sino la lista de contenidos de bonsaiai.
- El modelo está limitado a clasificación zero-shot y embeddings imagen-texto; no genera texto ni soporta tool calling.
- No se documentan idiomas soportados ni sesgos conocidos en esta card; deben consultarse en la card del modelo base.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de etiquetas incorrectas en clasificación zero-shot; no hay métricas publicadas aquí.
- La licencia apache-2.0 se hereda del modelo base y cubre los pesos derivados cuantizados.
- Soporte de plataformas parcial: Windows mediante XRT en AMD aún no comprobado; Apple requiere macOS 27 o posterior.
- Requiere máquinas de al menos 16 GB de memoria según el criterio de selección de bonsaiai.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/siglip2-large-patch16-256
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-256
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
