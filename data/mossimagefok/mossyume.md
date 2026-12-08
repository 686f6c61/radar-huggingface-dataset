# MOSSImagefok/MossYume

## Resumen

MossYume es un modelo de generacion de imagenes texto-a-imagen obtenido mediante fine-tuning del modelo base MOSS-Image-Base, desarrollado por el equipo OpenMOSS-Team. El fine-tune lo publica el usuario independiente MOSSImagefok como experimento comunitario, sin vinculacion con laboratorios ni empresas, con el objetivo declarado de corregir inconsistencias anatomicas y estabilizar la distribucion irregular de pesos del modelo base original. La version v0.2 incorpora ademas capacidades de prompting por layout y JSON para facilitar el control compositivo.

El modelo se distribuye con licencia Apache 2.0 y esta disenado para su uso en ComfyUI. Combina un encoder de texto Qwen3.5-9B, un VAE Flux.2 y el backbone de imagen de MOSS-Image-Base afinado sobre un dataset de 20 millones de imagenes creadas por humanos, con una proporcion equilibrada 1:1 entre estilos anime y realista, y entrenamiento a resoluciones dinamicas de entre 1024 y 2048 pixeles.

Su relevancia radica en que se publica como checkpoint base limpio, sin SFT, pensado para servir como punto de partida para LoRAs y entrenamientos posteriores, y en que ofrece soporte nativo de hasta 2048x2048 pixeles con una comprension profunda de etiquetas de Danbooru y conceptos de personajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (backbone MOSS-Image-Base) con encoder de texto Qwen3.5-9B y VAE Flux.2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo de 45,4 GB en pesos de difusion) |
| Idiomas soportados | no disponible (prompts de texto; el encoder Qwen3.5-9B es multilingue, pero la model card no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 45,4 GB; compatible con ComfyUI) |

## Arquitectura y entrenamiento

MossYume es un modelo de difusion para generacion de imagenes que reutiliza el backbone de MOSS-Image-Base, con un encoder de texto Qwen3.5-9B preentrenado y un VAE Flux.2 preentrenado. El fine-tuning se realizo sobre 20 millones de imagenes creadas por humanos, sin imagenes generadas por IA ni destilacion de modelos, con una distribucion equilibrada 1:1 entre anime y realista y entrenamiento a resoluciones dinamicas de 1024 a 2048 pixeles. Las fuentes de datos anime incluyen Danbooru (actualizado hasta el 4 de septiembre de 2026), e621, Gelbooru, Pixiv y Konachan.

La version v0.2 mantiene el mismo dataset que v0.1 pero anade prompting por layout y JSON para facilitar el control compositivo. El autor describe el proceso como una "curacion" del modelo base inspirada en el trabajo MOSS-Image-heal, con un metodo propio modificado para evitar el olvido catastrofico y permitir el aprendizaje de nuevo conocimiento. No se detallan en la informacion disponible el numero de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de imagenes texto-a-imagen de alta resolucion, con soporte nativo de hasta 2048x2048 pixeles.
- Comprension profunda de etiquetas de Danbooru y conceptos de personajes, con representaciones coherentes.
- Renderizado de detalles finos: accesorios complejos, texturas de tela, peinados y fondos ricos.
- Estilos anime y realistas equilibrados (proporcion 1:1 en entrenamiento).
- Prompting por layout y JSON (anadido en v0.2) para control compositivo.
- Checkpoint base limpio sin SFT, adecuado para fine-tuning posterior y creacion de LoRAs.
- Integracion con ComfyUI.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking.

## Casos de uso

- Generacion de ilustraciones anime para produccion editorial: el modelo entiende etiquetas de Danbooru y conceptos de personajes, lo que permite obtener ilustraciones coherentes con linework nitido y colores vivos a partir de prompts descriptivos.
- Creacion de arte conceptual realista: con su entrenamiento 1:1 en estilos realistas, sirve para generar referencias visuales de alta resolucion (hasta 2048x2048) en fases tempranas de diseno.
- Control compositivo mediante JSON/layout: en v0.2 se puede especificar la disposicion de elementos en la escena, util para maquetas de paginas, portadas o storyboards.
- Base para entrenamiento de LoRAs: al publicarse como checkpoint base sin SFT, es idoneo para que la comunidad entrene estilos o personajes concretos sin partir de cero.
- Generacion de assets para videojuegos y fondos: la resolucion nativa 2K y el detalle en fondos permiten producir ilustraciones de escenario y elementos de interfaz.
- Prototipado rapido en ComfyUI: los ajustes recomendados (CFG 3-5, 30 pasos, sampler er_sde, scheduler simple) facilitan flujos de trabajo reproducibles en pipelines de generacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 45,4 GB, por lo que la inferencia en precision completa requiere GPUs de alta capacidad (A100 80 GB o H100).
- GPU recomendadas: A100 o H100 para inferencia a resolucion completa; no se confirma viabilidad en GPUs de consumo.
- Compatibilidad con GPU de consumo: no disponible; probablemente requiere cuantizacion o tecnicas de offloading para caber en RTX 4090 (24 GB).
- Opciones de despliegue: ComfyUI (soporte declarado); otras opciones (vLLM, llama.cpp, Ollama, TGI) no son aplicables o no estan documentadas para este modelo de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MossYume | no disponible | no disponible | hasta 2048x2048 | Apache 2.0 | Hugging Face (repo 45,4 GB) |
| MOSS-Image-Base (OpenMOSS-Team) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Neta Lumina (neta-art) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (dataset compartido) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto comunitario independiente, no afiliado a ningun laboratorio ni empresa; el soporte y mantenimiento no estan garantizados.
- Riesgo de sesgos derivados del dataset: las fuentes anime (Danbooru, e621, Gelbooru, Pixiv, Konachan) pueden introducir sesgos de estilo, demograficos y de contenido.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir anatomias incorrectas o detalles incoherentes, aunque el fine-tune busca mitigarlo.
- La model card no documenta limitaciones de contexto, idioma ni rendimiento en prompts no ingleses.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones de los datasets de origen y del modelo base.
- No se especifican requisitos de hardware ni cuantizaciones oficiales, lo que dificulta el despliegue en entornos de produccion con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/MOSSImagefok/MossYume
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Referencia de curacion: https://huggingface.co/KBlueLeaf/MOSS-Image-heal
- Equipo OpenMOSS: https://huggingface.co/OpenMOSS-Team
- Perfil de narugo1992 (dataset Danbooru): https://huggingface.co/narugo
- Neta.art (dataset): https://huggingface.co/neta-art
