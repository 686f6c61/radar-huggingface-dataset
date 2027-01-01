# bilgicoderteam/Ebruli

## Resumen

Ebruli 2.6.0 es un adaptador LoRA de generación de imágenes texto-a-imagen desarrollado por BilgiCoderTeam sobre el modelo base Tongyi-MAI/Z-Image (6.000 millones de parámetros). Su objetivo específico es la representación correcta de texto en turco dentro de la imagen generada, incluyendo caracteres propios del alfabeto turco como `ı`, `İ`, `ğ`, `ş`, `ç`, `ö` y `ü`, además de comprender instrucciones libres en turco.

Es relevante porque, según la documentación del autor, se trata del primer modelo abierto de propósito general entrenado explícitamente para renderizar texto turco en imágenes. El autor reporta una tasa de acierto carácter por carácter de 73/100 frente a 23/100 del modelo base Z-Image en una prueba de 100 textos turcos no vistos durante el entrenamiento. La versión 2.6.0 se centra en mejorar la comprensión de instrucciones cortas en turco, manteniendo sin cambios los pesos generadores de la versión 2.5.0.

El modelo se distribuye en formato diffusers con pesos safetensors, con un tamaño de repositorio de 13,6 GB, y se publica bajo una licencia comunitaria propia de uso no comercial. Se trata de una versión de acceso anticipado con limitaciones reconocidas por el autor, especialmente en temáticas específicas de Turquía.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo base Tongyi-MAI/Z-Image (texto-a-imagen) |
| Parámetros totales | No disponible para el adaptador; el modelo base Z-Image tiene 6.000 millones de parámetros |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | ebruli-topluluk-lisansi-1.0 (uso no comercial) |
| Formato de pesos | Safetensors (librería diffusers) |

## Arquitectura y entrenamiento

Ebruli es un adaptador LoRA entrenado sobre Tongyi-MAI/Z-Image, un modelo de difusión texto-a-imagen de 6.000 millones de parámetros. El adaptador modifica el comportamiento del modelo base para especializarlo en la comprensión de instrucciones en turco y en la renderización de texto turco dentro de las imágenes generadas. La arquitectura subyacente corresponde al modelo Z-Image, cuyos detalles internos no se especifican en la documentación disponible.

El entrenamiento se ha orientado a dos tareas: la comprensión de peticiones cortas en turco y la escritura correcta de caracteres turcos en la imagen. La versión 2.6.0 actualiza únicamente la parte del modelo encargada de interpretar la instrucción, manteniendo los pesos generadores de la versión 2.5.0. El autor reporta mejoras en comprensión sobre conjuntos de evaluación no vistos: nombres conocidos de 30/60 a 52/60, nombres con apellido de 18/20 a 20/20 y palabras turcas de 87/150 a 92/150. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de instrucciones en turco e inglés, con resolución de 1024 px.
- Renderización de texto en turco dentro de la imagen, incluyendo caracteres especiales `ı`, `İ`, `ğ`, `ş`, `ç`, `ö` y `ü`.
- Comprensión de instrucciones cortas y cotidianas en turco, como peticiones de escenas o rótulos.
- Soporte de instrucciones en inglés con texto en turco dentro de la imagen (el autor recomienda usar descripción en inglés y texto turco en la prueba comparativa).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Cartelería y rótulos comerciales: el modelo permite generar imágenes con rótulos en turco correctamente escritos, como "Işıklar Lokantası", útil para prototipos de señalética y diseños publicitarios destinados al mercado turco.
- Ilustración editorial y cultural: generación de escenas de temática turca como paisajes de Capadocia o casas de Safranbolu, con texto integrado, para publicaciones, blogs y material divulgativo.
- Diseño de productos y merchandising: creación de mockups con texto turco, como camisetas o tazas con inscripciones, aprovechando la precisión en caracteres especiales.
- Prototipado rápido de portadas y banners: obtención de borradores visuales con títulos en turco para validación de concepto antes de pasar a diseño profesional.
- Aplicaciones educativas: generación de materiales visuales con vocabulario o frases turcas escritas correctamente, útil para aprendizaje de idiomas y recursos escolares.
- Generación de contenido para redes sociales en turco: creación de imágenes con leyendas y mensajes integrados para cuentas dirigidas a audiencia turcófona, reduciendo la necesidad de posprocesado tipográfico.
- Experimentación en investigación: estudio de la capacidad de adaptadores LoRA para mejorar la renderización de texto en alfabetos con caracteres diacríticos, comparando con el modelo base Z-Image.

## Benchmarks y rendimiento

| Prueba | Z-Image (base) | Ebruli 2.5.0 |
|---|---|---|
| Texto turco correcto carácter por carácter (100 textos no vistos) | 23/100 | 73/100 |
| Carácter `ı` correcto (90 peticiones) | 39 | 92 |
| Carácter `ğ` correcto (90 peticiones) | 78 | 98 |

| Comprensión de instrucciones (2.6.0 frente a 2.5.0) | 2.5.0 | 2.6.0 |
|---|---|---|
| Nombres conocidos | 30/60 | 52/60 |
| Nombres con apellido | 18/20 | 20/20 |
| Palabras turcas | 87/150 | 92/150 |
| Temáticas específicas de Turquía | 17/80 | 18/80 |

Notas del autor: la prueba de texto se realizó con 2.5.0 (2.6.0 usa los mismos pesos generadores); el recuento lo efectuó un modelo lector de texto y puede ser ligeramente optimista. El sistema completo del autor, que relee el texto generado y regenera si es incorrecto, alcanza 92/100, pero ese paso de lectura no está incluido en este paquete. Los resultados de `ı` y `ğ` provienen de una prueba separada de 90 peticiones, parcialmente usada durante la selección de versión.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación del modelo. El tamaño del repositorio es de 13,6 GB, pero el autor advierte que el recuento de parámetros no está verificado y no debe inferirse de él el tamaño de pesos ni la VRAM. Al apoyarse en el modelo base Z-Image de 6.000 millones de parámetros, los requisitos de inferencia vendrán determinados por dicho modelo base y su precisión de carga.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: librería diffusers (indicada en la model card). No se documentan alternativas como llama.cpp, Ollama, TGI o vLLM, que además no son aplicables a modelos de difusión.
- Latencia y throughput: no disponible. La prueba de referencia menciona 30 pasos de muestreo como configuración empleada.

## Comparativa con modelos similares

| Modelo | Instrucciones libres en turco | Entrenado para texto turco | Resolución | Tamaño | Licencia |
|---|---|---|---|---|---|
| Ebruli (BilgiCoderTeam) | Sí | Sí, 73/100 | 1024 px | 6.000 millones (base) | No comercial |
| BAAR5-IMG | Sí (20 idiomas) | No indicado | 512 px | 335 millones | No comercial |
| AltDiffusion-m18 | Sí (18 idiomas) | No indicado, 0/100 | 768 px | Base Stable Diffusion 2.1 | No especificada |
| Türkçe Mini Görsel Üretici | No (patrón fijo) | No | 128 px | ~3 millones | CC BY-NC 4.0 |
| T-Shirt LoRA | Ejemplos en inglés | No indicado | 1024 px | Adaptador sobre Z-Image-Turbo | Apache 2.0 |
| MertLens | No verificable (página con acceso restringido) | No verificable | No disponible | Base Z-Image-Turbo y FLUX.2 klein | Apache 2.0 |

Datos recopilados por el autor el 29 de diciembre de 2026 a partir de las páginas de cada modelo. AltDiffusion-m18 obtuvo 0/100 tanto con como sin sugerencia de caracteres, ya que no está diseñado para escribir texto en la imagen.

## Limitaciones y advertencias

- Es una versión de acceso anticipado con carencias reconocidas por el autor.
- En temáticas específicas de Turquía el rendimiento es bajo y apenas ha mejorado entre 2.5.0 y 2.6.0 (18/80).
- La tasa de texto correcto carácter por carácter es del 73 % con 2.5.0; cuando el texto es incorrecto se recomienda reintentar con otra semilla.
- El recuento de aciertos lo realizó un modelo lector de texto y puede ser optimista; las métricas de `ı` y `ğ` provienen de una prueba parcialmente usada en la selección de versión.
- No se ha realizado una evaluación amplia de las imágenes generadas por 2.6.0; las muestras mostradas en la model card son de 2.5.0 y seleccionadas entre las que salieron bien (seis de 162).
- La licencia ebruli-topluluk-lisansi-1.0 es comunitaria y de uso no comercial, según la comparativa del propio autor; el uso comercial requiere revisar los términos del archivo LICENSE.md.
- El modelo hereda las limitaciones y sesgos del modelo base Z-Image, no detallados en la información disponible.
- La documentación está mayoritariamente en turco; no todos los detalles técnicos están disponibles en inglés.
- El paso de verificación y regeneración de texto (que eleva la precisión al 92 %) no está incluido en el paquete publicado.

## Enlaces

- Hugging Face: https://huggingface.co/bilgicoderteam/Ebruli
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image
- Sitio del autor: https://bilgicoderteam.tr
- Demo: https://ebruli.art
- Repositorio GitHub: https://github.com/zynordev/Ebruli
- Metodología de la prueba de texto turco: https://github.com/zynordev/Ebruli/blob/main/docs/turkce-yazi-testi.md
- Community (debates): https://huggingface.co/bilgicoderteam/Ebruli/discussions
- Contacto: iletisim@bilgicoderteam.tr
- BAAR5-IMG: https://huggingface.co/aixk/BAAR5-IMG-335M
- AltDiffusion-m18: https://huggingface.co/BAAI/AltDiffusion-m18
- Türkçe Mini Görsel Üretici: https://huggingface.co/zoaosoa/nekun
- T-Shirt LoRA: https://huggingface.co/halilugur/tshirt_lora_v1
- MertLens: https://huggingface.co/mertturedu/mertlens
- Noticia sobre Yaratgan: https://www.guncel-haber.com/post/yaratgan-yapay-zeka-tabanli-gorsel-uretim-motorunu-duyurdu
