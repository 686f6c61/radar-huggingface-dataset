# abbuibuibui/AmagamiYae-Lora

## Resumen

AmagamiYae-Lora es un LoRA de personaje no oficial para modelos de difusion de imagenes basados en SDXL, concretamente entrenado sobre la linea AutismMix Pony. Lo publica el usuario abbuibuibui en Hugging Face y representa al personaje Amagami Yae de la obra *Tying the Knot with an Amagami Sister*. Su proposito es reproducir de forma consistente las caracteristicas visuales del personaje (pelo negro largo, mechon lateral atado con cordon y ojos verdes) en generaciones de texto a imagen.

El repositorio contiene exclusivamente pesos de la linea AutismMix Pony bajo el directorio `autism_pony/`, con siete checkpoints de epoca (E1-E7). El autor recomienda el checkpoint E6 a intensidad 1.0 (`autism_pony/yae_amagami-000006.safetensors`, 456.548.196 bytes). El LoRA se entreno con 67 imagenes fijas, 2 repeticiones, 7 epocas y rango 64 / alpha 32.

Es relevante para desarrolladores e investigadores que trabajen con personalizacion de personajes en pipelines de difusion SDXL/Pony, ya que ilustra un flujo de entrenamiento pequeno y reproducible con recetas de prompting concretas y avisos explicitos de compatibilidad entre lineas de modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion SDXL (linea AutismMix Pony) |
| Parametros totales | No disponible (LoRA de rango 64 / alpha 32; tamano del checkpoint E6: 456.548.196 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (compatible con diffusers) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 y alpha 32 entrenado sobre la linea AutismMix Pony, una variante de SDXL orientada a ilustracion anime. El entrenamiento utilizo 67 imagenes fijas con 2 repeticiones por imagen, 7 epocas y un total de 343 pasos de optimizador. Las leyendas (captions) se redactaron en prosa en lenguaje natural, sin token de activacion separado para la ropa; la identidad se ancla mediante la descripcion "long black hair, cord-tied sidelock, green eyes" y el token de disparo `yae_amagami`.

El repositorio incluye checkpoints por epoca de `yae_amagami-000001` a `yae_amagami-000006`, correspondientes a E1-E6, mas un archivo sin numerar `autism_pony/yae_amagami.safetensors` que equivale a E7 y que el autor no recomienda. La receta de generacion de las imagenes de muestra emplea 832x1216, muestreador Euler a, 24 pasos, CFG 6 y CLIP skip 2 sobre AutismMix Confetti.

## Capacidades

- Generacion de imagenes de personaje consistente (Amagami Yae) en modelos SDXL de la linea Pony.
- Activacion por token de disparo `yae_amagami` combinado con etiquetas de calidad Pony (`score_9, score_8_up, score_7_up, source_anime`).
- Descripcion de vestuario mediante prompt en lenguaje natural (por ejemplo, kosode blanco y hakama rojo de miko, camisa verde, sombrero de paja).
- Compatibilidad con prompts negativos especificos para evitar confusion con otros personajes (ojos marrones, pelo rojo, kimono rosa, etc.).
- Soporte multilingue limitado a documentacion en ingles y chino (README y README_zh).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de vision o audio, al no ser un modelo de lenguaje.

## Casos de uso

- Generacion de ilustraciones de fan art del personaje: usar el token `yae_amagami` con la receta recomendada (E6 a 1.0, 832x1216, Euler a, 24 pasos, CFG 6) para obtener imagenes consistentes del personaje en distintos escenarios.
- Creacion de hojas de personaje (character sheets): variar el prompt de vestuario (miko, camisa verde, sombrero de paja) manteniendo la identidad anclada por el LoRA para producir un conjunto coherente de vistas.
- Prototipado de pipelines de difusion personalizados: integrar el archivo safetensors en diffusers como adaptador LoRA sobre un modelo base AutismMix Pony para validar flujos de carga y mezcla de adaptadores.
- Investigacion sobre personalizacion con pocos datos: el repositorio documenta un entrenamiento con solo 67 imagenes y 343 pasos, util como referencia reproducible para estudiar el efecto del rango, las epocas y las leyendas en prosa.
- Evaluacion de compatibilidad entre lineas de modelos: el autor advierte explicitamente de que estos pesos no deben cargarse en Illustrious ni MOSS, lo que sirve como caso de estudio sobre gestion de linajes de checkpoints.
- Generacion de material visual para proyectos derivados no comerciales o bajo los terminos de CreativeML OpenRAIL-M, respetando los derechos del personaje y de la obra original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; depende del modelo base SDXL sobre el que se aplique el LoRA (el adaptador E6 ocupa unos 456 MB en disco).
- GPU recomendadas: no disponible en la informacion proporcionada; al tratarse de SDXL, se requiere una GPU con memoria suficiente para el modelo base, cuyo detalle no consta en la ficha.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: diffusers (libreria declarada en el repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusion.
- Latencia y throughput: no disponible. La receta de muestra usa 24 pasos con Euler a, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento frente a otras LoRA de personaje.

## Limitaciones y advertencias

- Los pesos incluidos pertenecen solo a la linea AutismMix Pony; el autor advierte de que no deben cargarse en Illustrious ni en MOSS.
- El archivo sin numerar `autism_pony/yae_amagami.safetensors` equivale a E7 y no es el recomendado; el autor indica usar E6 a intensidad 1.0.
- Las imagenes de muestra son una seleccion de E6 y no una matriz de evaluacion completa, por lo que no constituyen una validacion exhaustiva.
- Riesgo de confusion con otros personajes si no se aplica el prompt negativo recomendado.
- Las leyendas estan en prosa y no existe token de activacion separado para la ropa; los prompts de vestuario deben describirse explicitamente.
- Los prompts con ojos cerrados deben omitir el color de ojos.
- Es un derivado hecho por fans, no un producto oficial; los derechos del personaje y de la obra pertenecen a sus titulares.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (incluidas clausulas de uso aceptable) que deben revisarse antes de un despliegue comercial.
- Sesgos conocidos y tasas de alucinacion: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/AmagamiYae-Lora
- README en chino: ./README_zh.md (referenciado en la model card del repositorio)
- Directorio de pesos recomendado: `autism_pony/yae_amagami-000006.safetensors` (E6)
- Directorio de imagenes de muestra: `showcase_autism_pony/`
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
