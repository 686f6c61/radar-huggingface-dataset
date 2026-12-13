# Nekodeus/flux2-klein-4b-ov

## Resumen

FLUX.2-klein-4b-ov es una conversión a OpenVINO IR en precisión INT8 del modelo de generación de imágenes black-forest-labs/FLUX.2-klein-base-4B, publicada por el usuario Nekodeus en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: empaqueta el transformer rectified-flow de 4B parámetros, el text encoder y el VAE del modelo original en formato OpenVINO para ejecución sobre CPU y GPU sin dependencia de CUDA.

El interés del artefacto reside en su portabilidad. Al usar pass de conversión neutros respecto al proveedor, el pipeline puede compilarse en CPU de cualquier arquitectura y acelerarse en GPU de Intel, AMD o Nvidia mediante el plugin `AUTO` de OpenVINO. El repositorio completo ocupa unos 8 GB, con el transformer cuantizado a INT8 en torno a 3,9 GB, lo que permite ejecutar el pipeline en tarjetas con 8 GB de VRAM desplazando el text encoder a CPU.

La relevancia es práctica: facilita la inferencia de un modelo de difusión de texto a imagen de última generación en hardware sin CUDA, algo poco habitual en este segmento. La ficha describe el artefacto OpenVINO; las capacidades, datos de entrenamiento y benchmarks corresponden al modelo base FLUX.2-klein-base-4B, del que esta conversión hereda el comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer rectified-flow (difusión) de 4B parámetros, con text encoder y VAE |
| Parametros totales | 4B (transformer); total del pipeline no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (todas las capas, `--weight-format int8 --all-layers`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` + binarios); repositorio de 8,0 GB |
| Pipeline | text-to-image |
| Herramienta de conversión | `optimum-cli export openvino` |
| Librería | openvino |

## Arquitectura y entrenamiento

El modelo base es un transformer rectified-flow de 4B parámetros para generación de imágenes condicionada por texto, acompañado de un text encoder y un VAE. La conversión verifica previamente el layout estándar de diffusers y exporta los cuatro componentes (transformer, text_encoder, vae_encoder y vae_decoder) a OpenVINO IR, comprobando que todos cargan en `ov.Core` sobre una GPU de Kaggle.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de decodificación del modelo original en la información proporcionada. La única innovación documentada en este repositorio es la propia conversión: cuantización INT8 en todas las capas con passes neutros de dispositivo, lo que evita optimizaciones específicas de un fabricante y mantiene compatibilidad con CPU y GPU de Intel, AMD y Nvidia.

## Capacidades

- Generación de imágenes a partir de descripciones textuales en inglés (text-to-image).
- Control fino del resultado mediante prompt, presumiblemente con los parámetros estándar del pipeline de diffusers (guía, pasos de inferencia), aunque no se detallan en la model card.
- Ejecución en CPU sin CUDA y aceleración opcional en GPU mediante el plugin `AUTO` de OpenVINO.
- Despliegue mixto: transformer en GPU y text encoder en CPU para ajustarse a tarjetas de 8 GB.
- No se documentan capacidades de edición de imagen, inpainting, tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según el campo `language` de la model card.

## Casos de uso

- Generación de ilustraciones en estaciones de trabajo sin GPU Nvidia: el pipeline OpenVINO se compila en CPU y permite producir imágenes sin depender de CUDA, útil en entornos corporativos con hardware Intel o AMD.
- Prototipado en portátiles con GPU de 8 GB: al mantener el transformer INT8 (~3,9 GB) en GPU y el text encoder en CPU, cabe en tarjetas de gama media con margen de VRAM.
- Servicios de generación de imágenes en servidores con aceleradores Intel (iGPU, Arc) o AMD: el uso de `AUTO` delega la selección de dispositivo y aprovecha la aceleración disponible sin reescribir el código.
- Integración en aplicaciones de escritorio o edge: el formato OpenVINO IR se integra con el runtime de OpenVINO, adecuado para despliegues locales donde no se quiere distribuir pesos en safetensors ni depender de PyTorch.
- Generación de material visual para documentación y marketing en inglés: el modelo acepta prompts descriptivos y produce imágenes de forma reproducible en pipelines automatizados.
- Evaluación comparativa de calidad de difusión en CPU frente a GPU: la misma conversión INT8 permite medir latencia y fidelidad en distintos backends sin cambiar de artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo confirma la carga correcta de los cuatro componentes en `ov.Core` sobre una GPU de Kaggle; no incluye métricas de FID, CLIP score, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: pipeline completo ~8 GB; transformer INT8 ~3,9 GB. Con el text encoder en CPU, la carga en GPU baja notablemente y deja margen en tarjetas de 8 GB.
- GPU recomendadas: cualquier GPU soportada por OpenVINO (Intel Arc/iGPU, AMD, Nvidia). Para el modelo base en precisión completa se requeriría hardware de gama alta, pero no se documenta.
- Cabe en GPU de consumo de 8 GB si se coloca el text encoder en CPU, según la nota de despliegue del autor.
- Opciones de despliegue: runtime de OpenVINO (`ov.Core`, `compile_model` con dispositivo `AUTO`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Licencia | Contexto | Notas |
|---|---|---|---|---|---|
| Nekodeus/flux2-klein-4b-ov | 4B (transformer) | OpenVINO IR INT8 | Apache 2.0 | No disponible | Conversión comunitaria; ejecución en CPU/GPU sin CUDA |
| black-forest-labs/FLUX.2-klein-base-4B | 4B (transformer) | Diffusers (safetensors) | No disponible en la información | No disponible | Modelo original; requiere PyTorch y, típicamente, GPU |
| Alternativas de difusión de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un artefacto de conversión, no un modelo original: la calidad final depende del modelo base y de la cuantización INT8, que puede introducir pérdida de fidelidad frente a la precisión original.
- Solo soporta inglés según la model card; los prompts en otros idiomas pueden degradar el resultado.
- No se documentan sesgos del modelo base ni evaluación de seguridad; al ser una conversión comunitaria, no hay garantías de auditoría.
- Riesgo de alucinación visual y de artefactos propios de los modelos de difusión, especialmente con prompts ambiguos o composiciones complejas.
- Licencia Apache 2.0 declarada para el artefacto, pero conviene verificar la licencia del modelo base antes de uso comercial, ya que no se detalla en la información disponible.
- El repositorio tiene 0 descargas y 1 like: no hay evidencia de uso en producción ni validación independiente.
- La model card no incluye instrucciones completas de despliegue del pipeline (solo un fragmento de compilación del transformer); la integración con diffusers y OpenVINO debe resolverse por cuenta del usuario.
- No se documentan requisitos de memoria RAM para ejecución íntegra en CPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nekodeus/flux2-klein-4b-ov
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Documentación de OpenVINO: no disponible en la información proporcionada
- Paper, blog o demo del modelo: no disponible en la información proporcionada
