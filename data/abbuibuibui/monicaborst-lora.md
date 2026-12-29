# abbuibuibui/MonicaBorst-Lora

## Resumen

MonicaBorst-Lora es un LoRA de personaje para modelos de difusion SDXL de la linea Pony, desarrollado por el usuario abbuibuibui y publicado en Hugging Face. Reproduce a Monica Borst, personaje de la obra *Hazure Skill: Kinomi Master*, y esta entrenado sobre AutismMix Pony, con imagenes de muestra renderizadas sobre AutismMix Confetti.

El problema que resuelve es la generacion consistente de un personaje concreto (identidad visual fija: pelo rojo corto, dos moños y ojos rosa-rojo) sobre checkpoints Pony, algo que los modelos base no garantizan sin un adaptador especifico. Es relevante ahora como ejemplo de adaptador comunitario de bajo coste de entrenamiento (61 imagenes, 7 epocas, 308 pasos de optimizador, rango 64 / alpha 32) y como caso de gestion de versiones de pesos dentro de un mismo repositorio.

El repositorio ocupa 3,2 GB y en esta fecha solo contiene la variante AutismMix Pony en el subdirectorio `autism_pony/`; el autor indica que los archivos para WAI/Illustrious se publicaran en la raiz y los de MOSS-Image en `moss/`. No hay datos de descargas, likes ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea Pony / AutismMix Pony) |
| Parametros totales | no disponible (adaptador LoRA con rango 64 y alpha 32; el archivo recomendado E6 pesa 456.526.540 bytes) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible (pesos en precision original del adaptador; el LoRA puede combinarse o aplicarse sobre checkpoints FP16/BF16) |
| Idiomas soportados | en, zh (etiquetas del repositorio) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (archivos en `autism_pony/`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (Low-Rank Adaptation) de rango 64 y alpha 32 acoplado a la arquitectura del checkpoint base AutismMix Pony, derivado de SDXL. El entrenamiento se realizo con 61 imagenes fijas, 2 repeticiones por imagen, 7 epocas y un total de 308 pasos de optimizador. Las leyendas (captions) son prosa en lenguaje natural que describe la ropa y los atributos; no existe un token de vestuario separado, y la identidad se ancla a la cadena "monica_borst" mas la descripcion fisica "short red hair, twin buns, pink-red eyes".

El autor versiona los puntos de control de E1 a E6 como `monica_borst-000001` a `monica_borst-000006`, y el archivo sin numerar `monica_borst.safetensors` corresponde a E7. La version recomendada es E6 a fuerza 1.0, con SHA-256 `f115b6786225488e2cd2ba4038fc57a448e61503168c6feafa8a1ff0a18f60b5`. La receta de muestra usa 832x1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2. No se indica uso de RLHF, DPO ni tecnicas de refinamiento adicionales.

## Capacidades

- Generacion de imagenes de personaje con identidad consistente (pelo rojo corto, dos moños, ojos rosa-rojo) sobre checkpoints Pony/AutismMix.
- Control de vestuario mediante descripcion textual en el prompt, sin token de ropa dedicado.
- Tecnica de prompt con prefijos de calidad Pony (`score_9, score_8_up, score_7_up, source_anime`) y prompt negativo especifico que excluye rasgos de otros personajes.
- Composable con otros LoRA y con el checkpoint base al aplicar fuerza configurable (valor recomendado 1.0).
- Soporte de prompts en ingles; la card incluye una version en chino de la documentacion (README_zh.md).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un adaptador de difusion para imagenes.

## Casos de uso

- Ilustracion de fan art del personaje: aplicar el LoRA E6 a fuerza 1.0 sobre AutismMix Convetti con prompts en prosa para obtener retratos y planos medios reproducibles.
- Creacion de hojas de personaje para proyectos derivados: generar multiples vistas (plano medio, primer plano con gafas, variantes sin prenda definida) manteniendo rasgos fijos.
- Consistencia en narrativa visual: usar la misma semilla, receta (832x1216, Euler a, 24 pasos, CFG 6) y prompt base para mantener la identidad entre capitulos o escenas.
- Pruebas de pipelines de difusion con LoRA: servir como caso de prueba para validar carga de adaptadores de rango 64 sobre checkpoints SDXL en Diffusers.
- Investigacion sobre sobreajuste y seleccion de checkpoint: la serie E1-E7 permite estudiar el efecto del numero de epocas y pasos con solo 61 imagenes y 7 epocas.
- Generacion de material promocional no oficial de la obra: renders de escenas con el personaje para comunidades de fans, respetando la licencia y los derechos del titular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un LoRA sobre SDXL, el requisito viene determinado por el checkpoint base (tipicamente 8-12 GB en FP16 para generacion a 832x1216, segun el backend).
- GPU recomendadas: no indicadas por el autor; cualquier GPU con capacidad para SDXL (por ejemplo, RTX 3090/4090, A100, H100) es adecuada.
- Cabe en GPU de consumo: si, en el rango de 8-12 GB de VRAM segun backend y precision, aunque el dato no esta confirmado en la documentacion.
- Opciones de despliegue: Diffusers (libreria declarada en el repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles. La receta de muestra emplea 24 pasos con Euler a, CFG 6 y resolucion 832x1216.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MonicaBorst-Lora (este) | LoRA SDXL Pony | no disponible (rango 64, alpha 32) | no aplica | sin benchmarks | creativeml-openrail-m | Hugging Face, solo linea AutismMix Pony |
| AutismMix Pony (checkpoint base) | SDXL | no disponible en esta informacion | no aplica | sin benchmarks | no disponible | referenciado como base por el autor |
| AutismMix Confetti (checkpoint de showcase) | SDXL | no disponible en esta informacion | no aplica | sin benchmarks | no disponible | usado para las imagenes de muestra |
| LoRA de personaje Pony generico | LoRA SDXL | no disponible | no aplica | sin benchmarks | variable | no disponible |

## Limitaciones y advertencias

- Los pesos publicados solo son compatibles con la linea AutismMix Pony; el autor advierte explicitamente de no cargarlos en Illustrious ni en MOSS.
- El archivo sin numerar `monica_borst.safetensors` es E7 y no es el recomendado; usar E6 a fuerza 1.0.
- Es un derivado hecho por fans, no un producto oficial; los derechos del personaje y de la obra pertenecen a sus titulares.
- La evaluacion publicada se limita a 3 imagenes seleccionadas de E6, no a una matriz completa de evaluacion; el rendimiento fuera de esos prompts no esta verificado.
- El entrenamiento con 61 imagenes y 7 epocas puede producir sobreajuste en poses o composiciones concretas.
- Riesgo de mezcla de rasgos de otros personajes si se omiten los terminos negativos recomendados (por ejemplo, "lavender bob", "green eyes", "lime green hair").
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (clausulas de uso aceptable); conviene revisar su texto antes de un uso comercial.
- Los prompts de ojos cerrados deben omitir el color de ojos para evitar conflictos en la generacion.
- No hay datos de descargas ni de validacion por terceros en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/MonicaBorst-Lora
- Documentacion en chino: ./README_zh.md (referenciada en la model card)
- Carpeta de pesos: `autism_pony/`
- Imagenes de muestra: `showcase_autism_pony/` (05_standing_jacket.png, 10_goggles_close.png, 15_no_outfit_token.png)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
