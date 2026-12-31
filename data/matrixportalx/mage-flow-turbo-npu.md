# matrixportalx/mage-flow-turbo-npu

## Resumen
Mage-Flow-Turbo NPU es un paquete de pesos en formato GGUF preparado para ejecutar el modelo de generacion de imagenes a partir de texto Microsoft Mage-Flow-Turbo (4B parametros, destilado a 4 pasos y CFG 1) sobre la ruta de aceleracion Hexagon NPU de `stable-diffusion.cpp` en dispositivos Snapdragon. Lo publica el usuario `matrixportalx` como espejo de otros repositorios, con el objetivo de que sus aplicaciones puedan seguir accediendo a los ficheros aunque los repositorios fuente se retiren o se oculten.

El paquete contiene tres artefactos: un UNet/flow-matching cuantizado (`diffusion_model_q8.gguf`, con bloques en Q8_0 y capas de entrada, salida y tiempo en F16), un codificador de texto Qwen3-VL-4B en Q4_0 (`llm.gguf`) y el VAE de Mage-Flow en safetensors (`vae.safetensors`). Es relevante ahora porque permite inferencia de difusion de 4B en NPU de movil sin GPU dedicada, con un peso total de repositorio de 7,0 GB y licencia MIT para el modelo base.

No es un modelo de lenguaje: no genera texto, codigo ni ejecuta razonamiento. Es un generador texto-a-imagen, y la ficha se centra en esa tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion flow-matching (Mage-Flow-Turbo) + codificador de texto Qwen3-VL-4B + VAE Mage-VAE; ejecucion en ruta Hexagon NPU de stable-diffusion.cpp |
| Parametros totales | 4.115.745.408 (4,12B, segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (bloques del modelo de difusion), F16/F32 (capas de entrada, salida y tiempo), Q4_0 (codificador de texto Qwen3-VL-4B) |
| Idiomas soportados | no disponible (prompts en texto; el idioma de entrenamiento no se especifica) |
| Licencia | MIT (modelo base; codificador Qwen3-VL-4B bajo Apache 2.0) |
| Formato de pesos | GGUF (`diffusion_model_q8.gguf`, `llm.gguf`) y safetensors (`vae.safetensors`) |

## Arquitectura y entrenamiento
Mage-Flow-Turbo es un modelo de difusion de tipo flow-matching de 4B parametros, destilado para generar imagenes en 4 pasos de muestreo con clasificador libre (CFG 1). La inferencia se compone de tres piezas: el codificador de texto Qwen3-VL-4B (convertido a GGUF Q4_0), el modelo de difusion (UNet/transformer de flujo) convertido de `mage_flow_turbo_bf16.safetensors` a GGUF con los bloques grandes en Q8_0 y el resto en F16/F32, y el VAE `mage_flow_vae_bf16.safetensors`.

El paquete no aporta informacion sobre el conjunto de datos de entrenamiento, el numero de tokens/imagenes, ni si se aplico RLHF/DPO o destilacion por adversarial/rectified flow. La unica innovacion tecnica documentada es la conversion a GGUF y el empaquetado especifico para la ruta Hexagon NPU de `stable-diffusion.cpp` (etiqueta `snapdragon`), pensada para Android/movil. No hay cambios en los pesos mas alla de la cuantizacion.

## Capacidades
- Generacion de imagenes a partir de texto (text-to-image) en 4 pasos con CFG 1, apta para inferencia de baja latencia.
- Consumo de prompts descritos por un codificador de texto Qwen3-VL-4B, con mejor comprension de prompts largos y compuestos.
- Reconstruccion de imagenes via Mage-VAE en bf16 original y safetensors.
- Ejecucion en NPU Hexagon de SoC Snapdragon mediante `stable-diffusion.cpp`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas, vision (mas alla de la codificacion de texto) ni audio.
- No hay modo "thinking" ni etiquetas think en la model card.

## Casos de uso
- Generacion de imagenes on-device en moviles Snapdragon: el paquete coloca los tres artefactos en GGUF/safetensors listos para `stable-diffusion.cpp` con ruta NPU, permitiendo crear imagenes sin subir el prompt a la nube.
- Prototipado de apps de edicion creativa: usar el codificador Qwen3-VL-4B Q4_0 para prompts complejos y el modelo de difusion a 4 pasos para iterar rapido en un dispositivo.
- Filtrado y generacion de miniaturas en apps de galeria o notas: la latencia de 4 pasos con CFG 1 hace viable generar ilustraciones de acompanamiento en segundo plano.
- Investigacion sobre cuantizacion en NPU: comparar Q8_0/F16 en bloques frente a bf16 original midiendo calidad de imagen y tiempo de inferencia en Hexagon.
- Espejo de pesos para continuidad de aplicaciones: el autor mantiene el repositorio para que sus apps ("Rüya ve Esin") sigan teniendo acceso a los ficheros aunque las fuentes se retiren.
- Evaluacion de pipelines de difusion cuantizada: combinar Q4_0 en el codificador de texto con Q8_0 en el UNet para estudiar el compromiso calidad/tamano en 7 GB de repo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: el repositorio pesa 7,0 GB; la suma de pesos cuantizados (Q4_0 4B en el codificador + Q8_0 4B en difusion + VAE bf16) sugiere un uso de memoria en el rango de 6-8 GB para inferencia.
- GPU/SoC recomendados: NPU Hexagon en Snapdragon (objetivo principal del paquete); no se indica compatibilidad con A100, H100 ni RTX 4090 en la informacion disponible.
- Consumer GPU: no hay datos concretos; al ser GGUF, puede cargarse con `stable-diffusion.cpp` en GPU de escritorio, pero no se documenta.
- Opciones de despliegue: `stable-diffusion.cpp` (ruta Hexagon NPU), con los ficheros `diffusion_model_q8.gguf`, `llm.gguf` y `vae.safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponible (solo se indica el ajuste de 4 pasos y CFG 1, sin cifras medidas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Mage-Flow-Turbo NPU (este) | 4,12B | no disponible | GGUF + safetensors | MIT | Paquete para NPU Hexagon Snapdragon |
| Mage-Flow-Turbo (original, Comfy-Org/Mage-Flow) | 4B | no disponible | safetensors (bf16) | MIT | Pesos fuente del convertido |
| Krea-2-Turbo-npu (matrixportalx) | no disponible | no disponible | GGUF | no disponible | Origen del `llm.gguf` Q4_0 |
| Mage-Flow-Edit-Turbo-NPU (matrixportalx) | no disponible | no disponible | GGUF + safetensors | no disponible | Comparte ficheros de codificador y VAE |

## Limitaciones y advertencias
- No es un modelo de lenguaje: no responde a prompts conversacionales ni genera texto; su unica salida son imagenes.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles inexistentes o incoherentes con el prompt.
- Sesgos: no hay documentacion sobre sesgos del dataset de entrenamiento; se recomienda auditar el uso en produccion.
- Idiomas: no se especifica el idioma soportado por el codificador Qwen3-VL-4B en este paquete ni la calidad de prompts en castellano.
- Licencia: MIT para el modelo de difusion y Apache 2.0 para el codificador de texto; verificar atribucion en distribuciones.
- Cuantizacion agresiva: Q4_0 en el codificador y Q8_0 en el UNet pueden degradar la fidelidad al prompt frente a bf16; no hay mediciones publicadas.
- Es un espejo: los ficheros corresponden a conversiones de terceros (Comfy-Org/Mage-Flow, matrixportalx/Krea-2-Turbo-npu) sin validacion adicional; sin licencia propia del paquete.
- Compatibilidad limitada: la ruta NPU Hexagon de `stable-diffusion.cpp` es especifica de Snapdragon; en otros SoC puede requerir conversiones adicionales.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/matrixportalx/mage-flow-turbo-npu
- Fuente del modelo de difusion y VAE: https://huggingface.co/Comfy-Org/Mage-Flow
- Fuente del `llm.gguf`: https://huggingface.co/matrixportalx/Krea-2-Turbo-npu
- Perfil del autor: https://huggingface.co/matrixportalx
- Proyecto `stable-diffusion.cpp`: no se incluye enlace en la model card (no disponible)
- Paper o blog de Mage-Flow-Turbo: no disponible
