# mushroomfleet/djz-chimera-zenkai

## Resumen

djz Chimera Zenkai es un checkpoint de generacion texto-a-imagen derivado de Stable Diffusion 2.1-768, publicado por el autor mushroomfleet (Drift Johnson, djz). Se trata de un ajuste fino entrenado sobre Johnson Diffusion Zenkai con el conjunto de datos Zenkai Beta2, orientado a la generacion de imagenes fotorrealistas y estilizadas a 768x768 mediante prediccion v (v-prediction).

Su rasgo diferencial es la estrategia de entrenamiento "revisionista": a diferencia de djz Pegasus Zenkai, que sacrifica la memoria de estilos previos, Chimera preserva en mayor medida los estilos originales contenidos en Zenkai Beta1. Esto lo hace relevante para usuarios que hacen stacking de estilos, merges o uso de LoRA y necesitan que el checkpoint base no olvide estilos ya aprendidos. El modelo se distribuye en safetensors/ckpt fp16 podados y en cinco cuantizaciones GGUF (Q8_0 a Q4_0) de entre 1,74 y 2,04 GB, pensadas para stable-diffusion.cpp.

Con alrededor de 1.303 millones de parametros en los tensores de peso del repositorio, un tamano de repo de 14,5 GB y 603 descargas en el Hub, es una opcion ligera para entornos de bajo consumo de VRAM respecto a los modelos SDXL o de difusion de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion UNet (Stable Diffusion 2.1-768, prediccion v) |
| Parametros totales | 1.303.609.230 (tensores de peso del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; resolucion de salida 768x768, con hires pass a 1280x1280) |
| Tipos de cuantizacion | fp16 (safetensors/ckpt), GGUF Q8_0, Q5_1, Q5_0, Q4_1, Q4_0 |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors, ckpt (pickle), GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de difusion latente de Stable Diffusion 2.1-768: UNet de prediccion v entrenada para generar latentes de 768x768, con el codificador de texto CLIP de SD 2.1. Los pesos se publican en fp16 y podados, en dos formatos equivalentes (safetensors recomendado y ckpt original en pickle de PyTorch). Las GGUF cuantizan los tensores de mayor tamano y mantienen el resto en fp16, generadas con stable-diffusion.cpp.

El entrenamiento parte del checkpoint base stabilityai/stable-diffusion-2-1 y aplica un ajuste fino sobre Johnson Diffusion Zenkai usando el dataset Zenkai Beta2. La model card indica que Chimera sigue un enfoque "revisionista" frente al "abrogativo" de Pegasus: conserva el conocimiento de los estilos originales de Beta1 en lugar de reescribirlo. El repositorio incluye el zip de captions y wildcards de Zenkai Beta2 (solo texto, sin imagenes) empleado en el entrenamiento. No se detallan numero de tokens, composicion del dataset, pasos de entrenamiento ni uso de RLHF o DPO, datos que no figuran en la informacion disponible.

## Capacidades

- Generacion de imagenes texto-a-imagen a 768x768 con prediccion v de SD 2.1-768.
- Estilizacion mediante disparadores de estilo (style triggers) y wildcards de captions del paquete Zenkai Beta2.
- Multi-style: preservacion de estilos previos de Zenkai Beta1, util para merges y apilado de LoRA.
- Soporte de prompts negativos y embeddings negativos (ejemplos con DangerGoose, DangerHorse y DangerMoose).
- Uso con hires pass o upscaling posterior (ejemplos a 1280x1280 con denoising 0.3).
- Compatibilidad con el ecosistema SD: samplers tipo Euler a, CFG, clip skip y LoRA de aceleracion (p. ej. LCM 4-step LoRA de SD 2.1-768 del mismo autor).
- Inferencia cuantizada via stable-diffusion.cpp con GGUF.
- No es un modelo de lenguaje: no dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agentes.

## Casos de uso

- Ilustracion conceptual y arte digital: generar imagenes a 768x768 (y 1280x1280 con hires pass) a partir de prompts descriptivos; los ejemplos de la model card cubren escenas urbanas, paisajes y temas de ciencia ficcion.
- Pipelines de estilo combinado: aplicar varios style triggers en un mismo prompt (por ejemplo TropicalAstronaut y ModernCity en el mismo ejemplo) gracias a la preservacion de estilos del enfoque revisionista.
- Base para merges y LoRA stacking: al no degradar tanto la memoria de estilos previos, es adecuado como checkpoint base para fusiones con otros modelos SD 2.1-768.
- Despliegue en hardware modesto: las GGUF Q4_0 (1,74 GB) y Q8_0 (2,04 GB) permiten ejecutar inferencia con stable-diffusion.cpp en equipos con poca VRAM o en CPU.
- Generacion de imagenes para prototipado rapido: con la LCM 4-step LoRA del mismo autor se pueden obtener imagenes en 4 pasos, util para iterar prompts y composiciones.
- Uso con wildcards de captions: el zip Zenkai Beta2 facilita prompts consistentes con la distribucion de entrenamiento, util en produccion de lotes tematicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: no disponible de forma explicita; con 1,3 mil millones de parametros en fp16 (unos 2,6 GB de pesos) mas activaciones y el codificador de texto CLIP, el rango esperable para SD 2.1-768 debe validarse en el entorno de despliegue.
- Cuantizaciones GGUF: Q8_0 ~2,04 GB, Q5_1 ~1,85 GB, Q5_0 ~1,82 GB, Q4_1 ~1,78 GB, Q4_0 ~1,74 GB, lo que reduce el consumo de memoria frente a fp16.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de pesos, el modelo es compatible con GPU de consumo, aunque no se citan modelos concretos (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: stable-diffusion.cpp (formato GGUF, mencionado por el autor); los formatos safetensors y ckpt son compatibles con el ecosistema habitual de SD 2.1 (AUTOMATIC1111, ComfyUI, diffusers) por la naturaleza del formato, aunque no se documentan explicitamente en la model card.
- Latencia y throughput: no disponibles; los ejemplos usan Euler a, 32 pasos, CFG 7, 768x768, clip skip 2 y un hires pass x1,667 a 1280x1280 con denoising 0.3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| djz Chimera Zenkai | ~1.303 millones | 768x768 | no disponible | Open RAIL++-M | Hugging Face (safetensors, ckpt, GGUF) |
| djz Pegasus Zenkai | no disponible | SD 2.1-768 | no disponible | Open RAIL++-M (heredada del base) | Hugging Face |
| Johnson Diffusion Zenkai Collection | no disponible | SD 2.1-768 | no disponible | Open RAIL++-M (heredada del base) | Hugging Face |
| Stable Diffusion 2.1-768 (base) | ~1,3 mil millones segun arquitectura SD 2.1 | 768x768 | no disponible | CreativeML Open RAIL++-M | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; el modelo hereda los del base Stable Diffusion 2.1 y de su dataset de entrenamiento, no descrito en detalle.
- Riesgo de alucinacion: como todo modelo de difusion texto-a-imagen puede producir contenido incoherente o no fiel al prompt, especialmente con prompts complejos; no hay datos cuantitativos de fidelidad.
- Limitaciones de formato: los ejemplos se basan en prompts en ingles; no se declaran idiomas soportados. La resolucion nativa es 768x768.
- Seguridad de los pesos: el archivo `.ckpt` es un pickle de PyTorch y puede ejecutar codigo al cargarse; el autor recomienda usar el `.safetensors` o cargar el ckpt con configuraciones seguras (por ejemplo `weights_only`).
- Licencia: CreativeML Open RAIL++-M incluye restricciones de uso (clausulas de uso responsable) que deben revisarse antes de un uso comercial en produccion.
- Datos de evaluacion ausentes: no hay benchmarks, latencias ni requisitos de hardware medidos publicados en la informacion disponible; el numero de descargas (603) y de likes (0) indica un uso comunitario limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mushroomfleet/djz-chimera-zenkai
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-2-1
- Coleccion Johnson Diffusion Zenkai: https://huggingface.co/mushroomfleet/Johnson-Diffusion-Zenkai-Collection
- djz Pegasus Zenkai: https://huggingface.co/mushroomfleet/djz-Pegasus-Zenkai
- DJZ Liminal Space: https://huggingface.co/mushroomfleet/djz-liminalspace
- RealJuggsXL: https://huggingface.co/mushroomfleet/RealJuggsXL
- SD 2.1-768 LCM 4-step LoRA: https://huggingface.co/mushroomfleet/sd21-768-LCM-4-step
- Danger Zoo negative embeddings: https://huggingface.co/mushroomfleet/djz-Danger-Zoo-Embeddings
- DJZ 4X Landscapes (Real-ESRGAN upscaler): https://huggingface.co/mushroomfleet/djz-4x-landscapes-ESRGAN-upscaler
- stable-diffusion.cpp (formato GGUF, mencionado por el autor): no disponible enlace directo en la informacion proporcionada
