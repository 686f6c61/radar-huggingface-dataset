# borderlessint/Stillroom-H3-LoRA

## Resumen

Stillroom-H3-LoRA es un adaptador LoRA de estilo desarrollado por borderlessint (Sint.fyi) para el modelo base MiniMaxAI/MiniMax-H3, un modelo de generación de vídeo a partir de texto. El LoRA aplica una estética cinematográfica concreta: luz fría y natural, paleta desaturada, interiores europeos gastados y textura de fotografía analógica, orientada a escenas melancólicas con una mujer en primer plano.

El adaptador se distribuye como un único fichero safetensors de 591 MB (el repositorio completo ocupa 0,6 GB) y se carga sobre MiniMax-H3 sin necesidad de sustituir el checkpoint base ni de cambiar la precisión de ejecución. Su relevancia es práctica: permite incorporar un estilo consistente a un pipeline de text-to-video con un coste de almacenamiento y de integración muy bajo respecto a un checkpoint completo.

El uso está restringido a adultos: la model card indica que todas las personas mostradas son sintéticas y que el contenido explícito se aloja fuera de Hugging Face, en Civitai. La licencia es la MiniMax H3 Community License Agreement, no una licencia abierta estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMaxAI/MiniMax-H3; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (el adaptador pesa 591 MB; el número de parámetros del LoRA no se publica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card indica que el LoRA se ejecuta en la precisión del base que ya se esté usando) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (license: other) |
| Formato de pesos | safetensors (`stillroom-h3_h3-1-0.safetensors`); el repositorio incluye además `stillroom-lora-h3-license.zip` |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de bajo rango que se acopla al modelo base MiniMax-H3 mediante `LoraLoaderModelOnly`. El repositorio no publica detalles del rango, de las capas objetivo ni de la función de pérdida empleada, y tampoco hay información sobre el número de pasos de entrenamiento, el dataset utilizado o si hubo ajuste con preferencias (RLHF/DPO). El tamaño del fichero de pesos (591 MB) es el único dato cuantitativo disponible sobre la configuración del adaptador.

La model card describe el resultado como un adaptador de estilo que reproduce la estética del checkpoint Stillroom original: color lavado y frío, luz natural escasa, interiores europeos desgastados y grano de película fotográfica. El autor indica que no es necesario especificar en el prompt términos de película, grano, paleta o atmósfera: basta con describir la escena. Existe una palabra de activación opcional, `adbsint`, y el estilo aparece a fuerza completa incluso sin ella. El autor menciona que el adaptador también está publicado para los bases Krea 2 Turbo y MOSS, con fuerzas recomendadas de 1,0 en Krea 2 Turbo y H3 y de 1,4 en MOSS; las recetas de la model card incluyen configuraciones de 10, 20 y 30 pasos, CFG entre 1 y 3, samplers `res_multistep` y `euler` y resolución 1024x1280.

## Capacidades

- Generación de vídeo a partir de texto (pipeline `text-to-video`) con un estilo cinematográfico fotorrealista y melancólico.
- Transferencia de estética: paleta fría y lavada, luz natural baja, textura de película y localizaciones de interior europeo desgastadas.
- Composición de retrato y escena: los ejemplos publicados describen mujeres adultas en planos medios y primeros planos con mirada a cámara, en entornos como bares de hotel, cafeterías junto al mar, tranvías nocturnos y pasillos con papel pintado deteriorado.
- Control de la intensidad del estilo mediante la fuerza del LoRA, con valor recomendado de 1,0 sobre H3.
- Activación opcional mediante la palabra clave `adbsint`.
- Compatibilidad con ComfyUI mediante el nodo `LoraLoaderModelOnly` y con una versión de paquete para ejecutar en el nodo de MiniMax H3.
- Generación gratuita en línea a través de la página de Civitai del autor.
- No disponible: soporte de tool calling, capacidades de agente, razonamiento multi-paso, entrada de audio o vídeo, y capacidades multilingües declaradas.

## Casos de uso

- Producción de vídeo publicitario con identidad visual fija: cargar el LoRA sobre MiniMax-H3 con fuerza 1,0 y describir solo la escena, de modo que todas las piezas de una campaña compartan paleta y textura sin repetir descriptores de estilo en cada prompt.
- Prototipado rápido de escenas cinematográficas: con 10 a 20 pasos, CFG 1 y sampler `res_multistep` en 1024x1280 se obtienen planos de prueba de una escena nocturna o invernal antes de invertir en generación final.
- Storyboards y previsualización de vestuario, atrezzo y localizaciones: las recetas publicadas (abrigo rojo bajo una farola, cafetería de invierno, tranvía nocturno) sirven como plantillas reutilizables cambiando únicamente el sujeto.
- Diseño de estilo consistente para una serie o saga: al fijar la semilla y los ajustes del autor se reduce la variabilidad estética entre episodios, lo que facilita la continuidad visual en una narrativa por capítulos.
- Integración en flujos ComfyUI de un estudio: el LoRA se coloca en `models/loras` y se encadena con el base ya desplegado, sin duplicar checkpoints por cada precisión ni reentrenar el modelo principal.
- Exploración de estilos en investigación aplicada: compatible con otros bases del autor (Krea 2 Turbo con fuerza 1,0 y MOSS con 1,4), lo que permite comparar el mismo adaptador sobre arquitecturas distintas.
- Generación de material de referencia con moderación previa: el aviso de contenido solo para adultos y la exigencia de verificación de edad obligan a controlar el flujo antes de publicar, por ejemplo filtrando prompts que mencionen menores o personas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada de inferencia: no disponible de forma directa. El adaptador solo añade 591 MB de pesos; el requisito real lo determina el modelo base MiniMax-H3, cuyas especificaciones no aparecen en la información proporcionada.
- GPU recomendadas: no disponibles. El autor únicamente documenta ejecución en ComfyUI y en el nodo de MiniMax H3, sin indicar modelos de GPU ni cantidades de memoria.
- Ejecución en GPU de consumo: no disponible. No se indica si MiniMax-H3 ni el LoRA se ejecutan en tarjetas consumer como la RTX 4090.
- Opciones de despliegue: ComfyUI (`models/loras` más el nodo `LoraLoaderModelOnly`), el nodo de MiniMax H3 del propio modelo base y la web de Civitai para generación sin instalación. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son opciones habituales para text-to-video.
- Latencia y throughput: no disponibles. Las recetas del autor usan entre 10 y 30 pasos, CFG de 1 a 3 y samplers `res_multistep` y `euler` a 1024x1280, pero no se publican tiempos de generación.

## Comparativa con modelos similares

La información disponible no identifica otros adaptadores LoRA de estilo para MiniMax-H3, por lo que la comparativa se limita al propio ecosistema del autor.

| Modelo | Tipo | Base | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stillroom-H3-LoRA | LoRA de estilo | MiniMax-H3 | 591 MB | MiniMax H3 Community License | Hugging Face y Civitai |
| Stillroom LoRA (Krea 2 Turbo) | LoRA de estilo | Krea 2 Turbo | no disponible (fuerza recomendada 1,0) | no disponible | Civitai |
| Stillroom LoRA (MOSS) | LoRA de estilo | MOSS | no disponible (fuerza recomendada 1,4) | no disponible | Civitai |
| Checkpoint Stillroom original | Checkpoint completo | no disponible | no disponible | no disponible | Civitai |

No se dispone de datos comparativos de rendimiento, VRAM o calidad objetiva entre estas variantes.

## Limitaciones y advertencias

- Contenido para adultos (18+): la model card y la etiqueta `not-for-all-audiences` lo indican explícitamente. Cualquier uso en producción exige control de acceso y verificación de edad.
- Política de contenido del base: se aplican los términos de uso aceptable de MiniMax H3, que prohíben contenido con menores y la suplantación de personas reales sin consentimiento.
- Las muestras explícitas no están en Hugging Face sino en Civitai, lo que implica una dependencia externa y la posible retirada de ese material.
- Riesgo de alucinación y de artefactos visuales: no hay evaluación publicada de fidelidad a la anatomía, coherencia temporal del vídeo o texto en pantalla; no se dispone de datos sobre estabilidad entre fotogramas.
- Sesgo de estilo marcado: el adaptador impone una estética fija (intemperie fría, interiores desgastados, primera persona en cámara), lo que penaliza su uso en escenas luminosas, exteriores soleados o géneros incompatibles.
- Sesgo de representación: los ejemplos publicados se centran en un único tipo de sujeto y encuadre; el comportamiento del LoRA con otros sujetos es desconocido.
- Licencia no abierta: la MiniMax H3 Community License Agreement debe revisarse antes de cualquier uso comercial; el autor no indica condiciones de atribución ni de redistribución, y la licencia se incluye como fichero ZIP aparte.
- Cobertura idiomática no declarada: no se especifican los idiomas soportados por el pipeline de prompts.
- El autor recomienda no pedir en el prompt términos de estilo; añadir descriptores de grano o paleta puede duplicar el efecto del LoRA y degradar el resultado.
- Fichero único por base: el LoRA no es transferible entre modelos sin reentrenamiento, pese a existir versiones para Krea 2 Turbo y MOSS.
- Repositorio recién creado (20 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni incidencias documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/borderlessint/Stillroom-H3-LoRA
- Licencia (fichero incluido en el repo): LICENSE
- Página de Civitai con muestras y recetas: https://civitai.red/models/3026414
- Checkpoint Stillroom original (Krea/MOSS/H3): https://civitai.com/models/3027217
- Banner publicado por el autor: https://image.civitai.com/xG1nkqKTMzGDvpLrqFT7WA/e9084bc2-25f5-4b29-896a-c0c4b2e0ae30/original=true/banner-stillroom-lora.png
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
