# Comfy-Org/SDForcer

## Resumen

SDForcer es un paquete de pesos empaquetados por Comfy-Org para su uso en ComfyUI, distribuido como "diffusion-single-file". No es un modelo entrenado desde cero por Comfy-Org: agrupa y adapta ficheros de varios modelos base, entre ellos Voxoul/SDForcer, supra3d/supra-tex y Qwen/Qwen-Image-2.1, con el objetivo de facilitar su carga en flujos de trabajo de generacion de imagen y texturizado 3D.

El repositorio ocupa 36,9 GB e incluye el modelo de difusion Qwen-Image-2.1 (en variantes bf16 e int8), su text encoder basado en Qwen3-VL de 8B, el VAE correspondiente, un LoRA de materiales de SUPRA-Tex, y un VAE de texturas extraido de microsoft/TRELLIS.2-4B. La licencia declarada en la cabecera del repositorio es MIT, pero varios de los componentes incluidos estan sujetos a la Qwen Research License Agreement, que restringe el uso a investigacion y evaluacion sin fines comerciales.

La relevancia de este repositorio es practica: simplifica el despliegue de un pipeline completo de generacion de imagenes y texturas 3D dentro de ComfyUI, evitando al usuario tener que descargar y colocar manualmente ficheros de cuatro repositorios distintos. No se trata de un modelo de lenguaje, sino de un conjunto de artefactos de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (Qwen-Image-2.1) con text encoder Qwen3-VL 8B, VAE de imagen y VAE de texturas TRELLIS.2; LoRA de materiales SUPRA-Tex |
| Parametros totales | No disponible (el repo incluye varios ficheros; el text encoder es de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, fp16 e int8 (int8_convrot) |
| Idiomas soportados | No disponible |
| Licencia | MIT en la cabecera del repo; componentes sujetos a Qwen Research License Agreement (solo investigacion y evaluacion, sin uso comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no documenta un entrenamiento propio. Se compone de artefactos derivados de modelos existentes: el modelo de difusion Qwen-Image-2.1 (en versiones bf16 e int8 cuantizada), el text encoder Qwen3-VL de 8B (int8), el VAE de imagen Qwen-Image-2.1 en bf16, un VAE de forma (`sdforcer_shape_vae_fp16.safetensors`), el VAE de texturas de TRELLIS.2-4B (encoder y decoder fusionados en un solo fichero bf16) y un LoRA de materiales de SUPRA-Tex convertido al formato LoRA de ComfyUI, con los embeddings de modalidad almacenados en `diffusion_model.target_embeddings.config`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal del repositorio es de empaquetado e integracion: reorganiza y convierte pesos para que funcionen directamente en ComfyUI, incluyendo la conversion del adaptador de materiales a LoRA y la fusion del encoder y decoder del VAE de texturas.

## Capacidades

- Generacion de imagenes mediante el modelo de difusion Qwen-Image-2.1.
- Generacion y guiado de texturas 3D mediante el VAE de texturas de TRELLIS.2 y el VAE de forma incluido.
- Aplicacion de materiales y estilos mediante el LoRA de SUPRA-Tex.
- Comprension multimodal de prompts a traves del text encoder Qwen3-VL 8B.
- Ejecucion dentro de flujos de trabajo de ComfyUI con nodos estandar de diffusion_models, loras, text_encoders y vae.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Generacion de imagenes en ComfyUI: cargar `qwen_image_2.1_int8_convrot.safetensors` junto con el text encoder y el VAE para producir imagenes a partir de prompts de texto, aprovechando la cuantizacion int8 para reducir requisitos de memoria.
- Texturizado 3D: usar el VAE de texturas de TRELLIS.2 y el VAE de forma para generar texturas aplicables a mallas 3D dentro de un pipeline de diseno de activos.
- Aplicacion de materiales en activos 3D: emplear `supratex_material_lora.safetensors` como LoRA sobre Qwen-Image-2.1 para controlar la apariencia de materiales (madera, metal, tejidos, etc.) en las texturas generadas.
- Prototipado de pipelines de difusion: el repositorio agrupa todos los ficheros necesarios en una unica descarga, lo que facilita montar entornos de prueba reproducibles para investigacion sobre modelos de difusion.
- Evaluacion comparativa de cuantizaciones: al incluir variantes bf16 e int8 de los mismos pesos, permite medir el impacto de la cuantizacion en calidad y velocidad dentro de ComfyUI.
- Integracion en produccion de contenido visual: aunque las licencias de los componentes Qwen restringen el uso comercial, el pipeline puede emplearse en entornos de investigacion, docencia o evaluacion interna de herramientas de generacion de activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio completo ocupa 36,9 GB en disco; la inferencia con las variantes int8 reduce el consumo frente a bf16, pero no se documentan cifras concretas.
- El text encoder Qwen3-VL de 8B en int8 requiere aproximadamente varios GB de VRAM adicionales al modelo de difusion.
- GPU recomendadas: no disponible. Por el tamano de los pesos, es previsible que se necesiten GPUs con al menos 16-24 GB de VRAM para las variantes int8, y mas para bf16, pero no hay datos confirmados en la informacion proporcionada.
- Opciones de despliegue: ComfyUI (formato nativo del repositorio). No se documentan otros motores como vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos de difusion en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDForcer (Comfy-Org) | Paquete de difusion para ComfyUI | No disponible (incluye text encoder 8B) | No disponible | MIT en cabecera; componentes Qwen con licencia de investigacion | Hugging Face, 36,9 GB |
| Qwen-Image-2.1 (Qwen) | Modelo de difusion de imagenes | No disponible | No disponible | Qwen Research License Agreement | Hugging Face |
| TRELLIS.2-4B (Microsoft) | Modelo 3D con VAE de texturas | 4B (segun nombre del repo) | No disponible | MIT | Hugging Face |
| SUPRA-Tex (supra3d) | Adaptador de materiales para Qwen-Image-2.1 | No disponible | No disponible | Qwen Research License Agreement | Hugging Face |

## Limitaciones y advertencias

- La licencia MIT de la cabecera del repositorio no cubre todos los componentes: el modelo Qwen-Image-2.1, el text encoder Qwen3-VL y el LoRA de SUPRA-Tex estan bajo la Qwen Research License Agreement, que prohibe el uso comercial. Cualquier uso en produccion comercial requiere revisar y obtener las licencias correspondientes.
- El repositorio es un repackaging, no un modelo original; los sesgos y limitaciones de cada componente individual (Qwen-Image-2.1, TRELLIS.2, SUPRA-Tex) se heredan sin que se documenten en esta ficha.
- No hay informacion sobre sesgos conocidos, tasas de alucinacion ni limitaciones de idioma de los componentes.
- El tamano de 36,9 GB y la ausencia de datos de VRAM dificultan estimar requisitos de hardware sin pruebas propias.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es muy reciente y no ha sido ampliamente validado por la comunidad.
- La fecha de creacion (2026-12-20) y actualizacion (2026-12-20) son las unicas referencias temporales disponibles; no hay historial de versiones documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Comfy-Org/SDForcer
- Modelo original SDForcer: https://huggingface.co/Voxoul/SDForcer
- Qwen-Image-2.1 (original): https://huggingface.co/Qwen/Qwen-Image-2.1
- Qwen-Image-2.1 (empaquetado Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- TRELLIS.2-4B (Microsoft): https://huggingface.co/microsoft/TRELLIS.2-4B
- SUPRA-Tex (supra3d): https://huggingface.co/supra3d/supra-tex
- ComfyUI (GitHub): https://github.com/Comfy-Org/ComfyUI
