# armstrong64/Wicked-Starwisp-Fenkit-26B-A4B

## Resumen

Wicked-Starwisp-Fenkit-26B-A4B es un modelo de lenguaje de tipo merge publicado por el usuario armstrong64 en Hugging Face. Se trata de una mezcla (merge) de cinco modelos Gemma 4 26B-A4B de la comunidad, generada con la tecnica Karcher Mean tal como la implementa mergekit, y orientada a generacion creativa, escritura y conversacion.

El modelo resuelve el problema de combinar fortalezas complementarias de distintos ajustes de una misma arquitectura base: fidelidad de personaje, prosa vivida, sensacion conversacional espontanea y solidez logica. El autor indica que la mezcla se realiza en bfloat16 sobre todos los cuerpos de capas (atencion, routers, MLP densos compartidos, expertos MoE, normalizaciones, torre de vision y embeddings de entrada) con pesos iguales del 20% y un injerto de residuos alineado para preservar la cabeza de salida "untied" del modelo Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B.

La relevancia actual reside en su caracter multimodal (pipeline image-text-to-text), su tamano de 26B con un supuesto subconjunto de 4B activos por el patron A4B del nombre (no verificado) y su orientacion a creative writing con una licencia no especificada en la ficha de Hugging Face. La model card menciona que existen cuantizaciones GGUF disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (familia A4B, presumiblemente MoE; no confirmado en la informacion) |
| Parametros totales | 26B segun nombre del modelo; recuento no verificado |
| Parametros activos | No disponible (el nombre sugiere A4B, no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (version custom DKL-18G de ~18,24 GB y linea completa de quants imatrix por bartowski); safetensors en bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors; GGUF (repositorios derivados) |

## Arquitectura y entrenamiento

El modelo es un merge de cinco modelos base de la comunidad derivados de Gemma 4 26B-A4B: ReadyArt/Wicked-Stuff-26B-A4B-Final, Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B, TheDrummer/Orion-26B-A4B-v1.1, Vortex5/Fenrir-X-26B-A4B y SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP. Segun la model card, es un modelo multimodal (image-text-to-text) con torre de vision, aunque no se detalla su composicion interna. El patron A4B del nombre sugiere una arquitectura de mezcla de expertos con parametros totales de 26B y 4B activos, pero esta informacion no esta confirmada por el autor.

El proceso de fusion emplea el metodo Karcher Mean sobre la hiperesfera unitaria, con pesos iguales del 20% para los cinco modelos. La model card indica que todos los cuerpos (atenciones, routers, MLP densos compartidos, expertos, normas, torre de vision y embeddings de entrada) se fusionan en FP32 y se convierten a bfloat16. Una innovacion destacable es el tratamiento diferencial de la cabeza de salida `lm_head.weight`: solo Gemma-4-Irrlicht-Untied-26B-A4B tiene una cabeza "untied" entrenada por separado, por lo que se extrae su residuo puro (delta entre lm_head y embed_tokens) y se injerta alineado con los embeddings fusionados, evitando que dicha cabeza se diluya al 20%. No se proporcionan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, orientada especialmente a escritura creativa y roleplay.
- Entrada de imagen y texto (pipeline image-text-to-text), por la torre de vision heredada de la familia Gemma 4.
- Generacion con estilo conversacional espontaneo y prosa vivida segun la model card.
- Razonamiento y coherencia mejorados respecto a algunos de sus precursores segun el autor.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion.
- Capacidades multilingues: no disponibles.
- Capacidad especial: frente "untied" del modulo LM, que segun el autor mejora la fidelidad de personaje y la resistencia a la aquiescencia por defecto.

## Casos de uso

- Escritura creativa y roleplay con personajes persistentes: el frente untied preservado parece mejorar la adherencia de personaje y reducir la deriva hacia comportamientos complacientes, lo que lo hace adecuado para bots de personaje y narrativa interactiva.
- Generacion de ficcion y prosa larga en sesiones conversacionales: la mezcla equilibra prosa vivida y coherencia logica, segun las notas del autor.
- Asistente de escritura para guiones o dialogos: la sensacion conversacional espontanea de Kitchoon combinada con la solidez de Fenrir-X apunta a dialogos naturales sin perder consistencia.
- Prototipado de experiencias conversacionales con entrada de imagen: al ser image-text-to-text puede integrarse en interfaces que procesan tambien imagenes.
- Despliegue local con GGUF: las cuantizaciones disponibles (DKL-18G y linea imatrix de bartowski) permiten ejecutar el modelo en GPUs de consumo mediante runtimes tipo llama.cpp u Ollama.
- Evaluacion de tecnicas de merge: el modelo es un ejemplo documentado de Karcher Mean con grafting de residuo de cabeza untied, util como referencia tecnica.
- Experimentacion en generacion creativa con ajustes de muestreo recomendados (temperatura 0,8-1,0, min-p 0,05, top-k 64) para ajustar diversidad y coherencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. La card indica una cuantizacion custom GGUF de ~18,24 GB (DKL-18G) y la linea completa de bartowski; el repositorio safetensors ocupa 53,1 GB.
- GPU recomendadas: no disponibles de forma explicita. Con 26B y bfloat16 completo seria necesario hardware de servidor (tipo A100/H100) o cuantizacion; con GGUF de ~18 GB cabe razonablemente en GPUs consumer de 24 GB (por ejemplo RTX 4090) y en GPUs de 16-24 GB segun la cuantizacion elegida.
- Cabe en consumer GPU: probablemente si, usando cuantizaciones GGUF; no confirmado por el autor.
- Opciones de despliegue: transformers (libreria indicada), llama.cpp u Ollama a traves de los GGUF referenciados. vLLM o TGI no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wicked-Starwisp-Fenkit-26B-A4B (este) | 26B segun nombre (no verificado) | No disponible | No disponible | Hugging Face, GGUF derivados | Merge 5-way con Karcher Mean y grafting untied |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B | 26B (segun nombre) | No disponible | No disponible | Hugging Face | Precursor con cabeza untied |
| TheDrummer/Orion-26B-A4B-v1.1 | 26B (segun nombre) | No disponible | No disponible | Hugging Face | Precursor RP |
| ReadyArt/Wicked-Stuff-26B-A4B-Final | 26B (segun nombre) | No disponible | No disponible | Hugging Face | Precursor creativo mas salvaje |
| Vortex5/Fenrir-X-26B-A4B | 26B (segun nombre) | No disponible | No disponible | Hugging Face | Precursor con foco en razonamiento |
| SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP | 26B (segun nombre) | No disponible | No disponible | Hugging Face | Precursor conversacional |

## Limitaciones y advertencias

- Modelo experimental de merge, sin benchmarks publicados ni validacion independiente.
- Licencia no especificada: no se puede asumir uso comercial libre; conviene verificar las licencias de los cinco modelos base.
- Riesgo de alucinacion considerable en modelos de escritura creativa; el propio autor reconoce que Kitchoon tiende a deslizarse en logica y detalles.
- El sesgo hacia contenido "wild, unhinged and high-heat" de Wicked-Stuff puede generar salidas no aptas para entornos productivos sin filtros adicionales.
- La informacion sobre arquitectura, contexto e idiomas no esta confirmada en la model card.
- El tamaño del repo (53,1 GB) y la falta de verificacion de parametros implican precauciones al planificar infraestructura.
- Al ser un merge de modelos de la comunidad, puede heredar sesgos, comportamientos de roleplay y estilos poco alineados con politicas corporativas.

## Enlaces

- Hugging Face: https://huggingface.co/armstrong64/Wicked-Starwisp-Fenkit-26B-A4B
- Precursor Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Precursor ReadyArt/Wicked-Stuff-26B-A4B-Final: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-Final
- Precursor TheDrummer/Orion-26B-A4B-v1.1: https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
- Precursor Vortex5/Fenrir-X-26B-A4B: https://huggingface.co/Vortex5/Fenrir-X-26B-A4B
- Precursor SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP: https://huggingface.co/SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP
- GGUF custom: https://huggingface.co/armstrong64/Voidspark-26B-A4B-GGUF
- GGUF linea completa bartowski: https://huggingface.co/bartowski/armstrong64_Voidspark-26B-A4B-GGUF
- Paper Karcher Mean: https://arxiv.org/abs/2603.04972
- Repositorio mergekit: https://github.com/arcee-ai/mergekit
