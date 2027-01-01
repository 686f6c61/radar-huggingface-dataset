# IteraCompute/Unlimited-OCR-NVFP4

## Resumen

Unlimited-OCR-NVFP4 es una cuantización de pesos en NVFP4 (formato FP4 de OCP, 4 bits) del modelo baidu/Unlimited-OCR, distribuida por IteraCompute. El modelo original es un modelo de visión-lenguaje (VLM) orientado a OCR y comprensión de documentos de Baidu, con arquitectura `UnlimitedOCRForCausalLM` que combina un backbone visual SAM, un codificador de visión y un proyector con un decodificador de OCR.

La cuantización reduce el artefacto de 6,21 GiB a 2,83 GiB (-54,4%), con el objetivo de habilitar la inferencia en una única GPU de consumo con 8 GB de VRAM. Para preservar la calidad, IteraCompute mantiene en BF16/FP32 nativo los módulos sensibles (SAM, codificador de visión, proyector, embeddings, `lm_head` y capas de normalización), que suman 1,51 GiB del total.

Es relevante ahora porque permite desplegar un VLM de OCR de gran calidad en hardware de consumo usando vLLM y el formato `compressed-tensors`, algo que con los pesos BF16 originales no era posible en GPUs de 8 GB. La licencia MIT se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM para OCR: `UnlimitedOCRForCausalLM` (backbone visual SAM + codificador de vision + proyector + decodificador de OCR) |
| Parametros totales | no disponible (el autor advierte que el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16) con `compressed-tensors`; 2.163 matrices lineales cuantizadas; modulos sensibles en BF16/FP32 |
| Idiomas soportados | en, zh |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (`compressed-tensors`), 1 shard, 3,1 GB en el repo (2,83 GiB medidos) |

## Arquitectura y entrenamiento

El modelo base, baidu/Unlimited-OCR, es un VLM de OCR con arquitectura `UnlimitedOCRForCausalLM` que integra un backbone visual SAM (`model.sam_model.*`), un codificador de visión (`model.vision_model.*`), un proyector, separadores de vista (`view_seperator`) y `image_newline`, y un decodificador de lenguaje. El repositorio cuantizado mantiene estos componentes y el resto de capas sensibles en BF16/FP32 nativo, mientras que las 2.163 matrices lineales restantes se empaquetan en NVFP4 (1,32 GiB empaquetados).

La cuantización es de tipo weight-only W4A16 y se verificó mediante SQNR de reconstrucción offline por tensor (media de 20,440 dB, mínimo de 20,41 dB, equivalente a un RMSE del 9,51%), comprobaciones de integridad estructural y verificación de ausencia de valores NaN e Inf. Se fija la revisión upstream `17613a82366d5139300f00cf8984aef90dbfe57f`. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) y comprensión de documentos mediante entrada de imagen y texto.
- Generación de texto conversacional a partir de imágenes (pipeline `image-text-to-text`).
- Extracción de características (`feature-extraction`).
- Soporte multilingüe limitado a inglés (en) y chino (zh).
- Integración con vLLM mediante el formato `compressed-tensors`.
- Inferencia en una única GPU de consumo con 8 GB de VRAM.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, audio o modo de pensamiento.

## Casos de uso

- Digitalización de documentos en local: ejecución en una GPU de consumo de 8 GB para procesar facturas, formularios y PDFs escaneados en inglés y chino con un solo dispositivo.
- Pipeline de gestión documental: extracción automática de texto y estructura de documentos en entornos con restricciones de hardware o presupuesto, aprovechando el formato NVFP4 compatible con vLLM.
- OCR de documentos largos en chino: el modelo base está orientado a OCR de documentos extensos y soporta chino, algo útil para digitalizar archivos empresariales y archivos históricos.
- Servicio de extracción de texto en la nube con GPUs modestas: despliegue con vLLM en instancias de GPU de gama baja, reduciendo el coste por inferencia al -54,4% de huella respecto al BF16.
- Asistente local de lectura de documentos: aplicaciones de escritorio con necesidad de privacidad que requieren OCR sin enviar imágenes a servicios externos.
- Investigación en cuantización de VLMs: repositorio de referencia para estudiar el impacto de NVFP4 con protección de módulos sensibles (SAM, vision encoder, norms) en tareas de OCR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` del autor aparece con la lista de resultados vacía, y la model card indica que la validación se limitó a SQNR de reconstrucción (20,440 dB de media, 20,41 dB mínimo) y a comprobaciones de integridad estructural, sin evaluación de precisión a nivel de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: artefacto de 2,83 GiB; el objetivo declarado es una GPU de consumo de 8 GB. El espacio real de activación y KV cache no está documentado, por lo que la VRAM total dependerá de la longitud de contexto y el tamaño de imagen.
- GPU recomendadas: no se especifican modelos concretos; el formato NVFP4 está optimizado para hardware con soporte FP4 (GPU Blackwell) y con kernels compatibles en vLLM.
- GPU de consumo: cabe en una GPU de 8 GB según el autor, pero no se indica un modelo concreto.
- Opciones de despliegue: vLLM con el formato `compressed-tensors`; `transformers` con `trust_remote_code` (el repo requiere `custom_code`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| IteraCompute/Unlimited-OCR-NVFP4 | no disponible | no disponible | NVFP4 (W4A16) | MIT | 1 GPU de 8 GB |
| baidu/Unlimited-OCR (base) | no disponible | no disponible | BF16 (6,21 GiB) | MIT | GPU de mayor VRAM |
| IteraCompute/Unlimited-OCR-MXFP4 | no disponible | no disponible | MXFP4 | MIT | no disponible |

No se dispone de datos de otros modelos VLM de OCR comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se documenta cobertura de otros idiomas.
- La cuantización es weight-only y no se ha evaluado la precisión en tareas de OCR; el autor recomienda ejecutar evaluaciones downstream en el hardware objetivo antes de usar en producción.
- La model card incluye una advertencia explícita de que el recuento de parámetros del repo no está verificado y no debe inferirse de los tamaños de pesos.
- No se han publicado benchmarks de calidad que permitan comparar el modelo cuantizado con el modelo base.
- El repositorio requiere `trust_remote_code` en `transformers`, lo que implica ejecutar código personalizado del repositorio.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto específicas más allá de lo indicado.
- La licencia MIT permite uso comercial, pero los términos del modelo base deben verificarse en el repositorio upstream.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Unlimited-OCR-NVFP4
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR
- Edición MXFP4: https://huggingface.co/IteraCompute/Unlimited-OCR-MXFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Web de IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de la API: https://iteracompute.com/docs.html
- Precios: https://iteracompute.com/pricing/
- Repositorio de compressed-tensors: https://github.com/vllm-project/compressed-tensors
