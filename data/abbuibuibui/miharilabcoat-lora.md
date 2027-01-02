# abbuibuibui/MihariLabcoat-Lora

## Resumen
MihariLabcoat-Lora es un LoRA de personaje no oficial para Mihari Oyama (con bata de laboratorio) de la obra *Onii-chan wa Oshimai!*, entrenado sobre la linea AutismMix Pony de SDXL. Lo publica el usuario abbuibuibui en Hugging Face como un derivado hecho por fans, sin relacion con los propietarios de los derechos del personaje ni del anime.

El artefacto principal es un LoRA de rango 64 y alpha 32 entrenado con 64 imagenes fijas, 2 repeticiones y 7 epocas (308 pasos de optimizador), pensado para inyectarse en modelos base de la familia Pony/SDXL y generar ilustraciones del personaje con atuendos concretos (bata blanca, sudadera rosa) y rasgos de identidad fijos: pelo marron, coletas, interior morado, pinza dorada y ojos rojos.

Su relevancia es acotada: no es un modelo de lenguaje ni un modelo fundacional, sino un adaptador de difusion para generacion de imagenes de personaje. El repositorio ocupa 3,2 GB e incluye varias epocas (E1-E7); el autor recomienda usar E6 a fuerza 1,0. La model card advierte explicitamente de que el repositorio solo contiene, por ahora, la linea AutismMix Pony y que los pesos no deben cargarse en Illustrious ni en MOSS.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea AutismMix Pony); el modelo base es un UNet de difusion latente |
| Parametros totales | No disponible (el LoRA se define por rango 64 y alpha 32; el fichero E6 recomendado pesa 456.497.260 bytes) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No aplica: modelo de generacion de imagenes, no de texto |
| Tipos de cuantizacion | No disponible (el autor no documenta cuantizaciones; el formato nativo es safetensors) |
| Idiomas soportados | Ingles (en) y chino (zh); las etiquetas de texto del modelo base SDXL se manejan en ingles principalmente |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento
El modelo es un LoRA de personaje disenado para la familia Pony de SDXL, concretamente entrenado sobre AutismMix Pony, con imagenes de muestra renderizadas sobre AutismMix Confetti. Los ficheros se organizan bajo `autism_pony/`: `mihari_labcoat-000001` a `mihari_labcoat-000006` corresponden a las epocas E1-E6, y el fichero sin numerar `autism_pony/mihari_labcoat.safetensors` es E7. La recomendacion del autor es E6 a fuerza 1,0 (`autism_pony/mihari_labcoat-000006.safetensors`), con SHA-256 `c32eb039366c1ea67d4a8d6534f844f7433af52332e1264a87d071cc664ccfd3`.

El entrenamiento se hizo con 64 imagenes fijas, 2 repeticiones, 7 epocas, rango 64 sobre alpha 32 y 308 pasos de optimizador. Las captions son prosa en lenguaje natural: el autor indica que la ropa se describe en el prompt y que no existe un token separado de outfit; en prompts con ojos cerrados se omite el color de ojos. La identidad del personaje se codifica con la secuencia "brown hair, twintails, purple inner hair, gold hair clip, red eyes". No se documentan datos sobre composicion del dataset, tecnicas de regularizacion, RLHF/DPO (no aplica) ni procesos de decodificacion especulativa. El autor indica que los ficheros de las lineas WAI/Illustrious iran en la raiz y los de MOSS-Image en `moss/`, pero advierte de que no se carguen estos pesos en Illustrious ni en MOSS.

## Capacidades
- Generacion de imagenes de estilo anime del personaje Mihari Oyama con bata de laboratorio (lab coat), sudadera rosa y otras configuraciones descritas en el prompt.
- Fijacion de rasgos de identidad mediante los tokens de caption: pelo marron, coletas, interior morado, pinza dorada y ojos rojos.
- Control de encuadre y plano mediante prompts (por ejemplo, medium shot, upper coat, standing, sitting) y de elementos de escena como computer o indoor.
- Compatibilidad con el ecosistema diffusers para cargar el LoRA sobre el modelo base AutismMix Pony.
- Composicion con prompts negativos especificos para evitar confusion con otros personajes (por ejemplo, source_pony, source_furry, 1boy, pink hair tips, star hair clips).
- No tiene capacidades de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes, pensamiento multi-paso ni modo thinking: no es un modelo de lenguaje.

## Casos de uso
- Ilustracion de fan art de Mihari Oyama con bata de laboratorio: aplicar E6 a fuerza 1,0 sobre AutismMix Pony con el prompt de la model card proporciona resultados consistentes en identidad y vestuario, segun las muestras del autor.
- Generacion de variantes de vestuario: como las captions son prosa libre y no hay token de outfit, se puede cambiar "white lab coat" por "pink hoodie" y obtener variaciones sin reentrenar el LoRA, tal como muestra la imagen 08 del showcase.
- Produccion de escenas de interior: combinando "indoor", "medium shot", "sitting" o "standing" se generan planos de personaje en entornos domesticos o de laboratorio para narrativa visual o guiones ilustrados.
- Integracion en pipelines de SDXL via diffusers: el LoRA se carga en Python con la libreria diffusers sobre AutismMix Pony para generacion por lotes en automatizacion de assets de personaje.
- Creacion de material de referencia para proyectos derivados: usar las muestras del repositorio (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2) como base de prompts para mantener coherencia entre ilustraciones de distintas escenas.
- Pruebas comparativas de LoRA de personaje: al incluir varias epocas (E1-E7) y un showcase con cinco imagenes, sirve como caso de estudio para evaluar el efecto del numero de epocas en la fidelidad del personaje.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta parametros de generacion de las muestras del showcase (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2) y datos de entrenamiento (64 imagenes, 2 repeticiones, 7 epocas, rango 64, alpha 32, 308 pasos), sin metricas cuantitativas de calidad.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el LoRA (456 MB en E6) se suma al modelo base SDXL/AutismMix Pony, que requiere su propia VRAM adicional.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Si cabe en consumer GPU: no disponible en la informacion proporcionada; la model card no detalla hardware de entrenamiento ni de inferencia.
- Opciones de despliegue: libreria diffusers (indicada por el autor en `library_name`); no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplican a un modelo de difusion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| abbuibuibui/MihariLabcoat-Lora | LoRA de personaje sobre SDXL (AutismMix Pony) | No disponible (rango 64, alpha 32) | No aplica | Sin benchmarks publicados | creativeml-openrail-m | Hugging Face, repo de 3,2 GB, 0 descargas y 0 likes |
| Alternativa 1 | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativa 2 | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de otros LoRAs de personaje comparables con datos verdaderos, por lo que no se puede establecer una comparacion concreta de parametros, contexto o rendimiento.

## Limitaciones y advertencias
- Derivado no oficial hecho por fans: los derechos del personaje y de la obra original siguen siendo de sus propietarios; el autor lo declara como fan-made derivative.
- Lineaje restringido: el repositorio solo contiene, de momento, la linea AutismMix Pony (pesos en `autism_pony/`); el autor advierte de que no se carguen los ficheros en Illustrious ni en MOSS.
- Seleccion de fichero: el fichero recomendado es E6 (`mihari_labcoat-000006.safetensors`), no el fichero sin numerar, que es E7 y no es el recomendado por el autor.
- Evaluacion limitada: solo cinco imagenes de showcase seleccionadas, no una matriz completa de evaluacion; no hay metricas objetivas de similitud ni de calidad.
- Dataset pequeno: 64 imagenes fijas con 7 epocas y 308 pasos; el riesgo de sobreajuste a las poses y composiciones del dataset no esta cuantificado.
- Confusion de identidad: la captions de identidad es muy especifica y requiere un prompt negativo extenso para evitar rasgos de otros personajes; el autor lo documenta con una lista explícita de terminos.
- Ropa sin token dedicado: las variaciones de vestuario dependen por completo de la descripcion en prosa del prompt, lo que puede producir resultados menos estables que si hubiera un token de outfit.
- Licencia creativeml-openrail-m: uso comercial restringido y sujeto a condiciones de esta licencia; hay que revisarlas su uso en produccion.
- No soporta Rust, tool calling ni lenguajes de programacion: es un modelo de imagen, no de texto, y no tiene capacidades de razonamiento, agentes ni thinking.
- Sin benchmarks publicados que permitan estimar requisitos de hardware o latencia en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/abbuibuibui/MihariLabcoat-Lora
- README en ingles incluido en el repo: https://huggingface.co/abbuibuibui/MihariLabcoat-Lora/blob/main/README.md
- README en chino referenciado por el autor: ./README_zh.md (ruta relativa del repositorio, sin URL absoluta verificada)
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
