# IgorAherne/spellcast3d-marigold-metallic-rough-qwen-image-2.1

## Resumen

Spellcast3D Roughness & Metallic es un adaptador LoRA para el transformer de Qwen-Image 2.1 Turbo, acompañado de un decodificador VAE afinado, que convierte una imagen iluminada de un objeto en un mapa de material PBR con dos canales: rugosidad (canal R) y metalicidad (canal G). Lo desarrolla Igor Aherne como complemento del pipeline local Spellcast3D para generación de props 3D, y se entrena con la receta Marigold V2 de descomposición intrínseca.

El modelo resuelve un problema concreto de texturizado 3D: obtener mapas de rugosidad y metalicidad coherentes con el color base de un objeto pintado, sin necesidad de un motor de renderizado físico ni de etiquetado manual. Funciona en una sola pasada de transformer sobre el latente codificado de la imagen, con un embedding de prompt fijo de 43 tokens y sin codificador de texto en inferencia.

Es relevante porque demuestra que un modelo de difusión de imagen grande (Qwen-Image 2.1 Turbo) puede reutilizarse como estimador de propiedades intrínsecas mediante LoRA de rango 128 (684 MB) más un decodificador VAE afinado (518 MB), todo ejecutable en una única GPU de consumo (RTX 5090 en entrenamiento) y con integración en stable-diffusion.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusión Qwen-Image 2.1 Turbo + decodificador VAE afinado |
| Parámetros totales | No disponible (LoRA de rango 128 sobre 229 capas, 684 MB en bf16; decodificador VAE 518 MB en bf16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (embedding de prompt fijo de 43 tokens x 4096 dimensiones) |
| Tipos de cuantización | bf16 en los pesos publicados; el autor advierte de que fusionar el LoRA en un modelo de 4 bits lo redondearía |
| Idiomas soportados | No disponible (no hay codificador de texto en inferencia; el prompt es un tensor fijo) |
| Licencia | Qwen Research License Agreement (licencia "other", nombre qwen-research) |
| Formato de pesos | safetensors (material_lora.safetensors, material_vae.safetensors, material_condition.safetensors) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 128 y alpha 128 sobre 229 capas del transformer de Qwen-Image 2.1 Turbo, más una copia afinada del decodificador VAE (decoder.* y post_quant_conv.*) en la nomenclatura del VAE de Qwen-Image 2.1. La inferencia consta de cuatro pasos: codificar la imagen RGB en [-1, 1] con un canal alfa de 1 usando el VAE original y normalizar la media latente con la media y desviación del VAE; una pasada de transformer sobre ese latente sin ruido añadido en el timestep 0.498046875 (0.499 en bf16) con el embedding de prompt fijo y sin imágenes de referencia; restar la velocidad predicha al latente, desnormalizar y decodificar con el decodificador afinado, con clamp a [-1, 1]; y aplicar (x + 1) / 2 para obtener la imagen de material lineal en [0, 1], donde R es rugosidad, G es metalicidad y B no se usa (0).

El entrenamiento usó aproximadamente 19.600 modelos 3D con materiales PBR, renderizados en Blender Cycles bajo iluminación HDR de entorno en múltiples vistas, recortados al objeto y dibujados a 512, 768 o 1024 px sobre fondo negro. Se excluyeron los modelos cuya rugosidad y metalicidad eran valores por defecto del exportador o constantes en todo el modelo. La pérdida combina L1 enmascarada sobre la imagen de material más 0,2 veces una pérdida espacial DINOv3 (DINOv3 congelado, solo como pérdida de entrenamiento; no se incluyen sus pesos). Se entrenó con batch 1, AdamW de 8 bits, transformer base en NF4 y una RTX 5090: 20.000 pasos con learning rate de 5e-5 decayendo a 5e-6, y 30.000 pasos adicionales a 1e-5 decayendo a 5e-6 con dos cambios de receta (copias maestras en float32 para LoRA y decodificador en bf16, y un clamp final del decodificador que deja pasar gradientes que devuelven valores saturados al rango). Los pesos publicados son la media de cuatro checkpoints de la segunda fase (pasos 20.000, 25.000, 26.000 y 30.000).

## Capacidades

- Estimación de mapas PBR de rugosidad y metalicidad en una sola pasada de imagen a imagen.
- Descomposición intrínseca de propiedades de superficie a partir de una imagen iluminada con brillos y sombras.
- Salida en un único mapa de dos canales: R = rugosidad, G = metalicidad, B = 0, en espacio lineal [0, 1] sin gamma.
- Inferencia sin codificador de texto: usa un embedding de prompt fijo (tensor [43, 4096]).
- Integración con el pipeline Spellcast3D para texturizado de props 3D y proyección de mapas sobre mallas.
- Uso mediante stable-diffusion.cpp (fork del autor) con la API C sd_albedo().
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes.

## Casos de uso

- Texturizado de props 3D en pipelines locales: Spellcast3D ejecuta este add-on en su etapa Omni-Texture sobre cada hoja de vistas pintada y proyecta los mapas de rugosidad y metalicidad sobre el modelo junto al color base, evitando el ajuste manual de materiales en el motor 3D.
- Generación de mapas PBR para activos de videojuego: a partir de un render iluminado de un objeto se obtienen rugosidad y metalicidad coherentes con el albedo, listos para motores como Unreal o Unity que esperan esos canales.
- Reconstrucción de materiales desde fotografías de producto: el modelo está entrenado con renders bajo iluminación HDR, por lo que una foto de estudio con reflejos claros permite estimar si una superficie es metálica o dieléctrica y su rugosidad aproximada.
- Integración en herramientas C/C++ de generación de imágenes: el fork de stable-diffusion.cpp expone sd_albedo() con lora_path, condition_path, decoder_path y output_gamma = 1, lo que permite llamar al estimador desde una aplicación nativa sin Python.
- Procesado por lotes de hojas de vistas: el autor recomienda pasar hojas de varias vistas a unos 1024 x 1024 px en total y ampliar los mapas después, lo que encaja en flujos que renderizan varias vistas de un objeto en una sola imagen.
- Investigación en descomposición intrínseca: el código de entrenamiento está en la rama spellcast3d de github.com/IgorAherne/marigold-v2, lo que permite reproducir o adaptar la receta Marigold V2 a otros canales de material.
- Control de calidad de activos 3D: comparar los mapas estimados con los materiales originales del modelo para detectar texturas con valores por defecto o constantes, el mismo criterio de filtrado usado en el entrenamiento.

## Benchmarks y rendimiento

Evaluación sobre 200 imágenes de validación no vistas (dos vistas de 100 objetos, 1024 px, puntuadas sobre los píxeles iluminados del objeto):

| Métrica | Resultado |
|---|---|
| Rugosidad, error absoluto medio | 0,098 |
| Metalicidad, error absoluto medio | 0,112 |
| Distinción metal / no metal (metalicidad > 0,5), porcentaje de píxeles | 91,3 % (responder siempre "no metal": 77,2 %) |

El autor indica que la media de cuatro checkpoints de la segunda fase validó mejor (error medio 0,105) que el mejor checkpoint individual de la ejecución (0,108). No se han publicado comparativas con otros modelos de estimación de materiales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos del adaptador suman 684 MB (LoRA) + 518 MB (decodificador VAE) en bf16, más el transformer base Qwen-Image 2.1 Turbo y el codificador VAE original de Qwen-Image 2.1, que deben cargarse aparte.
- GPU recomendadas: el entrenamiento se realizó en una RTX 5090 con el transformer base en NF4; no se especifican requisitos de inferencia.
- GPU de consumo: el autor entrena en una única RTX 5090, lo que sugiere que la inferencia cabe en GPUs de consumo de gama alta, aunque no se publican cifras de VRAM.
- Opciones de despliegue: stable-diffusion.cpp (fork de IgorAherne), pipeline Spellcast3D, y difusión con diffusers aplicando el LoRA en tiempo de ejecución (no fusionado en modelos de 4 bits).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros / tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spellcast3D Roughness & Metallic (este) | LoRA + VAE afinado sobre Qwen-Image 2.1 Turbo | LoRA 684 MB + VAE 518 MB (bf16) | No disponible | Qwen Research License | Hugging Face, 1388 descargas |
| Spellcast3D Albedo (IgorAherne) | LoRA + VAE afinado sobre Qwen-Image 2.1 Turbo | No disponible | No disponible | Qwen Research License | Hugging Face |
| Marigold V2 (huawei-bayerlab) | Receta de descomposición intrínseca | No disponible | No disponible | No disponible | GitHub |

La comparativa se limita a los modelos mencionados en la información disponible; no se han encontrado otros estimadores de rugosidad y metalicidad comparables en los datos proporcionados.

## Limitaciones y advertencias

- Los mapas de material son plausibles, no exactos: el autor señala que las etiquetas de material son en parte cuestión de criterio y que una sola imagen no las resuelve.
- El fondo no está supervisado; la model card se corta en ese punto, por lo que no se detalla el comportamiento fuera del objeto.
- La imagen de entrada debe ser el render o pintura iluminada, no un albedo: la iluminación y los brillos son la señal que determina rugosidad y metalicidad.
- Los lados de la imagen deben ser múltiplos de 32 px; se entrenó con objetos únicos sobre fondo negro a hasta 1024 px.
- En imágenes grandes (por ejemplo, hojas de varias vistas) el autor recomienda pasar unos 1024 x 1024 px en total y ampliar los mapas después, porque por encima de eso los detalles no metálicos empiezan a leerse como metal.
- Licencia Qwen Research: los archivos son derivados de Qwen-Image 2.1 y no pueden revenderse, prestarse ni integrarse en una herramienta comercial; los renders y generaciones sí pueden usarse comercialmente según la declaración de Qwen.
- El LoRA debe aplicarse en tiempo de ejecución: fusionarlo en un modelo de 4 bits redondearía los pesos.
- No hay codificador de texto en inferencia; el prompt es un tensor fijo de 43 tokens, por lo que no se puede condicionar con texto.

## Enlaces

- Hugging Face: https://huggingface.co/IgorAherne/spellcast3d-marigold-metallic-rough-qwen-image-2.1
- Add-on de albedo: https://huggingface.co/IgorAherne/spellcast3d-marigold-albedo-qwen-image-2.1
- Pipeline Spellcast3D: https://github.com/IgorAherne/spellcast3d
- Marigold V2 (receta): https://github.com/huawei-bayerlab/marigold-v2
- Fork de stable-diffusion.cpp: https://github.com/IgorAherne/stable-diffusion.cpp
- Código de entrenamiento (rama spellcast3d): https://github.com/IgorAherne/marigold-v2
- Declaración de Qwen sobre uso comercial de generaciones: https://x.com/QwenDevs/status/2101917379785838660
