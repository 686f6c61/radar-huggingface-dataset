# MATLOWAI/H3-Dials

## Resumen

H3-Dials es una colección de ficheros de "steering" (direcciones de control) sin entrenamiento para MiniMax H3, el modelo de generación de vídeo de MiniMaxAI. Cada fichero (los "dials") ocupa aproximadamente 14 KB y se construye a partir de pares de prompts contrastados, definiendo una dirección en el espacio de prompts procesados de H3. La intensidad de cada dial funciona como un deslizador: valores negativos empujan la generación hacia el lado A del par y valores positivos hacia el lado B.

El repositorio lo mantiene MATLOWAI y se integra con extensiones de ComfyUI (ComfyUI-MAINodes y ComfyUI-Dials). Incluye dials como movimiento (de congelado a movimiento energético), estilos de villano (ocho direcciones de "maldad"), y un hook experimental para transiciones de bordes duros/suaves en movimiento. Los dials pueden aplicarse de forma constante o mediante curvas temporales, permitiendo cambiar el efecto a lo largo del clip.

Su relevancia radica en que permiten control creativo y estilístico sobre un modelo de vídeo grande sin reentrenar, con ficheros ligeros y reversibles. Es un mecanismo de interpretación y control que reduce la necesidad de ajustes finos costosos y facilita el prototipado de efectos concretos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo base; son ficheros de steering (diales) aplicados sobre MiniMax H3 (arquitectura subyacente no disponible en la información) |
| Parámetros totales | No disponible (peso del repo: 0,1 GB; cada dial ~14 KB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (generación de vídeo por frames; no aplica un contexto textual de tokens estándar) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (depende del modelo base MiniMax H3) |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors (hooks y ficheros LoRA) |

## Arquitectura y entrenamiento

Los dials no son modelos entrenados. Se construyen a partir de pares de prompts que contrastan dos conceptos (por ejemplo, "quieto/posando/congelado" frente a "corriendo/saltando/moviéndose con energía") y se materializan como direcciones en el espacio de prompts procesados del modelo base. No hay gradient descent ni ajuste supervisado: el proceso es "training-free". Cada hook se aplica típicamente tras el refinador de texto de H3 (post-refiner hook), y también se ofrece una versión LoRA con el mismo efecto (diferencia de sesgo en `condition_proj`, con unos 0,6× de eficacia por unidad).

La versión de movimiento se construyó con 24 pares (8 sujetos × 3 formulaciones), con una concordancia entre pares de 0,78. También existe un hook experimental de bordes construido a partir de ocho pares contrastados. Los dials pueden componerse: se aplican varios a la vez en una pila (Dial Rack), cada uno con su propia intensidad y, si se desea, con una curva temporal sobre la duración del clip.

## Capacidades

- Control estilístico y de intensidad de la generación de vídeo mediante deslizador continuo (negativo/positivo).
- Aplicación de múltiples direcciones simultáneamente (Dial Rack) con intensidad independiente.
- Variación de la intensidad mediante curva temporal a lo largo del clip (pulso, rampa, valores variables).
- Efecto de movimiento: desde congelado/cinemagráfico (−2, ~0,05× movimiento base) hasta zoom/movimiento acelerado (+2, ~2,7× movimiento base).
- Paquete de estilo "villainy" con ocho direcciones de "maldad" (amenaza, inquietud, frialdad, desquiciado, seductor, etc.) con control de intensidad.
- Hook experimental de transición de bordes en movimiento (duros ↔ suaves).
- Integración con ComfyUI-MAINodes (Make Dial, Dial Rack, Render Preset) y ComfyUI-Dials (Load Dial → Apply Dial).
- Compatibilidad con MiniMax H3 y variantes como Pika H3 Flex.
- Soporte de aplicación mediante LoRA estándar (Load LoRA) en una variante del dial de movimiento.

## Casos de uso

- Dirección creativa de piezas de vídeo: aplicar un dial de movimiento para pasar de una toma estática a una acción dinámica sin cambiar el prompt base, ajustando el deslizador según la intención.
- Narrativa cinematográfica con cambios graduales: usar curvas temporales para intensificar una emoción de forma progresiva a lo largo del clip (por ejemplo, de ritmo normal a intranquilidad creciente).
- Efectos puntuales en un momento concreto: un pulso corto de un dial de impacto para efectos de golpe o transformación que aparecen y desaparecen en pocos frames.
- Prototipado rápido de estilos visuales: probar ocho variaciones de tono "villainy" sobre una misma frase y semilla para elegir el tono deseado antes de un render definitivo.
- Control de consistencia con LoRA: exportar un dial en formato LoRA para usar en pipelines estándar de ComfyUI sin instalar extensiones específicas.
- Investigación sobre representaciones internas: usar los pares de prompts como sondas para estudiar direcciones semánticas en el espacio procesado del modelo base.
- Producción con requisitos de eficiencia: como los ficheros pesan ~14 KB y no requieren entrenamiento, es viable distribuir y versionar bibliotecas de efectos para distintos proyectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta observaciones cualitativas y medidas puntuales:

| Observación | Dato reportado |
|---|---|
| Efecto del dial de movimiento (−2 / +2) | 0,05× / 2,7× movimiento base |
| Eficacia de la variante LoRA del dial de movimiento | ~0,6× del efecto por unidad (usar ~1,6× de fuerza) |
| Concordancia entre pares del dial de movimiento | 0,78 |
| Tiempo de render (Pika H3 Flex, 6 pasos, con de-rope, 1280×704, RTX PRO 6000 Max-Q) | ~6 min, similar a un render base de 25 pasos |
| Impacto del dial de amenaza en audio (WER de Whisper a +2) | 0,84 frente a 0,00 en base |

## Requisitos de hardware

- Los dials en sí ocupan pocos kilobytes (~14 KB por fichero), por lo que no añaden requisitos de VRAM hasta el modelo base MiniMax H3.
- La VRAM de inferencia depende de MiniMax H3: no disponible en la información; en la model card se menciona una RTX PRO 6000 Max-Q como GPU usada en las pruebas.
- Requiere ComfyUI con los nodos ComfyUI-Dials o ComfyUI-MAINodes (o un cargador LoRA estándar para la variante LoRA).
- Opciones de despliegue: ComfyUI (con Load Dial → Apply Dial o Dial Rack), o Load LoRA (model only) para la variante LoRA.
- Rendimiento: en el ejemplo reportado, un render con Pika H3 Flex de 6 pasos con de-rope de 39 frames a 768×512 tarda ~6 min en RTX PRO 6000 Max-Q a 1280×704; los dials no modifican significativamente el tiempo por ser hooks ligeros.

## Comparativa con modelos similares

| Método | Formato | Entrenamiento | Tamaño | Controles | Integración |
|---|---|---|---|---|---|
| H3-Dials (este repo) | safetensors (hook / LoRA) | No requiere | ~14 KB por dial | Múltiples direcciones y curvas temporales | ComfyUI-MAINodes, ComfyUI-Dials, Load LoRA |
| LoRA estándar para H3 | safetensors | Sí (fine-tuning) | Mayor, típicamente MB–GB | Estilo/objeto fijo | ComfyUI estándar |
| Prompt engineering | N/A | No | N/A | Solo texto | Cualquiera |
| Otros modelos de vídeo (por ejemplo Pika H3 Flex como variante de H3) | Modelo base | Distilado / variante | No disponible | Combina con dials | ComfyUI |

No se dispone de comparativas cuantitativas con otros métodos de steering.

## Limitaciones y advertencias

- Los dials dependen estrictamente de MiniMax H3 y de su versión de prompts procesados; pueden dejar de funcionar o cambiar de comportamiento con actualizaciones del modelo base.
- Los dials de estilo "villainy" pueden alterar personajes, pose, tiempo y estilo; valores altos pueden cambiar la identidad de los sujetos.
- El dial de amenaza (`h3_evil_sinister`) degrada el audio: WER de Whisper de 0,84 a +2 frente a 0,00 en base; usar intensidades bajas si hay diálogo claro.
- El dial "unhinged" produce contenido agresivo e intimidante ya a +2; se advierte explícitamente.
- El hook de bordes es experimental: no es un control calibrado de motion blur y en valores extremos puede dar resultados pictóricos.
- La licencia minimax-h3-community-license-agreement impone restricciones de uso; hay que revisarla para uso comercial y redistribución.
- No hay información sobre sesgos ni idiomas soportados del modelo base en esta ficha; para producción conviene validar el comportamiento del dial en el idioma y dominio concretos.
- Los ficheros LoRA tienen menor efecto por unidad (~0,6×), hay que compensar con mayor fuerza.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/H3-Dials
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Repo ComfyUI-MAINodes: https://github.com/matlowai/ComfyUI-MAINodes
- Dials en MAINodes: https://github.com/matlowai/ComfyUI-MAINodes/tree/main/dials
- Guía Dials: https://github.com/matlowai/ComfyUI-MAINodes/blob/main/dials/README.md
- Ejemplo simple: https://github.com/matlowai/ComfyUI-MAINodes/blob/main/examples/dials/dials_simple_pika_derope.json
- ComfyUI-Dials (pack original): https://github.com/matlowai/ComfyUI-Dials
- Páginas Dials: https://matlowai.github.io/ComfyUI-Dials/
- Dials en curva: https://matlowai.github.io/ComfyUI-Dials/curves.html
- Lab: https://matlowai.github.io/ComfyUI-Dials/lab.html
- Word Dials: https://matlowai.github.io/ComfyUI-Dials/words.html
- First Frame: https://matlowai.github.io/ComfyUI-Dials/firstframe.html
- MOSS-Image: https://matlowai.github.io/ComfyUI-Dials/moss.html
- Pika H3 Flex: https://huggingface.co/Pika-Labs/Pika-H3-Flex
- Ejemplo de pares (bordes): https://huggingface.co/MATLOWAI/H3-Dials/tree/main/example_pairs
