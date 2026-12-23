# abbuibuibui/NanaHoshi-Lora

## Resumen

NanaHoshi-Lora es un LoRA de personaje no oficial para Nana Hoshi, personaje de la obra *Hibi wa Sugiredo Meshi Umashi*, entrenado sobre la base AutismMix Pony (una variante de SDXL orientada a estilo anime). Lo publica el usuario abbuibuibui en Hugging Face bajo licencia CreativeML OpenRAIL-M y con la librería diffusers. No es un modelo de lenguaje, sino un adaptador de bajo rango que se aplica sobre un checkpoint SDXL/Pony para generar imágenes del personaje con rasgos consistentes: coletas rubias, ojos verdes y pinzas rojas para el pelo.

El repositorio contiene únicamente la línea AutismMix Pony en la carpeta `autism_pony/`, con siete checkpoints de época (E1–E7). El autor recomienda el archivo `nana_hoshi-000006.safetensors` (E6) a fuerza 1.0. El entrenamiento se realizó con 62 imágenes fijas, 2 repeticiones, 7 épocas, rango 64 y alpha 32, lo que supone unos 217 pasos de optimizador. Es relevante para quien necesite generar fan art consistente de este personaje sobre la familia Pony/SDXL, aunque su alcance es muy acotado y su adopción actual es nula (0 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre SDXL, linaje AutismMix Pony |
| Parametros totales | No disponible (adaptador LoRA; rango 64, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh (etiquetas de la model card; no aplica a generación de texto) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (diffusers) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 y alpha 32 aplicado sobre un checkpoint SDXL de la familia Pony (AutismMix Pony). El repositorio incluye siete checkpoints de época: `nana_hoshi-000001` a `nana_hoshi-000006` (E1–E6) y `nana_hoshi.safetensors` sin numerar, que corresponde a E7 y no es el recomendado. El archivo recomendado, E6, ocupa 456.518.596 bytes y tiene SHA-256 `d0b723d301cc748ec18f0f2c7410c6c54f88d68c7bd2a6d1022f363009caa309`.

El entrenamiento usó 62 imágenes fijas, con 2 repeticiones por imagen, 7 épocas y aproximadamente 217 pasos de optimizador. Las leyendas (captions) están en prosa en lenguaje natural, sin token de activación específico para la ropa; el token de activación del personaje es `nana_hoshi`. Las imágenes de muestra se generaron sobre AutismMix Confetti con resolución 832×1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2. No se indica en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, que en cualquier caso no aplican a un LoRA de difusión.

## Capacidades

- Generación de imágenes del personaje Nana Hoshi sobre checkpoints SDXL de la familia Pony (AutismMix Pony).
- Consistencia de rasgos verificados: coletas rubias, ojos verdes y pinzas rojas para el pelo.
- Control de vestuario mediante descripción en lenguaje natural en el prompt (sin token de ropa dedicado).
- Soporte de prompts negativos para excluir rasgos no deseados (por ejemplo, colores de pelo o de ojos alternativos).
- Compatibilidad con la librería diffusers y con el ecosistema SDXL (ComfyUI, Automatic1111, etc., siempre que se cargue sobre una base Pony compatible).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de un modelo de lenguaje.
- No incluye modo de pensamiento, visión ni audio.

## Casos de uso

- Generación de fan art del personaje: aplicar el LoRA a fuerza 1.0 sobre AutismMix Pony con el prompt de activación `nana_hoshi` y los rasgos canónicos para obtener ilustraciones consistentes del personaje en distintas poses y escenarios.
- Creación de ilustraciones para proyectos derivados no comerciales o comerciales según la licencia OpenRAIL-M: el adaptador permite mantener la identidad visual del personaje en portadas, banners o material promocional de fan works.
- Pruebas de vestuario y variaciones: al describir la ropa en el prompt en lugar de usar un token dedicado, se pueden generar variantes (mono vaquero, ropa de invierno, etc.) sin reentrenar el LoRA.
- Integración en pipelines de generación por lotes con diffusers: el formato safetensors y la librería diffusers permiten cargar el adaptador en scripts de Python para producir conjuntos de imágenes de forma automatizada.
- Comparación de checkpoints de época: el repositorio incluye E1–E7, lo que permite evaluar qué época ofrece mejor fidelidad de rasgos y menor sobreajuste antes de fijar una versión en producción.
- Experimentación con prompts negativos: el autor proporciona una lista negativa detallada para evitar rasgos alternativos (coletas castañas, ojos azules, etc.), útil como plantilla base en flujos de trabajo de generación de personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tres imágenes de muestra seleccionadas de E6, que el propio autor aclara que no constituyen una matriz de evaluación completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un LoRA sobre SDXL, los requisitos son los del checkpoint base AutismMix Pony (típicamente 8–12 GB en fp16 según resolución y optimizaciones).
- GPU recomendadas: no disponible en la información proporcionada; por la naturaleza del modelo (SDXL), cabría esperar GPUs consumer de gama alta (RTX 3090, RTX 4090) y GPUs de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: no confirmado en la información disponible; el tamaño del adaptador (unos 456 MB para E6) es reducido, pero el checkpoint base SDXL es el que determina el consumo.
- Opciones de despliegue: diffusers (librería declarada en el repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, cualquier LoRA de personaje para SDXL/Pony comparte la misma categoría (adaptadores de bajo rango sobre checkpoints de difusión), pero no se han aportado datos concretos de alternativas para comparar parámetros, contexto, rendimiento, licencia ni disponibilidad.

## Limitaciones y advertencias

- Los pesos del repositorio corresponden únicamente al linaje AutismMix Pony; el autor advierte explícitamente de que no se carguen sobre Illustrious ni MOSS. Los archivos para WAI/Illustrious y MOSS-Image se publicarán más adelante en la raíz y en `moss/`, respectivamente.
- El archivo `autism_pony/nana_hoshi.safetensors` (E7) no es el recomendado; el autor indica usar E6 a fuerza 1.0.
- Es un derivado hecho por fans, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Riesgo de sobreajuste o deriva de rasgos si se usa con fuerza distinta de 1.0 o sobre checkpoints no Pony; no se han publicado evaluaciones sistemáticas más allá de tres imágenes de muestra.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (uso responsable, prohibición de usos dañinos según sus términos); conviene revisarla antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado, lo que indica que no ha sido validado por la comunidad.
- No es un modelo de lenguaje: no tiene capacidades de razonamiento, tool calling, agentes ni multilingüismo textual; las etiquetas de idioma (en, zh) son metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/NanaHoshi-Lora
- README en chino (referenciado en la model card): ./README_zh.md (ruta relativa dentro del repositorio)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
