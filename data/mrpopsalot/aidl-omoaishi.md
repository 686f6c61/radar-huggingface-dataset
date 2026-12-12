# mrpopsalot/aidl-omoaishi

## Resumen

AIDL: OmoAIShi es un adaptador LyCORIS (en concreto, un LoKr de matriz completa según la model card, aunque en el texto de presentación se menciona LoCon) desarrollado por Mr Pops Alot para modelos de difusión texto-a-imagen. Su función es incorporar conceptos relacionados con pañales y temáticas ABDL (infantilismo y fetichismo de pañales) a modelos base de generación de imágenes, un conjunto de conceptos que, según el autor, los modelos base y otros LoRA no cubrían de forma satisfactoria.

El adaptador se distribuye a través de Hugging Face con la librería diffusers y un tamaño de repositorio de 6,3 GB. Está entrenado para varios modelos base de la familia Stable Diffusion XL y arquitecturas afines, incluyendo OpenMOSS-Team/MOSS-Image-Base, ChenkinRF/ChenkinNoob-XL-v0.2-Rectified-Flow, Laxhar/noobai-XL-Vpred-1.0, OnomaAIResearch/Illustrious-XL-v2.0, neta-art/neta-lumina y CabalResearch/Mugen. La versión documentada en la model card (V18, "Full-Ups Edition") está orientada a Anima, con entrenamiento a 512 píxeles.

Es relevante en su nicho por ser el primer elemento de la serie AIDL (AI Diaper LyCORIS) y por emplear un formato de adaptador pensado para albergar múltiples conceptos en un mismo fichero. Se trata de un modelo marcado explícitamente como NSFW (no apto para todo público), en estado de alfa pública, y entrenado y probado únicamente con personajes dibujados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LyCORIS (LoKr de matriz completa; el texto menciona también LoCon) sobre modelos de difusión texto-a-imagen |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de imagen; los prompts se describen en la model card en inglés) |
| Licencia | Apache 2.0 (o la licencia del modelo base correspondiente) |
| Formato de pesos | diffusers; el repositorio ocupa 6,3 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LyCORIS que se aplica sobre modelos de difusión latente de tipo Stable Diffusion XL y variantes (MOSS Image, Anima, NoobAI-XL, Illustrious-XL, Mugen, neta-lumina). La model card indica que se emplea LyCORIS LoKr de matriz completa (con referencias previas a LoCon) en lugar del formato LoRA convencional, con el objetivo de poder entrenar varios conceptos dentro de un mismo adaptador. Las versiones documentadas se entrenaron a 512 píxeles para MOSS Image y Anima, mientras que otras variantes comentadas en el código de la model card se entrenaron a 1024 píxeles.

No se proporcionan datos sobre el volumen del dataset de entrenamiento, la composición de las imágenes, el número de pasos ni si se aplicaron técnicas de refinamiento como RLHF o DPO (no aplicables de forma habitual en difusión, pero no confirmadas). Tampoco se detallan innovaciones técnicas adicionales más allá del uso de LyCORIS para albergar múltiples conceptos. El estado del proyecto es de alfa pública y el autor advierte que las generaciones no representan el modelo final.

## Capacidades

- Generación de imágenes texto-a-imagen condicionada por el modelo base sobre el que se aplica el adaptador.
- Incorporación de conceptos relacionados con pañales y temáticas ABDL que, según el autor, los modelos base no representan de forma fiable.
- Soporte de múltiples conceptos dentro de un mismo adaptador gracias al formato LyCORIS empleado.
- Compatibilidad con varios modelos base de la familia SDXL y afines (MOSS Image, Anima, NoobAI-XL, Illustrious-XL, Mugen, neta-lumina), según la variante.
- Entrenado y probado exclusivamente con personajes dibujados (no fotorrealismo).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o vídeo, por tratarse de un modelo de imagen.

## Casos de uso

- Generación de ilustraciones de personajes con vestuario y accesorios específicos: el adaptador permite representar de forma consistente prendas y conceptos que el modelo base no genera de manera fiable, útil para ilustradores que trabajan con encargos de nicho.
- Creación de arte conceptual para proyectos de ficción adulta: sirve para explorar variaciones de diseño de personajes dentro de un estilo dibujado, aplicando el adaptador sobre un modelo base SDXL.
- Producción de contenido para comunidades especializadas: el adaptador está pensado para usuarios que ya trabajan con modelos base como Illustrious-XL o NoobAI-XL y necesitan un complemento temático concreto.
- Experimentación con adaptadores LyCORIS multi-concepto: investigadores o desarrolladores interesados en cómo se comporta un LoKr de matriz completa frente a un LoRA convencional al albergar varios conceptos pueden usar este repositorio como caso de estudio.
- Integración en flujos de trabajo con diffusers: al distribuirse en formato diffusers, puede cargarse mediante la librería de Hugging Face en pipelines de generación por lotes.
- Pruebas comparativas entre modelos base: al existir variantes para MOSS Image, Anima, NoobAI-XL, Illustrious-XL y otros, permite evaluar cómo un mismo concepto se comporta en distintas arquitecturas base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al ser un adaptador, los requisitos dependen del modelo base sobre el que se aplique (los modelos SDXL suelen requerir del orden de 8-12 GB de VRAM en fp16, aunque este dato no se confirma en la información proporcionada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: la librería indicada es diffusers; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a modelos de difusión en la mayoría de los casos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Licencia | Disponibilidad |
|---|---|---|---|---|
| AIDL: OmoAIShi (este) | LyCORIS (LoKr/LoCon) | MOSS Image, Anima, NoobAI-XL, Illustrious-XL, Mugen, neta-lumina | Apache 2.0 o la del base | Hugging Face, GitLab, Booth |
| AIDL: Mini | Adaptador de la misma serie (experimental) | no disponible | no disponible | Hugging Face |
| Otros LoRA/LyCORIS temáticos de la comunidad | LoRA/LyCORIS | SDXL y variantes | variable | Hugging Face, Civitai |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Contenido NSFW: el modelo está diseñado explícitamente para fines no aptos para todo público y sus etiquetas incluyen conceptos sexuales y escatológicos; no debe desplegarse en entornos sin control de acceso.
- Estado alfa pública: el autor advierte que las generaciones no representan el modelo final y pueden presentar inconsistencias.
- Entrenado solo con personajes dibujados: no está pensado para fotorrealismo y su comportamiento con imágenes reales no está validado.
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre ilustraciones y un nicho concreto puede heredar los sesgos estilísticos y demográficos de los modelos base y del dataset.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomía incorrecta o detalles incoherentes, especialmente en conceptos poco representados.
- Limitaciones de idioma: no se especifican idiomas soportados; los prompts de la model card están en inglés.
- Restricciones de licencia: se declara Apache 2.0, pero se indica que prevalece la licencia del modelo base correspondiente, por lo que el uso comercial depende del modelo sobre el que se aplique el adaptador.
- Dependencia del modelo base: el rendimiento y la calidad dependen en gran medida del modelo base elegido y de la variante del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/mrpopsalot/aidl-omoaishi
- Repositorio GitLab: https://gitgud.io/mrpopsalot/aidl-omoaishi
- Página de Booth: https://mrpopsalot.booth.pm/items/7895981
- Foro AllTheFallen: https://allthefallen.moe/forum/index.php?resources/aidl-omoaishi.7465/
- Foro Roriwalrus: https://www.roriwalrus.com/index.php?threads/aidl-omoaishi-diaper-lora.2905/
- Foro Azkosel's Corner: https://azkoselscorner.com/index.php?threads/aidl-omoaishi-diaper-lora.2796/
- Guía para principiantes de SD: https://gitgud.io/pops-aidl/sd-beginners-guide
- AIDL: Mini (adaptador relacionado): https://huggingface.co/mrpopsalot/aidl-mini
