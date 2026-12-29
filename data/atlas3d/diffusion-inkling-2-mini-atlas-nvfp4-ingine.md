# Atlas3D/Diffusion-Inkling-2-mini-atlas-nvfp4-ingine

## Resumen

Diffusion-Inkling-2-mini-atlas-nvfp4-ingine es un checkpoint adaptado por Atlas3D a partir de Inkling 2 Mini, el modelo de Thinking Machines Lab. Se trata de un modelo de generacion de texto por difusion de bloques con denoising enmascarado (masked-denoising), en el que el LoRA de proyeccion de queries se fusiona en el checkpoint completo junto con los pesos de convolucion orientada al futuro aprendidos. El modelo esta pensado para generar texto rellenando mascaras dentro de cada bloque, un paradigma distinto al autorregresivo clasico.

Es relevante porque explora una via alternativa (difusion en bloques) para modelos de lenguaje de aproximadamente 26.000 millones de parametros, y viene acompanado de un runner especifico (`run_diffusion.py`) que facilita su evaluacion. Aunque la etiqueta del repositorio indica cuantizacion nvfp4, la model card del autor describe los pesos en BF16 (con algunos tensores FP32), safetensors e incluye tokenizador, con soporte para ingles y japones.

La fecha de creacion (28 de diciembre de 2026) y el hecho de tener 0 descargas sugieren que es un modelo muy reciente y poco contrastado por la comunidad. La ficha se redacta a partir de los metadatos y la model card disponibles, sin datos de benchmarks publics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer con block-diffusion y masked-denoising (adaptacion de Inkling 2 Mini) |
| Parametros totales | 26.017.278.464 (~26.000 millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | nvfp4 segun la etiqueta del repositorio; la model card describe BF16 con algunos tensores FP32 |
| Idiomas soportados | ingles y japones (en, ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 con algunos FP32, tokenizador incluido) |

## Arquitectura y entrenamiento

El modelo emplea generacion por difusion de bloques: en lugar de predecir token a token de forma autorregresiva, el runner rellena mascaras dentro de bloques de manera iterativa mediante denoising enmascarado. Se ha fusionado en el checkpoint completo el LoRA de proyeccion de queries del modelo base junto con convoluciones de "mirada hacia adelante" (forward-looking convolution) aprendidas dentro del bloque. El runner por defecto emplea bloques de 128 tokens y acepta tamanos de bloque entre 1 y 512; bloques mayores y umbrales de confianza menores pueden degradar la calidad de la salida.

No se dispone del detalle de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO: no disponible en la informacion proporcionada. Si se indica que es un finetune independiente de `thinkingmachines/Inkling-2-Mini` y que la metodologia se referencia en el paper DiCALM (arXiv:2611.33919).

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Generacion por difusion de bloques con denoising enmascarado (no autorregresiva).
- Control del tamano de bloque de generacion (entre 1 y 512 tokens, 128 por defecto).
- Integracion via runner propio (`run_diffusion.py`) con el tokenizador incluido.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (pipeline `text-generation`).

## Casos de uso

- Investigacion en modelos de difusion para texto: el modelo permite evaluar generacion por denoising enmascarado frente a modelos autorregresivos sobre una base de 26.000 millones de parametros, gracias a que el runner expone el tamano de bloque y umbrales de confianza.
- Prototipado conversacional en japones e ingles: para proyectos que quieran generar respuestas en ambos idiomas con un modelo de base apache-2.0, usando el runner incluido y bloques de 128 tokens.
- Experimentos academicos sobre LoRA y fusion de pesos: al ser un finetune con LoRA de proyeccion de queries fusionado, sirve para estudiar el impacto de la fusion y de las convoluciones futuras en la calidad del texto.
- Generacion paralela no autorregresiva: el enfoque por bloques puede utilizarse en tareas donde se quiera predecir una ventana de tokens de forma conjunta, por ejemplo generacion de plantillas o respuestas cortas, evaluando la calidad con distintos tamanos de bloque.
- Evaluacion de formatos y cuantizacion: la discrepancia entre la etiqueta `nvfp4` y los pesos BF16 descritos permite a ingenieros comparar precisiones y requisitos de VRAM en GPU CUDA.
- Base para nuevos finetunes: con licencia Apache 2.0 y tokenizador incluido, puede servir de punto de partida para experimentos de adaptacion en ingles y japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica que se necesita una GPU CUDA con espacio para unos 52 GB de pesos mas buffers de ejecucion en BF16. La etiqueta `nvfp4` sugiere una variante cuantizada de menor huella, pero no se detalla su VRAM.
- GPU recomendadas: no se especifica una lista concreta; por tamano, encajaria en GPU de datacenter como A100/H100 con suficiente VRAM, o en configuraciones multi-GPU.
- Cabe en GPU de consumo: no en tarjetas individuales de 24 GB en BF16; requeriria cuantizacion (nvfp4 u otras) o descarga en memoria, extremo no confirmado en la informacion disponible.
- Opciones de despliegue: runner propio incluido (`run_diffusion.py`) con `requirements.txt`; soporte para vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada solo menciona el modelo base concreto (`thinkingmachines/Inkling-2-Mini`), sin datos de parametros, contexto, rendimiento ni licencia del mismo para realizar una comparativa numerica. No se dispone de cifras de modelos alternativos comparables en el material aportado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentacion sobre sesgos del finetune.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje generativo; la model card advierte de que bloques mayores y umbrales de confianza menores pueden degradar la calidad de la salida.
- Soporte de idiomas limitado a ingles y japones; no se garantiza rendimiento en castellano.
- No se documenta soporte de tool calling, agentes ni contexto largo.
- La cuantizacion `nvfp4` aparece en el nombre del repositorio, pero la model card describe pesos BF16 (algunos FP32); debe verificarse el formato real antes de desplegar.
- El modelo es un finetune reciente (0 descargas), sin benchmarks publicados ni validacion comunitaria.
- El uso debe respetar la Model Acceptable Use Policy del modelo base de Thinking Machines Lab ademas de la licencia Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Diffusion-Inkling-2-mini-atlas-nvfp4-ingine
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper de referencia (DiCALM): https://arxiv.org/abs/2611.33919
- Politica de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia del repositorio: ./blob/main/LICENSE
- Notice del repositorio: ./blob/main/NOTICE
