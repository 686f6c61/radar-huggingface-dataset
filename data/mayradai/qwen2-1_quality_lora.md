# Mayradai/Qwen2.1_quality_lora

## Resumen

Qwen2.1_quality_lora es un conjunto de dos adaptadores LoRA (uno de calidad general y otro de identidad facial) publicados por el usuario Mayradai para el modelo base Qwen/Qwen-Image-2.1 y su variante acelerada Qwen/Qwen-Image-2.1-Turbo. El objetivo es mejorar la generación texto a imagen y, sobre todo, la edición de imágenes con personas: iluminación más natural, escenas más completas e integración coherente de sujetos, además de habilitar intercambios de cara y cabeza entre fotografías.

El paquete incluye el adaptador Quality LoRA (rank 32, 117 MB) y el adaptador ID LoRA (rank 16, 59 MB), diseñado específicamente para face swap e intercambio de cabello y que debe cargarse junto al Quality LoRA. Ambos se distribuyen en safetensors con un total de 0,4 GB de repositorio, sin palabra de activación (trigger word) y con flujos de trabajo listos para ComfyUI, lo que facilita su uso inmediato en pipelines de edición de imagen.

Es relevante para desarrolladores que necesiten automatizar edición de retratos, sustitución de rostros o generación fotorrealista de personas sin entrenar adaptadores propios, aunque la licencia qwen-research restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo base de difusion (Qwen-Image 2.1 / Qwen-Image 2.1-Turbo) |
| Parametros totales | No aplicable como modelo independiente; LoRA Quality de rango 32 (117 MB) y LoRA ID de rango 16 (59 MB) |
| Parametros activos | No aplicable |
| Longitud de contexto | No aplicable (modelo de imagen) |
| Tipos de cuantizacion | No disponible en el adaptador; el base se usa en ComfyUI como `qwen_image_2.1_turbo_int8_convrot` y el codificador de texto como `qwen3vl_8b_w4a8` |
| Idiomas soportados | No disponibles |
| Licencia | qwen-research (uso no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA que se superponen al modelo base Qwen/Qwen-Image-2.1 y Qwen/Qwen-Image-2.1-Turbo, un modelo de difusión para generación y edición de imágenes. El adaptador Quality LoRA tiene rango 32 y pesa 117 MB; el adaptador ID LoRA tiene rango 16 y pesa 59 MB. La model card indica que el ID LoRA se entrenó con el Quality LoRA cargado a fuerza 1.0, por lo que el autor advierte que no lo ha probado de forma aislada.

Para la edición, los flujos de ComfyUI usan aproximaciones rápidas: 8 pasos con sampler euler, CFG 1 y una programación de sigmas personalizada (1.0, 0.978453, 0.95418, 0.926626, 0.89508, 0.845148, 0.704534, 0.414568, 0), con salidas en torno a 1 MP para ediciones y 2 MP para texto a imagen. El codificador de texto es Qwen3-VL 8B (cuantizado w4a8) y se emplea una VAE de terceros ("texture-fix VAE") en lugar de la de serie, que según el autor produiría resultados más blandos.

El autor documenta experimentos propios de fuerza del adaptador de identidad sobre seis intercambios: con 0.4 se obtienen piel y cabello más naturales pero pérdida parcial de luz y ojos cerrados; con 0.6 se consigue el mejor equilibrio; con 0.8 la piel se vuelve pálida y brillante; y con 1.0 aparecen deriva de tono de piel y contaminación de identidad sobre la segunda persona en fotos de dos sujetos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación texto a imagen con composición de escenas más completas e iluminación natural.
- Edición de imágenes con instrucciones en lenguaje natural: sustitución de ropa, adición o eliminación de objetos, cambio de encuadre o angulación y reconstrucción de fondos.
- Intercambio de cara (face swap) y de cabeza/cabello (head swap) usando dos imágenes de entrada, con control de la expresión facial mediante la mención explícita de "facial expression" en el prompt.
- Integración de nuevos sujetos en una escena existente manteniendo posición y escala natural.
- Eliminación de objetos con reconstrucción del fondo y una tasa de éxito reportada de 29 sobre 30 cuando se nombra explícitamente lo que hay detrás del objeto.
- Reconstrucción de detalle de piel (poros, arrugas finas, variación natural de tono) mediante prompts de ampliación.
- Soporte de dos estilos de prompting diferenciados: frases largas de descripción para texto a imagen y estructura "un cambio + qué se mantiene" en ediciones.
- Compatible con ComfyUI mediante nodos nativos (`Text Encode Qwen Image 2.1`), sin requisito de trigger word.

## Casos de uso

- Sustitución de rostro en fotografías de producto o editoriales: cargando Quality LoRA a 1.0 e ID LoRA a 0.6, se puede automatizar el intercambio de la cara de un modelo manteniendo pelo, ropa, postura e iluminación de la foto original.
- Edición personalizada para comercio electrónico: cambiar la ropa de una modelo en una imagen existente a partir de una segunda foto del vestuario, conservando su identidad y el fondo, útil para catálogos con bajo coste de producción.
- Reconstrucción forense o de archivo no sensible: eliminar objetos añadidos (papeleras, bicicletas) y reconstruir el fondo cuando la descripción del prompt nombra explícitamente qué hay detrás, con una tasa registrada de 29/30 en pruebas del autor.
- Retoque fotográfico profesional: amplían retratos con detalle de piel realista (poros, líneas finas) usando prompts de upscale, aunque el tamaño real de salida debe fijarse en el nodo Scale (en el ejemplo del autor, 1248 × 1696, unos 2 MP).
- Generación de escenas con personas para storyboards y previsualización: el Quality LoRA mejora la integración de figuras en el entorno y la iluminación, con prompts de 10 a 45 palabras (la mediana de entrenamiento era de unas 18 palabras).
- Transformaciones creativas controladas: convertir un sujeto real (por ejemplo, una iguana) en una criatura fantástica manteniendo pose, iluminación y encuadre, útil en ilustración y efectos especiales experimentales.
- Reposicionar cabezas y ampliar encuadres: girar una cabeza a vista tres cuartos o hacer zoom desde un retrato a plano general manteniendo identidad y cabello, en flujos de postproducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor sí publica tasas de éxito empíricas de sus propias pruebas: 29 de 30 eliminando objetos con descripción explícita del fondo frente a 21 de 30 con instrucciones genéricas, y 0 de 16 al invertir la dirección del intercambio de rostros. También documenta la degradación progresiva de calidad del ID LoRA a fuerzas 0.8 y 1.0.

## Requisitos de hardware

- El tamaño del adaptador es reducido (0,4 GB de repositorio), pero la VRAM exigida la determina el modelo base Qwen-Image-2.1-Turbo en proceso de difusión, que no se especifica en la información disponible.
- Por las dimensiones de salida citadas (alrededor de 1 MP para ediciones y 2 MP para texto a imagen) y el uso de un codificador de texto Qwen3-VL 8B cuantizado w4a8, será necesario un equipo con GPU de gama alta, aunque no hay cifras oficiales.
- El autor ha publicado los flujos con el modelo base en variante int8 (`qwen_image_2.1_turbo_int8_convrot`), lo que reduce el consumo frente a la versión de punto flotante.
- Infraestructura de despliegue recomendada en la información disponible: ComfyUI con nodos nativos `Text Encode Qwen Image 2.1`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión vía LoRA).
- Latencia y throughput: no disponibles. Se emplean 8 pasos con euler y CFG 1, configuración de difusión rápida que reduce el coste de inferencia respecto a los muestreos estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.1_quality_lora (adaptador LoRA) | No aplica; LoRA rank 32 + rank 16 sobre Qwen-Image 2.1 | No aplica | Sin benchmarks de referencia en la información disponible | qwen-research (no comercial) | Hugging Face, ComfyUI |
| Qwen/Qwen-Image-2.1 (base) | No disponible | No aplica | No disponible | No disponible en la información | Hugging Face |
| Qwen/Qwen-Image-2.1-Turbo (base) | No disponible | No aplica | No disponible | No disponible en la información | Hugging Face |

No se han identificado en la información proporcionada alternativas comparables del mismo tipo (adaptadores LoRA para edición de imagen con intercambio de rostro sobre modelos de difusión de 2026).

## Limitaciones y advertencias

- Licencia qwen-research: uso únicamente no comercial. Cualquier despliegue en producto o servicio comercial requiere licencia adicional del autor del modelo base y del adaptador.
- El ID LoRA no se ha probado sin el Quality LoRA; el autor afirma haberlo entrenado con Quality a 1.0, por lo que usarlo aislado es experimental.
- El ID LoRA a fuerza 1.0 produce deriva de tono de piel, pelo y piel más duros y puede contaminar la cara de una segunda persona en fotos con dos sujetos; se recomienda 0.6.
- Invertir la dirección del prompt de intercambio (colocar la cara de la imagen 1 en la imagen 2) falla sistemáticamente (0/16 pruebas del autor).
- El apartado de expresión del ID LoRA solo fue entrenado con prompts que mencionan "facial expression", por lo que omitirlo degrada la fidelidad de la expresión.
- Gafas u otros accesorios no nombrados explícitamente en el prompt se reconstruyen mal (gafas rotas en las pruebas del autor).
- La eliminación de objetos tiene mejores resultados (29/30) solo cuando se nombra el fondo; con instrucciones genéricas baja a 21/30.
- El tamaño de salida en upscale lo determina el nodo Scale (unos 2 MP en el ejemplo), no la palabra "4K" del prompt.
- No hay datos sobre sesgos, idiomas del modelo de imagen ni rendimiento cuantitativo en el repositorio; las cifras publicadas son evaluaciones informales del propio autor.
- El modelo base utiliza una VAE de terceros ("texture-fix"); con la VAE oficial el resultado puede ser más blando.
- Uso de intercambio de rostro: implica riesgos de suplantación de identidad; debe limitarse a casos con consentimiento y dentro del marco legal.
- Estado del repositorio: 0 descargas en el momento de la consulta, actualización del 16 de diciembre de 2026, lo que implica una validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mayradai/Qwen2.1_quality_lora
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Variante Turbo: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- VAE texture-fix: https://huggingface.co/madebyollin/texture-fix-vae-for-qwen-image-2.1
- Flujo de edición y face swap: https://huggingface.co/Mayradai/Qwen2.1_quality_lora/blob/main/workflows/Q2.1_edit_and_face_swap.json
- Flujo texto a imagen: https://huggingface.co/Mayradai/Qwen2.1_quality_lora/blob/main/workflows/Q2.1_text_to_image.json
