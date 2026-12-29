# abbuibuibui/Yui-Lora

## Resumen
Yui-Lora es un LoRA de personaje no oficial para Yui, personaje de la serie BOFURI: I Don't Want to Get Hurt, so I'll Max Out My Defense, entrenado sobre la base AutismMix Pony (una derivada de SDXL orientada a estética anime). Lo publica el usuario abbuibuibui en Hugging Face dentro del repositorio abbuibuibui/Yui-Lora, que actualmente contiene solo la línea de pesos AutismMix Pony en la carpeta autism_pony/. Se trata de un adaptador de bajo rango (rank 64, alpha 32) que permite invocar al personaje en generación de imagen mediante una etiqueta de activación y una descripción textual de sus atributos canónicos.

El modelo resuelve un problema muy concreto: la generación consistente de fan-art del personaje dentro de flujos de difusión basados en SDXL/Pony, sin necesidad de reentrenar un modelo completo. Su relevancia es limitada pero práctica para la comunidad de creadores que trabaja con la familia Pony y busca un adaptador ligero (el archivo recomendado pesa unos 456 MB) frente al repositorio completo de 3,2 GB.

No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de difusión para imágenes. La ficha se centra, por tanto, en sus especificaciones de difusión, receta de inferencia y limitaciones de compatibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea AutismMix Pony) |
| Parametros totales | No disponible (LoRA rank 64, alpha 32; archivo E6 de 456496636 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh (etiquetas del repositorio y documentacion bilingue) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (compatible con diffusers) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 64 y alpha 32 entrenado sobre AutismMix Pony, una base SDXL con estilización anime. Según la model card, el entrenamiento se realizó con 53 imágenes fijas (stills), 3 repeticiones por imagen, 7 épocas y un total de 364 pasos de optimizador. Las leyendas (captions) son en prosa en lenguaje natural; la identidad del personaje se describe con "long white hair, pink butterfly hair ornaments, purple eyes" y la ropa se especifica directamente en el prompt, sin token de vestuario independiente.

El repositorio contiene varias versiones por época: los archivos yui-000001 a yui-000006 corresponden a E1–E6, y el archivo sin numerar autism_pony/yui.safetensors corresponde a E7, que la model card indica explícitamente que no es el recomendado. La versión recomendada es E6 al peso 1.0 (autism_pony/yui-000006.safetensors), con hash SHA-256 2bd6519c72d4b27479a486dff5ad49fdb4202190a454523dc7826dad029650ff. Las imágenes de muestra se renderizaron sobre AutismMix Confetti, no sobre la propia base de entrenamiento.

## Capacidades
- Generación de imágenes de personaje (fan-art de Yui) condicionada por prompt de texto sobre bases SDXL de la familia Pony.
- Invocación mediante etiqueta de activación y atributos canónicos: pelo largo blanco, adornos de mariposa rosas en el pelo, ojos morados.
- Control de vestuario mediante descripción textual en el prompt (sin token de ropa dedicado).
- Funciona en combinación con prompts negativos específicos de Pony para suprimir estilos ajenos (source_pony, source_furry, monochrome, etc.).
- Compatible con la librería diffusers.
- Documentación bilingüe (inglés y chino).
- No soporta tool calling, razonamiento multi-paso ni agentes: es un adaptador de difusión.

## Casos de uso
- Generación de fan-art de Yui en Estudios/creadores: usar la receta recomendada (E6 a 1.0, 832×1216, Euler a, 24 pasos, CFG 6, CLIP skip 2) para renderizar retratos y escenas del personaje de forma reproducible.
- Integración en pipelines de imágenes personalizadas: cargar el LoRA con diffusers y activarlo condicionalmente cuando el prompt incluya la etiqueta de personaje, manteniendo la base AutismMix Pony como modelo principal.
- Batch de ilustraciones para proyectos comunitarios: el archivo E6 pesa unos 456 MB, lo que permite incorporarlo a flujos de generación por lotes sin duplicar un checkpoint completo y mantener coherencia de personaje entre imágenes.
- Iteración de vestuario y poses: al no existir token de ropa separado, se pueden definir variantes (por ejemplo "white outfit", "sitting dress") mediante prompt de texto para producir variaciones del personaje sin reentrenar.
- Evaluación comparativa de épocas: los archivos E1–E7 permiten probar distintos puntos de entrenamiento y elegir el de mejor fidelidad; la model card orienta hacia E6, pero el desarrollador puede validar con su propia matriz de pruebas.
- Creación de datasets o referencias consistente: generar varias imágenes del personaje con la etiqueta de activación para usar como material de referencia en proyectos derivados dentro de los límites de la licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de imagen (FID, CLIP score, etc.) en la informacion disponible. La model card únicamente incluye 6 imágenes de muestra seleccionadas del E6 y avisa de que no constituyen una matriz completa de evaluación.

## Requisitos de hardware
- El adaptador LoRA E6 pesa 456.496.636 bytes (unos 456 MB), aunque el repositorio completo ocupa 3,2 GB por contener múltiples épocas y archivos.
- Requiere cargar una base SDXL compatible (AutismMix Pony/AutismMix Confetti), cuyo peso típico ronda los 6–7 GB en precisión estándar.
- VRAM estimada para inferencia conjunta base SDXL + LoRA: en torno a 8–12 GB en fp16 según resolución y backend (valor orientativo; no confirmado en la model card).
- Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090; también en GPU de datacenter (A100, H100) para producción.
- Backends: diffusers es la librería declarada; también es posible usarlo en interfaces compatibles con LoRA de SDXL/Pony (ComfyUI, Automatic1111/Forge) siempre que la base sea de la familia Pony.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base / tipo | Tamaño adaptador | Compatibilidad | Licencia | Estado |
|---|---|---|---|---|---|
| Yui-Lora (este) | AutismMix Pony / LoRA de personaje | ~456 MB (E6) | Solo línea Pony (AutismMix) | creativeml-openrail-m | Disponible en HF |
| LoRA de personaje para Pony alternativos | SDXL Pony / LoRA | Variable (decenas–cientos de MB) | Solo Pony | Variable (CreativeML OpenRAIL-M frecuente) | No verificados en esta búsqueda |
| LoRA de personaje para Illustrious | Illustrious/SDXL / LoRA | Variable | Illustrious/SDXL | Variable | No aplicable (arquitectura distinta) |
| LoRA de personaje para MOSS-Image | MOSS-Image / LoRA | Variable | MOSS-Image | Variable | No aplicable (arquitectura distinta) |

Nota: la model card advierte explícitamente de que los archivos actuales no deben cargarse en Illustrious ni en MOSS. Los LoRA específicos para esas bases no están disponibles en este repositorio por ahora.

## Limitaciones y advertencias
- Derivada no oficial y fan-made: los derechos del personaje y de la obra original permanecen en sus titulares; no es un producto oficial.
- Compatibilidad restringida: los pesos actuales están entrenados sobre AutismMix Pony y no deben cargarse en Illustrious ni en MOSS. La model card indica que en el futuro habrá archivos para WAI/Illustrious en la raíz y para MOSS en la carpeta moss/, pero no están disponibles ahora.
- Archivo recomendado oneroso de distinguir: el archivo sin numerar autism_pony/yui.safetensors es E7 y no es el recomendado; hay que usar específicamente yui-000006.safetensors.
- Evaluación limitada: las 6 imágenes de la galería no constituyen una matriz completa de evaluación, por lo que la fidelidad del personaje en otras poses, outfits o composiciones no está documentada.
- Riesgo de alucinación visual: como todo LoRA de personaje, en prompts ambiguos o sin descriptores completos puede producir variaciones no fieles del personaje (colores de ojos, accesorios, etc.).
- Sesgos: no se documentan sesgos específicos; el propio origen de la base Pony implica sesgos estéticos propios de esa familia de modelos.
- Licencia creativeml-openrail-m: permite uso comercial con las condiciones y restricciones de uso de OpenRAIL-M (prohibición de usos ilícitos o dañinos, entre otras); conviene revisar el texto completo antes de usarlo en productos comerciales.
- Impacto limitado respecto a su utilidad: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de comunidad ni mantenimiento más allá de la model card.
- Restricción por idioma: la documentación está en inglés y chino; no hay documentación en castellano ni en otros idiomas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/abbuibuibui/Yui-Lora
- Documentación en chino: https://huggingface.co/abbuibuibui/Yui-Lora/blob/main/README_zh.md
- Aviso de licencia: https://huggingface.co/abbuibuibui/Yui-Lora/blob/main/README.md
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
