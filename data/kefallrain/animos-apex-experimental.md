# kefallrain/AniMos-Apex-experimental

## Resumen

AniMos Apex (Experimental) es un ajuste fino de parámetros completos del modelo de difusión text-to-image MOSS-Image-heal, desarrollado por el usuario kefallrain. Su objetivo es construir una base de ilustración anime 2D de propósito general que conserve las capacidades del modelo original: prompting en lenguaje natural, composición multi-personaje y renderizado de texto en chino e inglés. El modelo se publica como una instantánea experimental de entrenamiento, no como una versión final.

El repositorio contiene un único checkpoint correspondiente al final de la etapa 1 (adaptación amplia al dominio anime), tras 2.814 pasos de entrenamiento. Cada archivo almacena los pesos EMA del transformer en BF16, con un tamaño aproximado de 10,2 GB. La arquitectura subyacente es la de MOSS-Image, un modelo de difusión para generación de imágenes a partir de texto.

La relevancia de esta ficha es limitada por su carácter experimental: los checkpoints pueden reemplazarse o retirarse, y no hay datos publicados de benchmarks ni de composición del dataset de entrenamiento. Para versiones terminadas, el autor remite a kefallrain/AniMos-v2. La licencia Apache-2.0 se hereda de OpenMOSS-Team/MOSS-Image-Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (MOSS-Image); transformer con proyecciones de atencion q, k y v separadas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; checkpoint publicado en BF16 |
| Idiomas soportados | prompting en lenguaje natural; renderizado de texto en chino e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un unico archivo de ~10,2 GB con pesos EMA del transformer en BF16) |

## Arquitectura y entrenamiento

AniMos Apex es un ajuste fino de parámetros completos (full-parameter finetune) sobre MOSS-Image-heal, que a su vez deriva de OpenMOSS-Team/MOSS-Image-Base. Se trata de un modelo de difusión para generación de imágenes condicionada por texto, no de un modelo de lenguaje. Una particularidad técnica relevante es que las proyecciones de atención se almacenan como tensores `q`, `k` y `v` separados, en lugar del tensor `qkv` fusionado que usan los archivos de la carpeta `comfyui/` de MOSS-Image-heal, lo que afecta a la forma de cargar el checkpoint.

El entrenamiento se organiza por etapas. El único checkpoint publicado corresponde al final de la etapa 1 (adaptación amplia al dominio anime) tras 2.814 pasos, y los pasos se cuentan desde el inicio del ajuste. No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas adicionales más allá de la herencia de las capacidades del modelo base.

## Capacidades

- Generación de imágenes text-to-image orientada a ilustración anime 2D.
- Prompting en lenguaje natural, con buen rendimiento documentado con prompts largos y descriptivos.
- Composición multi-personaje, capacidad heredada de MOSS-Image.
- Renderizado de texto en chino e inglés dentro de la imagen generada.
- Integración con ComfyUI mediante `UNETLoader` y la cadena de nodos del modelo base.
- Estilización consistente cuando el prompt comienza con `anime illustration,`.
- No se documentan capacidades de tool calling, agentes, visión de entrada ni audio, por tratarse de un modelo de generación de imágenes.

## Casos de uso

- Producción de ilustraciones anime para proyectos personales o editoriales: el modelo genera imágenes 2D en estilo anime a partir de descripciones largas, adecuado para bocetos y arte conceptual.
- Creación de personajes consistentes en composiciones multi-personaje: la herencia de MOSS-Image permite describir varias figuras en un mismo prompt, útil para ilustraciones de grupo o escenas narrativas.
- Generación de carteles o portadas con texto en chino o inglés: el modelo conserva la capacidad de renderizar texto dentro de la imagen, útil para materiales promocionales bilingües.
- Prototipado rápido en ComfyUI: al cargarse como `diffusion_models` con `UNETLoader`, se integra en flujos de trabajo existentes para iterar sobre variaciones de estilo.
- Exploración de estilos para pipelines de arte: sirve como base experimental para evaluar la adaptación al dominio anime antes de migrar a AniMos-v2 en producción.
- Investigación sobre ajuste fino de modelos de difusión: al ser un snapshot intermedio con pesos EMA, permite estudiar la evolución del entrenamiento y comparar etapas.
- Generación de material de referencia para animación: las ilustraciones 2D pueden servir como referencia visual en preproducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en BF16 ocupa ~10,2 GB solo para el transformer; sumando el text encoder y el VAE, se requiere una GPU con al menos 16-24 GB de VRAM para inferencia en BF16.
- GPU recomendadas: A100, H100 o RTX 4090 para BF16; GPUs con 16 GB (RTX 4080, RTX 3090) pueden ser suficientes según la cadena de nodos y la resolución.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) y RTX 3090 (24 GB); en GPUs de 16 GB o menos puede requerir cuantización u optimizaciones no documentadas.
- Opciones de despliegue: ComfyUI mediante `UNETLoader` y la cadena de nodos de AniMos-v2; no se documentan otros entornos (vLLM, llama.cpp, Ollama, TGI no aplican a un modelo de difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AniMos Apex (Experimental) | no disponible | no aplica | sin benchmarks publicados | Apache-2.0 | Hugging Face, snapshot experimental |
| MOSS-Image-heal (base) | no disponible | no aplica | no disponible en esta ficha | no disponible | Hugging Face |
| AniMos-v2 (mismo autor) | no disponible | no aplica | no disponible en esta ficha | no disponible | Hugging Face, version terminada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Carácter experimental: los checkpoints pueden reemplazarse o eliminarse; no es una versión estable para producción.
- Con prompts muy cortos, el modelo puede derivar hacia un aspecto pictórico o fotográfico; se recomienda iniciar el prompt con `anime illustration,`.
- Funciona mejor con prompts largos y descriptivos; los prompts escuetos degradan la consistencia del estilo.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre un modelo base sin dataset publicado, no es posible evaluar sesgos de representación.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir anatomía, texto o composiciones incorrectas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones de MOSS-Image-Base y MOSS-Image-heal.
- Solo un checkpoint disponible (etapa 1); no hay garantía de calidad en otras fases del entrenamiento.
- El formato de atención con tensores `q`, `k`, `v` separados exige usar la cadena de nodos adecuada; cargarlo con los archivos `comfyui/` del modelo base puede fallar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kefallrain/AniMos-Apex-experimental
- Modelo base (MOSS-Image-heal): https://huggingface.co/KBlueLeaf/MOSS-Image-heal
- Versión terminada AniMos-v2: https://huggingface.co/kefallrain/AniMos-v2
- Modelo original (MOSS-Image-Base): https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
