# editmilliionss/celeste-loras

## Resumen

Celeste Loras es una colección de adaptadores LoRA para el modelo de generación de imágenes Tongyi-MAI/Z-Image-Turbo, publicada por el usuario editmilliionss. Su propósito es fijar la identidad visual de un personaje ficticio llamado Celeste, descrito por el autor como una "influenciadora digital 100% generada por IA", de modo que el modelo base reproduzca de forma consistente su rostro, cuerpo y rasgos característicos (pelo rizado con mechas caramelo, colar de cruz dorada, piel mate con pecas) en distintas escenas y encuadres.

El repositorio contiene cuatro archivos safetensors: dos variantes de rostro (v1 y v2), una de cuerpo y una versión adaptada a FLUX.2 Klein 9B. La variante recomendada para Z-Image combina el rostro v2 (peso 0.8) con el cuerpo (peso 0.5), y el autor documenta la configuración de inferencia: resolución de 1224×1536 o 1024×1280 y 8 pasos, el valor por defecto de Z-Image Turbo.

Es relevante ahora porque ejemplifica el flujo de trabajo de personalización de modelos de difusión de última generación mediante LoRA: adaptar un modelo turbo de pocos pasos a una identidad concreta con un conjunto de entrenamiento pequeño (58 imágenes en la v1, 77 en el rostro v2) y publicar los pesos con licencia Apache 2.0. No obstante, el repositorio no incluye información sobre arquitectura del modelo base, benchmarks ni detalles técnicos del entrenamiento más allá del número de pasos y de imágenes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Tongyi-MAI/Z-Image-Turbo; arquitectura del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 0.6 GB |
| Pipeline | text-to-image |
| Resolución recomendada | 1224×1536 (4:5) o 1024×1280 |
| Pasos de inferencia | 8 (valor por defecto de Z-Image Turbo) |
| Prompts de activación | celesteface, celestezx |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base Z-Image-Turbo ni la del adaptador; se limita a indicar que se trata de LoRAs de personaje. Los datos de entrenamiento que sí se documentan son: la versión v1 se entrenó con 58 imágenes (40 de cuerpo y 18 de rostro) durante 1500 pasos por adaptador, mientras que el rostro v2 se entrenó con 77 primeros planos (54 generados en varios ángulos y 23 recortes reales) durante 3000 pasos. No se especifican la composición del dataset, el método de anotación, el optimizador ni si hubo técnicas de regularización o aumento de datos más allá de la generación de ángulos sintéticos.

El autor advierte que la versión para FLUX.2 Klein 9B es más débil: el cuerpo tiende a salir más delgado y la piel más clara, lo que sugiere que el adaptador se transfiere entre modelos base con pérdida de fidelidad. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal; el interés técnico reside en la combinación de dos LoRAs (rostro y cuerpo) con pesos distintos para controlar la identidad sin saturar el estilo.

## Capacidades

- Generación de imágenes text-to-image con identidad de personaje consistente mediante los prompts de activación celesteface y celestezx.
- Control de rasgos faciales concretos: piel mate con poros visibles, pecas en nariz y mejillas, ojos verde-avellana, maquillaje mínimo y ausencia de brillos.
- Control de rasgos corporales y de estilo: pelo rizado con mechas caramelo, colar de cruz dorada, proporciones corporales.
- Reproducción de escenas y encuadres variados: selfis de espejo, fotografía de amigo con smartphone, luz natural o de hora dorada, interiores domésticos y exteriores con piscina.
- Soporte de estilos fotográficos realistas: ruido de sensor, espejo ligeramente sucio, colores naturales, sin retoque.
- Ajuste de fuerza del adaptador: 0.8 para rostro v2, 0.5 para cuerpo, hasta 0.9 en el rostro v1.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio; es un modelo exclusivamente de generación de imágenes.

## Casos de uso

- Creación de contenido para redes sociales de un personaje ficticio: el LoRA permite generar un flujo continuo de imágenes de Celeste en escenas cotidianas (cocina, baño, piscina) manteniendo el mismo rostro, lo que resulta adecuado para una cuenta de "influencer" sintética con coherencia visual entre publicaciones.
- Prototipado de personajes para narrativa o cómic: un guionista puede generar viñetas con el mismo personaje en distintos ángulos y expresiones usando los prompts celesteface y celestezx, con la ventaja de que el rostro v2 se entrenó con 54 ángulos generados para mejorar la consistencia.
- Pruebas de concepto de personalización de modelos de difusión: sirve como ejemplo reproducible de entrenamiento de LoRA con un dataset pequeño (58-77 imágenes) y de combinación de dos adaptadores con pesos distintos, útil para investigadores que estudien la transferencia de identidad.
- Generación de material de marketing con modelos de personas sintéticas: al tratarse de un personaje ficticio, evita problemas de derechos de imagen de personas reales, y la licencia Apache 2.0 permite uso comercial del adaptador (sujeto a la licencia del modelo base).
- Comparación de fidelidad entre modelos base: la existencia de una versión para FLUX.2 Klein 9B permite evaluar cómo se degrada la identidad al transferir un LoRA entre arquitecturas, un caso práctico para estudiar la portabilidad de adaptadores.
- Docencia sobre difusión y LoRA: el repositorio documenta pasos, número de imágenes y configuración de inferencia, lo que lo convierte en material didáctico para explicar el ajuste fino de modelos text-to-image con recursos limitados.
- Generación de imágenes de referencia para diseño de personajes: artistas pueden usar el LoRA para explorar variaciones de vestuario, iluminación y encuadre antes de producir ilustraciones finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio pesa 0.6 GB, por lo que el adaptador en sí es ligero; los requisitos reales dependen del modelo base Z-Image-Turbo, cuyas especificaciones no se detallan en la información proporcionada.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del adaptador (0.6 GB) sugiere que no es el factor limitante, pero no se puede confirmar que el modelo base quepa en tarjetas como RTX 4090 o RTX 3090.
- Opciones de despliegue: no se documentan en el repositorio; al ser un LoRA en safetensors, sería compatible con los runners que soporten el modelo base, pero no se confirma ninguna herramienta concreta (vLLM, llama.cpp, Ollama, TGI, Diffusers, ComfyUI).
- Latencia y throughput estimados: no disponibles; el autor indica 8 pasos de inferencia, lo que sugiere un modelo turbo de muestreo rápido, pero sin cifras de tiempo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, el propio repositorio menciona dos bases: Z-Image-Turbo (base principal) y FLUX.2 Klein 9B (base de la versión alternativa), pero no se aportan datos de parámetros, contexto ni rendimiento que permitan una comparación cuantitativa.

| Modelo | Base | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celeste Loras (rostro v2 + cuerpo) | Z-Image-Turbo | no disponible | Apache 2.0 | Hugging Face |
| Celeste LoRA (versión FLUX.2 Klein 9B) | FLUX.2 Klein 9B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de LoRA de personaje | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El personaje es ficticio según el autor, pero los prompts de ejemplo incluyen descripciones de desnudez parcial (toalla, bikini) y el contenido generado puede ser sensible; conviene revisar las políticas de uso del modelo base y de la plataforma de despliegue.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomía incorrecta, manos deformadas o incoherencias en el texto de las imágenes; el autor no documenta evaluaciones de calidad.
- La versión para FLUX.2 Klein 9B es más débil según el propio autor (cuerpo más delgado, piel más clara), por lo que la fidelidad de identidad no se garantiza fuera de Z-Image-Turbo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.
- No se documentan sesgos demográficos ni de representación; el personaje tiene rasgos muy específicos (pecas, ojos verde-avellana, pelo con mechas), lo que puede limitar la diversidad de resultados.
- La licencia Apache 2.0 se aplica al adaptador, pero el uso comercial depende también de la licencia del modelo base Z-Image-Turbo, que no se detalla en la información disponible.
- No hay información sobre el idioma de los prompts; los ejemplos están en inglés y no se confirma soporte multilingüe.
- El repositorio no incluye tarjetas de modelo con evaluación de seguridad, filtros NSFW ni recomendaciones de moderación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/editmilliionss/celeste-loras
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
