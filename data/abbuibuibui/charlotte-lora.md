# abbuibuibui/Charlotte-Lora

## Resumen

Charlotte-Lora es un LoRA de personaje no oficial para Charlotte, personaje de la serie *In Another World With My Smartphone*, entrenado sobre el modelo base AutismMix Pony (una variante de SDXL orientada a estilo anime). Lo publica el usuario abbuibuibui en Hugging Face y el repositorio contiene unicamente la rama de pesos correspondiente a AutismMix Pony, bajo el directorio `autism_pony/`. El modelo resuelve un problema muy concreto de generacion de imagenes: fijar de forma consistente la identidad visual del personaje (pelo verde menta, ojos verdes, tocado blanco) en prompts de difusion.

Es relevante para creadores de contenido y desarrolladores que construyan pipelines de generacion de imagenes con personajes recurrentes, ya que los LoRA de personaje permiten mantener consistencia entre generaciones sin reentrenar el modelo base. El entrenamiento se realizo con 61 imagenes fijas (stills), 2 repeticiones, 7 epocas, rango 64 / alpha 32 y 315 pasos de optimizador. El repositorio ocupa 3,2 GB, aunque el archivo recomendado pesa unos 456 MB.

El modelo es un derivado hecho por fans y no un producto oficial; los derechos del personaje y de la obra original permanecen en manos de sus titulares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea AutismMix Pony; red de difusion latente) |
| Parametros totales | no disponible (LoRA de rango 64 / alpha 32; el archivo recomendado pesa 456.494.652 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagenes; resolucion de ejemplo 832x1216) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; precision no especificada) |
| Idiomas soportados | en, zh (prompts en ingles; README tambien en chino) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (libreria `diffusers`) |

## Arquitectura y entrenamiento

Se trata de un LoRA (Low-Rank Adaptation) de rango 64 y alpha 32 aplicado sobre un modelo base SDXL de la familia AutismMix Pony. No es un modelo autonomo: requiere cargar el checkpoint base AutismMix Pony (las imagenes de muestra se generaron con AutismMix Confetti) y aplicar el adaptador encima. El repositorio indica explicitamente que estos pesos no deben cargarse sobre Illustrious ni sobre MOSS, y que los archivos para WAI/Illustrious y MOSS se publicaran mas adelante en otras rutas.

El conjunto de entrenamiento consta de 61 imagenes fijas con 2 repeticiones, 7 epocas y 315 pasos de optimizador. Las leyendas (captions) estan redactadas en prosa en lenguaje natural, no en etiquetas separadas, y la identidad del personaje se describe como "mint green hair, green eyes, white headpiece". No hay token de vestuario independiente: la ropa se describe directamente en el prompt. Los archivos `charlotte-000001` a `charlotte-000006` corresponden a las epocas E1 a E6, y el archivo sin numerar `autism_pony/charlotte.safetensors` corresponde a E7; el autor recomienda E6 a fuerza 1.0 y advierte que E7 no es el archivo recomendado.

## Capacidades

- Generacion de imagenes de personaje con identidad consistente (pelo verde menta, ojos verdes, tocado blanco).
- Control de plano y encuadre mediante prompt (por ejemplo, plano medio, de pie, sentada).
- Descripcion de vestuario en el prompt (vestido verde, vestido de parte superior, sin token de outfit).
- Soporte de prompts negativos para excluir estilos no deseados (`source_pony`, `source_furry`, `monochrome`, `greyscale`) y atributos conflictivos (otro personaje, colores de pelo alternativos).
- Prompts cerrados con ojos cerrados deben omitir el color de ojos, segun las instrucciones del autor.
- No dispone de tool calling, capacidad de agente, razonamiento multi-paso, vision ni audio: es un adaptador de difusion.
- Receta de generacion documentada: 832x1216, sampler Euler a, 24 pasos, CFG 6, CLIP skip 2.

## Casos de uso

- Ilustracion de fan art con consistencia de personaje: aplicar el LoRA sobre AutismMix Pony con el prompt de activacion (`charlotte, mint green hair, green eyes, white headpiece`) permite obtener variaciones del personaje manteniendo su diseno entre generaciones, algo que un prompt sin adaptador no garantiza.
- Generacion de paneles para comics o novelas ligeras: el LoRA permite fijar la apariencia del personaje en multiples planos (plano medio, de pie, sentada) y escenas interiores, reduciendo la deriva de diseno entre vinetas.
- Creacion de avatares y material promocional para comunidades de fans: con prompts de plano medio y control de vestuario se pueden producir retratos coherentes reutilizando la misma receta documentada (Euler a, 24 pasos, CFG 6, CLIP skip 2).
- Prototipado de pipelines de difusion con LoRA en `diffusers`: el repositorio incluye pesos en safetensors y etiquetas de libreria, lo que facilita integrarlo en scripts de Python que carguen el adaptador sobre el base y comparen epocas E1-E7.
- Evaluacion comparativa de checkpoints de LoRA: al publicar varias epocas con la misma receta, sirve como caso de estudio para medir sobreajuste y fidelidad de identidad entre epocas.
- Generacion condicionada por vestuario: al no existir token de outfit, se puede controlar la variacion de ropa mediante descripcion textual, util para generar hojas de personaje con distintos conjuntos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta una muestra seleccionada de 4 imagenes de la epoca E6, y advierte de que no constituye una matriz de evaluacion completa.

## Requisitos de hardware

- El adaptador recomendado (E6) pesa 456.494.652 bytes; el repositorio completo ocupa 3,2 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; al ejecutarse sobre un base SDXL, requiere la VRAM propia de SDXL (del orden de 8 GB o mas en consumer GPU, aunque el dato exacto no figura en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion; por el modelo base SDXL, se encuadran GPU consumer de gama alta tipo RTX 4090 y aceleradores de datacenter (A100, H100) para lotes mayores.
- Cabe en consumer GPU: si, siempre que se pueda cargar el checkpoint base SDXL; el autor no detalla modelos concretos.
- Opciones de despliegue: libreria `diffusers` (la documentada); no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponibles. La receta de ejemplo indica 24 pasos, CFG 6, CLIP skip 2 y resolucion 832x1216, que son los parametros de inferencia documentados.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Charlotte-Lora (abbuibuibui) | LoRA de personaje | AutismMix Pony (SDXL) | 832x1216 en ejemplos | creativeml-openrail-m | Hugging Face, rama `autism_pony/` unicamente |
| AutismMix Pony / AutismMix Confetti | Checkpoint base SDXL | SDXL | no disponible | no disponible en la informacion | Checkpoint base requerido para usar el LoRA |
| Otros LoRA de personaje para SDXL | LoRA de personaje | SDXL / Pony | no disponible | variable (a menudo creativeml-openrail-m) | no disponible como comparativa concreta |

No se dispone de datos de rendimiento ni de parametros de los modelos alternativos en la informacion proporcionada; la comparativa se limita al tipo, base y licencia.

## Limitaciones y advertencias

- Es un derivado hecho por fans: los derechos del personaje y de la obra original pertenecen a sus titulares; no es un producto oficial.
- Los pesos solo son compatibles con la linea AutismMix Pony; el autor advierte de no cargarlos sobre Illustrious ni sobre MOSS.
- El archivo `autism_pony/charlotte.safetensors` es E7 y no es el recomendado; el uso previsto es E6 (`charlotte-000006.safetensors`, SHA-256 `23ae806882cea1d12753bcdac9f37ed65a0e1fdc62d1823e78e6dffe8f840ecf`) a fuerza 1.0.
- Las captions son prosa en lenguaje natural, sin token de vestuario: la ropa debe describirse en el prompt.
- En prompts con ojos cerrados hay que omitir el color de ojos.
- La muestra de 4 imagenes no es una evaluacion completa; no hay datos de sesgos, tasas de alucinacion ni evaluaciones cuantitativas.
- El repositorio esta incompleto respecto a lo anunciado: los archivos WAI/Illustrious y MOSS-Image aun no estan publicados.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (uso comercial permitido con condiciones y prohibiciones de uso danino); conviene revisar sus terminos antes de produccion.
- No hay informacion sobre precision de los pesos, VRAM exacta ni latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/Charlotte-Lora
- README en chino (referenciado en la model card): ./README_zh.md
- Directorio de pesos recomendado: `autism_pony/charlotte-000006.safetensors`
- Directorio de imagenes de muestra: `showcase_autism_pony/`
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
