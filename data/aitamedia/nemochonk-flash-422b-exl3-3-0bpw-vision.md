# aitamedia/NemoChonk-Flash-422B-EXL3-3.0bpw-vision

## Resumen

NemoChonk-Flash-422B-EXL3-3.0bpw-vision es un paquete de parcheo (patch pack) publicado por aitamedia que permite dotar de capacidad de visión oficial a la cuantización EXL3 de 3,0 bits por peso del modelo NemoChonk-Flash-422B-A24B-Preview, distribuido originalmente por Mia-AiLab. No es un modelo completo: contiene únicamente la torre de visión en BF16 extraída del checkpoint oficial de Mistral (`mistralai/NemoChonk-Flash-422B-A24B-Preview`), el índice de pesos injertado, el `params.json` con el bloque del codificador visual y un script idempotente para reproducir el injerto sin descargar ficheros completos.

El modelo base es un transformer multimodal de la familia Mistral con 422 000 millones de parámetros totales y 24 000 millones activos, típico de una arquitectura Mixture-of-Experts (MoE), cuantizado con EXL3 (ExLlamaV3) a 3,0 bpw. La torre de visión es de la familia Pixtral (30 capas, dimensión oculta 2048, parches de 14 px, fusión espacial 2 y tamaño máximo de imagen 1540 px). El paquete está orientado al despliegue en DGX Spark GB10, con reglas de servicio y optimizaciones HLX (HyperFlare m5-flash) documentadas en un repositorio de recetas.

Su relevancia inmediata es práctica: permite añadir visión multimodal a una cuantización ultra-baja de un modelo de 422B sin reentrenar ni recuantizar, algo útil en entornos de memoria limitada. La licencia es la mistral-research-license, lo que restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Mixture-of-Experts (MoE) y torre de visión Pixtral |
| Parámetros totales | 422 000 millones (según nombre del modelo) |
| Parámetros activos | 24 000 millones (según nombre del modelo, A24B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 a 3,0 bits por peso (modelo base); torre de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | mistral-research-license |
| Formato de pesos | safetensors (shards ) + `model.safetensors.index.json`; pesos MTP en `model-mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de la familia Mistral con 422B de parámetros totales y 24B activos por token. La cuantización EXL3 (ExLlamaV3) a 3,0 bpw reduce las matrices de pesos de la red troncal a muy baja precisión manteniendo la del codificador visual en BF16, ya que la torre de visión es altamente sensible a la cuantización. El paquete no incluye la red troncal, solo los 276 tensores BF16 de la torre de visión (3 394 281 472 bytes) extraídos por rangos byte-exactos del shard 13 del checkpoint oficial de Mistral, más el índice recomputado (tamaño total de referencia 175 431 667 914 bytes).

La torre de visión emplea la arquitectura Pixtral: 30 capas, dimensión oculta 2048, parches de 14×14 píxeles, fusión espacial 2×2 y tokens especiales de imagen con IDs 10 (imagen), 12 (break) y 13 (end). El modelo base incluye además una capa de predicción multi-token (MTP) para decodificación especulativa, servida a través de `model-mtp.safetensors` con SHA256 verificado (`dce87375…23816`, 6 521 895 112 bytes).

No se dispone de información sobre el dataset de entrenamiento, número de tokens vistos, composición del corpus ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento a gran escala mediante el modelo MoE de 422B totales.
- Procesamiento de imágenes mediante la torre de visión Pixtral injertada: clasificación visual, descripción, comprensión de escenas y preguntas sobre imágenes.
- Razonamiento multi-paso y capacidad de agente derivada del modelo base.
- Decodificación especulativa mediante predicción multi-token (MTP) si se sirve con `--mtp-draft-tokens >= 1`.
- Soporte para despliegue en topologías TP2 sobre dos nodos DGX Spark GB10.
- Capacidades de imagen limitadas a 1 024 parches por imagen (aproximadamente 448×448 píxeles) en el perfil compacto de visión de GB10.
- No se documentan capacidades de tool calling, function calling ni audio en la información disponible.

## Casos de uso

- Inspección visual de documentos en entornos de memoria limitada: usar el paquete para dotar de visión a una cuantización EXL3 de 3 bpw de un modelo 422B, permitiendo describir facturas o formularios en hardware tipo DGX Spark sin necesidad de servir el checkpoint completo en BF16.
- Asistente multimodal en local sobre DGX Spark GB10: desplegar el modelo con el perfil compacto de visión (hasta 1 024 parches por imagen) para tareas de pregunta-respuesta sobre capturas de pantalla o fotografías en un entorno sin conexión a la nube.
- Generación de descripciones accesibles: producir alt-text para catálogos de imágenes verificando la torre de visión Pixtral con las pruebas de color y patrones documentadas por el autor.
- Filtrado de contenido visual en pipelines de datos: clasificar imágenes en lotes mediante `graft_vision.py` para preparar conjuntos de datos que requieran moderación o etiquetado.
- Prototipos de agentes visuales con decodificación especulativa: activar MTP (`model-mtp.safetensors` con verificación SHA256) para reducir latencia en interacciones iteradas sobre imágenes.
- Evaluación comparativa de cuantizaciones EXL3 con y sin torre de visión: usar el script idempotente para producir dos versiones del modelo y medir la degradación introducida por la cuantización en tareas visuales.
- Integración en pipelines de investigación con servidores HyperFlare: reproducir la configuración de servicio documentada (`quantize_nvfp4=False` para la torre) en despliegues TP2 sobre dos GB10.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para la red troncal cuantizada EXL3 a 3 bpw en un modelo 422B: aproximadamente 160-180 GB de pesos según el tamaño de índice reportado (175,4 GB). La torre de visión en BF16 ocupa 3,4 GB adicionales.
- GPU recomendadas para el modelo completo: DGX Spark GB10 (el autor valida TP2 sobre dos nodos), H100/H200 en configuraciones multi-GPU, o A100-80GB en paralelo para servir el estado cuantizado.
- No cabe en GPU de consumo (RTX 4090, 24 GB) salvo despliegues parciales de la torre de visión aislada.
- La capa MTP requiere `model-mtp.safetensors` (6,5 GB) y soporte del motor de servicio para `--mtp-draft-tokens`.
- Opciones de despliegue: HyperFlare m5-flash (referencia del autor) sobre DGX Spark GB10; también previsiblemente exllamav3 y llama.cpp si soportan EXL3, y vLLM únicamente si el formato EXL3 se ha integrado en el motor.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-EXL3-3.0bpw-vision | 422B / 24B activos | No disponible | Sí (Pixtral, 1 024 parches) | mistral-research-license | Hugging Face (solo parche) |
| NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw | 422B / 24B activos | No disponible | No (modelo base sin torre) | mistral-research-license | Hugging Face (Mia-AiLab) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B activos | No disponible | Sí (oficial) | mistral-research-license | Hugging Face |
| mistralai/Pixtral-Large | 123B | No disponible | Sí | Mistral Research License | Hugging Face |

La ventaja de este paquete frente al modelo base de Mia-AiLab es la incorporación de la torre de visión oficial sin recuantizar. Frente a Pixtral-Large, ofrece un total de parámetros muy superior a costa de una cuantización agresiva a 3 bpw.

## Limitaciones y advertencias

- Este repositorio no es un modelo utilizable por sí mismo: es un conjunto de parches que debe injertarse sobre `Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw`. Servir los ficheros tal cual sin aplicar el injerto no funcionará.
- Licencia `mistral-research-license`: restringe el uso comercial. Revisar los términos completos antes de cualquier despliegue productivo.
- Resolución visual muy limitada a 1 024 parches (~448×448 px) en el perfil compacto de GB10; tareas que requieran leer texto pequeño o detalles finos pueden degradarse.
- La torre de visión en BF16 no debe cuantizarse a NVFP4 (`quantize_nvfp4=False`), bajo riesgo de degradación visual.
- El rendimiento exacto de la cuantización EXL3 a 3 bpw no está contrastado con benchmarks públicos; la fidelidad frente al modelo BF16 no está medida.
- La capa MTP exige verificar SHA256 antes de servir; un `model-mtp.safetensors` incorrecto puede corromper la decodificación especulativa.
- No hay datos sobre sesgos, alucinaciones o comportamiento multilingüe del pack.
- Repositorio con 0 descargas y 0 likes en el momento de redactar: sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aitamedia/NemoChonk-Flash-422B-EXL3-3.0bpw-vision
- Modelo base del que se extrae la torre: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Modelo sobre el que se injerta: Mia-AiLab `NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw` (Hugging Face, autoría de Mia-AiLab)
- Recetas de servicio y método de injerto: https://github.com/styles01/sparkrun-recipes (directorio `packs/nemochonk-flash-422b-exl3-3.0bpw/`)
