# kascade/z-image-turbo-int8-ov

## Resumen

Z-Image-Turbo int8 OpenVINO es una conversión no oficial del modelo de generación de imágenes Z-Image-Turbo (desarrollado por Tongyi-MAI, el laboratorio de IA de Alibaba), adaptada por el usuario kascade para ejecutarse en el ecosistema OpenVINO de Intel. El modelo original es un transformer de difusión (DiT) de flujo único de tipo S3-DiT con 6.150 millones de parámetros, destilado para generar imágenes en solo 8 pasos de inferencia y sin necesidad de classifier-free guidance (CFG). Esta versión concreta aplica cuantización INT8 asimétrica por canal solo a los pesos del transformer y del codificador de texto, manteniendo el VAE en fp16, lo que reduce el paquete completo a unos 10,28 GB frente a los 20,35 GB de la variante fp16.

La relevancia de esta conversión radica en que permite ejecutar un modelo de texto-a-imagen de 6B en hardware Intel, incluidas GPU integradas como la Arc B370, con tiempos de generación de aproximadamente 19 segundos por imagen a 1024x1024 y 8 pasos, frente a los 27,6 segundos de la variante fp16. El modelo original emplea Qwen3-4B como codificador de texto y soporta prompts en chino con renderizado de texto en chino e inglés. La licencia Apache-2.0 del modelo base se mantiene en esta conversión, aunque se trata de un artefacto comunitario sin respaldo oficial de Tongyi-MAI.

Las capacidades de contexto y de idioma del pipeline no están documentadas en detalle en la información disponible; lo que sí está confirmado es que el pipeline es exclusivamente de texto-a-imagen, no un modelo de lenguaje general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) de flujo unico S3-DiT, destilado a 8 pasos sin CFG |
| Parametros totales | 6.150 millones en el transformer (aprox. 10,2B considerando text_encoder Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; longitud de prompt maxima no documentada) |
| Tipos de cuantizacion | INT8 asimetrica por canal (weight-only, data-free, NNCF INT8_ASYM); variantes fp16 e int4 disponibles en el repositorio |
| Idiomas soportados | No disponibles como lista formal; la model card indica soporte de prompts en chino y renderizado de texto en chino e ingles |
| Licencia | Apache-2.0 (heredada del modelo base Tongyi-MAI/Z-Image-Turbo) |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Z-Image-Turbo es un transformer de difusión de flujo único de tipo S3-DiT con 6.150 millones de parámetros, acompañado de un codificador de texto Qwen3-4B. Fue destilado para 8 pasos de inferencia y funciona sin CFG (guidance_scale=0.0), lo que elimina la necesidad de prompts negativos y reduce el coste computacional por imagen. No hay información en la documentación disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; se trata de un modelo de difusión, no de un LLM, por lo que esos métodos no aplican directamente.

La conversión realizada por kascade consiste únicamente en un cambio de formato (diffusers a OpenVINO IR) y una cuantización post-entrenamiento con NNCF: INT8 asimétrica, weight-only, per-channel y data-free sobre transformer y text_encoder, con VAE en fp16 (0,10 GB el decoder y 0,07 GB el encoder). No se ha reentrenado ni modificado la estructura del modelo ni la lógica de muestreo. El paquete final ocupa 10,28 GB: 6,16 GB para el transformer, 3,93 GB para el text_encoder, 0,10/0,07 GB para el VAE y unos 7 MB para el tokenizer. Existen también variantes fp16 (20,35 GB) e int4 (5,63 GB) en el mismo repositorio.

## Capacidades

- Generación de imágenes texto-a-imagen con resolución recomendada de 1024x1024 (múltiplos de 16).
- Inferencia rápida en 8 pasos sin classifier-free guidance (guidance_scale=0.0).
- Soporte de prompts en chino y renderizado de texto en chino e inglés (ejemplo en `assets/sample_text_zh.png`).
- Ejecución mediante OpenVINO GenAI en dispositivos GPU o CPU.
- No soporta tool calling, agentes ni capacidades multilingües generales documentadas: no es un modelo de lenguaje.

## Casos de uso

- Generación local de imágenes en estaciones de trabajo con GPU Intel Arc: el paquete INT8 cabe en 10,28 GB de disco y se ejecuta en una iGPU Arc B370 (32 GB de RAM) a unos 19 segundos por imagen de 1024x1024, lo que hace viable la generación privada sin tarjeta dedicada de gama alta.
- Prototipado rápido de pipelines de texto-a-imagen en entornos Intel: la integración con OpenVINO GenAI (`ov_genai.Text2ImagePipeline`) permite usar el modelo con una API similar a la de diffusers en Python.
- Generación de activos para interfaces en idioma chino: el modelo puede renderizar texto en chino e inglés directamente en la imagen, útil para banners, carteles o mockups localizados.
- Aplicaciones de creación de contenido en entornos con restricciones de memoria: la variante int4 (5,63 GB) reduce aún más el uso de disco y memoria a costa de una calidad ligeramente inferior, permitiendo despliegues en máquinas más modestas.
- Evaluación y benchmarking de cuantización NNCF: el repositorio incluye scripts reproducibles (`scripts/zimage_export_parts.py`, `scripts/quantize_zimage_ov.py`) para comparar fidelidad y latencia entre fp16, int8 e int4.
- Integración en flujos de automatización de imágenes por lotes: con ~19 s por imagen en iGPU, es adecuado para generación no interactiva de conjuntos de imágenes en producción con presupuesto de hardware contenido.

## Benchmarks y rendimiento

El repositorio solo publica mediciones de latencia, no resultados de benchmarks estándar de calidad de imagen. Los tiempos medidos en Intel Arc B370 iGPU (32 GB de RAM, 1024x1024, 8 pasos) son:

| Variante | Tiempo de generacion |
|---|---|
| fp16 | 27,6 s |
| int8 (este repositorio) | 19,1 s |
| int4 | 18,3 s |

La model card indica que la calidad visual de la salida int8 es "casi idéntica" a la de fp16. No se han publicado resultados cuantitativos de benchmarks (FID, CLIP, etc.) en la información disponible.

## Requisitos de hardware

- Almacenamiento: 10,28 GB para el paquete INT8; 20,35 GB para fp16; 5,63 GB para int4.
- VRAM/RAM: no se especifica la huella de memoria en inferencia; la medición se hizo en una iGPU Arc B370 con 32 GB de RAM del sistema.
- GPU recomendadas: procesadores gráficos Intel Arc (B370 medido); también puede ejecutarse en CPU (sin mediciones de velocidad).
- Compatibilidad con GPU de consumo: sí en iGPU Intel Arc; la model card no aporta datos sobre GPUs NVIDIA. El plugin NPU de OpenVINO no está probado porque requiere formas estáticas y el IR de este repo usa formas dinámicas.
- Despliegue: OpenVINO GenAI >= 2026.5.1 (Python), con `openvino-genai`, `pillow` y `numpy`. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros servidores.
- Latencia: ~19,1 s por imagen 1024x1024 con 8 pasos en iGPU Arc B370 (INT8); CPU sin medir.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|
| kascade/z-image-turbo-int8-ov (este) | ~6,15B DiT + Qwen3-4B | OpenVINO IR INT8 (variantes fp16/int4) | Apache-2.0 | Conversion comunitaria no oficial, optimizada para Intel Arc/iGPU |
| Tongyi-MAI/Z-Image-Turbo (modelo base) | ~6,15B DiT | Safetensors (diffusers) | Apache-2.0 | Original oficial de Tongyi-MAI; 8 pasos sin CFG |
| Otras variantes del mismo repo (fp16, int4) | Igual | OpenVINO IR fp16 (20,35 GB) / int4 (5,63 GB) | Apache-2.0 | Misma arquitectura con distinto equilibrio calidad/latencia |

No se dispone de comparación directa con otros modelos de texto-a-imagen en la información proporcionada; los únicos comparables documentados son el modelo base y las otras precisiones del mismo repositorio.

## Limitaciones y advertencias

- Conversión no oficial: no cuenta con el respaldo de Tongyi-MAI y el autor indica que eliminará el repositorio si los autores originales lo solicitan.
- El plugin NPU de OpenVINO no está soportado por las formas dinámicas del IR; solo se ha probado en GPU (y CPU según indicaciones, sin mediciones).
- El rendimiento depende de hardware y controladores; los 19,1 s de referencia corresponden a una iGPU Arc B370 con 32 GB de RAM.
- Calidad de imagem: solo se afirma visualmente que es "casi idéntica" a fp16; no hay métricas objetivas publicadas.
- Sin datos sobre sesgos, riesgo de alucinación de texto en la imagen o limitaciones de idioma más allá de la mención a chino e inglés.
- Licencia Apache-2.0 del modelo base, sin restricciones adicionales documentadas para uso comercial en esta conversión.
- Contexto de prompt y número de tokens admitidos no documentados; puede haber truncamiento silencioso de prompts largos.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: madurez y soporte comunitario muy limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kascade/z-image-turbo-int8-ov
- Modelo base en Hugging Face: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Documentación de OpenVINO GenAI: no disponible en la información proporcionada
- Scripts de reproducción: incluidos en `scripts/` del propio repositorio (`zimage_export_parts.py`, `quantize_zimage_ov.py`)
- Ejemplos visuales: `assets/sample_cat_fp16.png`, `assets/sample_cat_int8.png`, `assets/sample_cat_int4.png`, `assets/sample_text_zh.png`
