# ethanzxv/Sharm-QwenImage2.1-PixelArt-V2-20261130

## Resumen

Sharm-QwenImage2.1-PixelArt-V2 es un adaptador LoRA de rango 16 para el modelo de difusion texto-a-imagen Qwen-Image-2.1, desarrollado por el usuario ethanzxv bajo el paraguas "Sharm". Su proposito es especializar el modelo base en la generacion de pixel art, un estilo grafico con convenciones muy marcadas (paletas limitadas, bordes duros, rejillas de pixeles visibles) que los modelos generalistas rara vez reproducen con fidelidad. El adaptador no incluye los pesos del modelo base: se distribuye como un fichero LoRA que debe cargarse sobre la pipeline de Qwen-Image-2.1.

El entrenamiento se realizo sobre 26.293 imagenes (6.800 de la version V1 y 19.493 adicionales), con 26.293 pasos, batch size 1, precision BF16 y una unica GPU A100-SXM4-80GB en Modal. Las anotaciones proceden de un proceso de autorrevision automatica con un modelo denominado LFM3 (26.000 anotaciones) mas 293 selecciones manuales complementarias, lo que el propio autor advierte que no equivale a revision humana.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador de nicho con un benchmark pareado publicado (24 prompts, dos semillas, cuatro tamanos); por otro, ilustra las limitaciones de evaluar modelos de pixel art con metricas genericas como CLIP, donde el adaptador obtiene puntuaciones ligeramente inferiores al base pese a estar especializado en el estilo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Qwen-Image-2.1; rango 16, alpha 16 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible para el adaptador; los pesos del base congelados no se cuantizaron durante el entrenamiento (BF16) |
| Idiomas soportados | No disponible (los prompts de entrenamiento no se documentan por idioma) |
| Licencia | qwen-research (Qwen Research License): solo investigacion y evaluacion salvo licencia comercial separada |
| Formato de pesos | Pesos LoRA compatibles con la libreria diffusers (load_lora_weights); no se especifica el formato de fichero exacto |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre los pesos congelados de Qwen-Image-2.1, un modelo de difusion texto-a-imagen. El entrenamiento se ejecuto durante 26.293 pasos con batch size 1 en BF16 sobre una NVIDIA A100-SXM4-80GB, sin cuantizar los pesos base. Las imagenes de entrada se redimensionaron con interpolacion nearest-neighbor (coherente con el estilo pixel art, que no debe suavizarse) y se organizaron en buckets de aspecto.

El dataset consta de 26.293 imagenes: 6.800 de la version V1 del adaptador y 19.493 selecciones adicionales. Las anotaciones se generaron mediante autorrevision con LFM3 (26.000) mas 293 selecciones suplementarias de Atlas. El autor advierte explicitamente de que la autorrevision automatica no es revision humana y de que el estatus de derechos de las imagenes de origen es desconocido, un caveat relevante para cualquier uso mas alla de la investigacion. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un adaptador de estilo.

## Capacidades

- Generacion de imagenes en estilo pixel art a partir de prompts de texto, sobre la pipeline de Qwen-Image-2.1.
- Control de estilo mediante el prompt: el adaptador modifica la estetica de salida del base hacia convenciones de pixel art.
- Generacion en multiples relaciones de aspecto, segun los buckets de entrenamiento (el benchmark cubre 64x64, 96x96, 96x160 y 256x160).
- Compatibilidad con la API de diffusers: carga mediante `pipe.load_lora_weights(...)` sobre la pipeline del modelo base.
- No se documenta soporte de tool calling, agentes, vision de entrada, audio ni modo de razonamiento; es un adaptador puramente generativo texto-a-imagen.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Prototipado de assets para videojuegos indie: generar sprites y tiles en pixel art a partir de descripciones textuales para iterar rapidamente sobre direcciones artisticas antes de encargar el trabajo final a un artista.
- Generacion de iconos y avatares de estilo retro: producir conjuntos de iconos coherentes estilisticamente para aplicaciones, foros o comunidades con estetica de 8/16 bits.
- Exploracion conceptual en diseno: crear moodboards de pixel art para presentaciones o pitches, aprovechando que el adaptador fija el estilo y reduce la varianza entre generaciones.
- Contenido para redes y comunidades retro: ilustraciones de tamano pequeno (64x64 a 256x160) adecuadas para posts, banners o stickers de tematica retro.
- Investigacion sobre adaptacion de estilo en modelos de difusion: el adaptador y su benchmark pareado publicado sirven como caso de estudio sobre como un LoRA de estilo puede reducir metricas genericas de alineacion texto-imagen.
- Generacion de placeholders en pipelines de desarrollo de juegos: rellenar temporalmente huecos de assets con imagenes de estilo consistente mientras se produce el arte definitivo.
- Docencia y demostraciones: ejemplo compacto de entrenamiento LoRA sobre un modelo de difusion grande con un unico GPU de 80 GB.

## Benchmarks y rendimiento

El autor publica un benchmark pareado con 24 prompts, semillas 42 y 123, cuatro tamanos (64x64, 96x96, 96x160, 256x160), 20 pasos de inferencia y CFG 3.0 con prompt negativo vacio. El evaluador CLIP es sentence-transformers/clip-ViT-B-32.

| Modelo | CLIP / 100 | Precision en negativos duros | Margen en negativos duros / 100 |
|---|---:|---:|---:|
| Qwen-Image-2.1 base | 37,02 | 95,3 % | 2,94 |
| Base + LoRA | 35,86 | 92,7 % | 2,87 |

En el piloto GenEval (12 prompts oficiales de foto, una semilla), el evaluador automatico aprobo 5/12 imagenes del base y 2/12 del adaptador. El propio autor advierte de que estos resultados no permiten establecer un ranking: solo hay dos prompts por categoria y una semilla, y los detectores entrenados con fotos son poco fiables sobre pixel art de baja resolucion.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende del modelo base Qwen-Image-2.1, que no se documenta en esta informacion. El entrenamiento se realizo en una A100-SXM4-80GB, lo que da una referencia del orden de magnitud para el base en BF16.
- GPU recomendadas: A100 80 GB o H100 para entrenamiento e inferencia en precision completa; para inferencia en consumer GPU se requeriria cuantizacion del modelo base, cuyos detalles no se proporcionan.
- Cabe en consumer GPU: no disponible; sin datos del base ni de sus variantes cuantizadas no puede confirmarse.
- Opciones de despliegue: diffusers con `load_lora_weights` sobre la pipeline de Qwen-Image-2.1. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sharm-QwenImage2.1-PixelArt-V2 | LoRA sobre difusion | No disponible | No aplica / hasta 256x160 en benchmark | qwen-research | Hugging Face, 22 descargas |
| Sharm-Iris-PixelArt-V2 | LoRA sobre difusion (otra arquitectura) | No disponible | No disponible | No disponible | Hugging Face; mismo conjunto de prompts de benchmark |
| Qwen-Image-2.1 base | Difusion texto-a-imagen | No disponible | No disponible | qwen-research | Hugging Face (Qwen/Qwen-Image-2.1) |

La comparativa mas directa es contra el propio base y contra el adaptador hermano Sharm-Iris-PixelArt-V2, que comparte prompts de benchmark pero difiere en arquitectura e implementacion de guidance, por lo que el autor advierte que las puntuaciones cruzadas deben interpretarse con cautela. No se dispone de datos de otros adaptadores de pixel art comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: uso restringido a investigacion y evaluacion salvo que se obtenga una licencia comercial separada del titular de Qwen-Image-2.1. El adaptador hereda esta restriccion.
- El adaptador no incluye los pesos base; el usuario debe descargar Qwen-Image-2.1 por separado y cumplir su licencia.
- Estatus de derechos de las imagenes de entrenamiento desconocido, segun el propio autor; las anotaciones son de autorrevision automatica (LFM3), no de revision humana.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar contenido incoherente con el prompt, especialmente en resoluciones muy bajas.
- El benchmark pareado muestra metricas CLIP y de negativos duros ligeramente inferiores al base, lo que sugiere que el adaptador puede degradar la alineacion texto-imagen generica a cambio de estilo.
- El piloto GenEval es demasiado pequeno (12 prompts, una semilla) para extraer conclusiones de rendimiento.
- Fondo transparente no fiable: aunque el base puede emitir RGBA, el adaptador se entreno con entradas derivadas de RGB, por lo que no se garantiza transparencia correcta.
- Las dimensiones del benchmark (64x64 a 256x160) son mucho menores que las resoluciones objetivo tipicas de Qwen, lo que puede penalizar al base y no refleja el rendimiento a resoluciones altas.
- Sin datos de sesgos, idiomas soportados ni comportamiento multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanzxv/Sharm-QwenImage2.1-PixelArt-V2-20261130
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Adaptador hermano (Iris): https://huggingface.co/ethanzxv/Sharm-Iris-PixelArt-V2-20261130
- Evaluador CLIP: https://huggingface.co/sentence-transformers/clip-ViT-B-32
- Comparacion de datasets: dataset-comparison-v1-v2.md (en el repositorio del modelo)
- Desglose detallado de etiquetas: dataset-label-breakdown-v1-v2.md (en el repositorio del modelo)
- Resultados CLIP por imagen: benchmark/clip-results.jsonl (en el repositorio del modelo)
- Resultados por formato: benchmark/by-format.csv (en el repositorio del modelo)
- Resultados por familia: benchmark/by-family.csv (en el repositorio del modelo)
- Prompts y ajustes del benchmark: benchmark/comparison-prompts.json (en el repositorio del modelo)
- Piloto GenEval: benchmark/geneval-pilot/ (metadata.jsonl, base-results.jsonl, lora-results.jsonl)
