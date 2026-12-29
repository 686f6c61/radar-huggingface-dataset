# abbuibuibui/Mai-Lora

## Resumen

Mai-Lora es un LoRA de personaje no oficial para Mai, personaje de la serie *BOFURI: I Don't Want to Get Hurt, so I'll Max Out My Defense*, entrenado sobre el modelo base AutismMix Pony (una variante de SDXL orientada a ilustración anime). Lo publica el usuario abbuibuibui en Hugging Face y su función es fijar la identidad visual del personaje (pelo largo negro, adornos de mariposa verdes, ojos verdes) dentro de un pipeline de generación de imagen con Stable Diffusion XL / Pony.

El artefacto principal es un archivo LoRA de aproximadamente 435 MiB (`mai-000006.safetensors`, versión E6, recomendada por el autor) que se carga con `diffusers` junto al modelo base. El repositorio ocupa 3,2 GB y alberga también checkpoints intermedios de entrenamiento (E1-E7) y una colección de imágenes de muestra. Es relevante para quien trabaje en generación de personajes consistentes con SDXL y busque un adaptador liviano y reutilizable en lugar de un modelo completo.

La ficha describe un adaptador de difusión, no un modelo de lenguaje: no hay contexto en tokens, ventana de idiomas ni razonamiento. Los apartados de capacidades, benchmarks y requisitos se adaptan a ese tipo de artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL, linaje AutismMix Pony |
| Parametros totales | No disponible (el archivo E6 pesa 456.492.804 bytes; rango 64, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh (prompts y documentacion) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (compatible con diffusers) |

Datos adicionales del repositorio: tamano total del repo de 3,2 GB; archivo recomendado `autism_pony/mai-000006.safetensors` (SHA-256 `473cb00885b6b66ae81d012d036ff9c452f0002e5a4ffad05f50b499f1bb2bc7`); libreria declarada `diffusers`; pipeline no disponible en la metadata de Hugging Face.

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 64 y alpha 32 que se inyecta en las capas de atencion del modelo base AutismMix Pony (familia SDXL). El repositorio contiene siete checkpoints (E1 a E6 numerados como `mai-000001` a `mai-000006` y un `mai.safetensors` sin numerar que corresponde a E7); el autor recomienda E6 con fuerza 1.0 y advierte que E7 no es el archivo recomendado. Los pesos actuales son exclusivamente del linaje AutismMix Pony: el propio autor indica que no deben cargarse sobre Illustrious ni MOSS, y que los archivos para WAI/Illustrious y MOSS-Image se publicaran mas adelante en el directorio raiz y en `moss/` respectivamente.

El entrenamiento se realizo con 55 imagenes fijas, 3 repeticiones por imagen, 7 epocas y un total de 357 pasos de optimizador. Las leyendas (captions) estan escritas en prosa en lenguaje natural, no en formato de etiquetas; la identidad se ancla con la descripcion "long black hair, green butterfly hair ornaments, green eyes". No hay un token de activacion separado para el atuendo: la ropa debe describirse en el prompt. Las imagenes de muestra se renderizaron sobre AutismMix Confetti con resolucion 832x1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2. El autor aclara que esas cuatro imagenes son una seleccion de muestra, no una matriz de evaluacion completa.

## Capacidades

- Generacion de imagenes de un personaje concreto (Mai de BOFURI) condicionada por el prompt, con consistencia de rasgos faciales y del pelo.
- Inyeccion de identidad mediante el token `mai` combinado con la descripcion canonica: pelo largo negro, adornos de mariposa verdes y ojos verdes.
- Control fino de estilo mediante los prefijos de calidad tipicos de Pony: `score_9, score_8_up, score_7_up, source_anime`.
- Soporte de prompt negativo para excluir rasgos no deseados (por ejemplo, `pink butterfly hair ornaments`, `long white hair`, `purple eyes`).
- Modificacion de escena y vestuario a traves del prompt en lenguaje natural (close-up, vestido negro, interiores, bosque, escena nocturna).
- Prompts en ingles y en chino segun la documentacion bilingue del repositorio.
- No dispone de tool calling, razonamiento multi-paso, agentes ni capacidades de vision, audio o texto: es un adaptador de difusion.

## Casos de uso

- Generacion de ilustraciones de personaje consistentes: cargando el LoRA sobre AutismMix Pony con fuerza 1.0 y el prompt recomendado, se obtiene una representation estable de Mai en nuevas poses y escenas sin reentrenar.
- Creacion de fondos de pantalla y fan art a 832x1216: la receta del autor (Euler a, 24 pasos, CFG 6, CLIP skip 2) produce salidas listas para publicar en redes o galerias.
- Prototipado de variantes de vestuario: al no existir token de atuendo, basta describir la ropa en el prompt para cambiar el look manteniendo la identidad facial.
- Produccion de hojas de personaje para proyectos derivados: combinando prompts de close-up y plano medio se obtienen referencias coherentes para animacion o modelado.
- Integracion en pipelines de generacion por lotes con `diffusers`: el archivo safetensors de ~435 MiB se carga como adaptador sobre el modelo base en un script de Python, lo que permite generar cientos de imagenes sin duplicar el modelo completo.
- Experimentacion con fuerza de adaptador: los checkpoints E1-E6 permiten comparar niveles de sobreentrenamiento y elegir el punto de equilibrio entre fidelidad al personaje y flexibilidad creativa.
- Fine-tuning posterior sobre otros estilos anime: al ser un LoRA ligero, sirve como base para adaptar la identidad a otros modelos de la misma familia siempre que se respete la advertencia de no cargarlo sobre Illustrious o MOSS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta cuatro imagenes de muestra renderizadas con E6 a fuerza 1.0 sobre AutismMix Confetti (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2) y aclara explicitamente que no constituyen una evaluacion completa.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion. El LoRA pesa ~435 MiB, pero la inferencia depende del modelo base SDXL, que tipicamente requiere entre 8 y 12 GB de VRAM en precision completa y menos con cuantizacion u offloading.
- GPU recomendadas: no disponible en la informacion proporcionada; al ser un adaptador SDXL, se beneficia de GPUs con al menos 8-12 GB de VRAM.
- Cabe en GPU de consumo: no disponible de forma explicita; depende del modelo base AutismMix Pony, no del LoRA.
- Opciones de despliegue: `diffusers` (libreria declarada en el repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un adaptador de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mai-Lora (abbuibuibui) | LoRA de personaje | AutismMix Pony (SDXL) | No aplica | creativeml-openrail-m | Hugging Face, repo de 3,2 GB, 17 likes |
| AutismMix Pony / AutismMix Confetti | Checkpoint SDXL completo | SDXL | No aplica | No disponible en esta ficha | Modelo base referenciado por el autor |
| WAI / Illustrious | Familia SDXL alternativa | SDXL | No aplica | No disponible en esta ficha | El autor anuncia versiones futuras de este LoRA, aun no publicadas |
| MOSS-Image | Familia alternativa | No disponible | No aplica | No disponible en esta ficha | El autor anuncia versiones futuras en `moss/`, aun no publicadas |

No se dispone de datos comparativos de rendimiento ni de parametros entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un derivado hecho por fans, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Los pesos actuales solo funcionan sobre AutismMix Pony: el autor advierte explicitamente de no cargarlos sobre Illustrious ni sobre MOSS.
- El archivo sin numerar `autism_pony/mai.safetensors` corresponde a E7 y no es el recomendado; hay que usar `mai-000006.safetensors` (E6) a fuerza 1.0.
- La evaluacion se limita a cuatro imagenes de muestra; no hay matriz de evaluacion ni metricas objetivas, por lo que el comportamiento en otras poses, expresiones o estilos es incierto.
- No hay token de atuendo: si no se describe la ropa en el prompt, el modelo puede arrastrar el vestuario de las imagenes de entrenamiento.
- Las leyendas son prosa en lenguaje natural, no etiquetas; prompts con sintaxis de etiquetas pueden degradar el resultado.
- El prompt negativo listado por el autor incluye rasgos concretos a excluir (adornos de mariposa rosas, pelo largo blanco, ojos morados, pelo largo azul claro, pelo marron, ojos grises, pelo negro corto); omitirlo puede reducir la fidelidad.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (categorias prohibidas y obligacion de propagar la licencia a derivados); revisar antes de uso comercial.
- Riesgo de sesgos y alucinacion visual no disponible en la informacion proporcionada; no hay datos sobre comportamiento con personajes no anime ni con estilos fotograficos.
- El repositorio ocupa 3,2 GB por incluir checkpoints intermedios e imagenes de muestra; para produccion basta descargar el archivo E6 y el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abbuibuibui/Mai-Lora
- Documentacion en chino: ./README_zh.md (relativa al repositorio)
- Archivo recomendado E6: `autism_pony/mai-000006.safetensors` (dentro del repositorio)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
