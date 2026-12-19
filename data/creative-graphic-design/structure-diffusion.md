# creative-graphic-design/structure-diffusion

## Resumen

StructureDiffusion es un metodo de generacion texto-a-imagen sin entrenamiento (training-free) que mejora el enlazado de multiples objetos y atributos en Stable Diffusion. Lo desarrollan Weixi Feng et al. y fue publicado en ICLR 2023 (arXiv:2212.05032); el repositorio de Hugging Face lo comparte la organizacion creative-graphic-design. El metodo analiza cada prompt en ingles en sintagmas nominales mediante parsing de constitucion o de grafos de escena, codifica tanto el prompt completo como los sintagmas individuales y combina sus claves y valores de atencion cruzada durante el proceso de denoising.

La relevancia practica es que no requiere reentrenar pesos: se implementa como una extension de `diffusers.StableDiffusionPipeline` (`StructureDiffusionPipeline`) con opciones `parser_type` y `conjunction`, y se apoya en el checkpoint Stable Diffusion v1.4 de CompVis. El repositorio publicado contiene unicamente codigo, sin pesos propios del metodo; los pesos se descargan aparte desde el checkpoint base, que es un modelo con acceso restringido (gated) bajo licencia CreativeML OpenRAIL-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion model (UNet + encoder de texto CLIP) con guiado por atencion cruzada estructurada; no entrena pesos nuevos |
| Parametros totales | No disponible (depende del checkpoint base Stable Diffusion v1.4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (prompts en ingles; la longitud la fija el tokenizer CLIP del checkpoint base) |
| Tipos de cuantizacion | No disponible (heredados del checkpoint base; el paquete no define cuantizaciones propias) |
| Idiomas soportados | Ingles (prompts) |
| Licencia | Apache-2.0 para el paquete de codigo; los pesos de Stable Diffusion v1.4 tienen terminos CreativeML OpenRAIL-M |
| Formato de pesos | No aplica al paquete (solo codigo); el checkpoint base se carga con `from_pretrained` de diffusers |

## Arquitectura y entrenamiento

StructureDiffusion no es un modelo entrenado desde cero, sino un metodo de guiado de inferencia sobre Stable Diffusion. El pipeline parsea el prompt en ingles en sintagmas nominales usando un parser de constitucion (Stanza) o, opcionalmente, un parser de grafos de escena (spaCy). A continuacion codifica el prompt completo y cada sintagma por separado, y combina las claves y valores de atencion cruzada de ambas codificaciones durante el denoising para que cada atributo quede ligado al objeto correcto.

No hay datos de entrenamiento propios ni fases de RLHF/DPO: el metodo es training-free y modifica unicamente la condicion de atencion cruzada. La innovacion tecnica clave es el guiado por estructura linguistica (structured diffusion guidance), que mejora la adhesion al prompt en escenas con multiples objetos, atributos y relaciones. El comportamiento de generacion hereda los datos, sesgos y restricciones del checkpoint Stable Diffusion v1.4 seleccionado.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en ingles.
- Mejora del enlazado de objetos multiples y atributos (attribute binding) mediante guiado por estructura linguistica.
- Soporte de dos modos de parsing: constitucion (Stanza, por defecto) y grafos de escena (spaCy, opcional).
- Opciones de configuracion `parser_type` y `conjunction` en el pipeline.
- Integracion con `diffusers` como extension de `StableDiffusionPipeline`.
- No incluye tool calling, agentes, vision, audio ni modo de razonamiento; es exclusivamente un pipeline de difusion texto-a-imagen.

## Casos de uso

- Investigacion en generacion texto-a-imagen: evaluar mejoras de adhesion al prompt con prompts que describen varios objetos y atributos, comparando resultados frente a Stable Diffusion sin guiado estructurado.
- Diseno creativo con escenas complejas: generar borradores visuales de composiciones con varios elementos (por ejemplo, "un gato rojo junto a una silla azul") donde el enlazado de atributos es critico.
- Prototipado de material grafico: producir imagenes preliminares para flujos de diseno, revisandolas despues en cuanto a adhesion al prompt y adecuacion de contenido.
- Experimentacion con parsing linguistico: comparar el efecto del parser de constitucion frente al de grafos de escena sobre la misma semilla y prompt.
- Reproducibilidad de experimentos: registrar checkpoint, parser, scheduler, dimensiones, semilla y pasos de inferencia para comparar resultados entre configuraciones.
- Docencia y formacion: ilustrar como el guiado de atencion cruzada condiciona la generacion sin necesidad de reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del checkpoint Stable Diffusion v1.4 y de la precision y resolucion empleadas.
- GPU recomendadas: no disponible en la informacion proporcionada; el metodo se ejecuta sobre el checkpoint base de difusion, por lo que los requisitos son los de Stable Diffusion v1.4.
- Cabe en GPU consumer: no disponible como dato explicito; depende del checkpoint base.
- Opciones de despliegue: pipeline de `diffusers` (`StructureDiffusionPipeline`), instalable como paquete desde el archivo del repositorio o mediante checkout con `uv sync --package structure-diffusion`.
- Latencia y throughput estimados: no disponible.
- Prerrequisitos de software: modelos de Stanza en ingles (`tokenize,pos,constituency`) para el parser de constitucion; modelo de spaCy en ingles para el parser de grafos de escena (opcional).

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. Como referencia estructural, el metodo se apoya en Stable Diffusion v1.4 y se diferencia de la inferencia estandar de Stable Diffusion por el guiado de atencion cruzada estructurada, sin cambios en los pesos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StructureDiffusion (este) | No disponible (hereda SD v1.4) | No disponible | No disponible | Apache-2.0 (codigo) / CreativeML OpenRAIL-M (pesos base) | Codigo en HF; pesos base gated |
| Stable Diffusion v1.4 | No disponible | No disponible | No disponible | CreativeML OpenRAIL-M | Gated en HF |
| Alternativas de guiado estructurado | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El parser de constitucion por defecto es solo para ingles; los prompts en otros idiomas no estan soportados.
- Requiere instalar por separado los modelos de Stanza en ingles (tokenize, pos, constituency) y, para grafos de escena, un modelo de spaCy en ingles.
- Los resultados varian segun el checkpoint, el parser, el scheduler, el dispositivo, la precision y las versiones de las librerias.
- El paquete no incluye pesos propios; depende del checkpoint Stable Diffusion v1.4, que es gated y exige solicitar acceso y aceptar los terminos CreativeML OpenRAIL-M.
- El comportamiento de generacion hereda los sesgos, datos de entrenamiento y restricciones del checkpoint base.
- No ofrece garantia de seguridad de imagen; las imagenes generadas no deben tratarse como representaciones verificadas de personas o eventos reales.
- Riesgo de alucinacion visual: las imagenes no deben usarse como evidencia de que los atributos del prompt se hayan renderizado correctamente.
- Recomendacion: inspeccionar las imagenes antes de su uso posterior y registrar los parametros de inferencia para comparar resultados.

## Enlaces

- Hugging Face: https://huggingface.co/creative-graphic-design/structure-diffusion
- Paper (arXiv): https://arxiv.org/abs/2212.05032
- Implementacion oficial (Structured Diffusion Guidance): https://github.com/weixi-feng/Structured-Diffusion-Guidance/tree/773b2ba068c6cc60443d5d747a725413c8c9d46f
- Checkpoint base (CompVis/stable-diffusion-v1-4): https://huggingface.co/CompVis/stable-diffusion-v1-4
- Documentacion de diffusers: https://huggingface.co/docs/diffusers/index
- Pipeline Stable Diffusion text2img: https://huggingface.co/docs/diffusers/api/pipelines/stable_diffusion/text2img
- Stanza: https://stanfordnlp.github.io/stanza/
- spaCy: https://spacy.io/
- Repositorio design-generators: https://github.com/creative-graphic-design/design-generators
