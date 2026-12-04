# lantianws666/moss-minimax-girl

## Resumen

MOSS-MiniMax-Girl es un LoRA de personaje para generación de imágenes texto-a-imagen, entrenado sobre el modelo base OpenMOSS-Team/MOSS-Image-Base (y compatible con su variante SFT). Lo publica el usuario lantianws666 en Hugging Face bajo licencia Apache 2.0. El adaptador codifica un personaje original de estilo anime llamado MiniMax Girl (MiniMax 娘 / "深海声影歌姬"), con atributos muy definidos: melena bob rojo rosada con puntas coral, dos moños redondos simétricos con lazos negros, ojos con degradado rosa-dorado, un pasador con forma de onda de audio en la sien izquierda y seis tentáculos de pulpo coral que emergen de la zona lumbar.

El LoRA resuelve el problema de consistencia de personaje en pipelines de difusión: permite reproducir un diseño concreto de forma estable a través de prompts, ángulos de cámara y vestuario. Incluye dos conjuntos de ropa entrenados explícitamente (un vestido de escenario "deep-sea diva outfit" al 70 % del dataset y un cárdigan casual "teal cardigan outfit" al 30 %), lo que facilita alternar entre looks sin perder la identidad del personaje.

Es relevante para quienes trabajan con el ecosistema MOSS-Image y necesitan personajes consistentes para ilustración, cómic o generación de assets. El repositorio ocupa 0,2 GB y se distribuye en formato compatible con diffusers. La información disponible no incluye detalles sobre el número de pasos de entrenamiento, el dataset completo ni métricas de calidad objetivas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión texto-a-imagen; el modelo base MOSS-Image no detalla su arquitectura interna en la información disponible |
| Parámetros totales | no disponible (el LoRA ocupa 0,2 GB en el repositorio) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen); el codificador de texto recomendado es Qwen3.5-9B en BF16 |
| Tipos de cuantización | El autor recomienda BF16 para el modelo base y el codificador de texto, y evitar la cuantización int8 del text encoder; VAE en fp32 para decodificación |
| Idiomas soportados | no disponible (los prompts de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos LoRA compatibles con diffusers; el repositorio ocupa 0,2 GB |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de personaje, no de un modelo completo. Se entrena sobre OpenMOSS-Team/MOSS-Image-Base, un modelo de difusión texto-a-imagen del ecosistema MOSS, y el autor indica que también funciona con la variante MOSS-Image-SFT en BF16. El pipeline recomendado emplea el codificador de texto Qwen3.5-9B en BF16, el VAE flux2-vae con decodificación en fp32 y un sampler flowmatch con shift 5.0. El LoRA se aplica con un peso de 0,85 en uso individual y de 0,80 cuando se apila con el LoRA de estilo cb_v6_pure_1500 a 0,75.

La información disponible no detalla el número de imágenes del dataset, los pasos de entrenamiento ni la composición exacta de los datos. La model card sí indica la proporción de cada conjunto de ropa (70 % vestido de escenario, 30 % cárdigan casual) y describe con precisión los anclajes anatómicos del personaje que deben mantenerse en el prompt. No se mencionan técnicas de RLHF, DPO ni innovaciones de decodificación; las recomendaciones técnicas se centran en el uso de SLG (skip layer guidance) con la capa 22, o la 24 para poses complejas con escorzos de piernas o sillas reclinables.

## Capacidades

- Generación de imágenes texto-a-imagen de un personaje anime concreto con identidad visual estable.
- Reproducción consistente de atributos faciales y de color: bob rojo rosado con puntas coral, moños con lazos negros, ojos con degradado rosa-dorado y pasador de onda de audio.
- Representación de elementos anatómicos no humanos: seis tentáculos de pulpo coral con ventosas pálidas.
- Cambio de vestuario mediante etiquetas entrenadas: `deep-sea diva outfit` y `teal cardigan outfit`.
- Adaptación a variaciones de ropa no entrenadas de forma explícita (por ejemplo, cárdigan teal abierto sobre camisola).
- Composición de escenas y control de cámara mediante prompts descriptivos (planos de cuerpo completo, poses, entornos como terraza junto al mar o estudio nocturno).
- Apilamiento con LoRA de estilo (por ejemplo, cb_v6_pure_1500) para modificar la estética sin perder al personaje.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o vídeo, al no ser un modelo de lenguaje.

## Casos de uso

- Ilustración de personaje para cómic o novela ligera: el LoRA mantiene el diseño de MiniMax Girl estable entre viñetas y ángulos, lo que reduce el retrabajo manual al generar paneles coherentes.
- Creación de hojas de personaje (character sheets): combinando el bloque de identidad con distintos prompts de cámara se pueden producir vistas frontal, lateral y trasera con el mismo diseño.
- Generación de assets para videojuegos o prototipos: el cambio entre `deep-sea diva outfit` y `teal cardigan outfit` permite obtener variantes de vestuario del mismo personaje para menús, avatares o ilustraciones promocionales.
- Pruebas de concepto de moda o vestuario: la adaptación del cárdigan teal a variantes indoor demuestra que el adaptador generaliza parcialmente a prendas no entrenadas, útil para explorar diseños.
- Integración en pipelines de generación por lotes con diffusers: al ser un LoRA ligero (0,2 GB), se puede cargar junto al modelo base y automatizar la producción de imágenes con parámetros fijos (50 pasos, CFG 3,0, resolución 1216x1712).
- Exploración estilística mediante apilamiento de LoRA: la combinación documentada con cb_v6_pure_1500 permite generar al personaje con una estética distinta (por ejemplo, escenas de cama con terciopelo) sin perder sus rasgos.
- Prototipado de arte conceptual para animación: la consistencia del personaje y la posibilidad de fijar poses complejas con SLG en la capa 24 facilitan la generación de keyframes preliminares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base MOSS-Image en BF16 y el codificador de texto Qwen3.5-9B en BF16, lo que domina el consumo de VRAM.
- La VRAM total estimada no está disponible en la información proporcionada; el codificador de texto de 9 000 millones de parámetros en BF16 ya supone del orden de 18 GB solo para sus pesos, antes de contar el modelo de difusión y el VAE.
- No se especifican GPU recomendadas. Por el tamaño del codificador de texto, es previsible que se necesiten GPU de gama alta (A100, H100 o RTX 4090 con 24 GB) o configuraciones con offloading; esta estimación es orientativa y no está confirmada por el autor.
- No se confirma que quepa en GPU de consumo con menos de 24 GB; la recomendación explícita de evitar int8 en el text encoder limita las opciones de reducción de memoria.
- Opciones de despliegue: la librería indicada es diffusers; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión).
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-MiniMax-Girl (este) | LoRA de personaje | MOSS-Image-Base / MOSS-Image-SFT | Prompt de texto (Qwen3.5-9B) | Apache 2.0 | Hugging Face, 0 descargas |
| LoRA de personaje para SDXL (genérico) | LoRA de personaje | Stable Diffusion XL | Prompt de texto | Varía (a menudo CreativeML OpenRAIL) | Amplia en Hugging Face y Civitai |
| LoRA de personaje para Flux (genérico) | LoRA de personaje | FLUX.1 | Prompt de texto | Varía (FLUX.1 dev con licencia no comercial) | Amplia en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos adaptadores en la información proporcionada. La comparativa se limita a aspectos estructurales y de licencia; los LoRA para SDXL y Flux son las alternativas naturales de la misma categoría, pero no se han evaluado frente a este modelo.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria ni evidencia de robustez en producción.
- No se documentan sesgos conocidos; al ser un LoRA de personaje anime, puede heredar los sesgos del modelo base y del dataset de entrenamiento, que no se detalla.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomía incorrecta, tentáculos mal formados o detalles del vestuario inconsistentes, especialmente en poses complejas.
- La consistencia del personaje depende de incluir el bloque de identidad completo en cada prompt; omitir anclajes como el pasador o los moños degrada el resultado.
- El autor recomienda evitar la cuantización int8 del codificador de texto, lo que restringe el despliegue en hardware con poca VRAM.
- Los prompts de ejemplo están en inglés; no se confirma el soporte multilingüe de prompts.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse también la licencia del modelo base MOSS-Image y del codificador Qwen3.5-9B, que pueden imponer condiciones adicionales.
- El personaje tiene connotaciones de propiedad intelectual (nombre MiniMax, diseño asociado a una marca); el uso comercial del diseño puede requerir revisión legal independientemente de la licencia del adaptador.
- No hay información sobre el número de pasos de entrenamiento ni sobre la calidad del dataset, lo que impide evaluar la solidez del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lantianws666/moss-minimax-girl
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
