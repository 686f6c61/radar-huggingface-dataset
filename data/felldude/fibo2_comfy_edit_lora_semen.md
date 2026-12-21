# Felldude/Fibo2_Comfy_Edit_Lora_Semen

## Resumen

Fibo2_Comfy_Edit_Lora_Semen es un LoRA de edicion de imagen publicado por el usuario Felldude en Hugging Face, derivado mediante fine-tuning del modelo base briaai/Fibo-2.0-dev. El repositorio ocupa 0,2 GB y esta etiquetado con los pipelines text-to-image, image-to-image, inpainting y edicion multi-referencia, con soporte declarado para prompts estructurados. Su proposito declarado es introducir en el modelo base la capacidad de generar ediciones de imagen de contenido sexual explicito, segun los ejemplos de prompt incluidos en la model card.

El modelo se distribuye con licencia "other" identificada como bria-fibo, cuyo enlace apunta a Creative Commons Attribution-NonCommercial 4.0, lo que restringe el uso comercial. El unico idioma declarado es el ingles. El autor indica que el LoRA esta pensado para su uso en ComfyUI o con KQV fusionado, y advierte explicitamente de que no es compatible con PEFT de Diffusers.

La relevancia de esta ficha es fundamentalmente documental y de evaluacion de riesgos: se trata de un modelo con muy baja adopcion (43 descargas, 0 likes) y con un caso de uso claramente restringido por su contenido y su licencia no comercial. No se dispone de informacion sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (LoRA sobre el modelo base briaai/Fibo-2.0-dev, familia de difusion para imagen) |
| Parametros totales | no disponible (tamano del repositorio: 0,2 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | bria-fibo (licencia "other", enlazada a CC BY-NC 4.0) |
| Formato de pesos | no disponible (repositorio compatible con la libreria diffusers; el autor indica uso en ComfyUI o con KQV fusionado, no PEFT de Diffusers) |

## Arquitectura y entrenamiento

No se dispone de informacion tecnica sobre la arquitectura del modelo base briaai/Fibo-2.0-dev en la informacion proporcionada: no se detalla el tipo de backbone (UNet o transformer de difusion), el numero de parametros, la resolucion nativa ni el esquema de condicionamiento. El artefacto publicado es un ajuste fino de tipo LoRA sobre ese modelo base, segun las etiquetas `base_model:finetune:briaai/Fibo-2.0-dev` y `fine-tuning`.

Tampoco se documentan el numero de pasos de entrenamiento, el dataset utilizado, la composicion de las imagenes de entrenamiento, ni si se emplearon tecnicas como regularizacion, captions estructurados o aumento de datos. La model card unicamente menciona que el modelo esta orientado a "structured-prompts" y a edicion multi-referencia, sin aportar detalles sobre como se implementa ese condicionamiento.

## Capacidades

- Edicion de imagen a partir de una imagen de entrada y una instruccion textual (image-to-image).
- Inpainting: modificacion localizada de regiones de la imagen.
- Edicion multi-referencia, segun las etiquetas del repositorio.
- Soporte de prompts estructurados ("structured-prompts"), sin detalle del esquema.
- Generacion text-to-image heredada del pipeline declarado.
- Contenido explicito: la model card incluye ejemplos de prompt orientados a anadir fluido seminal a distintas regiones anatomicas.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision de entrada mas alla de la propia imagen a editar, audio ni modo de pensamiento.

## Casos de uso

- Edicion localizada de imagenes en flujos de trabajo con ComfyUI: el LoRA se carga sobre el modelo base FIBO-2.0-dev y se aplica mediante nodos de inpainting para modificar regiones concretas sin regenerar la imagen completa.
- Experimentacion artistica de contenido para adultos: el modelo esta disenado para generar ediciones explicitas, por lo que su uso queda limitado a entornos con control de acceso y verificacion de edad.
- Investigacion sobre sesgos y seguridad en modelos generativos: permite estudiar como un LoRA de bajo coste (0,2 GB) puede alterar el comportamiento de un modelo base con filtros o alineamiento, lo que resulta util para evaluar robustez de salvaguardas.
- Evaluacion de pipelines de moderacion de contenido: sirve como caso de prueba para clasificadores de imagenes y sistemas de deteccion de contenido NSFW en plataformas.
- Pruebas de compatibilidad de formatos de LoRA: el aviso del autor sobre KQV fusionado frente a PEFT de Diffusers lo convierte en un caso practico para validar conversiones de pesos entre ecosistemas.
- Docencia y auditoria de licencias: ejemplo de modelo derivado con licencia no comercial y restricciones de atribucion, util para ilustrar obligaciones legales en proyectos de IA generativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existen datos de FID, CLIP score, evaluaciones humanas ni comparativas cuantitativas frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base briaai/Fibo-2.0-dev, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; al tratarse de un LoRA de 0,2 GB sobre un modelo de difusion, la viabilidad dependera de la VRAM requerida por el modelo base.
- Opciones de despliegue: ComfyUI (indicado por el autor) o inferencia con KQV fusionado. El autor advierte de que no debe usarse con PEFT de Diffusers. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Felldude/Fibo2_Comfy_Edit_Lora_Semen | LoRA de edicion de imagen sobre FIBO-2.0-dev | no disponible (repo 0,2 GB) | no aplica | bria-fibo (no comercial) | Hugging Face, 43 descargas |
| briaai/Fibo-2.0-dev | Modelo base de difusion para imagen | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| Alternativas de edicion de imagen (p. ej. InstructPix2Pix, FLUX.1 Kontext) | Modelos de edicion por instruccion | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa de rendimiento. La unica comparacion fiable es estructural: este repositorio es un LoRA derivado del modelo base briaai/Fibo-2.0-dev, por lo que hereda sus capacidades y limitaciones y anade la especializacion de contenido explicito.

## Limitaciones y advertencias

- Contenido explicito: el modelo esta entrenado para generar imagenes sexualmente explicitas, lo que implica riesgos legales y de politica de uso en plataformas, y exige verificacion de edad y consentimiento en cualquier despliegue.
- Licencia no comercial: la licencia bria-fibo enlaza a CC BY-NC 4.0, por lo que el uso comercial no esta permitido sin autorizacion adicional.
- Compatibilidad limitada: el autor advierte de que el LoRA no funciona con PEFT de Diffusers y requiere ComfyUI o KQV fusionado, lo que restringe su integracion en pipelines estandar.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al ser un ajuste fino sobre un modelo base con datos no descritos, los sesgos del modelo base se heredan y pueden amplificarse con el fine-tuning.
- Alucinacion y artefactos: no hay datos sobre la fidelidad de las ediciones ni sobre la tasa de artefactos anatomicos, un riesgo conocido en modelos de difusion entrenados con datasets pequenos.
- Idiomas: solo ingles; los prompts en castellano no estan soportados explicitamente.
- Adopcion minima: 43 descargas y 0 likes, sin issues ni discusion documentada, lo que reduce la confianza en la reproducibilidad y el soporte.
- Ausencia de documentacion tecnica: no se especifican datos de entrenamiento, hiperparametros ni evaluaciones, lo que impide auditar el origen de las imagenes utilizadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Felldude/Fibo2_Comfy_Edit_Lora_Semen
- Modelo base: https://huggingface.co/briaai/Fibo-2.0-dev
- Licencia enlazada (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.en
