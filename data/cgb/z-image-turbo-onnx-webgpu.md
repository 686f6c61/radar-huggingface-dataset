# cgb/z-image-turbo-onnx-webgpu

## Resumen

`cgb/z-image-turbo-onnx-webgpu` es una conversión a ONNX del modelo de generación de imágenes Tongyi-MAI/Z-Image-Turbo de Alibaba, preparada para ejecutarse íntegramente en el navegador mediante WebGPU a través de ONNX Runtime Web. No es un lanzamiento oficial de Tongyi-MAI, sino un derivado convertido y cuantizado por el usuario cgb, publicado bajo licencia Apache 2.0, que es lo que descarga la aplicación Imagine de freegen.ai.

El paquete se compone de tres grafos: un codificador de texto basado en Qwen3-4B truncado a 35 capas en int4, un denoiser de 6.15B parámetros en int8 con multiplicaciones DP4A y atención por bloques, y un decodificador VAE de estilo FLUX.1 en fp32. El total del repositorio ocupa 9.3 GB y los pesos se reparten en fragmentos de menos de 2 GiB para que el navegador pueda cargarlos en memoria.

Su relevancia radica en que demuestra que un modelo de difusión de más de 6.000 millones de parámetros puede ejecutarse de forma local en un navegador moderno con WebGPU, sin subir datos a un servidor y sin coste por uso. En una RTX 5090 con Chrome, una imagen de 512x512 tarda alrededor de 1,5 segundos una vez cargados los modelos, y una de 1024x1024 unos 7 segundos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión texto-a-imagen: codificador de texto Qwen3-4B (35 capas), denoiser transformer de 6.15B parámetros y decodificador VAE estilo FLUX.1 |
| Parámetros totales | 6.15B (denoiser) + Qwen3-4B truncado a 35 capas (codificador de texto) + VAE |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (caption con padding a múltiplo de 32) |
| Tipos de cuantización | int4 (bloque 128) en el codificador de texto, int8 (bloque 128) con DP4A en el denoiser, fp32 en el VAE y en las activaciones del codificador |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos fragmentados en shards de menos de 2 GiB con manifiestos `*.manifest.json`) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusión texto-a-imagen que combina tres componentes convertidos a ONNX. El codificador de texto es Qwen3-4B truncado a las 35 primeras capas que el pipeline lee (`hidden_states[-2]`), con la normalización final eliminada y ejecutado en fp32 porque la capa 35 produce valores fuera del rango de fp16. El denoiser es un transformer de 6.15B parámetros con pesos int8 en bloques de 128, multiplicaciones DP4A y atención por bloques; está adaptado para una sola imagen, con el caption rellenado a múltiplo de 32, máscara de padding, position ids como entradas y embeddings rotatorios como cos y sin reales. Las proyecciones de salida de atención y feed-forward se dividen por 32 porque alimentan únicamente a una RMSNorm; el resultado no cambia, pero sin ese ajuste la primera salida de atención desbordaría fp16. El timestep se pasa en fp32. El decodificador VAE es de estilo FLUX.1 en fp32 con el escalado latente integrado.

El muestreo usa 8 pasos Euler sobre el calendario estático shift-3 del scheduler, equivalente a los 9 pasos de la versión original, cuyo último paso se ejecuta con sigma 0. Los scripts de conversión y el pipeline de navegador forman parte de FreeGen y no son públicos; la model card describe todos los cambios aplicados al modelo. No se dispone de información sobre los datos de entrenamiento originales de Z-Image-Turbo ni sobre procesos de RLHF o DPO.

## Capacidades

- Generación de imágenes texto-a-imagen en el navegador mediante WebGPU y ONNX Runtime Web.
- Resoluciones de 512x512 (aproximadamente 1,5 s en RTX 5090) y 1024x1024 (aproximadamente 7 s tras la carga inicial).
- Ejecución completamente local: no se suben datos a ningún servidor, no requiere cuenta y no tiene coste por uso.
- Carga diferida de 8,7 GB de pesos en el primer uso, con fragmentación en shards de menos de 2 GiB para ajustarse a los límites de memoria del navegador.
- Integración con la aplicación Imagine de freegen.ai, que ofrece selección de modelo entre Z-Image Turbo y FLUX.2 Klein.
- No dispone de soporte de tool calling, agentes, visión ni audio; es exclusivamente un modelo de generación de imágenes.

## Casos de uso

- Generación de imágenes privada en el navegador: el modelo permite crear ilustraciones o imágenes a partir de texto sin que los prompts salgan del equipo del usuario, algo adecuado para contenido sensible o trabajo con datos que no deben pasar por servidores de terceros.
- Prototipado rápido de conceptos visuales: con 1,5 segundos por imagen a 512x512 en una RTX 5090, un diseñador puede iterar sobre variaciones de una idea en pocos minutos sin depender de una API externa.
- Aplicaciones web sin backend de inferencia: al ejecutarse con ONNX Runtime Web, el modelo puede integrarse en una página que no requiera infraestructura de GPU en servidor, reduciendo costes operativos y latencia de red.
- Demos y herramientas educativas: la generación local en el navegador facilita mostrar el funcionamiento de modelos de difusión en talleres o entornos formativos sin instalar dependencias de Python ni CUDA.
- Creación de contenido para entornos con restricciones de conectividad: una vez descargados los 8,7 GB de pesos, la generación funciona sin conexión, útil en escenarios con red limitada o intermitente.
- Evaluación comparativa de modelos de difusión: la disponibilidad de una versión ONNX cuantizada permite medir calidad (PSNR de 16,6 a 22,7 dB frente al pipeline PyTorch bf16) y latencia en distintas GPU de consumo sin montar un entorno de inferencia completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (FID, CLIP score, MMLU, etc.) en la información disponible. Los únicos datos cuantitativos aportados por el autor son de fidelidad y latencia:

| Métrica | Valor |
|---|---|
| PSNR frente a PyTorch bf16 con las mismas semillas | 16,6 a 22,7 dB |
| Latencia 512x512 en RTX 5090 con Chrome (modelos cargados) | Aproximadamente 1,5 s |
| Latencia 1024x1024 en RTX 5090 con Chrome (modelos cargados) | Aproximadamente 7 s |
| Descarga inicial de pesos | 8,7 GB (una sola vez) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 9,3 GB y la descarga inicial es de 8,7 GB, por lo que se necesita al menos esa cantidad de memoria de GPU o de memoria compartida del navegador para mantener los pesos cargados.
- GPU recomendadas: el autor solo reporta mediciones en RTX 5090 con Chrome; no hay datos para A100, H100, RTX 4090 u otras GPU.
- GPU de consumo: no se confirma compatibilidad con GPU de gama media o baja; únicamente se documenta la RTX 5090.
- Opciones de despliegue: navegador con WebGPU mediante ONNX Runtime Web (Chrome en las pruebas del autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato de pipeline de difusión.
- Latencia y throughput: 1,5 s por imagen de 512x512 y 7 s por imagen de 1024x1024 en RTX 5090, medidos una vez cargados los modelos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cgb/z-image-turbo-onnx-webgpu | 6.15B (denoiser) + Qwen3-4B truncado | No disponible | 16,6-22,7 dB PSNR frente a PyTorch bf16; 1,5 s a 512x512 en RTX 5090 | Apache 2.0 | ONNX para WebGPU en navegador |
| Tongyi-MAI/Z-Image-Turbo | No disponible | No disponible | Referencia bf16 del pipeline PyTorch | Apache 2.0 | Pesos originales en Hugging Face |
| FLUX.2 Klein (build de FreeGen) | No disponible | No disponible | El autor indica que el PSNR está en el mismo rango que esta build | No disponible | Ejecutable en freegen.ai/imagine |

No se dispone de datos suficientes para comparar parámetros, contexto ni benchmarks con otras alternativas de generación texto-a-imagen.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Tongyi-MAI: los pesos han sido modificados (truncado del codificador, cuantización int4/int8, división por 32 de proyecciones, muestreo de 8 pasos) y cualquier diferencia de calidad respecto al original es responsabilidad del derivado.
- La fidelidad frente al pipeline PyTorch bf16 se sitúa entre 16,6 y 22,7 dB PSNR, lo que implica diferencias perceptibles respecto a la versión de referencia.
- Los scripts de conversión y el pipeline de navegador no son públicos, lo que dificulta auditar o reproducir la conversión.
- Requiere un navegador con WebGPU (las pruebas se hicieron en Chrome) y una GPU con memoria suficiente para los 8,7 GB de pesos; no se documenta compatibilidad con otros navegadores o GPU.
- El modelo solo genera imágenes a partir de texto; no admite edición, visión, audio ni tool calling.
- No hay información sobre sesgos, idiomas soportados ni comportamiento con prompts en castellano; la model card no documenta evaluación multilingüe.
- Riesgo de alucinación visual y de contenido inapropiado inherente a los modelos de difusión texto-a-imagen; no se mencionan filtros de seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un derivado no oficial conviene verificar las condiciones del modelo base Tongyi-MAI/Z-Image-Turbo antes de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cgb/z-image-turbo-onnx-webgpu
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Demo en navegador: https://freegen.ai/imagine
- Blog de FreeGen: https://freegen.ai/blog
- FreeGen (raíz): https://freegen.ai
