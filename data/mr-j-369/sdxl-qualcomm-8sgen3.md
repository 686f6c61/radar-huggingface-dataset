# Mr-J-369/SDXL-Qualcomm-8sGEN3

## Resumen

SDXL-Qualcomm-8sGEN3 es un paquete de pesos convertidos de SDXL (Stable Diffusion XL) para ejecutar generacion de imagenes completamente en el NPU (HTP) de procesadores Qualcomm Snapdragon, mediante el runtime QNN. Lo publica el usuario Mr-J-369 en Hugging Face como complemento de su aplicacion movil FancyAI, y su objetivo es eliminar la dependencia de la nube para la generacion text-to-image en dispositivo.

El repositorio (33,3 GB) contiene contextos QNN calibrados en cuantizacion W8A16, con soporte de prompts de hasta 231 tokens mediante troceado (chunking) y atencion enmascarada. Segun las mediciones del autor, genera una imagen de 1024x1024 en 20 pasos en unos 74 segundos sobre un Snapdragon 8s Gen 3 y en unos 41 segundos sobre un Snapdragon 8 Elite.

Es relevante porque demuestra una via practica de despliegue de difusion de gran tamano en movil sin estacion de trabajo ni conversion en la nube (sin AIMET), y porque la app permite convertir checkpoints SDXL a paquetes NPU directamente en el dispositivo en chips de gama alta (8 Elite y posteriores).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDXL (UNet latente de difusion + VAE + codificadores de texto), convertida a contexto QNN para NPU Hexagon (HTP) |
| Parametros totales | no disponible (pesos derivados de SDXL; el repositorio ocupa 33,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 231 tokens de prompt (soporte con troceado/chunking) y atencion enmascarada |
| Tipos de cuantizacion | W8A16 (pesos de 8 bits, activaciones de 16 bits) |
| Idiomas soportados | no disponible (prompts en texto; no se detallan idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | paquetes QNN (contextos NPU calibrados); el flujo de conversion parte de checkpoints SDXL en safetensors |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: se parte de un checkpoint SDXL (text-to-image latente) y se convierte a un grafo QNN ejecutable en el Hexagon Tensor Processor. La conversion se realiza totalmente en local: entrada en safetensors y salida de un contexto NPU calibrado. El paquete usa cuantizacion W8A16, lo que reduce el ancho de banda de memoria en el NPU manteniendo activaciones en 16 bits.

No se detallan en la informacion disponible los datos de entrenamiento del SDXL base, el proceso de calibracion (dataset y numero de muestras), ni si hubo ajuste fino posterior. Como innovaciones tecnicas declaradas aparecen el soporte de prompts largos mediante chunking hasta 231 tokens, la atencion enmascarada y la conversion en dispositivo para chips 8 Elite y superiores dentro de la app FancyAI. No se menciona el uso de etiquetas think ni de decodificacion especulativa.

## Capacidades

- Generacion de imagenes text-to-image a partir de prompts de texto, con resolucion de salida de 1024x1024 (segun las mediciones publicadas).
- Ejecucion 100% en dispositivo sobre NPU de Snapdragon, sin conexion a la nube.
- Soporte de prompts de hasta 231 tokens mediante troceado, con atencion enmascarada.
- Importacion mediante el flujo "Get Models" de la app FancyAI o carga lateral (sideload) en la carpeta de modelos de la app.
- Conversion de checkpoints SDXL propios a paquetes QNN en dispositivo en flagships 8 Elite y superiores.
- No se documentan capacidad de vision, audio, tool calling, agentes ni razonamiento multi-paso: el modelo es exclusivamente de generacion de imagenes.

## Casos de uso

- Generacion de imagenes en movil sin conexion: con 231 tokens de prompt y ejecucion en NPU, permite crear ilustraciones y avatares en un tablet o telefono Snapdragon sin enviar prompts a servicios externos, lo que resulta util en entornos sin red o con requisitos de privacidad.
- Prototipado de apps de diseno generativo: integrando el paquete en una app Android mediante el flujo de importacion de modelos, se puede validar una experiencia de generacion local (unos 41-74 s por imagen) antes de decidir si se necesita un backend en nube.
- Aplicaciones de privacidad sensible: al no salir los prompts del dispositivo, es adecuado para generar material visual en contextos sanitarios, legales o corporativos donde no se permite el envio de datos a terceros.
- Demostracion y evaluacion de rendimiento NPU: los datos medidos (74 s en 8s Gen 3, 41 s en 8 Elite para 1024x1024 y 20 pasos) sirven para comparar el rendimiento HTP frente a GPU o CPU en el mismo dispositivo.
- Generacion por lotes fuera de linea en tablets: para crear conjuntos de imagenes de forma desatendida en un dispositivo dedicado, sin coste de inferencia en nube.
- Flujo de conversion de checkpoints propios: en chips 8 Elite y superiores, la app convierte safetensors SDXL a contexto QNN calibrado en local, lo que permite adaptar modelos afinados por el desarrollador sin estacion de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, etc.) en la informacion disponible. El autor solo publica mediciones de tiempo de generacion:

| Dispositivo | Paquete | Resolucion y pasos | Tiempo medido |
|---|---|---|---|
| Snapdragon 8s Gen 3 (tablet) | `8sgen3` | 1024x1024, 20 pasos | ~74 s |
| Snapdragon 8 Elite (S25 Ultra) | `8sgen3` | 1024x1024, 20 pasos | ~41 s |

## Requisitos de hardware

- NPU Qualcomm Hexagon (HTP) con runtime QNN; el paquete esta etiquetado para Snapdragon 8s Gen 3 y es ejecutable tambien en 8 Elite.
- Almacenamiento: el repositorio ocupa 33,3 GB; hay que prever espacio libre equivalente en el dispositivo para el paquete.
- VRAM/RAM: no disponible de forma explicita; el despliegue es en NPU con pesos W8A16, y no se detalla el consumo de memoria.
- No se contempla ejecucion en GPU de escritorio (A100, H100, RTX 4090) en la informacion disponible: el formato es un contexto QNN para NPU, no safetensors ni GGUF estandar.
- Opciones de despliegue: app FancyAI (importacion por "Get Models" o sideload en la carpeta de modelos) con QNN como backend. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 74 s y 41 s por imagen de 1024x1024 a 20 pasos en 8s Gen 3 y 8 Elite, respectivamente (aproximadamente 0,81 y 0,46 imagenes por minuto).

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion/formato | Hardware objetivo | Licencia | Contexto de prompt | Rendimiento publicado |
|---|---|---|---|---|---|---|
| SDXL-Qualcomm-8sGEN3 | SDXL convertido a QNN | W8A16, contexto QNN | NPU Snapdragon (8s Gen 3, 8 Elite) | apache-2.0 | 231 tokens (con chunking) | ~74 s / ~41 s por imagen 1024x1024 a 20 pasos |
| SDXL original (Stability AI) | SDXL en PyTorch/safetensors | FP16/BF16 | GPU NVIDIA/AMD, Apple Silicon | CreativeML OpenRAIL++-M | 77 tokens por bloque de texto | No comparable en dispositivo movil |
| SDXL en Core ML o GGUF cuantizado para movil | SDXL convertido | Core ML / GGUF (Q4-Q8) | Apple Neural Engine, CPU/GPU movil | Segun checkpoint base | Variable | No disponible |

No se dispone de datos de comparativas oficiales del autor frente a estas alternativas; la comparacion se limita a formato, hardware y licencia declarados.

## Limitaciones y advertencias

- Es un paquete de despliegue especifico para NPU Hexagon; no es un checkpoint SDXL generico y no se puede cargar directamente en PyTorch, diffusers o llama.cpp.
- La licencia declarada del repositorio es apache-2.0, pero los pesos derivan de SDXL: conviene verificar la licencia del checkpoint base empleado (SDXL se distribuye habitualmente bajo OpenRAIL++-M) antes de un uso comercial.
- El limite de 231 tokens de prompt obliga a trocear prompts largos; no se describe como afecta el troceado a la coherencia del resultado.
- Solo hay mediciones en dos dispositivos (8s Gen 3 y 8 Elite); en chips inferiores el rendimiento y la viabilidad no estan documentados.
- No se publican evaluaciones de calidad de imagen (FID, CLIP, alineacion con el prompt), sesgos ni tasas de alucinacion visual; la cuantizacion W8A16 puede degradar el detalle fino respecto al modelo en FP16.
- El proyecto tiene 0 descargas y fue creado en diciembre de 2026: el soporte comunitario y la validacion independiente son minimos.
- El autor indica que la conversion en dispositivo solo esta soportada en flagships 8 Elite y superiores; en modelos anteriores hay que descargar el paquete ya convertido.
- No se documenta el consumo de memoria ni el impacto termico en dispositivo durante sesiones largas de generacion.

## Enlaces

- Hugging Face: https://huggingface.co/Mr-J-369/SDXL-Qualcomm-8sGEN3
- Google Play (Fancy AI): https://play.google.com/store/apps/details?id=com.fancyai
- Apoyo al autor (Ko-fi): https://ko-fi.com/mrj369
- No se han encontrado en la informacion disponible papers, blogs tecnicos, repositorios de codigo ni demos adicionales.
