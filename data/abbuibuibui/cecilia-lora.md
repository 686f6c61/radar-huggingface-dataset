# abbuibuibui/Cecilia-Lora

## Resumen

Cecilia-Lora es un LoRA de personaje no oficial para Cecilia, personaje de la serie *Shiro Seijo to Kuro Bokushi*, desarrollado por el usuario abbuibuibui y publicado en Hugging Face. Se trata de un adaptador de bajo rango entrenado sobre el modelo base AutismMix Pony (una variante de SDXL orientada a estilo anime/Pony), no de un modelo completo: el repositorio contiene pesos LoRA que deben cargarse junto al checkpoint base.

El LoRA se centra en la identidad visual del personaje, con cabello verde claro y ojos verdes como captions de identidad, y se distribuye con pesos en `safetensors` compatibles con la librería `diffusers`. El repositorio ocupa 3,2 GB e incluye múltiples épocas (E1-E7), siendo la E6 la recomendada por el autor.

Su relevancia es acotada: es un recurso de nicho para generación de imágenes de personajes concretos dentro de la comunidad de modelos Pony/SDXL, con licencia CreativeML OpenRAIL-M y soporte declarado para inglés y chino. No aporta capacidades de texto, código o razonamiento, sino personalización estética de un modelo difusor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (modelo base AutismMix Pony; difusor de tipo U-Net/UNet con adaptadores de bajo rango) |
| Parametros totales | No disponible (el archivo recomendado E6 ocupa 456.493.684 bytes; no se indica el número de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de difusión de imágenes) |
| Tipos de cuantizacion | No disponible (pesos LoRA en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (carpeta `autism_pony/`) |

## Arquitectura y entrenamiento

El modelo es un LoRA de rango 64 y alpha 32 entrenado sobre AutismMix Pony, un checkpoint derivado de SDXL ajustado para estética anime. Según la model card, el entrenamiento utilizó 52 imágenes fijas con 3 repeticiones, 7 épocas y un total de 357 pasos de optimizador. Los captions están redactados en lenguaje natural en prosa, sin token de activación separado para la ropa; la identidad del personaje se describe mediante rasgos (cabello verde claro, ojos verdes).

El repositorio incluye las épocas E1 a E6 en `autism_pony/cecilia-000001.safetensors` a `cecilia-000006.safetensors`, y un archivo sin numerar `autism_pony/cecilia.safetensors` que corresponde a E7 y que el autor señala explícitamente como no recomendado. La versión recomendada es E6 a fuerza 1.0, con SHA-256 `d4c695b5fb4fd7be1506c7aadfb5bf68e2a2576562dbcae277657e73dc992391`. Las imágenes de muestra se generaron con AutismMix Confetti a 832x1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2.

## Capacidades

- Generación de imágenes de personaje (Cecilia) dentro del ecosistema SDXL/Pony.
- Control de atributos mediante prompts en lenguaje natural: ropa (túnica blanca, velo, vestido de santa, uniforme de sirvienta), pose y encuadre.
- Consistencia de identidad basada en cabello verde claro y ojos verdes.
- Soporte de prompts negativos para filtrar atributos indeseados (estilo Pony, rasgos humanos o de otros personajes).
- Compatible con la librería `diffusers`.
- No incluye capacidades de texto, visión, audio, tool calling ni agentes.

## Casos de uso

- Ilustración de fan art: cargar el LoRA E6 sobre AutismMix Pony/Confetti con el prompt de activación `cecilia, light green hair, green eyes` para generar retratos consistentes del personaje.
- Creación de variantes de vestuario: describir en el prompt prendas concretas (túnica, velo, uniforme de sirvienta) sin token de ropa dedicado.
- Generación de escenas de perfil o planos medios: usar los prompts de muestra (perfil, plano medio, exterior) como plantilla reutilizable.
- Producción de fondos de pantalla o avatares de personaje: renderizar a 832x1216 con la receta documentada (Euler a, 24 pasos, CFG 6, CLIP skip 2).
- Integración en pipelines de generación por lotes con `diffusers`: aplicar el LoRA con fuerza 1.0 para mantener la identidad en series de imágenes.
- Experimentación con fuerza y épocas: comparar E1-E6 para evaluar la fidelidad de la identidad antes de fijar una versión en producción.
- Creación de material promocional de fan project: uso en proyectos no oficiales sujetos a la licencia OpenRAIL-M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; al ser un LoRA sobre SDXL, los requisitos vienen determinados por el checkpoint base AutismMix Pony (no indicados).
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado en la model card; depende del checkpoint base SDXL.
- Opciones de despliegue: `diffusers` (librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusión).
- Latencia y throughput: no disponibles. La receta de muestra usa 24 pasos de Euler a, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cecilia-Lora (este) | LoRA de personaje | AutismMix Pony (SDXL) | creativeml-openrail-m | Hugging Face, 0 descargas, 0 likes | Época recomendada E6, rank 64/alpha 32 |
| Otros LoRA de personaje Pony | LoRA de personaje | Pony Diffusion / AutismMix | variable (a menudo OpenRAIL-M) | Comunidad Hugging Face / Civitai | No se dispone de datos concretos en la información proporcionada |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No se identifican alternativas específicas en la información suministrada |

## Limitaciones y advertencias

- Es un derivado no oficial de fan art; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Solo contiene la línea AutismMix Pony; el autor advierte que no debe cargarse en Illustrious ni en MOSS.
- El archivo sin numerar `cecilia.safetensors` (E7) no es el recomendado; usar E6 a 1.0.
- Evaluación limitada: solo 8 imágenes de muestra seleccionadas, no una matriz completa de evaluación.
- Entrenamiento con 52 imágenes y 357 pasos: riesgo de sobreajuste y de generalización pobre a poses o estilos no vistos.
- Riesgo de alucinación visual: deriva de identidad si se combina con otros LoRA o fuerzas altas.
- Licencia CreativeML OpenRAIL-M: impone restricciones de uso (uso comercial permitido con condiciones de la licencia; prohibiciones de uso dañino según sus anexos).
- Sin benchmarks ni métricas cuantitativas publicadas.
- Soporte de idiomas declarado en/zh, pero los prompts de muestra están en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/Cecilia-Lora
- README en chino (referenciado en la model card): ./README_zh.md (ruta relativa dentro del repositorio)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
