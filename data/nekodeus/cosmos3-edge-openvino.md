# Nekodeus/cosmos3-edge-openvino

## Resumen

Cosmos3-Edge OpenVINO es una conversión a formato OpenVINO IR del modelo `nvidia/Cosmos3-Edge`, un world model de 4B parámetros con arquitectura Mixture-of-Transformers que combina una torre autorregresiva de texto con una torre de difusión que desruidiza latentes de vídeo del VAE de Wan. Lo publica el usuario Nekodeus en Hugging Face y su propósito es ejecutar generación de vídeo a partir de texto (text-to-video) sobre hardware Intel, incluyendo CPU, sin necesidad de GPU NVIDIA.

La conversión se realizó con `openvino 2026.5.1` mediante `ov.convert_model` en un kernel de Kaggle solo con CPU, siguiendo el tutorial oficial de `openvino_notebooks` para Cosmos3-Edge. El resultado es un grafo de forma estática que genera 17 fotogramas a 256x256 píxeles, con pesos IR comprimidos en FP16 y una variante de precisión balanceada que mantiene el embedding de timestep en FP32.

Su relevancia radica en que permite desplegar un modelo de generación de vídeo de 4B parámetros en entornos Intel (CPU o GPU Arc) con OpenVINO, aunque el repositorio no contiene pesos (tamaño 0.0 GB), no tiene descargas ni likes y la licencia es "other", heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (torre autorregresiva de texto + torre de difusión) |
| Parámetros totales | 4B |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 comprimido en IR; variante balanceada con timestep embedding en FP32 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de nvidia/Cosmos3-Edge) |
| Formato de pesos | OpenVINO IR |

## Arquitectura y entrenamiento

El modelo base `nvidia/Cosmos3-Edge` es un world model de 4B parámetros con arquitectura Mixture-of-Transformers: una torre autorregresiva de texto y una torre de difusión que desruidiza latentes de vídeo producidos por el VAE de Wan. La conversión incluye los componentes `cosmos3_edge_text_encoder_v2` (torre de texto que produce text_k/text_v), `cosmos3_edge_denoiser_v2` (con variante `cosmos3_edge_denoiser_v2_time_f32` de precisión balanceada), `cosmos3_edge_vae_decoder_f16_opt` (decoder del VAE de Wan con reescritura de upsampling nearest), tokenizador de texto, configuración del scheduler y un módulo auxiliar `cosmos3_edge_helper.py` para preprocesado de prompts y helpers del scheduler.

La escala de guiado (guidance scale 6.0) está fijada dentro de los grafos IR del denoiser y el classifier-free guidance se ejecuta dentro del grafo. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición de datos ni técnicas de alineación (RLHF, DPO) en la información proporcionada.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con forma estática de 17 fotogramas a 256x256 píxeles.
- Desruidizado por pasos mediante denoiser IR, con classifier-free guidance integrado en el grafo.
- Codificación de prompt una vez por prompt mediante la torre de texto; el denoiser se ejecuta una vez por paso del scheduler.
- Decodificación final de latentes a fotogramas mediante el decoder del VAE de Wan.
- Preprocesado de prompts y helpers del scheduler incluidos en `cosmos3_edge_helper.py`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Generación de vídeo corto en entornos Intel: usar el pipeline `Cosmos3EdgePipeline` de OpenVINO para producir clips de 17 fotogramas a 256x256 a partir de un prompt de texto, aprovechando la ejecución en CPU o GPU Arc sin GPU NVIDIA.
- Prototipado de world models en investigación: ejecutar el modelo en un portátil o estación con CPU Intel para experimentar con prompts y pasos de scheduler sin requerir hardware de datacenter.
- Integración en aplicaciones de escritorio Intel: desplegar la generación de vídeo dentro de una aplicación local usando OpenVINO Runtime, con los IR y el helper incluidos en el repositorio.
- Evaluación de pipelines de difusión de vídeo: usar los IR de denoiser por pasos para estudiar el efecto del número de pasos del scheduler y comparar variantes FP16 frente a la variante `time_f32`.
- Demostraciones educativas: seguir el tutorial oficial de `openvino_notebooks` para explicar cómo se convierte un modelo Mixture-of-Transformers de texto a vídeo a IR estático.
- Pruebas de despliegue en GPU Arc: compilar los IR en GPU Intel Arc con la opción `enable_large_allocations` o caer a CPU para el decoder si el driver rechaza asignaciones mayores de 512 MB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base tiene 4B parámetros en FP16, lo que implicaría aproximadamente 8 GB de pesos más memoria de activaciones, pero no se confirma en la documentación.
- GPU recomendadas: no se especifican modelos concretos; se mencionan GPU Intel Arc como objetivo de compilación.
- Cabe en consumer GPU: no se confirma; el modelo se convirtió en un kernel de Kaggle solo con CPU, lo que indica viabilidad en CPU, aunque sin datos de latencia.
- Opciones de despliegue: OpenVINO Runtime con el pipeline `Cosmos3EdgePipeline` de `openvino_notebooks` y el archivo `cosmos3_edge_helper.py` incluido.
- En GPU Intel Arc se recomienda activar `enable_large_allocations` si el driver rechaza asignaciones mayores de 512 MB, o ejecutar el decoder en CPU como alternativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Edge OpenVINO (Nekodeus) | 4B | no disponible | other | OpenVINO IR | Repositorio sin pesos (0.0 GB), 0 descargas |
| nvidia/Cosmos3-Edge | 4B | no disponible | other | no disponible | Modelo base en Hugging Face |
| Otros world models text-to-video de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio tiene un tamaño de 0.0 GB, por lo que no contiene los pesos IR; sería necesario obtenerlos o reproducir la conversión siguiendo el tutorial de `openvino_notebooks`.
- Formas estáticas: solo se valida la generación de 17 fotogramas a 256x256; las formas variables requieren re-trazar con ejes dinámicos.
- No se incluye el generador fusionado de 4 pasos del tutorial original; los IR de denoiser por pasos admiten cualquier número de pasos.
- La licencia es "other" y se hereda de `nvidia/Cosmos3-Edge`; es necesario revisar la licencia del modelo base antes de cualquier uso comercial.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto más allá de lo indicado.
- El modelo está pensado para ejecución en hardware Intel; el rendimiento y la compatibilidad en otras plataformas no están documentados.
- En GPU Intel Arc pueden aparecer problemas de compilación por asignaciones de memoria superiores a 512 MB.

## Enlaces

- https://huggingface.co/Nekodeus/cosmos3-edge-openvino
- https://huggingface.co/nvidia/Cosmos3-Edge
- https://github.com/openvinotoolkit/openvino_notebooks/blob/latest/notebooks/cosmos3-edge-text-to-video/cosmos3-edge-text-to-video.ipynb
