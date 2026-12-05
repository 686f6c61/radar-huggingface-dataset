# MeowqaraAI/zynra-1

## Resumen

Zynra 1 es un adaptador LoRA de bajo rango entrenado sobre Stable Diffusion 1.5 por Meowqara (MeowSamOPDZN Studio), un estudio encuadrado en la marca MNAI. No se trata de un modelo generativo desde cero, sino de un ajuste fino del UNet de SD 1.5 que aporta dos capacidades concretas: fotografías de escenas cotidianas y sprites de pixel-art, en tres relaciones de aspecto (cuadrada, 16:9 y 9:16). El adaptador ocupa apenas 6,4 MB y contiene 1.594.368 parámetros entrenables (rango 8, alpha 8), que se inyectan sobre los 860M del UNet base.

La propuesta de valor es la velocidad y la ligereza: combinado con LCM-LoRA de latent-consistency, permite generar imágenes en 8 pasos de inferencia con `guidance_scale=1.0`, lo que reduce drásticamente el coste computacional frente a los 20-50 pasos habituales en SD 1.5. Incorpora además un disparador textual propio, `/hyperdetail`, entrenado dentro del adaptador, que activa la variante de mayor detalle del modelo sin necesidad de configuración adicional en la aplicación que lo cargue.

Por su naturaleza (adaptador sobre SD 1.5, licencia CreativeML Open RAIL-M, solo inglés y 34 descargas en el momento de la ficha) es una pieza de nicho, orientada a prototipado rápido de generación de imágenes estilizadas y pixel-art en hardware modesto, más que a producción de alta fidelidad. El repositorio no incluye los pesos completos: es imprescindible descargar por separado el checkpoint base de SD 1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8, alpha 8) sobre UNet de Stable Diffusion 1.5 (difusión latente, transformer convolucional) |
| Parametros totales | 1.594.368 en el adaptador LoRA (~1,59M); UNet base de SD 1.5: 860M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del pipeline base) |
| Idiomas soportados | inglés (en) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (adaptador LoRA guardado con PEFT); requiere pesos base de SD 1.5 en safetensors/FP16 |

## Arquitectura y entrenamiento

Zynra 1 es un ajuste fino LoRA sobre el UNet de Stable Diffusion 1.5, un modelo de difusión latente con codificador de texto CLIP y decodificador VAE. El adaptador se entrena únicamente sobre el UNet (no sobre el codificador de texto ni el VAE), con rango 8, alpha 8, 1.000 pasos, tasa de aprendizaje 1e-4 y una única GPU Kaggle T4. El adaptador se guarda mediante PEFT y debe fusionarse con `merge_and_unload()` antes de cargar el LCM-LoRA para muestreo de pocos pasos.

El conjunto de datos combina 3.000 fotografías generales con leyendas humanas (COCO captions) y 1.000 imágenes de pixel-art con leyendas (pixel-art-atlas), lo que explica su doble competencia: objetos y escenas cotidianas por un lado, personajes y sprites pixel-art por otro. El entrenamiento se realizó en tres cubos de relación de aspecto: 512x512 (cuadrado), 768x432 (16:9) y 432x768 (9:16). No se documenta uso de RLHF, DPO ni preferencias humanas; es un ajuste supervisado puro sobre pares imagen-texto. La innovación destacable es el disparador `/hyperdetail` entrenado dentro del adaptador, que fuerza la variante de mayor detalle sin infraestructura adicional.

## Capacidades

- Generación de imágenes text-to-image a partir de descripciones en inglés.
- Generación de fotografías de escenas y objetos cotidianos (perros, gatos, parques, interiores).
- Generación de sprites y personajes en estilo pixel-art.
- Soporte de tres relaciones de aspecto nativas: 512x512, 768x432 (16:9) y 432x768 (9:16).
- Disparador `/hyperdetail` integrado en el prompt para forzar la versión de mayor detalle.
- Muestreo rápido con LCM-LoRA: 8 pasos de inferencia con `guidance_scale=1.0`.
- Compatible con el ecosistema diffusers y PEFT.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión de entrada ni audio: es exclusivamente generación de imágenes.

## Casos de uso

- Prototipado rápido de assets pixel-art para videojuegos: el modelo genera sprites y personajes en 512x512 o 16:9 en 8 pasos, lo que permite iterar bocetos de arte en minutos sobre una GPU consumer.
- Generación de ilustraciones para blogs y redes sociales: con los cubos 16:9 y 9:16 nativos se obtienen imágenes listas para publicar sin recortes, usando `/hyperdetail` para las piezas destacadas.
- Creación de mockups y placeholders en desarrollo web: imágenes cotidianas (interiores, parques, objetos) generadas rápidamente para sustituir contenido real en maquetas.
- Exploración de estilos para artistas: el disparador `/hyperdetail` permite comparar la versión estándar y la detallada del mismo prompt para evaluar variantes de acabado.
- Fines educativos y demos de difusión: al ser un LoRA de 6,4 MB sobre SD 1.5, es un caso de estudio ligero para enseñar ajuste fino con PEFT y muestreo LCM en entornos con recursos limitados.
- Generación por lotes en hardware modesto: al requerir 8 pasos y un adaptador mínimo, encaja en pipelines de generación masiva de imágenes estilizadas en GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pipeline completo SD 1.5 en FP16 requiere aproximadamente 4-6 GB de VRAM; el adaptador LoRA añade un coste despreciable (6,4 MB).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100. El entrenamiento se realizó en una Kaggle T4 (16 GB).
- Cabe en GPU consumer: sí, en RTX 3060/4060 y superiores; también en GPUs con 8 GB mediante `enable_model_cpu_offload()` o `enable_attention_slicing()`.
- Opciones de despliegue: diffusers (recomendado, con PEFT y LCM-LoRA), así como cualquier runtime compatible con SD 1.5 (ComfyUI, Automatic1111, InvokeAI) cargando el LoRA sobre el checkpoint base; llama.cpp y Ollama no aplican (no es un modelo de lenguaje).
- Latencia y throughput: no se publican cifras; con 8 pasos y `guidance_scale=1.0` la inferencia es sustancialmente más rápida que SD 1.5 estándar (20-50 pasos), pero no se dispone de medidas concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zynra 1 | LoRA sobre SD 1.5 | 1,59M (adaptador) + 860M (UNet base) | 512x512, 768x432, 432x768 | CreativeML Open RAIL-M | Hugging Face (34 descargas) |
| Stable Diffusion 1.5 | Modelo base completo | ~860M (UNet) | 512x512 nativo | CreativeML Open RAIL-M | Hugging Face (ampliamente disponible) |
| LCM-LoRA SD 1.5 | LoRA de aceleracion | no disponible | compatible con SD 1.5 | no disponible | Hugging Face (latent-consistency) |
| Pixel-art LoRA genericos | LoRA sobre SD 1.5 | variable | 512x512 | variable | Hugging Face / Civitai |

No se dispone de datos de rendimiento comparativo entre Zynra 1 y estas alternativas; la comparación se limita a tipo, tamano y licencia.

## Limitaciones y advertencias

- La relación de aspecto 9:16 es la más débil: el cubo vertical tuvo solo 664 imágenes de entrenamiento frente a 2.130 del horizontal, por lo que los rostros pueden verse desproporcionados en imágenes altas.
- Hereda todas las limitaciones y sesgos de Stable Diffusion 1.5, incluidos sesgos demográficos y estereotipos presentes en los datos de entrenamiento.
- Riesgo de alucinación visual: puede generar anatomías incorrectas, texto ilegible y detalles incoherentes, especialmente en prompts complejos.
- Solo soporta inglés; los prompts en otros idiomas no están garantizados.
- El repositorio contiene únicamente el adaptador LoRA (6,4 MB), no los pesos completos: es obligatorio descargar el checkpoint base de SD 1.5 por separado.
- La licencia CreativeML Open RAIL-M impone restricciones de uso: prohíbe usos dañinos descritos en la licencia y requiere que los derivados mantengan la misma licencia; conviene revisar las cláusulas antes de uso comercial.
- El disparador `/hyperdetail` está entrenado en el adaptador; su efecto puede degradarse si se combina con otros LoRA que alteren el espacio latente.
- Modelo de nicho con muy pocas descargas (34) y sin benchmarks publicados: no hay evidencia de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MeowqaraAI/zynra-1
- Modelo base SD 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- LCM-LoRA SD 1.5: https://huggingface.co/latent-consistency/lcm-lora-sdv1-5
- Dataset COCO captions: https://huggingface.co/datasets/Multimodal-Fatima/COCO_captions_train
- Dataset pixel-art-atlas: https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
