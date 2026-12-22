# adirik/prism-flux2-klein-4B

## Resumen

PRISM-Flux es una adaptación de código abierto del marco PRISM (*A Unified Framework for Photorealistic Reconstruction and Intrinsic Scene Modeling*, arXiv:2504.14219) construida sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`. Lo desarrolla la investigadora Alara Dirik (usuario `adirik` en Hugging Face) y se publica bajo licencia Apache 2.0. No es un modelo de lenguaje, sino un modelo generativo de imágenes de tipo rectified-flow DiT de 4B parámetros que unifica siete modalidades alineadas a nivel de píxel: RGB, albedo, normal, profundidad, irradiancia, rugosidad y metalicidad.

El problema que resuelve es la descomposición intrínseca de escenas y el re-renderizado fotorrealista en un único modelo, en lugar de encadenar varios modelos especializados. Soporta cinco modos de operación: texto a RGBX (generar RGB y los seis mapas intrínsecos), RGB a X (descomponer una foto), X a RGB (renderizar desde cualquier subconjunto de mapas), relighting (descomponer, sustituir la irradiancia y re-renderizar) y edición enmascarada localmente coherente. Es relevante ahora porque ofrece una alternativa abierta y de licencia permisiva para pipelines de edición de imagen, reconstrucción de escenas y renderizado basado en física (PBR) sin depender de servicios propietarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de flujo rectificado, adaptación de FLUX.2-klein-base-4B |
| Parámetros totales | 4B (según el nombre del modelo y el modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantización | no disponible (el repo se distribuye en safetensors; el ejemplo usa bfloat16) |
| Idiomas soportados | no disponible (el texto se procesa con el codificador Qwen3-4B del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 16,0 GB) |
| Pipeline | image-to-image |
| Librería | diffsynth |
| Modalidades | 7 alineadas a píxel: RGB, albedo, normal, profundidad, irradiancia, rugosidad, metalicidad |
| Modelo base | black-forest-labs/FLUX.2-klein-base-4B |

## Arquitectura y entrenamiento

El modelo es un DiT de flujo rectificado de 4B parámetros que hereda la arquitectura, el VAE, el codificador de texto Qwen3-4B y el tokenizador de FLUX.2-klein-base-4B. Sobre esa base se ha adaptado el marco PRISM para predecir de forma conjunta siete modalidades alineadas a píxel en un único espacio de difusión, lo que permite tanto la descomposición intrínseca (RGB a X) como la renderización directa (X a RGB) con el mismo modelo. El runtime de inferencia está adaptado de DiffSynth-Studio.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de difusión). La innovación técnica destacable es la unificación de tareas de reconstrucción y modelado intrínseco en un solo modelo de 4B parámetros, frente a los enfoques que requieren modelos separados para albedo, normales, profundidad o relighting. El ejemplo de inferencia usa 30 pasos, `cfg_scale` de 4,0 en generación y de 1,0 en descomposición, y resoluciones como 688×512.

## Capacidades

- Generación de imágenes fotorrealistas a partir de texto (texto a RGBX), produciendo RGB y los seis mapas intrínsecos alineados.
- Descomposición intrínseca de una imagen RGB en albedo, normal, profundidad, irradiancia, rugosidad y metalicidad.
- Renderizado directo (X a RGB) a partir de cualquier subconjunto de mapas intrínsecos, con prompt de iluminación opcional.
- Relighting: descomponer, eliminar o sustituir la irradiancia y re-renderizar bajo una nueva iluminación.
- Edición enmascarada localmente coherente sobre RGBX mediante máscaras espaciales arbitrarias.
- Salida PBR (albedo, rugosidad, metalicidad) y mapas geométricos (normal, profundidad).
- Inferencia por línea de comandos (`inference.py`) y demo interactiva de 5 pestañas en Gradio (`app.py`).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de audio; no es un modelo de lenguaje.

## Casos de uso

- Reconstrucción de escenas para pipelines de renderizado 3D: el modelo extrae albedo, normales, profundidad, rugosidad y metalicidad de una foto, lo que permite alimentar un motor PBR o un proceso de reconstrucción sin modelos separados.
- Relighting de fotografías de producto o de interiores: se descompone la imagen, se sustituye la irradiancia y se re-renderiza bajo una nueva iluminación manteniendo albedo y geometría, útil para catálogos y publicidad.
- Edición de imagen con coherencia intrínseca: la edición enmascarada modifica regiones locales de RGBX de forma consistente, adecuada para retoque profesional donde los mapas de normales y profundidad deben seguir siendo válidos.
- Generación de activos con mapas PBR desde texto: un único prompt produce RGB y los seis mapas, útil para prototipado rápido de materiales y escenas en videojuegos o diseño.
- Aumento de datos para visión por computador: la descomposición RGB a X permite generar etiquetas intrínsecas (normales, profundidad, albedo) para entrenar modelos de percepción sin anotación manual.
- Investigación en modelado intrínseco y renderizado inverso: al ser un modelo abierto de 4B con licencia Apache 2.0, sirve como base para experimentación reproducible y comparación con métodos especializados.
- Previsualización de iluminación en arquitectura e interiorismo: renderizar desde mapas de albedo, normal y profundidad con distintos prompts de iluminación permite explorar variantes de luz antes del render final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas comparativas ni métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4B parámetros en bfloat16 y el codificador de texto Qwen3-4B, se espera un consumo en el rango de decenas de GB, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; el ejemplo usa `device="cuda"` con `torch_dtype=torch.bfloat16`.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repo (16,0 GB) sugiere que puede requerir GPUs de gama alta o cuantización adicional.
- Opciones de despliegue: pipeline `Flux2PRISMPipeline` de la librería diffsynth, CLI `inference.py` y demo Gradio `app.py` del repositorio GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRISM-Flux (adirik/prism-flux2-klein-4B) | 4B | no aplica | no disponible | Apache 2.0 | Hugging Face y GitHub |
| FLUX.2-klein-base-4B | 4B | no aplica | no disponible | Apache 2.0 | Hugging Face |
| Modelos especializados de descomposición intrínseca | no disponible | no aplica | no disponible | variable | no disponible |

La comparativa se limita al modelo base, del que PRISM-Flux hereda arquitectura, VAE y codificador de texto, y a la categoría genérica de modelos de descomposición intrínseca. No se dispone de datos de rendimiento ni de parámetros de alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones cuantitativas en la información disponible, por lo que el rendimiento real frente a métodos especializados no está verificado.
- Riesgo de artefactos y alucinación visual inherente a los modelos de difusión: los mapas intrínsecos generados pueden no ser físicamente consistentes con la imagen RGB de entrada.
- La calidad de la descomposición y del relighting depende de la resolución y de los parámetros de inferencia (pasos, `cfg_scale`); no se documentan rangos óptimos más allá del ejemplo.
- No se especifican sesgos conocidos ni cobertura de idiomas del codificador de texto.
- El modelo se distribuye en safetensors con un repo de 16,0 GB; no se documentan versiones cuantizadas oficiales.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base y el runtime de DiffSynth-Studio también son Apache 2.0 y deben atribuirse según la model card.
- Es un modelo de imagen: no debe evaluarse ni usarse como modelo de lenguaje, agentes o tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/adirik/prism-flux2-klein-4B
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Repositorio GitHub de inferencia: https://github.com/alaradirik/prism-flux
- Paper PRISM (arXiv): https://arxiv.org/abs/2504.14219
- DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
- Semantic Scholar (CorpusID 277955224): https://api.semanticscholar.org/CorpusID:277955224
