# bravikron/retro-film-anime-illustrious-lora

## Resumen

Retro Film Anime es un LoRA de estilo para generación de imágenes texto-a-imagen, entrenado por Bravikron Labs sobre Illustrious XL v1.1, un modelo SDXL especializado en ilustración anime desarrollado por OnomaAI Research. El adaptador aplica una estética de fotografía analógica de los años 80 y 90 sobre ilustraciones anime: dominante cálida, sombras verdosas, mayor contraste, halación suave y sensación de flash directo. No es un modelo autónomo, sino un complemento que se carga junto al modelo base.

El adaptador se entrenó con solo 30 imágenes generadas con Illustrious XL v1.1 y procesadas con un efecto de película propio del autor, lo que lo convierte en un ejemplo de destilación de estilo mediante un dataset sintético y pequeño. El repositorio ocupa 0,2 GB y contiene un único fichero de pesos en formato safetensors. Se activa mediante la palabra disparadora `retrofilm_anime` y está pensado para usarse con fuerza 1.0, 28 pasos, CFG 6 y resolución de 1024 px.

Su relevancia es acotada: se publica en diciembre de 2026 con cero descargas y cero likes, y el propio autor advierte que el LoRA por sí solo aporta únicamente parte del aspecto final. El grano y la caída de luz del flash los añade un nodo personalizado de ComfyUI (Bravikron Film Finish), lo que condiciona su uso real a ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL; modelo base Illustrious XL v1.1 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es SDXL) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusión texto-a-imagen) |
| Tipos de cuantizacion | no disponible; pesos en safetensors, sin variantes GGUF publicadas |
| Idiomas soportados | no disponible (los prompts de ejemplo están en inglés) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (`retrofilm_anime_v3.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA que se inyecta en las capas del modelo base Illustrious XL v1.1, un transformer de difusión de la familia SDXL orientado a ilustración anime. No se documenta el rango del adaptador, las capas objetivo ni los hiperparámetros de entrenamiento (learning rate, batch size, número de pasos), por lo que estos datos no están disponibles.

El dataset de entrenamiento consta de 30 imágenes generadas con Illustrious XL v1.1 y postprocesadas con un efecto de película del propio autor. No se menciona el uso de RLHF, DPO ni técnicas de preferencia, algo por otra parte ajeno a los modelos de difusión. La innovación destacable no está en el adaptador en sí, sino en el flujo de trabajo asociado: el nodo Bravikron Film Finish añade grano y caída de flash, y para el modo `flash` requiere un mapa de profundidad generado con Depth Anything 3 Mono Large.

## Capacidades

- Generación de imágenes texto-a-imagen en estilo anime con estética de fotografía analógica de los 80 y 90.
- Aplicación de un look concreto: color cálido, sombras verdosas, contraste elevado, halación y sensación de flash directo.
- Retratos de personajes (primeros planos, medio cuerpo) con prompts descriptivos detallados.
- Escenas sin personas (`no humans`): paisajes, interiores, animales y arquitectura.
- Compatibilidad con el ecosistema SDXL e Illustrious, incluidos prompts de calidad tipo `masterpiece, best quality`.
- Integración con ComfyUI mediante un flujo de trabajo específico y nodos personalizados.
- No soporta tool calling, agentes, razonamiento multi-step ni modalidades distintas de la imagen.

## Casos de uso

- Ilustración de estilo nostálgico para editorial: generar retratos y escenas con aspecto de fotografía analógica para portadas, artículos o ficción ambientada en los 80 y 90, usando el trigger `retrofilm_anime` junto a descripciones de momentos cotidianos.
- Creación de fondos y escenarios para animación o videojuegos: el LoRA produce escenas sin personajes (`no humans`) con interiores, calles nocturnas o paisajes, útiles como arte conceptual de ambientación retro.
- Prototipado rápido de dirección de arte: al entrenarse con solo 30 imágenes, permite comprobar en minutos si una estética de película antigua encaja con un proyecto antes de invertir en un pipeline de postproducción completo.
- Generación de avatares y retratos de personaje: los prompts de ejemplo con `1girl`/`1boy`, medio cuerpo y mirada a cámara funcionan bien para fichas de personaje con acabado fotográfico.
- Flujos de trabajo en ComfyUI con postproceso: combinado con el nodo Bravikron Film Finish y Depth Anything 3, se integra en grafos que aplican grano y flash de forma controlada según la escena (`flash`, `day`, `night`).
- Experimentación académica con datasets sintéticos pequeños: sirve como caso de estudio de cómo un LoRA entrenado con 30 imágenes generadas puede transferir un estilo compuesto (color, contraste, textura) a un modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, CLIP score ni evaluaciones humanas) y el repositorio registra cero descargas, por lo que tampoco existen evaluaciones de la comunidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para el LoRA; depende del modelo base Illustrious XL v1.1 (SDXL), que en fp16 requiere aproximadamente 8-10 GB de VRAM para inferencia a 1024 px.
- GPU recomendadas: no disponibles en la documentación; por el modelo base, cabría esperar funcionamiento en GPUs de consumo con 8 GB o más, aunque el autor no lo confirma.
- No se indica si cabe en GPUs de consumo concretas ni se publican latencias o throughput.
- Opciones de despliegue: ComfyUI con los nodos Bravikron 1.1.0 o superior y Depth Anything 3 Mono Large en `models/geometry_estimation/`; el autor no menciona vLLM, llama.cpp, Ollama ni TGI (herramientas no aplicables a difusión en este formato).
- Ajustes probados: fuerza LoRA 1.0, 28 pasos, CFG 6, sampler euler_ancestral / normal, 1024 px; nodo Film Finish con fuerza 0.5.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Retro Film Anime (este) | LoRA de estilo | Illustrious XL v1.1 | 1024 px | Open RAIL++-M | Hugging Face, Civitai |
| Illustrious XL v1.1 | Modelo de difusión completo | SDXL | 1024 px (SDXL) | no disponible en la información | Hugging Face (OnomaAIResearch) |
| LoRA de estilo genéricos para SDXL | LoRA de estilo | SDXL | 1024 px | variable según autor | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El LoRA por sí solo aporta solo parte del aspecto (color, contraste, brillo); el grano y la caída de flash los añade principalmente el nodo Film Finish, de modo que sin ese nodo el resultado difiere del mostrado.
- El modo `flash` puede quemar ropa y rostros claros con fuerzas altas del nodo; el autor indica 0.5 como valor probado.
- Las manos y las escenas con varias personas pueden salir mal.
- El autor recomienda no usar prompts negativos largos, ya que en sus pruebas eliminaban gran parte del grano y la textura de película.
- Dataset de entrenamiento muy reducido (30 imágenes sintéticas), lo que limita la variedad y puede provocar sobreajuste al estilo concreto del autor.
- No hay información sobre sesgos demográficos ni sobre el comportamiento multilingüe de los prompts.
- Licencia Open RAIL++-M: impone restricciones de uso recogidas en el párrafo 5 y el anexo A, y obliga a transmitir la licencia y esas restricciones a cualquiera que reciba el modelo o un derivado. No es un producto oficial de Illustrious ni de Stability AI.
- Riesgo de alucinación visual: como todo modelo generativo de imagen, puede producir detalles anatómicos o de escena incoherentes.
- Repositorio sin descargas ni validación de la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/bravikron/retro-film-anime-illustrious-lora
- Civitai: https://civitai.com/models/3081997
- Nodos ComfyUI del autor: https://github.com/Bravikron/ComfyUI-Bravikron-Nodes
- Depth Anything 3 (Comfy-Org): https://huggingface.co/Comfy-Org/Depth-Anything-3
- Modelo base Illustrious XL v1.1: https://huggingface.co/OnomaAIResearch/Illustrious-XL-v1.1
- Texto de la licencia Open RAIL++-M: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md
- Sitio del autor: https://bravikron.com
