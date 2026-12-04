# Journey9ni/ViewNeXt

## Resumen

ViewNeXt es un adaptador LoRA para síntesis de vistas novedosas (novel view synthesis) construido sobre el modelo de difusión de vídeo MiniMax-H3. Dado un conjunto de una o varias imágenes de una escena con poses de cámara conocidas, el modelo genera la misma escena desde nuevos puntos de vista, bien como imágenes en poses objetivo concretas (modo sparse), bien como un vídeo que sigue una trayectoria de cámara fotograma a fotograma. Lo desarrolla un equipo académico liderado por PHAI Lab (Texas A&M), con colaboración de 2077AI, UW-Madison, Google DeepMind, Amazon, Adobe y Stanford.

El modelo no entrena desde cero: se distribuye como adapter sobre MiniMaxAI/MiniMax-H3, que debe descargarse por separado. El repositorio incluye dos pesos: uno de 50 pasos que reproduce los resultados del paper y otro destilado de 6 pasos mediante PDMD para el modo vídeo rápido. La relevancia actual reside en que unifica en un solo modelo la generación de vistas dispersas y la síntesis de trayectorias de cámara continuas, una tarea que tradicionalmente requería pipelines separados (NeRF, Gaussian Splatting o difusión condicionada por pose).

El tamaño del repositorio es de 5,5 GB, correspondiente a los adaptadores; el modelo base MiniMax-H3 no está incluido. La información pública disponible es limitada: no se detallan parámetros, arquitectura interna ni resultados numéricos de benchmarks más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo de difusión de vídeo MiniMax-H3 (image-to-video) |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base no está incluido) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | to-be-announced (adaptador); el modelo base se rige por MiniMax-H3 Community License |
| Formato de pesos | safetensors (viewnext.safetensors, viewnext-6step.safetensors) |

## Arquitectura y entrenamiento

ViewNeXt se apoya en MiniMax-H3, un modelo de difusión para generación de vídeo condicionada por imagen (pipeline image-to-video). Sobre él se aplica un adaptador LoRA que introduce el condicionamiento por pose de cámara y la capacidad de síntesis de vistas. El modelo base se invoca en dos variantes según el flujo: FL2VA (transformer y VAE de vídeo) y Ref2VA (text encoder y processor), tal como reflejan los comandos de descarga de la model card.

El entrenamiento se realizó sobre el modelo base congelado, ajustando únicamente los adaptadores. El checkpoint principal corresponde a 50 pasos de muestreo y es el que produce todos los resultados reportados en el paper. El segundo checkpoint (viewnext-6step.safetensors) se obtuvo por destilación del primero mediante PDMD (Progressive Distillation of Diffusion Models, según la abreviatura indicada por el autor) para habilitar el modo vídeo rápido con 6 pasos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La innovación destacable es la unificación de dos tareas (vistas dispersas y trayectorias de cámara) en un único modelo con control explícito de pose.

## Capacidades

- Síntesis de vistas novedosas a partir de una o varias imágenes con pose conocida.
- Modo imagen: generación de vistas en poses de cámara objetivo (sparse views).
- Modo vídeo: generación de una secuencia que sigue una trayectoria de cámara fotograma a fotograma.
- Control de cámara explícito mediante especificación de escena (scene.json) y caption de texto.
- Muestreo rápido: 6 pasos en modo imagen con el checkpoint principal, y 6 pasos en modo vídeo con el checkpoint destilado.
- Condicionamiento por texto a través del text encoder de MiniMax-H3 (Ref2VA).
- Idioma de los prompts: inglés.
- No se documentan capacidades de tool calling, agentes, audio ni razonamiento multi-paso.

## Casos de uso

- Reconstrucción de escenas para visualización 3D: a partir de unas pocas fotos de un objeto o habitación, generar vistas intermedias para inspección o montaje de un visor interactivo.
- Generación de trayectorias de cámara para cine y previsualización: usar el modo vídeo para producir un travelling sintético entre dos poses conocidas, útil en storyboards y previz.
- Aumento de datos para pipelines de visión por computador: sintetizar vistas adicionales de un objeto para entrenar detectores o modelos de reconstrucción con mayor cobertura angular.
- E-commerce y catálogo de producto: generar ángulos adicionales de un artículo a partir de una foto principal, reduciendo la necesidad de sesiones fotográficas múltiples.
- Realidad aumentada y virtual: crear vistas coherentes desde posiciones de cámara arbitrarias para insertar objetos o explorar entornos capturados con pocas imágenes.
- Investigación en síntesis de vistas: servir como baseline reproducible sobre MiniMax-H3 para comparar métodos de difusión frente a NeRF o Gaussian Splatting en tareas de interpolación y extrapolación de vistas.
- Prototipado de recorridos virtuales inmobiliarios: generar un vídeo de recorrido por una estancia a partir de fotos fijas con poses estimadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 5,5 GB, pero requiere además el modelo base MiniMax-H3 (transformer FL2VA, VAE de vídeo y text encoder Ref2VA), cuyos requisitos de VRAM no se detallan en la información disponible.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; por el tipo de modelo (difusión de vídeo sobre un transformer de gran tamaño) se espera necesidad de GPUs de centro de datos (A100, H100) o, como mínimo, GPUs consumer de gama alta con suficiente VRAM, aunque el autor no lo confirma.
- ¿Cabe en GPU consumer?: no disponible.
- Opciones de despliegue: el repositorio oficial (github.com/phai-lab/ViewNext) proporciona un módulo de inferencia (`python -m inference generate`) que invoca el modelo base y el adaptador; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el checkpoint de 6 pasos está pensado para reducir el coste de muestreo en modo vídeo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de síntesis de vistas (NeRF, Gaussian Splatting u otros modelos de difusión condicionados por pose), ni datos de rendimiento que permitan una comparación rigurosa. El único punto de referencia explícito es el modelo base MiniMax-H3, del que ViewNeXt es un adaptador.

## Limitaciones y advertencias

- Licencia del adaptador pendiente de anuncio ("to-be-announced"); no se puede garantizar uso comercial hasta que se publique.
- El uso de los adaptadores queda sujeto a la MiniMax-H3 Community License, que puede imponer restricciones adicionales al uso comercial.
- Solo se declara soporte de inglés en los prompts; el comportamiento en otros idiomas no está documentado.
- No se detallan sesgos conocidos, tasa de alucinación visual ni límites de contexto; al ser un modelo de síntesis de vistas, el riesgo principal es la generación de geometría o texturas inconsistentes en zonas poco observadas.
- El modelo requiere poses de cámara conocidas como entrada; no se documenta estimación de pose integrada.
- Dependencia obligatoria del modelo base MiniMax-H3, que debe descargarse aparte y cuya disponibilidad y términos pueden cambiar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación por la comunidad aún inexistentes.
- No hay información sobre cuantizaciones, por lo que el despliegue en hardware limitado no está soportado de forma documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Journey9ni/ViewNeXt
- Paper (arXiv): https://arxiv.org/abs/2612.06207
- Página del proyecto: https://phai-lab.github.io/ViewNext/
- Repositorio GitHub: https://github.com/phai-lab/ViewNext
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Journey9ni/ViewNeXt
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Pesos del adaptador: https://huggingface.co/Journey9ni/ViewNeXt/blob/main/viewnext.safetensors
- Pesos destilados de 6 pasos: https://huggingface.co/Journey9ni/ViewNeXt/blob/main/viewnext-6step.safetensors
