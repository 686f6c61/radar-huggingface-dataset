# kascade/z-image-base-int8-ov

## Resumen

Z-Image Base en formato OpenVINO INT8 es una conversión no oficial del modelo de generación de imágenes texto-a-imagen Z-Image Base, desarrollado por Tongyi-MAI (laboratorio Tongyi de Alibaba). El modelo original emplea una arquitectura DiT (Diffusion Transformer) de flujo único S3-DiT con 6,15 mil millones de parámetros en el transformer y un codificador de texto Qwen3-4B. Este repositorio, mantenido por el usuario kascade, adapta los pesos de diffusers a OpenVINO IR con formas dinámicas y aplica cuantización de pesos INT8 sin datos (data-free) mediante NNCF.

La relevancia de esta conversión radica en que permite ejecutar un modelo de difusión de gran tamaño en hardware Intel sin GPU dedicada, usando el runtime OpenVINO GenAI. Sin embargo, el propio autor advierte de que la versión cuantizada solo es viable en CPU: en GPU Intel la computación fp16 desborda numéricamente y el modo bf16 no soporta los operadores de cuantización dinámica de pesos. El resultado es un modelo funcional para validación y tareas offline, con tiempos de generación muy altos (unos 52,5 segundos por paso a 512×512).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de flujo único S3-DiT (diffusion transformer) con codificador de texto Qwen3-4B |
| Parametros totales | 6,15 B en el transformer; el repositorio completo ocupa ~9,58 GB en INT8 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; la ventana del codificador de texto no se detalla) |
| Tipos de cuantizacion | INT8 asimétrica per-channel en transformer y text_encoder; VAE en fp16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (formas dinámicas), con tokenizer/detokenizer en IR |

## Arquitectura y entrenamiento

El modelo base Z-Image Base es un diffusion transformer de flujo único (S3-DiT) de 6,15 B de parámetros, en su variante no destilada, que admite classifier-free guidance (CFG) y prompt negativo. El pipeline combina el transformer de difusión con un codificador de texto Qwen3-4B y un VAE. La conversión de este repositorio no entrena el modelo: únicamente transforma los pesos de diffusers a OpenVINO IR con formas dinámicas, descompone las GroupNorm del VAE en operadores mean/var equivalentes compatibles con bf16 y aplica compresión de pesos INT8 data-free con NNCF sobre transformer y text_encoder, manteniendo el VAE en fp16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF/DPO) empleadas en el modelo original. La información disponible tampoco detalla innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de imágenes texto-a-imagen con resolución configurable entre 512 y 2048 píxeles (múltiplos de 16).
- Soporte de prompt negativo y classifier-free guidance (guidance_scale recomendado de 3,0 a 5,0; valor sugerido 4,0).
- Muestreo configurable entre 28 y 50 pasos de inferencia (el autor documenta pruebas con 4 y 28 pasos).
- Control de semilla (rng_seed) para reproducibilidad.
- No se documentan capacidades de edición de imagen, inpainting, tool calling, agentes ni razonamiento multilingüe.
- Ejecución mediante el runtime OpenVINO GenAI (requiere versión >= 2026.5.1).

## Casos de uso

- Validación funcional del pipeline en CPU: el modelo permite comprobar que el flujo texto-a-imagen completo (tokenizer, text_encoder, transformer y VAE) opera correctamente en un equipo sin GPU, usando pocos pasos (4) a 512×512 para verificar la salida antes de desplegar en hardware mayor.
- Generación de imágenes offline por lotes: en tareas donde la latencia no es crítica (por ejemplo, generación nocturna de un catálogo de ilustraciones), el modelo puede producir imágenes sin conexión a servicios externos, aunque a un coste temporal de alrededor de 24 minutos por imagen a 28 pasos.
- Prototipado de prompts en entornos de desarrollo con Intel Core Ultra: el codificador Qwen3-4B y el transformer cuantizado permiten iterar sobre prompts y prompts negativos en un portátil o mini-PC con 32 GB de RAM.
- Evaluación de cuantización INT8 frente a fp16: este repositorio sirve como referencia para medir la pérdida de calidad introducida por la compresión data-free respecto a la variante fp16 (18,95 GB) del mismo autor.
- Integración en aplicaciones OpenVINO GenAI: el formato IR con formas dinámicas se puede cargar directamente con openvino_genai.Text2ImagePipeline, lo que facilita su incorporación en aplicaciones Python que ya usen el ecosistema OpenVINO.
- Benchmarking de hardware Intel: el modelo permite medir el rendimiento de CPU, GPU iGPU y NPU Intel en cargas de difusión, aunque el propio autor advierte de que la NPU no ha sido probada por requerir formas estáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento aportados son mediciones del autor en hardware Intel Core Ultra 5 338H con 32 GB de RAM y OpenVINO GenAI 2026.5.1: en CPU, 4 pasos a 512×512 con CFG 4.0 tardan 210,1 segundos (52,5 s por paso); cada paso en CPU tarda entre 48 y 53 segundos (int4: 48,1 s/paso; int8: 52,5 s/paso), y 28 pasos a la misma resolución llevarían aproximadamente 24 minutos. El consumo de memoria RAM en CPU es de unos 24 GB.

## Requisitos de hardware

- VRAM o RAM estimada: aproximadamente 9,58 GB de pesos en INT8; en CPU el autor reporta un uso de memoria de entorno a 24 GB.
- GPU recomendadas: no se recomienda ninguna GPU para esta variante; en GPU Intel la computación fp16 desborda numéricamente y produce artefactos, y en bf16 el driver no soporta los operadores de cuantización dinámica de pesos. Para aceleración en GPU se debe usar la variante fp16 (kascade/z-image-base-fp16-ov) en modo bf16.
- Cabe en GPU de consumo: no de forma práctica con esta variante INT8; el autor indica uso exclusivo en CPU.
- Opciones de despliegue: OpenVINO GenAI (>= 2026.5.1) con Text2ImagePipeline en CPU. Existe también una variante GGUF (kascade/z-image-base-gguf) para stable-diffusion.cpp y una variante int4 (kascade/z-image-base-int4-ov) de 5,25 GB orientada a CPU.
- Latencia y throughput estimados: 52,5 s por paso a 512×512 en CPU (4 pasos: 210,1 s); 48,1 s por paso en la variante int4.
- NPU: no probada; el plugin NPU de OpenVINO exige formas estáticas y este repositorio usa IR de formas dinámicas.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Tamaño | Licencia | Notas |
|---|---|---|---|---|---|
| kascade/z-image-base-int8-ov | 6,15 B (transformer) + Qwen3-4B | OpenVINO IR INT8 | ~9,58 GB | Apache-2.0 | Solo CPU; cuantización data-free |
| kascade/z-image-base-fp16-ov | 6,15 B (transformer) + Qwen3-4B | OpenVINO IR fp16 | 18,95 GB | Apache-2.0 | Recomendado para GPU en modo bf16 |
| kascade/z-image-base-int4-ov | 6,15 B (transformer) + Qwen3-4B | OpenVINO IR INT4 | 5,25 GB | Apache-2.0 | Orientado a CPU |
| kascade/z-image-base-gguf | 6,15 B (transformer) + Qwen3-4B | GGUF | No disponible | Apache-2.0 | Para stable-diffusion.cpp |
| Tongyi-MAI/Z-Image (original) | 6,15 B (transformer) + Qwen3-4B | diffusers | No disponible | Apache-2.0 | Modelo base oficial |

## Limitaciones y advertencias

- Restricción de hardware: la variante INT8 solo se recomienda en CPU; en GPU Intel produce artefactos por desbordamiento fp16 y falla con operadores de cuantización dinámica en bf16.
- Rendimiento muy lento en CPU: 48 a 53 segundos por paso a 512×512, lo que equivale a unos 24 minutos por imagen con 28 pasos; solo apta para validación funcional o tareas offline.
- Consumo de memoria elevado: alrededor de 24 GB de RAM en CPU para ejecutar el pipeline completo.
- Pérdida de calidad: la cuantización de pesos data-free introduce degradación de la imagen respecto al modelo original y a la variante fp16.
- Modelo no oficial: la conversión no está respaldada por Tongyi-MAI ni por Alibaba, y el autor indica que el repositorio se eliminará si el autor original lo solicita.
- NPU no soportada: el plugin NPU de OpenVINO requiere formas estáticas y este repositorio emplea IR de formas dinámicas.
- Riesgo de alucinación visual y sesgos: no se documentan análisis de sesgos ni evaluación de fidelidad de las imágenes generadas en la información disponible.
- Idiomas: no se especifican los idiomas soportados por el codificador de texto, por lo que la calidad multilingüe de los prompts no está verificada.
- Licencia Apache-2.0: permite uso comercial, pero al ser una conversión no oficial conviene verificar los términos del modelo base antes de desplegar en producción.
- Requisito de versión: es necesario openvino-genai >= 2026.5.1; versiones anteriores no cargarán el pipeline correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kascade/z-image-base-int8-ov
- Modelo base oficial: https://huggingface.co/Tongyi-MAI/Z-Image
- Variante fp16: https://huggingface.co/kascade/z-image-base-fp16-ov
- Variante int4: https://huggingface.co/kascade/z-image-base-int4-ov
- Variante GGUF: https://huggingface.co/kascade/z-image-base-gguf
- Licencia Apache-2.0: https://huggingface.co/kascade/z-image-base-int8-ov/blob/main/LICENSE
