# abbuibuibui/HaruKagurano-Lora

## Resumen

HaruKagurano-Lora es un LoRA de personaje no oficial para SDXL, entrenado sobre la línea AutismMix Pony, que representa al personaje Haru Kagurano de la obra *Science Fell in Love, So I Tried to Prove It*. Lo publica el usuario abbuibuibui en Hugging Face y su objetivo es permitir la generación consistente de este personaje concreto en modelos base derivados de Pony Diffusion, algo que los modelos genéricos no garantizan.

El repositorio ocupa 3,2 GB y contiene únicamente los pesos de la línea AutismMix Pony dentro de la carpeta `autism_pony/`; según la model card, los archivos para WAI/Illustrious y MOSS-Image se publicarán más adelante en otras rutas. El autor recomienda el checkpoint E6 (`autism_pony/haru-000006.safetensors`, 456.493.956 bytes) a fuerza 1.0.

Es relevante ahora por su carácter de ejemplo de LoRA de personaje con receta de prompting documentada (trigger, negativos, parámetros de muestreo y SHA-256 del archivo recomendado), aunque el modelo cuenta con 0 descargas y 0 likes en el momento de la consulta y no dispone de benchmarks ni de pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL, línea AutismMix Pony |
| Parametros totales | No disponible (rank 64 / alpha 32 del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | en, zh (etiquetas de la model card; el prompting de ejemplo está en inglés) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 y alpha 32 entrenado sobre AutismMix Pony, un modelo base SDXL de la familia Pony. Las imágenes de muestra del autor se renderizaron sobre AutismMix Confetti. El entrenamiento se realizó con 51 imágenes fijas, 3 repeticiones, 7 épocas y 336 pasos de optimizador.

Las leyendas (captions) están en prosa en lenguaje natural y la identidad del personaje se describe como "blonde hair, hairclip, purple eyes". No hay token de trigger separado para la ropa: la vestimenta debe describirse en el prompt. El autor advierte explícitamente que estos pesos no deben cargarse sobre Illustrious ni sobre MOSS. No se documentan datos sobre composición del dataset, técnicas de regularización, RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de imágenes de un personaje concreto (Haru Kagurano) condicionada por texto, con consistencia de identidad mediante el token `haru` y los descriptores "blonde hair, hairclip, purple eyes".
- Control de vestimenta y escena mediante prompt en lenguaje natural, sin trigger específico de ropa.
- Compatibilidad con el ecosistema de prompts de Pony (prefijos `score_9, score_8_up, score_7_up, source_anime`).
- Funciona con prompts negativos documentados para excluir rasgos de otros personajes o estilos no deseados (por ejemplo `source_pony, source_furry, monochrome`, colores de pelo y ojos alternativos).
- Prompting en inglés documentado; la model card incluye una versión en chino (`README_zh.md`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto, visión o audio: es un LoRA de difusión.

## Casos de uso

- Ilustración de fan art del personaje: cargando `haru-000006.safetensors` a fuerza 1.0 sobre AutismMix Pony con el prompt de ejemplo, se obtienen imágenes consistentes del personaje sin necesidad de describir rasgos faciales en cada generación.
- Producción de viñetas o paneles de cómic: el LoRA mantiene la identidad del personaje entre planos, lo que reduce el retrabajo de consistencia cuando se generan varias imágenes de la misma escena.
- Creación de avatares y retratos para comunidades de fans: con `832×1216`, Euler a, 24 pasos, CFG 6 y CLIP skip 2, el autor obtiene resultados directos sin postprocesado, lo que facilita flujos reproducibles.
- Generación de variantes de vestuario: al no existir trigger de ropa, se pueden pedir uniformes escolares, ropa de calle u otros atuendos describiéndolos en el prompt manteniendo la identidad fija.
- Pruebas comparativas de checkpoints de la familia Pony: el repositorio separa los archivos por época (E1–E6 y el no numerado E7), lo que permite evaluar la evolución del entrenamiento y elegir el mejor compromiso.
- Integración en pipelines de `diffusers`: al declarar `library_name: diffusers` y distribuir pesos en safetensors, el adaptador se puede cargar mediante la API de LoRA de diffusers en scripts de generación por lotes.
- Material de referencia para entrenamiento de LoRA de personaje: la receta documentada (51 imágenes, 3 repeticiones, 7 épocas, rank 64/alpha 32, 336 pasos) sirve como punto de partida reproducible para otros personajes de anime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador E6 ocupa 456.493.956 bytes (aproximadamente 435 MB), por lo que el requisito real lo determina el modelo base SDXL sobre el que se aplique.
- GPU recomendadas: no disponibles en la información proporcionada. Al ser un LoRA sobre SDXL, se aplican los requisitos habituales de SDXL, que no se detallan en la model card.
- Compatibilidad con GPU de consumo: no documentada por el autor.
- Opciones de despliegue: la librería declarada es `diffusers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un LoRA de difusión).
- Latencia y throughput: no disponibles. Los parámetros de muestreo documentados son `832×1216`, Euler a, 24 pasos, CFG 6 y CLIP skip 2, sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| HaruKagurano-Lora | LoRA de personaje | AutismMix Pony (SDXL) | creativeml-openrail-m | Hugging Face, 0 descargas |
| LoRA de personaje sobre Pony Diffusion (genéricos) | LoRA de personaje | Pony Diffusion XL | habitualmente creativeml-openrail-m | no disponible (sin referencia concreta en la información) |
| LoRA de personaje sobre Illustrious | LoRA de personaje | Illustrious | no disponible | no disponible; el autor advierte que estos pesos no son compatibles |

No se dispone de datos de benchmarks ni de modelos comparables concretos en la información proporcionada.

## Limitaciones y advertencias

- Los pesos actuales solo son válidos para la línea AutismMix Pony; el autor advierte explícitamente de no cargarlos sobre Illustrious ni sobre MOSS.
- El archivo sin numerar `autism_pony/haru.safetensors` corresponde a E7 y no es el recomendado; el uso previsto es `haru-000006.safetensors` (E6) a fuerza 1.0.
- Es una obra derivada hecha por un fan, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Licencia creativeml-openrail-m: incluye restricciones de uso comercial y obligaciones de atribución propias de OpenRAIL-M; conviene revisar el texto completo antes de un uso comercial.
- Riesgo de deriva de identidad si se cambia el modelo base o la fuerza del LoRA; la model card solo valida el resultado con AutismMix Pony/Confetti y la receta indicada.
- Los prompts con ojos cerrados deben omitir el color de ojos, según indica el autor.
- No hay evaluación cuantitativa ni matriz de pruebas: la única imagen de muestra es una selección del autor, no una evaluación completa.
- El repositorio no declara pipeline y no tiene descargas ni likes, por lo que no hay validación de la comunidad.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/HaruKagurano-Lora
- Model card en chino: ./README_zh.md (referenciado en el repositorio)
- Imagen de muestra: ./showcase_autism_pony/13_outdoor.png (referenciada en el repositorio)
