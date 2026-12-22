# jamescaden/DudZ-DreamShaper-8-Uncensored

## Resumen

DudZ DreamShaper 8 Uncensored es una conversión y empaquetado del modelo de difusión latente Lykon/dreamshaper-8, derivado a su vez de Stable Diffusion 1.5, orientado a generación de imágenes texto-a-imagen en local. Lo publica el usuario jamescaden dentro del proyecto DudZ, que distribuye los pesos en formatos optimizados para su lector de escritorio propio (.dzphoto) y en GGUF para stable-diffusion.cpp.

La variante "Uncensored" no implica ningún reentrenamiento ni eliminación de filtros de los pesos: los tensores aprendidos son idénticos a los de la versión original. La diferencia es de comportamiento del lector DudZ, que no añade términos de exclusión y deja el prompt negativo vacío por defecto. Esto la hace relevante para quien necesite un pipeline texto-a-imagen sin prompt negativo predefinido y con ejecución totalmente offline, aunque traslada al usuario la responsabilidad sobre el contenido generado.

El modelo maneja prompts de hasta 75 tokens, se distribuye en cuatro ficheros (dos .dzphoto y dos GGUF) con tamaños entre 725 MB y 2,13 GB, y está etiquetado como NSFW y not-for-all-audiences por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + VAE + text encoder CLIP), heredada de Stable Diffusion 1.5 |
| Parametros totales | 1.066.235.307 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 75 tokens de prompt (truncado y reportado por el lector DudZ) |
| Tipos de cuantizacion | Q8_0 y F16 en GGUF; Small (pesos comprimidos) y Exact (sin perdida) en .dzphoto |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | GGUF, .dzphoto (formato propietario DudZ) |

## Arquitectura y entrenamiento

El modelo es una conversión de Lykon/dreamshaper-8, un checkpoint de Stable Diffusion 1.5 ajustado por Lykon para generación de imágenes. La arquitectura es la clásica de difusión latente: un UNet que predice el ruido en el espacio latente, un VAE que codifica y decodifica entre píxeles y latentes, y un codificador de texto CLIP que condiciona la generación. Los pesos ocupan 1.066.235.307 parámetros según los metadatos del Hub.

DudZ no realizó entrenamiento, merge ni modificación de los pesos: la model card indica explícitamente que los tensores aprendidos son los originales. Las variantes Small y Exact omiten el codificador de imagen del VAE, conservando los tensores de generación. La variante Small usa pesos comprimidos que el lector DudZ puede consumir directamente en GPU NVIDIA; Exact almacena los tensores sin pérdida. Los GGUF Q8_0 y F16 están pensados para software de imágenes compatible con Stable Diffusion 1.5 (stable-diffusion.cpp), no para motores de texto.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts en inglés de hasta 75 tokens.
- Ejecución local y offline: el lector DudZ incluye una previsualización de prompt que no contacta con ningún servicio.
- Prompt negativo configurable por el usuario; en esta edición arranca vacío y sin términos de exclusión añadidos por el lector.
- Compatibilidad con stable-diffusion.cpp mediante GGUF (build probada master-1260-4aaf34b).
- Verificación de descargas mediante perfil JSON con SHA-256 y fichero SHA256SUMS.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada (solo texto como condición).
- No hay modo "thinking" ni procesamiento de audio.

## Casos de uso

- Generación de ilustraciones conceptuales en local: el modelo produce imágenes 512x512 en un PC con GPU NVIDIA sin conexión a servicios externos, útil en entornos con requisitos de privacidad.
- Prototipado rápido de assets para videojuegos o cómics: con prompts de hasta 75 tokens y control de seed, se pueden generar variaciones reproducibles de personajes y escenarios.
- Investigación sobre filtrado y moderación: al permitir prompt negativo vacío, sirve para estudiar cómo distintos loaders y aplicaciones aplican sus propios filtros, comparando el comportamiento del lector DudZ con el de terceros.
- Pruebas de cuantización en pipelines de difusión: la disponibilidad de Q8_0, F16, Small y Exact permite medir el impacto de la compresión en la salida (el autor verificó coincidencia de píxeles en una comprobación de seed fijo por variante).
- Despliegue en estaciones de trabajo Windows con RTX: el lector DudZ incluye DLL x64 para Windows y soporte CUDA, adecuado para flujos de trabajo de diseño que no quieren depender de la nube.
- Evaluación de formatos GGUF para difusión: integrable en stable-diffusion.cpp con muestreo dpm++2m, scheduler karras, 20 pasos y cfg-scale 7, como referencia para comparar motores de inferencia.
- Generación de material sensible bajo control del usuario: la edición Uncensored está pensada para usuarios que gestionan sus propias exclusiones, aunque requiere políticas de uso claras en entornos compartidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta comprobaciones funcionales: en un PC Windows con RTX 5090, 4/4 ficheros cargaron y produjeron una imagen no en blanco de 512x512, y 4/4 coincidieron píxel a píxel con su versión original en una comprobación de seed fijo por variante. El autor indica que esto no mide calidad general de imagen, velocidad en móvil ni comportamiento de filtros de terceros.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de fichero, F16 (2,13 GB) y Q8_0 (1,80 GB) caben holgadamente en GPUs consumer de 8 GB o más, y Small (725 MB) reduce aún más el requisito.
- GPU recomendadas: el autor probó en una RTX 5090 con Windows; el lector DudZ soporta CUDA para NVIDIA. No se documentan pruebas en A100, H100 ni otras GPUs.
- Cabe en GPU consumer: sí, previsiblemente en cualquier NVIDIA con 4-8 GB de VRAM según variante, aunque no hay cifras oficiales.
- Opciones de despliegue: lector DudZ Photo Reader Uncensored 1.1 (Windows x64, Python con NumPy, Pillow y PyTorch; compilación nativa en Linux con `sh build-reader.sh`) y stable-diffusion.cpp para los GGUF.
- Latencia y throughput: no disponibles. La generación en móvil con esta edición no ha sido probada según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (prompt) | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DudZ DreamShaper 8 Uncensored | 1.066.235.307 | 75 tokens | Sin benchmarks publicados; 4/4 pruebas funcionales en RTX 5090 | creativeml-openrail-m | Hugging Face (GGUF y .dzphoto) |
| Lykon/dreamshaper-8 | Mismo checkpoint base | 75 tokens | Benchmarks originales enlazados por el autor | creativeml-openrail-m | Hugging Face |
| Stable Diffusion 1.5 | ~860M en UNet (aprox.) | 75 tokens | Ampliamente documentado | creativeml-openrail-m | Múltiples repositorios |

La comparativa se limita al linaje directo porque no se dispone de datos de rendimiento de esta edición frente a otros modelos de difusión.

## Limitaciones y advertencias

- Contenido NSFW: el propio autor etiqueta el modelo como `nsfw` y `not-for-all-audiences`; los resultados pueden incluir material sensible.
- Sin filtro en el lector: la edición Uncensored no añade términos de exclusión ni moderación; la responsabilidad recae en el usuario y en la aplicación que cargue los pesos.
- Los filtros de terceros no se pueden controlar: un loader GGUF o una app móvil puede añadir prompt negativo o moderación propia; la model card advierte de que esta descarga no cambia esos ajustes.
- Sesgos y alucinaciones: no hay información específica sobre sesgos del checkpoint; como modelo de difusión, puede generar artefactos anatómicos o composiciones incoherentes, especialmente con prompts ambiguos.
- Idioma: solo inglés; los prompts en otros idiomas no están soportados oficialmente.
- Límite de 75 tokens: prompts más largos se truncan y el lector DudZ lo reporta.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso (prohibición de usos dañinos o ilegales según los términos de la licencia); conviene revisar las cláusulas antes de producción.
- Endoso: Lykon no ha revisado ni respaldado esta edición.
- Mobile: la generación en móvil con esta edición no ha sido probada.
- Los GGUF no sirven para motores de solo texto; requieren software de imágenes compatible con Stable Diffusion 1.5.

## Enlaces

- Hugging Face: https://huggingface.co/jamescaden/DudZ-DreamShaper-8-Uncensored
- Modelo base: https://huggingface.co/Lykon/dreamshaper-8
- Versión original DudZ DreamShaper 8: https://huggingface.co/jamescaden/DudZ-DreamShaper-8
- Benchmarks originales: https://huggingface.co/jamescaden/DudZ-DreamShaper-8/tree/58a07694d7ef0ad122bcb0e276444c99fccd0bb7/results
- stable-diffusion.cpp (build probada): https://github.com/leejet/stable-diffusion.cpp/releases/tag/master-1260-4aaf34b
- PyTorch: https://pytorch.org/get-started/locally/
- Descarga Small (.dzphoto): https://huggingface.co/jamescaden/DudZ-DreamShaper-8-Uncensored/resolve/main/DudZ-DreamShaper-8-Uncensored-small.dzphoto?download=true
- Descarga Exact (.dzphoto): https://huggingface.co/jamescaden/DudZ-DreamShaper-8-Uncensored/resolve/main/DudZ-DreamShaper-8-Uncensored-exact.dzphoto?download=true
- Descarga Q8_0 (.gguf): https://huggingface.co/jamescaden/DudZ-DreamShaper-8-Uncensored/resolve/main/DudZ-DreamShaper-8-Uncensored-Q8_0.gguf?download=true
- Descarga F16 (.gguf): https://huggingface.co/jamescaden/DudZ-DreamShaper-8-Uncensored/resolve/main/DudZ-DreamShaper-8-Uncensored-F16.gguf?download=true
- Lector de escritorio: https://huggingface.co/jamescaden/DudZ-DreamShaper-8-Uncensored/resolve/main/DudZ-Photo-Reader-Uncensored-1.1.zip?download=true
