# johndpope/MiniMax-H3-LoT

## Resumen

MiniMax-H3-LoT es un conjunto de adaptadores de investigación (LoRA y cabezas LoT) desarrollados por johndpope sobre el modelo base MiniMaxAI/MiniMax-H3, un DiT (Diffusion Transformer) orientado a la generación de vídeo. El objetivo es permitir que el DiT opere sobre una disposición *Level-of-Token* (LoT), descrita en Nakayama et al. (arXiv 2610.05816): en lugar de procesar todos los tokens a resolución completa, se agrupan en tokens más grandes y menos numerosos en las zonas de bajo detalle, recuperando después la velocidad a resolución completa. Esto reduce el coste computacional del forward del DiT sin tocar el decodificador VAE.

En una única tarjeta de 24 GB se midió un forward de 124 fotogramas a 768×1344 en 52,3 s en modo denso frente a 18,3 s en modo LoT (2,85×). En el muestreador de ComfyUI la aceleración es de 2,6× por paso en un clip de 22 fotogramas y de 1,35× en una imagen fija. El repositorio incluye dos carpetas de *runs* (`run3_iso3d_distill` y `run4_nikki_distill`) con el adaptador LoT, la LoRA de rango 16 sobre el DiT FL2VA y los registros de entrenamiento.

Se trata de checkpoints de investigación, no de un modelo terminado: el propio autor advierte de que la salida LoT es visiblemente peor que la del H3 denso, con regiones gruesas borrosas y distorsión de caras en planos de *talking-head*. La licencia es la MiniMax H3 Community License, que excluye su uso en la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoT (cabezas + banco de extensión ajustado) y LoRA de rango 16 sobre el DiT FL2VA de MiniMax-H3 |
| Parametros totales | no disponible (adaptadores; el modelo base no reporta cifra en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión de vídeo; ventana temporal de 22 a 124 fotogramas en las pruebas) |
| Tipos de cuantizacion | Los adaptadores se distribuyen en safetensors; el DiT base usado en las pruebas es int8 ConvRot (pruned) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (uso y redistribución solo fuera de la UE, Reino Unido, Corea del Sur y EE. UU.; uso comercial por encima de 20 M USD anuales requiere autorización escrita de MiniMax) |
| Formato de pesos | safetensors (`adapter.safetensors`, `lora.safetensors`) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un Diffusion Transformer (DiT) para generación de vídeo; estos adaptadores añaden una vía LoT que reorganiza la malla de tokens en una jerarquía de resoluciones: tokens grandes en zonas de bajo detalle y tokens finos donde hace falta, con recuperación posterior de la velocidad a resolución completa. El adaptador incluye las cabezas LoT y un banco de extensión ajustado; la LoRA (rango 16) se aplica sobre el DiT FL2VA. La paridad está verificada: con configuración 1×1 el resultado LoT coincide con el denso (`lot/parity_h3.py`).

El entrenamiento parte del DiT int8 ConvRot FL2VA y usa destilación del profesor (H3 denso). El `run3_iso3d_distill` consta de tres tandas de 2.000 pasos sobre 777 imágenes fijas isométricas en 3D; el `run4_nikki_distill` añade 1.500 pasos sobre el run 3 con 516 clips de *talking-head* y pose de un personaje llamado "Nikki", cuyas referencias faciales provienen, según las notas del propio dataset, de una generación de Grok Imagine, más las imágenes fijas anteriores. Cada carpeta incluye `train_log.jsonl` con las curvas de entrenamiento.

## Capacidades

- Generación de vídeo y de imágenes fijas mediante el DiT de MiniMax-H3 con aceleración LoT en el forward.
- Aceleración configurable por disposición de tokens: `center`, `bands` y `uniform2`, con distintos factores de speedup según la forma del clip.
- Integración con ComfyUI mediante el nodo ComfyUI-MiniMax-H3-Image-Lane (flujos `lot_video_api.json` y `t1_lot_image_api.json`).
- Ejecución en Python a través del runtime musubi-tuner empaquetado en scrya-com/lot-diffusion.
- Entrenamiento propio a partir de vídeos mp4 o de latentes H3 existentes con la receta de destilación del profesor.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de difusión, no un LLM.
- Capacidades multilingües: no disponibles (no es un modelo de texto).

## Casos de uso

- Investigación sobre eficiencia en difusión: medir el impacto de la disposición LoT en calidad y latencia sobre un DiT de vídeo real, usando los scripts `time_lot_h3.py` y `parity_h3.py` para validar la implementación antes de experimentar.
- Prototipado de generación de vídeo en una sola GPU de 24 GB: el clip de 512×768 y 22 fotogramas con disposición `center` ofrece 2,55× de aceleración por forward, lo que permite iterar sobre prompts y semillas sin clúster.
- Generación de imágenes fijas en pipelines de previsualización: con 768×1152 y disposición `uniform2` se alcanza 2,48× en el forward, útil para generar *stills* de referencia antes de lanzar el vídeo completo.
- Reproducción de experimentos académicos: el par adaptador + LoRA + `train_log.jsonl` permite replicar la destilación del profesor descrita en el paper y comparar curvas de evaluación.
- Ampliación de un dataset propio de vídeo: la receta de entrenamiento desde mp4 permite adaptar el LoT a dominios concretos (por ejemplo, planos isométricos o *talking-heads*) partiendo de los checkpoints publicados.
- Docencia y divulgación: los flujos de ComfyUI con comparación lado a lado (una semilla, dos pasadas, LoT y densa) sirven para mostrar de forma medible el compromiso entre calidad y velocidad en difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FVD, CLIP score, etc.) en la información disponible. Los únicos datos medidos son de latencia, sobre una RTX PRO 4000 Blackwell de 24 GB, run-4, un forward del DiT con todos los bloques residentes:

| Forma | `center` | `bands` | `uniform2` |
|---|---|---|---|
| Imagen fija 768×1152 | 2,15× | 1,67× | 2,48× |
| Clip 512×768, 22 fotogramas | 2,55× | 1,92× | 3,24× |
| Clip 768×1344, 124 fotogramas (48 bloques en streaming) | 2,85× | 2,57× | no disponible |

En el muestreador de ComfyUI la aceleración es de 2,6× por paso en el clip de 22 fotogramas y de 1,35× en una imagen fija. El decodificado VAE no se acelera. En el caso de 124 fotogramas a 768×1344, el forward denso tarda 52,3 s frente a 18,3 s en LoT.

## Requisitos de hardware

- VRAM: los adaptadores ocupan 0,7 GB en el repositorio; el DiT base int8 ConvRot FL2VA debe caber además en memoria. Las pruebas se hicieron con todos los bloques residentes en 24 GB para formas de hasta 22 fotogramas a 512×768; para 124 fotogramas a 768×1344 se usó streaming de 48 bloques.
- GPU recomendadas: RTX PRO 4000 Blackwell (24 GB) es la plataforma medida; por capacidad, cualquier GPU de 24 GB o más (RTX 4090, RTX 5090, A100, H100) debería poder ejecutar las formas pequeñas, aunque no hay medidas publicadas en ellas.
- GPU de consumo: sí, cabe en tarjetas de 24 GB para las formas probadas; por debajo de esa cifra no hay datos.
- Despliegue: ComfyUI con el nodo ComfyUI-MiniMax-H3-Image-Lane, o Python con scrya-com/lot-diffusion (que incluye el runtime musubi-tuner). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un DiT de difusión.
- Latencia: 2,85× de aceleración en el forward de 124 fotogramas a 768×1344 (52,3 s denso frente a 18,3 s LoT); 2,6× por paso en el muestreador de ComfyUI para el clip de 22 fotogramas. Throughput absoluto no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Aceleración | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniMax-H3-LoT (este) | Adaptadores LoT + LoRA sobre DiT de vídeo | no disponible | no aplica | 2,85× en forward (124 frames, 768×1344) | MiniMax H3 Community (excluye UE, RU, Corea del Sur y EE. UU.) | Hugging Face, 0 descargas, 3 likes |
| MiniMax-H3 (base) | DiT de vídeo denso | no disponible | no aplica | 1× (referencia) | MiniMax H3 Community | Hugging Face (MiniMaxAI) |
| Alternativas de difusión de vídeo con destilación de pasos (p. ej. familia Stable Video Diffusion, Wan) | DiT de vídeo | no disponible | no aplica | no disponible | varía | no disponible en la información |

No se dispone de datos de benchmarks de calidad que permitan una comparación cuantitativa con alternativas; la comparación disponible es únicamente de latencia frente al H3 denso.

## Limitaciones y advertencias

- Checkpoint de investigación sin terminar: el autor indica que la salida LoT es visiblemente peor que la del H3 denso, con regiones gruesas borrosas y caras distorsionadas en planos de *talking-head*.
- La LoRA puede deformar cuerpos incluso con LoT desactivado.
- Restricción territorial severa: la licencia prohíbe descargar o usar los archivos en la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos.
- Uso comercial por encima de 20 M USD de facturación anual requiere autorización escrita de MiniMax; se aplica además la Acceptable Use Policy, que prohíbe la suplantación sin consentimiento y exige declarar la salida generada por máquina.
- Los datos de entrenamiento incluyen clips de un personaje ("Nikki") cuya cara de referencia proviene de una generación de Grok Imagine; no deben usarse estos pesos para suplantar a nadie.
- Riesgo de alucinación visual y artefactos propios de la difusión, agravados por el estado temprano del entrenamiento.
- Sin datos de sesgos, idiomas ni evaluación de calidad publicados.
- El decodificado VAE no se acelera, por lo que el speedup total del pipeline es menor que el del forward del DiT.
- Requiere usar el DiT int8 ConvRot FL2VA con el que se entrenaron los adaptadores y aplicar LoT Unscale Latent antes del VAE Decode; otras configuraciones pueden romper la paridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johndpope/MiniMax-H3-LoT
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Paper de referencia (Nakayama et al.): https://arxiv.org/abs/2610.05816
- Repositorio de código y entrenamiento: https://github.com/scrya-com/lot-diffusion
- Cheatsheet de entrenamiento: https://github.com/scrya-com/lot-diffusion/blob/main/lot/CHEATSHEET.md
- Entrenamiento desde mp4 propios: https://github.com/scrya-com/lot-diffusion/blob/main/lot/README.md#training-h3-for-lot-from-your-own-mp4s
- Nodo de ComfyUI: https://github.com/scrya-com/ComfyUI-MiniMax-H3-Image-Lane
- Resultados y renders (issue 1): https://github.com/johndpope/MiniMax-H3/issues/1
- Discusión help-wanted: https://github.com/scrya-com/lot-diffusion/discussions/1
- Licencia: https://huggingface.co/johndpope/MiniMax-H3-LoT/blob/main/LICENSE
- Aviso legal: https://huggingface.co/johndpope/MiniMax-H3-LoT/blob/main/NOTICE
- Runtime musubi-tuner: https://github.com/kohya-ss/musubi-tuner
- DiT base en Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
