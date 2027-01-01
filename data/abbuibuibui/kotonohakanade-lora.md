# abbuibuibui/KotonohaKanade-Lora

## Resumen

KotonohaKanade-Lora es un LoRA de personaje no oficial para Kotonoha Kanade, personaje de la serie *Science Fell in Love, So I Tried to Prove It*, entrenado sobre la base AutismMix Pony (lineage SDXL/Pony). Lo publica el usuario abbuibuibui en Hugging Face bajo licencia CreativeML OpenRAIL-M, con soporte declarado para prompt en inglés y documentación adicional en chino. El repositorio ocupa 3,2 GB e incluye varios checkpoints intermedios de entrenamiento (E1–E7) más una carpeta de imágenes de muestra.

El modelo resuelve un caso muy concreto: generar ilustraciones consistentes de este personaje concreto dentro de pipelines de difusión basados en SDXL y en el ecosistema Pony, sin necesidad de reentrenar un modelo completo. Es relevante para quienes construyen flujos de generación de imagen con personajes recurrentes (fan art, cómics, ilustración de marca personal) y necesitan un adaptador ligero que se pueda cargar sobre un checkpoint base ya disponible.

La información pública es limitada: no hay pipeline declarado, no hay benchmarks cuantitativos de calidad de imagen y la model card solo documenta el linaje AutismMix Pony, dejando explícito que los ficheros de WAI/Illustrious y MOSS-Image llegarán más adelante y que estos pesos no deben cargarse sobre esas bases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (lineage AutismMix Pony); red de difusión latente con adaptadores de bajo rango |
| Parametros totales | no disponible (LoRA con rank 64 / alpha 32 segun la model card; el numero de parametros del adaptador no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/FP8 publicadas) |
| Idiomas soportados | en, zh (prompt en ingles; documentacion tambien en chino) |
| Licencia | creativeml-openrail-m (CreativeML OpenRAIL-M) |
| Formato de pesos | safetensors (carpeta `autism_pony/`; p. ej. `kotonoha-000006.safetensors`, 456 500 436 bytes) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de personaje aplicado sobre un checkpoint SDXL de la familia Pony (AutismMix Pony), con imágenes de muestra renderizadas sobre AutismMix Confetti. El entrenamiento documentado en la model card usa 59 imágenes fijas (stills), con 2 repeticiones, 7 épocas, rank 64 y alpha 32, lo que da un total de 315 pasos de optimizador. Las leyendas (captions) están escritas en prosa en lenguaje natural y describen la identidad del personaje como "light brown hair, gold hair clip, purple eyes"; no hay token separado para la ropa, que debe describirse en el prompt.

El repositorio publica checkpoints numerados `kotonoha-000001` a `kotonoha-000006` (E1–E6) y un `autism_pony/kotonoha.safetensors` sin numerar que corresponde a E7 y que la model card marca explícitamente como no recomendado. El fichero recomendado es E6 a peso 1.0 (`autism_pony/kotonoha-000006.safetensors`), con SHA-256 `de355c6412a84b9b497a15a273d1e5d66cf7c565b59172fc54a5b51ea093bdef`. La receta de inferencia de referencia es 832×1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2. No se documenta uso de RLHF, DPO ni técnicas de destilación.

## Capacidades

- Generación de imágenes de un personaje concreto (Kotonoha Kanade) mediante LoRA sobre checkpoints SDXL/Pony.
- Control de identidad mediante una combinación de prompt de disparo (`kotonoha`) y descripción de atributos físicos: pelo castaño claro, pinza dorada, ojos morados.
- Control de indumentaria únicamente mediante prompt en lenguaje natural (no hay token de outfit).
- Estilo compatible con el ecosistema Pony, incluyendo los prefijos de calidad `score_9, score_8_up, score_7_up, source_anime`.
- Prompt y negativos documentados para evitar rasgos de otros personajes (pelo azul oscuro, gafas, ojos marrones, pelo lavanda, ojos verdes, pelo rubio, etc.).
- Capacidad multilingüe limitada a la documentación (inglés y chino); los prompts de referencia están en inglés.
- No es un modelo de texto, código, matemáticas, visión por comprensión ni tool calling: no tiene capacidades de razonamiento, agentes ni function calling.

## Casos de uso

- Generación de fan art consistente de Kotonoha Kanade: usar el prompt de disparo con E6 a 1.0 y CLIP skip 2 para producir ilustraciones coherentes del personaje entre distintas escenas, cambiando solo la ropa y el encuadre en el prompt.
- Series de viñetas o cómics cortos: la consistencia de atributos faciales y del pin de pelo permite mantener el personaje reconocible a lo largo de varias imágenes generadas en un mismo lote.
- Ilustración de perfil o avatares para proyectos personales: con resolución 832×1216 se obtienen encuadres de plano medio aptos para cabeceras, fichas de personaje o portadas.
- Producción de material para juegos de mesa o rol: generar retratos y poses del personaje para fichas, cartas o ilustraciones de campaña.
- Integración en pipelines de difusión con `diffusers` o ComfyUI/Automatic1111: el LoRA se carga como adaptador estándar sobre AutismMix Pony y permite automatizar la generación por lotes desde un script.
- Exploración de variantes de vestuario (bata blanca, sudadera amarilla) dentro de un mismo estilo visual, útil para prototipado de merchandising o pruebas de concepto de diseño.
- Evaluación comparativa de checkpoints intermedios (E1–E6): los pesos numerados permiten estudiar cómo evoluciona el ajuste del personaje a lo largo del entrenamiento, un caso útil en experimentación sobre LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un LoRA sobre SDXL, la inferencia depende del checkpoint base. Como referencia orientativa para SDXL a 832×1216, se recomienda al menos 8 GB de VRAM en cuantización fp16 con optimizaciones, y 12–16 GB para trabajar con comodidad.
- GPU recomendadas: no indicadas por el autor; por el tamaño del modelo base SDXL, tarjetas tipo RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores; GPU de centro de datos (A100, H100) si se genera por lotes.
- ¿Cabe en GPU de consumo? Sí, siempre que el checkpoint base AutismMix Pony quepa: es viable en GPUs de consumo con 8 GB o más, con requisitos de VRAM similares a las de SDXL.
- Opciones de despliegue: `diffusers` (librería declarada en el repositorio), y por compatibilidad con SDXL/Pony, herramientas habituales como Automatic1111, ComfyUI o Forge; no se documentan opciones específicas en la model card.
- Latencia y throughput: no disponibles; la model card solo indica los parámetros de muestreo (Euler a, 24 pasos, CFG 6, CLIP skip 2) sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros / tamano | Contexto / resolucion | Licencia | Impacto |
|---|---|---|---|---|---|---|
| KotonohaKanade-Lora (este) | LoRA de personaje | AutismMix Pony | rank 64 / alpha 32; repo de 3,2 GB; fichero E6 de ~456,5 MB | n/a; ejemplos a 832×1216 | CreativeML OpenRAIL-M | No disponible (0 descargas, 0 likes) |
| LoRA de personaje en Pony (otros autores) | LoRA de personaje | Pony SDXL | variable | variable | habitualmente CreativeML OpenRAIL-M | no disponible |
| Adaptador estilo/character en SDXL base | LoRA / DreamBooth | SDXL | variable | hasta 1024×1024 | CreativeML OpenRAIL-M | no disponible |
| Checkpoint completo especializado en un personaje | fine-tune SDXL | SDXL | ~6,6 GB en fp16 | hasta 1024×1024 | CreativeML OpenRAIL-M | no disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un derivado no oficial hecha por un fan: los derechos del personaje y de la obra original pertenecen a sus titulares; el uso comercial puede estar restringido adicionalmente por esos derechos, más allá de la licencia CreativeML OpenRAIL-M.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (no discriminación, no usos prohibidos por la propia licencia); conviene revisar sus cláusulas antes de un despliegue comercial.
- La model card advierte explícitamente de que solo están presentes los pesos del linaje AutismMix Pony y de que **no** deben cargarse sobre Illustrious ni sobre MOSS-Image.
- El fichero sin numerar `autism_pony/kotonoha.safetensors` corresponde a E7 y está marcado como no recomendado; el uso previsto es E6 a 1.0.
- No hay token de vestuario: los cambios de ropa deben describirse en el prompt, lo que aumenta la dependencia de la formulación textual y la variabilidad entre generaciones.
- No hay evaluación cuantitativa publicada: la selección de E6 se basa en 4 imágenes de muestra, no en una matriz de evaluación completa, por lo que la calidad fuera de esos encuadres no está verificada.
- Riesgo de deriva de personaje y de sesgo estilístico hacia el checkpoint base (Pony), especialmente si se cambia el sampler, el CFG o el CLIP skip respecto a la receta recomendada.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, lo que implica ausencia de validación por parte de la comunidad.
- El prompt y los negativos están en inglés; no hay evidencia de que funcionen igual de bien con prompts en chino pese a que el idioma `zh` figure en los metadatos.
- El tamaño del repositorio (3,2 GB) se debe a los múltiples checkpoints; descargar solo el E6 reduce la huella a unos 456 MB.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/KotonohaKanade-Lora
- README en chino (referenciado en la model card): ./README_zh.md (relativo al repositorio)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la búsqueda web.
