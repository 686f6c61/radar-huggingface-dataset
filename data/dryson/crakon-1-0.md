# dryson/Crakon-1.0

## Resumen

Crakon-1.0 es un proyecto de modelo de generacion de imagenes texto-a-imagen desarrollado por el usuario dryson, construido sobre el modelo base `stabilityai/sd-turbo` y publicado en Hugging Face con la libreria `diffusers`. El repositorio se presenta como una linea de modelos de la familia "zet", disenada especificamente para fine-tuning accesible en una GPU T4 de Google Colab, lo que reduce la barrera de entrada frente a alternativas como SD3 Medium, cuyo codificador de texto T5-XXL exige mucha mas memoria.

El estado actual del proyecto es embrionario: la model card indica explicitamente que no se han publicado pesos ("No weights are published yet") y que el entrenamiento esta a la espera de que el usuario aporte un dataset de pares imagen-caption. El repositorio, de 2.6 GB, incluye un script preparado (`train_crakon_sdturbo.py`) para ejecutar un fine-tuning LoRA sobre la UNet con rango 8, 100 pasos y tasa de aprendizaje 1e-4, tras redimensionar las imagenes a 512x512.

La relevancia de este proyecto es limitada por ahora: se trata de una plantilla o receta reproducible para fine-tuning ligero de SD-Turbo, mas que de un modelo con capacidades demostradas. No hay benchmarks, no hay pesos descargables y el contador de descargas y likes es cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (heredada de SD-Turbo) con codificador de texto CLIP ViT-L/14 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompts de texto procesados por CLIP, limite tipico de 77 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el codificador CLIP es principalmente ingles) |
| Licencia | Apache-2.0 (sujeta a las licencias del modelo base y del dataset) |
| Formato de pesos | safetensors (pipeline `diffusers`), con adaptador LoRA separado en `lora/` |

## Arquitectura y entrenamiento

Crakon-1.0 se apoya en la arquitectura de SD-Turbo: un modelo de difusion latente con UNet y un unico codificador de texto CLIP (`openai/clip-vit-large-patch14`), lo que evita el coste de memoria del T5-XXL presente en SD3 Medium. La receta de entrenamiento planificada consiste en un fine-tuning LoRA sobre la UNet con rango 8, 100 pasos y aprendizaje de 1e-4, precedido de un preprocesado de las imagenes a 512x512 mediante redimensionado y recorte. Tras el entrenamiento, el adaptador LoRA se fusiona y se publica un pipeline autonomo en `diffusion/`, ademas del adaptador en `lora/`.

No se especifican datos de entrenamiento concretos: el dataset debe ser aportado por el usuario y no se indica numero de tokens, composicion ni si se aplica RLHF o DPO (en modelos de difusion estos metodos no son habituales). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en lenguaje natural (capacidad heredada de SD-Turbo, condicionada a que se publiquen pesos).
- Fine-tuning ligero mediante LoRA sobre la UNet, disenado para ejecutarse en una GPU T4.
- Publicacion de un pipeline `diffusers` autonomo y de un adaptador LoRA reutilizable.
- No se documentan capacidades de vision, audio, tool calling, agentes ni razonamiento multi-paso.
- Soporte multilingue: no disponible; el codificador CLIP esta orientado principalmente a ingles.

## Casos de uso

- Prototipado rapido de generacion de imagenes en entornos con recursos limitados: al estar pensado para una T4 de Colab, permite experimentar con fine-tuning de difusion sin acceso a GPUs de gama alta.
- Personalizacion de un modelo SD-Turbo con un dataset propio: el script `train_crakon_sdturbo.py` permite adaptar el modelo a un dominio concreto (por ejemplo, un estilo visual o una tematica) con solo 100 pasos de LoRA.
- Educacion y aprendizaje de fine-tuning de modelos de difusion: la receta es sencilla y reproducible, adecuada para cursos o talleres sobre LoRA y `diffusers`.
- Generacion de imagenes de baja latencia en produccion ligera: SD-Turbo esta disenado para pocos pasos de inferencia, lo que resulta util en aplicaciones donde la velocidad prima sobre la fidelidad maxima.
- Creacion de adaptadores LoRA intercambiables: el formato `lora/` permite distribuir estilos o dominios especificos sin duplicar el modelo base completo.
- Integracion en pipelines de `diffusers`: al seguir la interfaz estandar de la libreria, puede conectarse con herramientas existentes de generacion de imagenes en Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye pesos ni evaluaciones, y la model card no reporta metricas como FID, CLIP score ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el proyecto esta disenado para ejecutarse en una GPU T4 (16 GB de VRAM) durante el fine-tuning.
- GPU recomendadas: NVIDIA T4 (entorno objetivo declarado), y por extension GPUs consumer con al menos 8-16 GB de VRAM para inferencia de SD-Turbo.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060 12 GB, RTX 4070 o superiores, aunque no se aportan cifras concretas.
- Opciones de despliegue: pipeline `diffusers` en Python (formato nativo del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crakon-1.0 | no disponible | 512x512 | sin benchmarks | Apache-2.0 | sin pesos publicados |
| stabilityai/sd-turbo | no disponible | 512x512 | modelo base establecido | licencia Stability/sd-turbo | pesos publicados |
| stabilityai/stable-diffusion-3-medium | no disponible | hasta 1024x1024 | referencia de mayor calidad | licencia Stability | pesos publicados |

La comparativa es limitada porque Crakon-1.0 no publica pesos ni metricas; su unica ventaja declarada frente a SD3 Medium es el menor consumo de memoria al usar un unico codificador CLIP en lugar de T5-XXL.

## Limitaciones y advertencias

- No hay pesos publicados: el modelo no es usable actualmente, solo la receta de entrenamiento.
- Depende de un dataset aportado por el usuario; sin el, no se puede reproducir el fine-tuning.
- Licencia Apache-2.0 declarada, pero sujeta a las licencias del modelo base (SD-Turbo) y del dataset, que pueden imponer restricciones adicionales para uso comercial.
- Riesgo de sesgos y alucinacion visual heredado de SD-Turbo y del dataset que se utilice; no se documenta mitigacion alguna.
- El codificador CLIP esta orientado principalmente a ingles, por lo que los prompts en castellano pueden degradar la calidad.
- No se especifican requisitos de cuantizacion ni soporte para formatos como GGUF.
- Proyecto con cero descargas y cero likes: no hay evidencia de uso ni validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dryson/Crakon-1.0
- Modelo base: https://huggingface.co/stabilityai/sd-turbo
- Codificador de texto: https://huggingface.co/openai/clip-vit-large-patch14
