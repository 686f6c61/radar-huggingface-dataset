# abbuibuibui/KaoriShirasaki-Lora

## Resumen

KaoriShirasaki-Lora es un LoRA de personaje no oficial para Kaori Shirasaki, personaje de la serie *Arifureta: From Commonplace to World's Strongest*. Lo publica el usuario abbuibuibui en Hugging Face y está entrenado sobre el modelo base AutismMix Pony, una variante de SDXL orientada a ilustración de estilo anime. El repositorio contiene únicamente la línea AutismMix Pony (los pesos están en la carpeta `autism_pony/`), con la advertencia explícita de no cargarlos sobre Illustrious ni MOSS.

El LoRA fija la apariencia verificada del personaje: pelo largo negro, ojos marrones, sombrero blanco de sacerdotisa, collar con cruz dorada y gema verde en el pecho. Se entrenó con 64 imágenes fijas, 2 repeticiones, 7 épocas, rango 64 / alpha 32 y unos 224 pasos de optimizador. El archivo recomendado es la época E6 (`autism_pony/kaori_shirasaki-000006.safetensors`), de 456.527.692 bytes; el archivo sin numerar del directorio es la época E7 y no se recomienda.

Es relevante para quien genere ilustraciones de personajes concretos con SDXL/Pony: permite reproducir un personaje concreto con un trigger token (`kaori_shirasaki`) y un prompt de receta cerrado, en lugar de depender de descripciones textuales ambiguas. No es un modelo de lenguaje ni un modelo multimodal de texto: es un adaptador de difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (línea AutismMix Pony); red de difusión latente |
| Parametros totales | no disponible (LoRA de rango 64 / alpha 32; el archivo E6 pesa 456.527.692 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el prompt de texto es la entrada) |
| Tipos de cuantizacion | no disponible (pesos LoRA en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (librería diffusers) |
| Tamano del repo | 3,2 GB |
| Trigger token | `kaori_shirasaki` |
| Modelo base | AutismMix Pony (imágenes de muestra renderizadas en AutismMix Confetti) |

## Arquitectura y entrenamiento

Se trata de un LoRA de adaptación de bajo rango aplicado sobre un modelo de difusión SDXL (AutismMix Pony). El entrenamiento usó 64 imágenes fijas de Kaori Shirasaki, con 2 repeticiones por imagen, 7 épocas y unos 224 pasos de optimizador, con rango 64 y alpha 32. Las épocas E1 a E6 están numeradas (`kaori_shirasaki-000001` a `kaori_shirasaki-000006`) y el archivo sin numerar `autism_pony/kaori_shirasaki.safetensors` corresponde a E7, que el autor marca como no recomendado.

Las leyendas de entrenamiento son prosa en lenguaje natural y describen la ropa en el prompt: no existe un token separado para el atuendo. Cuando el prompt pide ojos cerrados, se omite el color de ojos. El autor indica que el repositorio solo contiene la línea AutismMix Pony y que los archivos de WAI/Illustrious se añadirán más adelante en la raíz y los de MOSS-Image en `moss/`; los pesos actuales no deben cargarse sobre Illustrious ni MOSS. No se documentan datos sobre el dataset de imágenes, el proceso de captura ni si hubo curación o filtrado adicional.

## Capacidades

- Generación de imágenes de estilo anime con SDXL mediante LoRA: reproduce la apariencia de Kaori Shirasaki (pelo largo negro, ojos marrones, sombrero blanco de sacerdotisa, collar con cruz dorada, gema verde en el pecho).
- Control de encuadre y escena por prompt: el autor muestra planos medios, perfiles, capa morada y expresión preocupada en las imágenes de muestra.
- Prompt negativo recomendado para evitar rasgos de otros personajes (pelo blanco corto, parche negro, pelo rubio, ojos rojos, pelo azul claro, orejas de conejo, ojos dorados, cuernos de dragón, ojos verdes, orejas de aleta).
- Soporte multilingüe limitado a inglés y chino según los metadatos; la receta de prompt publicada está en inglés.
- No dispone de tool calling, razonamiento multi-paso ni modo de pensamiento: no es un modelo de lenguaje.
- No hay capacidades de visión, audio ni generación de vídeo documentadas.

## Casos de uso

- Ilustración de fan art de personaje concreto: cargar el LoRA sobre AutismMix Pony y usar el trigger `kaori_shirasaki` con la receta publicada (por ejemplo, `score_9, score_8_up, score_7_up, source_anime, 1girl, solo, kaori_shirasaki, long black hair, brown eyes, white priest hat, medium shot, priest outfit, green chest gem, looking at viewer, indoor`) para obtener una representación consistente del personaje sin describir cada rasgo.
- Generación de variaciones de atuendo y pose: como las leyendas describen la ropa en prosa y no hay token de atuendo, se puede cambiar el prompt (capa morada, expresión preocupada, perfil) manteniendo la identidad del personaje.
- Creación de material para proyectos de fans: banners, avatares o portadas para ficción y comunidades, con la salvedad de que es una obra derivada no oficial y los derechos del personaje pertenecen a sus titulares.
- Pruebas de integración de LoRA en pipelines de diffusers: el repositorio está etiquetado con `library_name: diffusers`, por lo que sirve para validar la carga de adaptadores safetensors en flujos de generación con SDXL.
- Comparación de épocas de entrenamiento: al incluir E1 a E7 en el mismo repositorio, permite evaluar el sobreajuste y elegir la época con mejor equilibrio entre identidad y flexibilidad (el autor recomienda E6 a peso 1.0).
- Generación por lotes con receta fija: los ajustes documentados (832×1216, Euler a, 24 pasos, CFG 6, CLIP skip 2) permiten reproducir resultados de forma determinista en un pipeline automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta cuatro imágenes de muestra seleccionadas de E6 (sacerdotisa de medio cuerpo, perfil con árboles, capa morada y expresión preocupada), renderizadas a 832×1216 con Euler a, 24 pasos, CFG 6 y CLIP skip 2, y señala explícitamente que no constituyen una matriz de evaluación completa.

## Requisitos de hardware

- El LoRA en sí pesa 456.527.692 bytes (unos 435 MiB) en el archivo E6; el repositorio completo ocupa 3,2 GB.
- La VRAM real la determina el modelo base SDXL/Pony, no el adaptador: se necesita una GPU con memoria suficiente para SDXL en la precisión elegida (no se publican cifras concretas en la información disponible).
- GPU recomendadas: no disponible en la documentación; por categoría de modelo (SDXL), cabría esperar GPUs de gama alta de consumo y profesionales, pero el autor no especifica modelos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: diffusers (librería declarada en el repositorio); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre LoRA comparables de este mismo personaje ni de métricas para comparar con alternativas de la misma categoría. Como referencia estructural, la comparación natural sería con otros LoRA de personaje entrenados sobre AutismMix Pony, pero no se han proporcionado datos de esos modelos.

| Modelo | Base | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KaoriShirasaki-Lora (abbuibuibui) | AutismMix Pony (SDXL) | LoRA rango 64 / alpha 32 | no aplica | creativeml-openrail-m | Hugging Face |
| Alternativas de personaje sobre Pony | no disponible | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Es una obra derivada hecha por fans, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Los pesos actuales solo son válidos para la línea AutismMix Pony; el autor advierte de que no deben cargarse sobre Illustrious ni MOSS.
- El archivo sin numerar `autism_pony/kaori_shirasaki.safetensors` corresponde a E7 y no es el recomendado; usar E6 a peso 1.0.
- Solo se han publicado cuatro imágenes de muestra de E6, no una evaluación exhaustiva; el comportamiento fuera de esas condiciones no está verificado.
- No hay token de atuendo: la ropa debe describirse en el prompt, lo que puede introducir variabilidad no deseada.
- El prompt negativo recomendado incluye rasgos de otros personajes; reutilizarlo fuera de este caso puede sesgar los resultados.
- Riesgo de alucinación visual y artefactos propio de los modelos de difusión: no hay datos de evaluación sobre anatomía, manos o coherencia en escenas complejas.
- Idiomas soportados limitados a inglés y chino; no hay garantía de interpretación de prompts en castellano.
- Licencia `creativeml-openrail-m`: conviene revisar sus condiciones antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/KaoriShirasaki-Lora
- README en chino (referenciado en la model card): ./README_zh.md dentro del repositorio
- Carpeta de pesos recomendada: `autism_pony/kaori_shirasaki-000006.safetensors` (SHA-256: `15d0d61c180c606ff01f8bef68d058c529dc592eeb80792e8dc09c3e010fcf8b`)
- Imágenes de muestra: `showcase_autism_pony/` (04_upper_priest.png, 06_profile_trees.png, 10_purple_cape.png, 14_concerned.png)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
