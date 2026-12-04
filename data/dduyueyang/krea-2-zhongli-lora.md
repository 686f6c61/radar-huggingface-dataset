# dduyueyang/Krea-2-Zhongli-LoRA

## Resumen

Krea 2 - Zhongli LoRA es un adaptador de bajo rango (LoRA) de tipo character para el modelo de difusion texto-a-imagen Krea 2 Raw, desarrollado por el usuario dduyueyang. Su funcion es fijar la identidad visual de Zhongli, personaje del videojuego Genshin Impact, de forma que el modelo base genere representaciones consistentes del personaje a partir de una frase de activacion. No es un modelo fundacional autonomo: requiere cargar Krea 2 Raw (o un fine-tune compatible) y aplicar el adaptador encima.

El adaptador se entrena con rango 16 y alpha 16 (r16/a16) en precision bf16 sobre el checkpoint krea/Krea-2-Raw, usando la herramienta ai-toolkit. El repositorio pesa 0,2 GB y distribuye dos checkpoints en formato safetensors: uno recomendado en el paso 1000 y una alternativa en el paso 800. La activacion se realiza mediante la frase "Zhongli from Genshin Impact".

Es relevante para flujos de generacion de imagenes con personajes con licencia de videojuego, especialmente en pipelines ComfyUI, donde los LoRA de personaje son un componente habitual. La licencia es la Krea 2 Community License, no una licencia open source estandar, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Krea 2 Raw |
| Parametros totales | no disponible (adaptador r16/a16; el modelo base no declara parametros en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; no hay contexto textual declarado) |
| Tipos de cuantizacion | no disponible; pesos del adaptador en safetensors, entrenado en bf16 |
| Idiomas soportados | no disponible (las indicaciones de prompt de la model card estan en ingles) |
| Licencia | Krea 2 Community License Agreement (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre el modelo base Krea 2 Raw, un modelo de difusion texto-a-imagen. El entrenamiento se realizo con ai-toolkit en precision bf16 sobre el checkpoint krea/Krea-2-Raw. No se documentan en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset, el numero de pasos totales ni si hubo tecnicas de regularizacion o refuerzo. La model card solo referencia dos checkpoints intermedios (paso 800 y paso 1000), lo que sugiere un entrenamiento corto orientado a capturar la identidad del personaje sin sobreajustar el estilo.

La innovacion tecnica es la habitual en LoRA de personaje: un adaptador de bajo rango que modifica los pesos del modelo base para asociar una frase de activacion con un concepto visual concreto, manteniendo el resto de capacidades generativas del modelo base. La model card recomienda reducir el peso de otros LoRA de estilo fuertes (por debajo de 0,2) si la cara del personaje se desvia, lo que indica que el adaptador compite con otros adaptadores por el control de la identidad facial.

## Capacidades

- Generacion de imagenes texto-a-imagen del personaje Zhongli de Genshin Impact a partir de la frase de activacion "Zhongli from Genshin Impact".
- Control de identidad facial y de vestuario del personaje mediante prompts descriptivos de ropa, pose, expresion e iluminacion.
- Compatibilidad con el modelo base Krea 2 Raw y con fine-tunes de anime del mismo modelo (probado en krea2_anime_uwu_v2).
- Integracion en flujos ComfyUI mediante carga de LoRA sobre el modelo base.
- Ajuste de intensidad del adaptador entre 0,8 y 1,0 (recomendado empezar en 0,9 o 1,0).
- No dispone de tool calling, razonamiento multi-paso, vision de entrada ni modo thinking: es exclusivamente un adaptador de generacion de imagen.
- Capacidades multilingues de prompt: no disponibles en la informacion.

## Casos de uso

- Ilustracion de fan art de Genshin Impact: el adaptador fija la identidad de Zhongli y permite variar pose, vestuario e iluminacion con prompts descriptivos, reduciendo el coste frente a entrenar un modelo desde cero.
- Generacion de assets para contenido de comunidad: creacion de imagenes consistentes del personaje para wikis, guias o publicaciones, manteniendo la coherencia facial entre piezas.
- Prototipado de escenas narrativas: combinacion del LoRA con prompts de entorno para producir ilustraciones de escenas con el personaje en distintos contextos, util para comics o storyboards no comerciales.
- Pruebas de estilo en pipelines ComfyUI: uso del adaptador junto a LoRA de estilo con peso bajo (<= 0,2) para explorar variaciones artisticas sin perder la identidad del personaje.
- Comparacion de checkpoints: evaluacion del paso 800 frente al paso 1000 para medir el equilibrio entre fidelidad al personaje y flexibilidad creativa en un flujo de trabajo interno.
- Educacion y experimentacion con LoRA: ejemplo practico de entrenamiento de character LoRA con ai-toolkit sobre un modelo de difusion moderno, util para aprender el flujo completo de entrenamiento e inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente imagenes de muestra (samples/sample_1.jpg y samples/sample_2.jpg) sin metricas cuantitativas de fidelidad, similitud facial ni calidad de generacion.

## Requisitos de hardware

- El adaptador en si ocupa 0,2 GB en safetensors; el requisito real de VRAM lo determina el modelo base Krea 2 Raw, cuyas especificaciones no estan disponibles en la informacion proporcionada.
- GPU recomendadas: no disponible para el modelo base; para adaptadores LoRA de difusion de este tamano suele ser suficiente una GPU consumer con 8-12 GB, pero no se puede confirmar sin los datos del modelo base.
- Cabe en GPU consumer: no confirmable con la informacion disponible; depende del modelo base.
- Opciones de despliegue: ComfyUI (mencionado en la model card), y cualquier runtime que cargue safetensors de difusion y soporte LoRA (por ejemplo, diffusers). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a modelos de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de personaje comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un LoRA de personaje de un videojuego, hereda los sesgos del dataset de entrenamiento del modelo base, que no se detalla.
- Riesgo de deriva facial: la propia model card advierte que otros LoRA de estilo con peso alto pueden desviar la cara del personaje; recomienda mantenerlos en <= 0,2.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma y requiere Krea 2 Raw o un fine-tune compatible; la calidad final depende del modelo base.
- Restricciones de licencia: se distribuye bajo la Krea 2 Community License Agreement, que no es una licencia open source estandar; el uso comercial esta sujeto a los terminos de dicha licencia y al aviso NOTICE.txt.
- Afiliacion: es un derivado comunitario independiente, no afiliado ni respaldado por Krea.
- Idiomas: no se documenta soporte multilingue de prompts; la model card esta redactada en ingles.
- Advertencia de propiedad intelectual: Zhongli es un personaje de Genshin Impact, propiedad de HoYoverse; el uso del personaje puede estar sujeto a derechos de terceros independientemente de la licencia del adaptador.
- Sin datos de benchmarks: no hay metricas publicadas que permitan validar la fidelidad del personaje de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Zhongli-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Coleccion de LoRA de personajes del autor: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Licencia Krea 2: https://krea.ai/krea-2-licensing
- Herramienta de entrenamiento ai-toolkit: no se proporciona enlace en la informacion disponible.
