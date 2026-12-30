# ElohimElElyon/Qwen3.8-27B-NVFP4-QAD-GGUF

## Resumen

Qwen3.8-27B-NVFP4-QAD-GGUF es una conversión directa al formato GGUF del modelo nvidia/Qwen3.8-27B-NVFP4-QAD, publicada por el usuario ElohimElElyon en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text con aproximadamente 27.320 millones de parámetros, pensado para tareas de conversación con entrada de imagen y texto.

La particularidad de esta publicación no es el entrenamiento, sino el empaquetado: conserva sin recuantizar los pesos originales de NVIDIA en formato NVFP4 (con tamaño de grupo 16) y F8_E4M3, e incluye la cabeza MTP nativa y el codificador de visión en un GGUF separado (mmproj) en BF16. Esto permite ejecutar el modelo en llama.cpp y en metanoia.cpp, este último optimizado para ejecución half2 en NVIDIA Tesla P100 y Quadro GP100.

Es relevante ahora porque facilita llevar un modelo de más de 27.000 millones de parámetros con capacidades de visión a infraestructura con GPUs menos recientes y a entornos de inferencia local basados en GGUF, sin perder la precisión de la cuantización original de NVIDIA. La licencia es la NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text, con cabeza MTP y codificador de vision) |
| Parametros totales | 27.320.698.658 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (gs=16) y F8_E4M3 conservados sin recuantizar; codificador de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (campo license: other) |
| Formato de pesos | GGUF (`Qwen3.8-27B-NVFP4-QAD.gguf` 19.1 GB; `mmproj-Qwen3.8-27B-NVFP4-QAD-BF16.gguf` 931 MB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza multimodal image-text-to-text. Los metadatos indican que procede de nvidia/Qwen3.8-27B-NVFP4-QAD, cuyos pesos fueron entrenados con un método referido como QAD, e incluyen una cabeza MTP (multi-token prediction) nativa y el componente de visión separado en `mmproj`. La conversión a GGUF preserva los pesos NVFP4 con grupo de cuantización de 16 y los F8_E4M3 tal como los publicó NVIDIA, sin recuantización adicional.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni etapa de alineación (RLHF, DPO u otros). Tampoco hay información sobre innovaciones técnicas de inferencia como decodificación especulativa o atención lineal. El único mecanismo técnico documentado es el de la cuantización NVFP4/F8_E4M3 y la cabeza MTP.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`, con codificador de visión en `mmproj`).
- Inferencia multiformato: ejecutable en `llama.cpp` y en `metanoia.cpp`.
- Precisión reducida manteniendo la cuantización original de NVIDIA (NVFP4 gs=16 y F8_E4M3).
- Cabeza MTP incluida en el GGUF principal.
- Soporte de agentes y tool calling: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento explícito: no disponible.

## Casos de uso

- Inferencia local multimodal en GPUs antiguas: ejecutar el modelo en NVIDIA Tesla P100 o Quadro GP100 mediante metanoia.cpp aprovechando el pase half2, ya que la ruta NVFP4/Ollama/vLLM no está pensada para P100.
- Análisis de documentos con imagen: procesar capturas, escaneos o figuras acompañadas de preguntas en texto usando el `mmproj` BF16 como codificador de visión junto al modelo principal.
- Asistentes de conversación con contexto visual: chatbots que reciben una imagen y mantienen diálogo en múltiples turnos, aprovechando el formato GGUF para despliegue ligero con `llama.cpp`.
- Prototipado de pipelines visión-lenguaje en investigación: evaluación rápida de un modelo de 27B cuantizado sin requerir un servidor de inferencia completo, usando los pesos originales de NVIDIA sin recuantización adicional.
- Integración en aplicaciones de escritorio o locales: empaquetar los dos GGUF (19.1 GB + 931 MB) en herramientas de escritorio basadas en llama.cpp sin dependencias de nube.
- Benchmarking de cuantización NVFP4 frente a otras cuantizaciones GGUF: servir como referencia para medir el impacto de NVFP4/F8_E4M3 frente a Q4/Q8 en tareas de visión y texto.
- Despliegue en entornos con VRAM limitada: al ocupar ~20 GB totales, puede ejecutarse en GPUs de 24 GB o en configuraciones con offloading de capas en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB en total considerando `Qwen3.8-27B-NVFP4-QAD.gguf` (19.1 GB) y el `mmproj` BF16 (931 MB); con KV cache y overhead, se recomienda al menos 24 GB de VRAM para inferencia completa en GPU.
- GPUs objetivo declaradas por el autor: NVIDIA Tesla P100 y Quadro GP100 mediante `metanoia.cpp` (ruta half2).
- Compatibilidad GPU consumer: modelos con 24 GB de VRAM (por ejemplo, RTX 3090/4090) son el escenario realista; no hay datos de ejecución en GPUs de 8-12 GB.
- Opciones de despliegue: `llama.cpp` y `metanoia.cpp` (repositorio de ElohimElElyon); la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se documenta soporte para vLLM, TGI ni Ollama con NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motivo de comparacion |
|---|---|---|---|---|---|
| ElohimElElyon/Qwen3.8-27B-NVFP4-QAD-GGUF | 27.32B | no disponible | GGUF (NVFP4, F8_E4M3, BF16 mmproj) | nvidia-open-model-license | Modelo de esta ficha |
| nvidia/Qwen3.8-27B-NVFP4-QAD | 27.32B | no disponible | Pesos originales NVIDIA (NVFP4/QAD) | nvidia-open-model-license | Modelo base del que deriva |
| Otras publicaciones GGUF de Qwen3.8-27B | no disponible | no disponible | GGUF | no disponible | No hay datos en la informacion proporcionada |
| Alternativas multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos: no disponibles; no hay informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como modelo multimodal conversacional, es esperable en tareas de imagen-texto, pero no hay mediciones publicadas.
- Idiomas soportados: no declarados, por lo que no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible; impide planificar escenarios de contexto largo.
- Licencia: NVIDIA Open Model License; es necesario revisar sus terminos para uso comercial, ya que el campo del Hub figura como `license: other`.
- La publicacion es una conversion comunitaria del modelo de NVIDIA; no procede del equipo original. La precision de la conversion GGUF frente a los pesos originales no esta verificada en la tarjeta.
- Compatibilidad limitada a `llama.cpp` y `metanoia.cpp`; la etiqueta `nvfp4` implica que motores sin soporte NVFP4 no podran cargar los pesos tal cual.
- El modelo tiene 0 likes y ~1085 descargas con fecha de creacion reciente (diciembre de 2026): existe poco feedback comunitario sobre su comportamiento real.
- La cabeza MTP incluida puede no ser aprovechada por todos los backends.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ElohimElElyon/Qwen3.8-27B-NVFP4-QAD-GGUF
- Modelo base (NVIDIA): https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD
- Backend metanoia.cpp (repositorio del autor): https://github.com/ElohimElElyon/metanoia.cpp
