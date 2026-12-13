# bonsaiai/FLUX.2-klein-4B

## Resumen

FLUX.2-klein-4B es un modelo de generación de imágenes texto-a-imagen desarrollado originalmente por Black Forest Labs. La versión aquí descrita, publicada por bonsaiai, es una conversión cuantizada de los pesos originales para su ejecución sobre unidades de procesamiento neuronal (NPU) de AMD, Apple y Qualcomm. El modelo base es un transformer de difusión (DiT) de 3.900 millones de parámetros con la forma de FLUX, acompañado de un codificador de texto Qwen3-4B que interpreta las instrucciones y un VAE propio de FLUX.2.

La relevancia de esta conversión reside en que permite ejecutar un modelo de difusión de casi 4.000 millones de parámetros en hardware de consumo sin GPU dedicada, aprovechando la NPU integrada de portátiles y equipos de sobremesa. La conversión mantiene licencia Apache-2.0 y ofrece exportaciones específicas para AMD XDNA2 (Strix Point y posteriores), Apple Neural Engine (todos los Mac con Core AI) y Qualcomm Hexagon (Snapdragon X y X2).

El modelo genera imágenes en 4 pasos sin guiado (guidance), soporta edición y composición a partir de imágenes de referencia, y está diseñado para ejecutarse exclusivamente mediante la librería bonsaiai, no siendo compatible con transformers, llama.cpp ni ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con forma FLUX + codificador de texto Qwen3-4B + VAE FLUX.2 |
| Parametros totales | 3.900 millones (DiT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion propia del exportador bonsaiai (LUT de 8 bits segun nombres de carpeta `lut8`); no se especifican otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Exportaciones propietarias de bonsaiai: `amd-npu2` (IRON), `coreai` (Core AI), `qnn-v73`/`qnn-v81` (Qualcomm HTP); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión de 3.900 millones de parámetros con la topología de FLUX, que actúa como generador de imágenes. El texto se procesa mediante un codificador Qwen3-4B, y la decodificación latente a píxeles corre a cargo del VAE de FLUX.2. La generación se realiza en 4 pasos sin guiado (guidance), lo que reduce el coste computacional frente a esquemas de muestreo más largos. El modelo soporta además edición y composición a partir de una, dos o tres imágenes de referencia.

La conversión de bonsaiai no reentrena el modelo: transforma los pesos originales (commit `e7b7dc27f91deacad38e78976d1f2b499d76a294` del repositorio de Black Forest Labs) a formatos ejecutables sobre NPU. Las exportaciones incluyen compilación anticipada para arquitecturas concretas (por ejemplo, `coreai-<chip>` para cada Neural Engine de Apple) y paquetes precompilados para los drivers HTP de Qualcomm, de modo que el equipo destino no necesita compilar ni descargar el checkpoint original. Los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de imágenes texto-a-imagen en resoluciones de 512 x 512 y 1024 x 1024.
- Generación en 4 pasos sin guiado, lo que reduce la latencia por imagen.
- Edición de imágenes a partir de una imagen de referencia (flag `--image`).
- Composición a partir de dos o tres imágenes de referencia.
- Ejecución sobre NPU de AMD (XDNA2), Apple (Neural Engine) y Qualcomm (Hexagon).
- Exportación única que cubre varias resoluciones en el mismo paquete (8 tamaños según el nombre del export de Core AI).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Generación de ilustraciones en portátiles sin GPU dedicada: el modelo se ejecuta sobre la NPU integrada de equipos con AMD Strix Point o Apple Silicon, generando una imagen de 1024 x 1024 en aproximadamente 29 s (AMD) o 41 s (Apple M1), lo que lo hace viable para flujos de trabajo creativos en movilidad.
- Edición rápida de imágenes de producto: con una imagen de referencia, el modelo produce una edición en torno a 1 minuto en NPU AMD, adecuado para iteraciones de catálogo o marketing sin depender de servicios en la nube.
- Composición multi-referencia para diseño gráfico: la capacidad de combinar dos o tres imágenes de referencia (47-56 s en AMD a 512 x 512) permite generar variaciones a partir de varios materiales de marca en un mismo equipo.
- Prototipado de conceptos visuales en estudios pequeños: al ejecutarse localmente con licencia Apache-2.0, equipos sin presupuesto para GPUs profesionales pueden generar borradores de ilustración en hardware de consumo.
- Generación de imágenes en entornos con requisitos de privacidad: al no requerir conexión a servicios externos, el modelo es apto para generar material visual con datos sensibles que no deben salir del equipo.
- Integración en aplicaciones de escritorio para macOS y Windows on Arm: los paquetes `coreai` y `qnn` permiten empaquetar la generación de imágenes dentro de aplicaciones nativas que aprovechan la NPU sin compilar el modelo en el equipo del usuario.
- Evaluación de modelos de difusión en NPU: investigadores pueden medir latencia y calidad de FLUX.2-klein-4B en distintas arquitecturas de NPU usando las exportaciones ya preparadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son latencias de inferencia por plataforma:

| Plataforma | Resolucion | Tarea | Latencia |
|---|---|---|---|
| AMD XDNA2 (Ryzen AI) | 1024 x 1024 | texto a imagen | ~29 s |
| AMD XDNA2 (Ryzen AI) | 512 x 512 | edicion con 1 referencia | ~1 min |
| AMD XDNA2 (Ryzen AI) | 512 x 512 | composicion con 2-3 referencias | 47-56 s |
| Apple Neural Engine (M1) | 1024 x 1024 | texto a imagen | ~41 s |
| Apple Neural Engine (M1) | 512 x 512 | texto a imagen | ~11 s |

## Requisitos de hardware

- Memoria mínima de máquina: 8 GB en todas las plataformas soportadas.
- Memoria en ejecución: 3,9 GB en AMD XDNA2; 4,9 GB en Apple Neural Engine y Qualcomm Hexagon.
- Descarga requerida: 16 GB en AMD XDNA2, 7,87 GB en Apple, 16 GB en Qualcomm (16,73 GB para qnn-v73 y 16,85 GB para qnn-v81 en disco).
- AMD: NPU XDNA2 (Strix Point y posteriores); Linux verificado, Windows a través de XRT no verificado.
- Apple: cualquier Mac con Core AI (macOS 27 o posterior); carpetas por chip para M1 a M5 y variantes c/s/d.
- Qualcomm: NPU Hexagon qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2) sobre Windows on Arm.
- No requiere GPU dedicada; no se soportan A100, H100 ni RTX 4090 mediante esta conversión.
- Despliegue exclusivo mediante la librería bonsaiai (`bonsaiai-image generate -m FLUX.2-klein-4B`); no compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX.
- Throughput estimado: aproximadamente 1 imagen cada 29-41 s a 1024 x 1024 según plataforma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion | Licencia | Ejecucion en NPU |
|---|---|---|---|---|---|
| FLUX.2-klein-4B (bonsaiai) | 3,9 B (DiT) | no disponible | 512 y 1024 | Apache-2.0 | Si (AMD, Apple, Qualcomm) |
| FLUX.2-klein-4B (original, Black Forest Labs) | 3,9 B (DiT) | no disponible | no disponible | Apache-2.0 | No (requiere GPU) |
| Alternativas de difusion de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de difusion en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo funciona con la librería bonsaiai; no es un modelo transformers, llama.cpp ni ONNX, y su `config.json` no es un config de transformers.
- La conversión está cuantizada, por lo que la calidad de imagen puede diferir de la del modelo original en precisión completa; no se documenta la magnitud de esa diferencia.
- La cobertura de plataformas es limitada: AMD XDNA2 en Linux (Windows sin verificar), Apple Core AI en macOS 27 o posterior, y Qualcomm Hexagon en Windows on Arm. No hay soporte para GPU NVIDIA o AMD convencionales.
- El tamaño de descarga es elevado (hasta 16,85 GB) pese a tratarse de un modelo de 3,900 millones de parámetros, debido a los formatos de exportación precompilados.
- No se documentan sesgos conocidos, comportamiento multilingüe ni riesgos específicos de alucinación visual en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar los términos del repositorio original de Black Forest Labs.
- Los paquetes Qualcomm dependen de la versión del driver HTP; un driver incompatible obliga a que el modelo se compile en el equipo.
- No se especifican limitaciones de longitud de prompt ni de idioma para el codificador Qwen3-4B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/FLUX.2-klein-4B
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Librería bonsaiai: https://github.com/shibukawa/bonsaiai
