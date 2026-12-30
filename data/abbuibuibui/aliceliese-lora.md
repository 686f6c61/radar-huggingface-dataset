# abbuibuibui/AliceLiese-Lora

## Resumen

AliceLiese-Lora es un LoRA de personaje no oficial para Alicia Liese, protagonista de la serie *Our Last Crusade or the Rise of a New World*, entrenado sobre el modelo base AutismMix Pony (familia SDXL/Pony). Lo publica el usuario abbuibuibui en Hugging Face como derivado fan-made, sin descargas ni likes registrados en el momento de la consulta.

El repositorio contiene actualmente únicamente la rama AutismMix Pony, con los pesos en el subdirectorio `autism_pony/`. Segun la model card, esta previsto anadir en el futuro variantes para WAI/Illustrious en la raiz y para MOSS-Image en `moss/`, pero los archivos actuales no deben cargarse sobre Illustrious ni MOSS. El LoRA se entreno con 57 imagenes fijas, 3 repeticiones y 7 epocas, con rango 64 y alpha 32, lo que da 385 pasos de optimizador.

Su relevancia es acotada: se trata de un adaptador de bajo rango para generacion de imagenes de un personaje concreto, no de un modelo de lenguaje. Resulta util para quien necesite reproducir el personaje en flujos SDXL/Pony con receta de prompt documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo base SDXL/Pony (AutismMix Pony) |
| Parametros totales | No disponible (adaptador LoRA; rango 64, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (via diffusers); archivo recomendado de 456.494.060 bytes |

## Arquitectura y entrenamiento

Se trata de un LoRA de bajo rango (rank 64, alpha 32) aplicado sobre AutismMix Pony, un modelo de difusion de la familia SDXL con la estetica y el vocabulario de prompts de Pony. El entrenamiento se realizo con 57 imagenes fijas, 3 repeticiones por imagen y 7 epocas, totalizando 385 pasos de optimizador. Las captions estan escritas en prosa en lenguaje natural y la identidad del personaje se describe con la cadena "long blonde hair, red hair ribbons, red eyes". No hay token separado para la ropa: la vestimenta debe describirse directamente en el prompt, y en prompts con ojos cerrados se omite el color de ojos.

El repositorio incluye parcialmente los checkpoints intermedios: `alice-000001` a `alice-000006` corresponden a E1-E6, y el archivo sin numerar `autism_pony/alice.safetensors` corresponde a E7. La model card recomienda explicitamente E6 a peso 1.0 (`autism_pony/alice-000006.safetensors`, SHA-256 `0590b12571574e5992ee7cfbaaab64a2a44b1e3bbd89b36b9c265a42d1521e6b`), y senala que el archivo sin numerar no es el recomendado. Las imagenes de muestra se generaron en AutismMix Confetti con 832x1216, Euler a, 24 pasos, CFG 6 y CLIP skip 2.

## Capacidades

- Generacion de imagenes fijas del personaje Alicia Liese sobre AutismMix Pony.
- Control de identidad mediante el token de disparo `alice` junto a la descripcion de rasgos (pelo rubio largo, cintas rojas, ojos rojos).
- Control de vestimenta mediante descripcion textual, sin token de atuendo dedicado.
- Soporte de prompts negativos especificos para evitar confusion con otros personajes (otros colores de pelo u ojos, presencia de personajes masculinos, multiple girls, etc.).
- Empaquetado en formato diffusers con pesos safetensors, apto para pipelines SDXL/LoRA.
- Documentacion bilingue (ingles y chino, con `README_zh.md`).
- No dispone de capacidades de texto, razonamiento, codigo, vision, audio o tool calling: es un adaptador de difusion.

## Casos de uso

- Ilustracion fan art del personaje: aplicar E6 a peso 1.0 sobre AutismMix Pony con la receta documentada (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2) para obtener variaciones consistentes del personaje.
- Generacion de fichas de personaje para proyectos de narrativa visual: el LoRA permite producir retratos coherentes del personaje en distintos atuendos describiendolos en el prompt.
- Prototipado de key art para proyectos personales de juegos o comics: reutilizar la identidad del personaje en escenas concretas (por ejemplo, con abrigo blanco) sin reentrenar.
- Automatizacion de lotes de imagenes mediante la libreria diffusers: cargar el safetensors de E6 en un pipeline SDXL y generar variaciones por lotes con prompts parametrizados.
- Creacion de material de referencia para otros artistas: generar hojas de pose y vestuario siguiendo la receta reproducible (seed fija, mismos parametros de muestreo).
- Pruebas comparativas de adaptadores LoRA: usar los checkpoints E1-E6 y E7 como serie para estudiar el efecto del numero de epocas en la fidelidad del personaje y el sobreajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta dos imagenes de muestra seleccionadas de E6 (con abrigo blanco y sin token de atuendo), no una matriz completa de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion; depende del modelo base AutismMix Pony (familia SDXL) y de la resolucion 832x1216, no del adaptador LoRA, que pesa unos 456 MB.
- GPU recomendadas: no disponible; por la familia SDXL cabe en GPUs consumer con 8-12 GB de VRAM y en GPUs de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: previsiblemente si, siempre que la VRAM soporte el modelo base SDXL completo; el dato concreto no esta documentado.
- Opciones de despliegue: libreria diffusers (indicada en la ficha), con formatos safetensors; no se documentan opciones como llama.cpp, Ollama o vLLM, que no aplican a un modelo de difusion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AliceLiese-Lora (este) | LoRA de personaje | AutismMix Pony (SDXL) | No disponible (rank 64, alpha 32) | No aplica | creativeml-openrail-m | HF: abbuibuibui/AliceLiese-Lora |
| Alternativas de LoRA de personaje SDXL | LoRA de personaje | Diversos SDXL/Pony | No disponible | No aplica | Variable (a menudo CreativeML OpenRAIL-M) | No disponible en la informacion |
| AutismMix Pony (modelo base) | Modelo de difusion | SDXL | No disponible | No aplica | No disponible | No disponible en la informacion |

No se dispone de datos sobre modelos comparables concretos en la informacion proporcionada; la comparativa queda por tanto limitada a la categoria y no a resultados medidos.

## Limitaciones y advertencias

- Es un derivado fan-made no oficial: los derechos del personaje y de la obra original pertenecen a sus respectivos titulares.
- Los pesos actuales solo son compatibles con AutismMix Pony; la propia model card advierte de no cargarlos en Illustrious ni en MOSS.
- Solo hay 57 imagenes de entrenamiento, por lo que la generalizacion a poses, angulos y atuendos fuera de la distribucion de entrenamiento puede degradarse.
- La evaluacion publicada se reduce a dos imagenes de E6; no hay matriz de evaluacion ni metricas objetivas.
- El archivo `autism_pony/alice.safetensors` (E7) no es el recomendado; usar E6 a peso 1.0 segun la model card.
- El riesgo de alucinacion en el sentido de modelos de lenguaje no aplica; el riesgo equivalente es la deriva de identidad del personaje o la aparicion de rasgos de otros personajes, mitigable con el prompt negativo documentado.
- Restricciones de licencia: CreativeML OpenRAIL-M impone condiciones de uso (uso comercial permitido con restricciones de la OpenRAIL, incluida la prohibicion de usos daninos y la obligacion de distribuir la licencia con los pesos); conviene revisar el texto completo antes de un uso comercial.
- No hay datos de cuantizacion, latencia ni benchmarks que permitan estimar coste de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/AliceLiese-Lora
- README en chino: ./README_zh.md (referenciado en la model card; ruta relativa al repositorio)
- Carpeta de showcase: ./showcase_autism_pony/ (imagenes de muestra referenciadas en la model card)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
