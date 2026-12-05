# abbuibuibui/NadekoSengoku-Lora

## Resumen

NadekoSengoku-Lora es un LoRA de personaje para generación de imágenes con modelos de difusión, desarrollado por el usuario abbuibuibui. Reproduce a Nadeko Sengoku, personaje de la serie *Monogatari*, y se distribuye en dos linajes técnicos distintos dentro del mismo repositorio: una rama principal entrenada sobre waiIllustriousSDXL v17 (familia SDXL/Illustrious) y una rama secundaria bajo el subdirectorio `moss/` entrenada sobre MOSS-Image Base, que no es SDXL y requiere un recetario de prompts diferente.

El modelo resuelve un problema acotado: la generación consistente de un personaje concreto con dos conjuntos de vestuario definidos por tokens de activación (`nadeko_sengoku_school_uniform` y `nadeko_sengoku_blue_overalls`), manteniendo identidad facial y peinado estables a distintas orientaciones y escenarios. El autor publica siete épocas de la rama SDXL y diez de la rama MOSS, con una evaluación comparativa propia que recomienda la época E6 a fuerza 0.8 en la rama SDXL y la E9 a fuerza 1.0 en la rama MOSS.

Es relevante ahora por dos motivos: la elección documentada de una época concreta mediante una matriz de evaluación (épocas × escenas × fuerzas) y la convivencia de dos familias de modelos base en un mismo repo, algo que exige leer con atención las instrucciones para no cargar pesos incompatibles. El repositorio ocupa 4,7 GB e incluye los ficheros de pesos, imágenes de muestra y registros de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión (SDXL/Illustrious en la rama principal; MOSS-Image en la rama `moss/`) |
| Parametros totales | No disponible (el LoRA tiene rango 64 y alpha 32; el fichero E6 pesa 456.491.852 bytes y el E9 de MOSS 148.901.016 bytes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en safetensors (bf16 según la configuración de entrenamiento) |
| Idiomas soportados | en, zh (etiquetas del repositorio; los prompts de ejemplo están en inglés) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

La rama principal es un LoRA de rango 64 y alpha 32 sobre waiIllustriousSDXL v17, un modelo base de la familia SDXL orientado a ilustración anime. El entrenamiento usó AdamW en bf16, buckets con tope de 1536 píxeles y 7 épocas. El conjunto de datos consta de 53 pares de imágenes repartidas entre los dos vestuarios (School_Uniform y Blue_Overalls), con repeticiones 3, y las leyendas se generaron con `keep_tokens = 2`, omitiendo con frecuencia el color de pelo y de ojos, que el usuario debe añadir explícitamente en el prompt. El entrenamiento y la evaluación se realizaron en un NVIDIA DGX Spark con ComfyUI.

La rama `moss/` es un LoRA independiente entrenado sobre MOSS-Image Base, con imágenes de muestra renderizadas sobre MOSS Cat Tower v2 en bf16. No comparte base ni receta de prompt con la rama SDXL: el autor advierte explícitamente de no cargarla sobre WAI Illustrious ni reutilizar la cadena de etiquetas de estilo de esa familia. La evaluación de la rama SDXL se organizó en rondas: una primera criba de E1 a E7 a fuerza 0.8 y una matriz posterior de E5, E6 y E7 por 10 escenas y 4 fuerzas (0.4, 0.6, 0.8 y 1.0), de la que se seleccionó E6 como opción recomendada.

## Capacidades

- Generación de imágenes de un personaje concreto (Nadeko Sengoku) con identidad estable: pelo castaño oscuro a la altura de los hombros, flequillo recto y ojos marrones.
- Control de vestuario mediante tokens dedicados: uniforme escolar (`nadeko_sengoku_school_uniform`) y peto vaquero azul (`nadeko_sengoku_blue_overalls`).
- Consistencia en distintos encuadres: retrato frontal, tres cuartos, perfil, cuerpo completo, sentada y escenas nocturnas, según la matriz de evaluación publicada.
- Funcionamiento sin token de vestuario, con el modelo completando la apariencia por defecto (imagen `05_no_outfit`).
- Compatibilidad con el ecosistema SDXL/Illustrious en ComfyUI, con ajustes documentados: Euler a, 28 pasos, CFG 4.5, CLIP skip 2 y resolución 832×1216.
- En la rama MOSS, generación con prompts en lenguaje natural precedidos por `nadeko_sengoku.`, con ajustes propios: Euler, 50 pasos, CFG 3, shift 5, SLG skip 22/24/26 y lienzo 1088×1456.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador de difusión, no un modelo de lenguaje.

## Casos de uso

- Ilustración de fan art de *Monogatari*: el LoRA permite generar láminas del personaje con encuadres variados (retrato, perfil, cuerpo entero) manteniendo rasgos coherentes entre imágenes de una misma serie.
- Creación de fichas de personaje para proyectos narrativos: con los dos tokens de vestuario se pueden producir variantes de indumentaria del mismo personaje para una biblia visual, usando E6 a 0.8 como configuración por defecto.
- Prototipado de escenas para cómic o novela ligera: la matriz de evaluación incluye escenas simples, nocturnas y con fondo complejo, lo que permite comprobar de antemano el comportamiento en composiciones cargadas antes de invertir tiempo en render final.
- Pruebas de pipelines de generación en ComfyUI: el repositorio documenta resolución, sampler, pasos y CFG, de modo que sirve como caso de referencia para validar flujos de trabajo con LoRA de personaje sobre SDXL.
- Comparación de linajes de modelos base: al incluir ramas para waiIllustriousSDXL y MOSS-Image, permite evaluar cómo se transfiere un mismo personaje entre dos familias de difusión con recetas distintas.
- Generación de avatares o imágenes de perfil: el retrato frontal y las vistas de tres cuartos y perfil de la evaluación son directamente utilizables para iconos de comunidad o redes, con la advertencia de licencia correspondiente.
- Investigación sobre selección de épocas en LoRA: el registro de evaluación por rondas y fuerzas es un ejemplo reproducible de cómo elegir un checkpoint por criterios observables en lugar del último epoch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor aporta una evaluación cualitativa por rondas en lugar de métricas cuantitativas (FID, CLIP score u otras). Los resultados observados se resumen así:

| Candidato | Observación del autor | Decisión |
|---|---|---|
| E5 (rama SDXL) | Pelo castaño oscuro a la altura de los hombros utilizable | Alternativa |
| E6 (rama SDXL) | Retrato con flequillo recto, ojos marrones y cuello marinero; cuerpo completo con tirantes de pinafore marrón sobre blusa blanca; peto vaquero con camisa blanca, cinta roja, bolso amarillo y botas marrones | Recomendada a 0.8 |
| E7 (rama SDXL) | Comportamiento cercano a E6 | Alternativa final |
| E9 (rama MOSS) | Uniforme marinero, exterior, blusa blanca y seiza en el suelo | Recomendada a 1.0 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Al ser un LoRA sobre SDXL, el requisito lo marca el modelo base; el repositorio no publica cifras de VRAM.
- GPU recomendadas: el autor entrenó y evaluó en un NVIDIA DGX Spark. Para inferencia con SDXL en bf16 se requieren GPU con memoria suficiente para el modelo base completo; no se detallan modelos concretos.
- GPU de consumo: no confirmado en la información. El tamaño del LoRA (unos 456 MB en la rama SDXL y unos 149 MB en la rama MOSS) es reducido, pero el modelo base condiciona el requisito real.
- Opciones de despliegue: ComfyUI es el entorno documentado por el autor, con los ajustes de sampler, pasos, CFG y resolución indicados. La librería declarada es diffusers; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de otros LoRA de personaje comparables en la información disponible. La comparación interna entre las dos ramas del propio repositorio es la siguiente:

| Criterio | Rama SDXL (waiIllustriousSDXL v17) | Rama MOSS (MOSS-Image Base) |
|---|---|---|
| Épocas publicadas | E1–E7 | E1–E10 |
| Checkpoint recomendado | E6 a fuerza 0.8 | E9 a fuerza 1.0 |
| Tamaño del fichero recomendado | 456.491.852 bytes | 148.901.016 bytes |
| Prompt | Etiquetas estilo Illustrious más tokens de personaje | Frase en lenguaje natural precedida de `nadeko_sengoku.` |
| Ajustes | Euler a, 28 pasos, CFG 4.5, CLIP skip 2, 832×1216 | Euler, 50 pasos, CFG 3, shift 5, SLG skip 22/24/26, 1088×1456 |
| Compatibilidad | No cargar en MOSS | No cargar en WAI Illustrious |

## Limitaciones y advertencias

- Es una obra derivada no oficial: los derechos del personaje y de la franquicia permanecen en sus titulares. El autor lo declara explícitamente como fan-made.
- La licencia creativeml-openrail-m impone condiciones de uso; conviene revisar sus cláusulas antes de cualquier uso comercial, especialmente por tratarse de un personaje de propiedad intelectual ajena.
- Riesgo de mezclar linajes: cargar los pesos de `moss/` sobre WAI Illustrious o reutilizar la receta de prompt de la rama SDXL produce resultados incorrectos. El propio autor lo advierte.
- Las leyendas de entrenamiento omitían con frecuencia el color de pelo y de ojos, por lo que es necesario añadirlos en el prompt para obtener la apariencia esperada.
- El conjunto de datos es pequeño (53 pares de imágenes), lo que limita la variedad de poses, expresiones e indumentaria más allá de los dos vestuarios entrenados.
- No hay métricas cuantitativas publicadas: la selección de época se basa en evaluación visual del autor, no en benchmarks reproducibles.
- El repositorio no declara pipeline en Hugging Face ni cifras de VRAM, latencia o throughput, lo que dificulta planificar despliegues en producción.
- El repositorio tiene 142 descargas y ningún like en el momento de la consulta, con lo que la validación por parte de la comunidad es aún muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/NadekoSengoku-Lora
- Dataset en Hugging Face: https://huggingface.co/datasets/abbuibuibui/NadekoSengoku-Dataset
- Modelo en ModelScope: https://www.modelscope.cn/models/abbuibuibui/NadekoSengoku-Lora
- Dataset en ModelScope: https://www.modelscope.cn/datasets/abbuibuibui/NadekoSengoku-Dataset
