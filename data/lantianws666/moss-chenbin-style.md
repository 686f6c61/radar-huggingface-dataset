# lantianws666/moss-chenbin-style

## Resumen

`lantianws666/moss-chenbin-style` es un LoRA de estilo para generacion de imagen texto-a-imagen, entrenado sobre el modelo base `OpenMOSS-Team/MOSS-Image-Base` (familia MOSS-Image) y distribuido en formato diffusers. Lo publica el usuario `lantianws666` bajo licencia Apache 2.0. El adaptador destila un estilo de ilustracion anime concreto: linework fino y expresivo, paleta calida-fria internalizada (luz solar dorada frente a sombras lavanda-violeta), rubor diagonal en las mejillas, iris con degradado luminoso y brillos blancos, masas de pelo limpias en forma de cinta y texturas de medias de nylon translucido de 20 denieres.

El LoRA se entrena con rango 32 y alpha 32 sobre un conjunto curado de 73 ilustraciones anime, a resolucion 1024, durante 1500 pasos con programacion coseno de learning rate (1e-4 a 1e-6), `adamw8bit`, `caption_dropout_rate` de 0.05, `flowmatch` y `uncond_skip_layers: [22]`. El repositorio ocupa 0.6 GB y acumula 1099 descargas y 1 like en el momento de la consulta.

Su relevancia practica es acotada pero clara: permite reproducir un estilo ilustrativo especifico sobre MOSS-Image sin reentrenar el modelo base, y se puede apilar con LoRAs de personaje (pesos recomendados de 0.75 para el estilo y 0.80 para el personaje) o con LoRAs regionales para escenas de dos personajes. No es un modelo de lenguaje ni un modelo multimodal de proposito general: es un adaptador de estilismo para un pipeline de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen MOSS-Image; rango 32, alpha 32 |
| Parametros totales | no disponible (tamano del repo: 0.6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); resoluciones recomendadas 1216x1712, 1024x1536 y 1024x1024 |
| Tipos de cuantizacion | pesos publicados en BF16; la model card recomienda evitar cuantizacion int8 en el codificador de texto |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`V6-1500.safetensors`), libreria `diffusers` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado sobre `OpenMOSS-Team/MOSS-Image-Base` en BF16. El pipeline emplea `Qwen3.5-9B` en BF16 como codificador de texto (la model card desaconseja explicitamente la cuantizacion int8) y `flux2-vae` para decodificacion, con decodificacion en fp32 recomendada. El muestreo usa `flowmatch` con shift 5.0 (o Euler Simple), CFG 3.0, entre 30 y 50 pasos y `uncond_skip_layers` (SLG) en `[22]`, subiendo a `[24]` en poses complejas como sentado, reclinado o piernas cruzadas.

El entrenamiento se hizo sobre un dataset curado de 73 ilustraciones anime, reducido desde un conjunto previo de 117 imagenes para homogeneizar el trazo y eliminar relleno de bajo detalle. Un detalle tecnico relevante es que se eliminaron de las leyendas de entrenamiento las etiquetas explicitas de dominante de color e iluminacion, de modo que la paleta calido-frio queda internalizada en los pesos y el adaptador generaliza a esquemas de color de personaje distintos, interiores nocturnos, vistas de espaldas y escenas con varios personajes. La model card declara una mejora de mas del 35 % en detalle de alta frecuencia en superficies, con tejido de nylon transparente, costuras de refuerzo en la puntera y sombreado diagonal en las mejillas. No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO, que no aplican a este tipo de adaptador.

## Capacidades

- Generacion de imagen texto-a-imagen en estilo ilustracion anime mediante LoRA sobre MOSS-Image.
- Transferencia de estilo: linework delicado, paleta calida-fria internalizada, rubor diagonal, iris con degradado y brillos, masas de pelo limpias.
- Renderizado de tejidos y materiales especificos: medias de nylon translucido de 20 denieres en blanco y negro, con transparencia de piel y sombras suaves.
- Apilamiento multi-LoRA: combinacion con LoRAs de personaje (0.75 de estilo + 0.80 de personaje) y con LoRA regional para composiciones de dos personajes.
- Control de composicion mediante prompt estructurado: bloques de ojos y rubor, bloques de iluminacion calido-frio y bloques de medias.
- Ajuste fino de intensidad del estilo con el peso del LoRA (rango util 0.65 a 0.85).
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: no es un modelo de lenguaje.
- Capacidades multilingues: no disponibles; los ejemplos documentados estan en ingles.

## Casos de uso

- Ilustracion editorial y portadas: el LoRA reproduce un estilo anime coherente con linework fino y paleta calida-fria, util para series de portadas con identidad visual uniforme usando 1216x1712 y CFG 3.0.
- Creacion de personajes originales: con peso 0.80 a 0.85 se obtiene el trazo mas puro del adaptador sin necesidad de LoRA de personaje, adecuado para diseno de personajes y hojas de referencia.
- Composicion de escenas con dos personajes: apilando `V6-1500 @ 0.75` con dos LoRAs de personaje a 0.75 y descripciones separadas izquierda/derecha, o con un LoRA regional, se generan escenas con dos sujetos en un mismo encuadre.
- Ilustracion de producto textil: los bloques de prompt para medias de nylon de 20 denieres permiten generar imagenes de catalogo con transparencia de piel y sombras de tejido controladas.
- Exploracion de estilo para estudios de arte: el adaptador sirve como referencia de estilismo para comparar variantes (v2 frente a v6) y calibrar pesos entre 0.65 y 0.85 segun el nivel de detalle de tejido deseado.
- Integracion en pipelines de generacion por lotes con `diffusers`: al ser un LoRA safetensors cargable en el pipeline de MOSS-Image, se puede automatizar la generacion de variaciones con prompts plantilla y parametros fijos (50 pasos, CFG 3.0, flowmatch shift 5.0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta afirmaciones cualitativas del autor (por ejemplo, una mejora declarada de mas del 35 % en detalle de alta frecuencia) y una galeria de muestras, sin metricas objetivas como FID, CLIP score o comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador pesa 0.6 GB, pero el coste real lo determina el modelo base MOSS-Image junto con el codificador de texto `Qwen3.5-9B` en BF16 y el VAE `flux2-vae` en fp32.
- GPU recomendadas: no disponibles en la informacion proporcionada; el uso de BF16 en el codificador de texto de 9B mil millones de parametros implica VRAM considerable y descarta configuraciones de gama baja.
- Cabe en GPU de consumo: no disponible; la recomendacion de evitar int8 en el codificador de texto sugiere que no se ha validado en GPUs con poca memoria.
- Opciones de despliegue: pipeline `diffusers` con el modelo base MOSS-Image; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `lantianws666/moss-chenbin-style` (V6-1500) | LoRA de estilo sobre MOSS-Image | no disponible (repo 0.6 GB) | no aplica | no disponible | Apache 2.0 | Hugging Face, 1099 descargas, 1 like |
| `OpenMOSS-Team/MOSS-Image-Base` | Modelo base texto-a-imagen | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face |
| Versiones previas del mismo LoRA (v2, v3) | LoRA de estilo | no disponible | no aplica | no disponible | Apache 2.0 | Referenciadas en la model card, sin enlace directo |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el dataset de 73 ilustraciones anime introduce un sesgo de estilo muy marcado hacia un tipo concreto de ilustracion.
- Riesgo de alucinacion: propio de los modelos de difusion; la model card advierte de artefactos concretos como sobreexposicion en escenas blancas y superficies planas en medias si se anaden modificadores de brillo fuerte.
- Limitaciones de prompt: la model card desaconseja modificadores artificiales de microhebras de pelo (`medium strands crossing`, `thin loose strands`, `dark gaps between strands`) porque degradan las masas de pelo limpias del estilo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `OpenMOSS-Team/MOSS-Image-Base` tiene su propia licencia que debe verificarse por separado antes de un despliegue comercial.
- Caveat de precision: la model card recomienda BF16 completo en el codificador de texto y evitar int8, lo que incrementa los requisitos de memoria y puede limitar el despliegue en hardware modesto.
- Caveat de apilamiento: al combinar varios LoRAs (estilo, personaje, regional) los pesos deben ajustarse de forma conjunta; valores fuera de las horquillas recomendadas (0.65 a 0.85) pueden degradar el resultado.
- Idiomas: no hay informacion sobre soporte multilingue de prompts; todos los ejemplos documentados estan en ingles.
- Madurez: el repositorio tiene 1 like y 1099 descargas, con versionado interno (V6-1500) que sugiere iteraciones frecuentes y posible inestabilidad de la API de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lantianws666/moss-chenbin-style
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios de codigo o demos.
