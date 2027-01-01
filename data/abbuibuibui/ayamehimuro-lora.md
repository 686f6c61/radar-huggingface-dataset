# abbuibuibui/AyameHimuro-Lora

## Resumen

AyameHimuro-Lora es un LoRA de personaje no oficial para SDXL, entrenado sobre la linea AutismMix Pony por el usuario abbuibuibui. Representa al personaje Ayame Himuro de la serie *Science Fell in Love, So I Tried to Prove It* y resuelve un problema muy concreto: fijar la identidad visual del personaje (pelo largo lavanda, ojos verdes) dentro de un flujo de generacion de imagenes basado en ponies/marcas de calidad propios de la familia Pony.

El repositorio contiene exclusivamente pesos de la linea AutismMix Pony, ubicados en la carpeta `autism_pony/`. Se recomienda el fichero `autism_pony/himuro-000006.safetensors` (epoch E6) a fuerza 1.0. El LoRA se entreno con 57 imagenes fijas, 3 repeticiones, 7 epocas, rango 64 y alpha 32, con 357 pasos de optimizador. Es relevante como ejemplo de LoRA de personaje de bajo coste, con receta de prompt explicita y pesos bajo licencia CreativeML OpenRAIL-M, aunque con descargas y likes nulos en el momento de la consulta.

La ficha trata el modelo como lo que es: un adaptador de difusion para SDXL/Pony, no un modelo de lenguaje. Por tanto, las filas de arquitectura, parametros y contexto se adaptan a esa naturaleza y se marcan como no disponibles los datos que la informacion no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre SDXL, linea base AutismMix Pony (difusion texto-a-imagen) |
| Parametros totales | No disponible (el fichero recomendado E6 pesa 456.493.692 bytes; el repo completo, 3,2 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de difusion; la ventana es la longitud del prompt, no especificada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | en, zh (prompts; la model card indica que las captions son prosa en lenguaje natural) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre el modelo base AutismMix Pony, que a su vez es un fine-tuning de SDXL orientado a la generacion de imagenes con etiquetas de calidad propias de la familia Pony (`score_9`, `score_8_up`, `score_7_up`, `source_anime`). El LoRA se entreno con rank 64 y alpha 32, lo que da una escala efectiva de 0,5 sobre las matrices de bajo rango. Se realizaron 357 pasos de optimizador con 57 imagenes de referencia, 3 repeticiones y 7 epocas.

Las captions son prosa en lenguaje natural y describen el personaje como "long lavender hair, green eyes". No existe un token de vestuario separado: la ropa se describe en el prompt. Los prompts con ojos cerrados omiten el color de ojos. El repositorio almacena los pesos intermedios E1 a E6 numerados (`himuro-000001` a `himuro-000006`) y un fichero sin numerar `himuro.safetensors` que corresponde al epoch E7 y que la model card marca explicitamente como no recomendado. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, lo cual es coherente con que se trate de un modelo de difusion.

## Capacidades

- Generacion de imagenes de personaje en el estilo de la familia Pony/SDXL con identidad consistente de Ayame Himuro.
- Control de atributos concretos mediante prompt: pelo largo lavanda, ojos verdes, bata de laboratorio blanca, posturas (sentada en interior), ojos cerrados sin color.
- Soporte de prompts en ingles y chino (idiomas declarados en la model card).
- Etiquetas de calidad Pony (`score_9`, `score_8_up`, `score_7_up`) y control de estilo mediante `source_anime` y negativos (`source_pony`, `source_furry`, etc.).
- Ajuste de fuerza del LoRA: la model card recomienda 1.0 para el fichero E6.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un adaptador de generacion de imagenes.

## Casos de uso

- Ilustracion de fan art de personaje: generar imagenes de Ayame Himuro con consistencia de rasgos usando la receta de prompt de la model card y el LoRA E6 a fuerza 1.0, con `832×1216` y Euler a.
- Novela visual o webtoon amateur: producir variaciones de poses y vestuario del personaje manteniendo identidad fija, describiendo la ropa en el prompt sin token de vestuario.
- Escenas de contenido de laboratorio: generar al personaje con bata blanca en interiores sentada, utiles para portadas o paneles de comics.
- Pruebas comparativas de ajuste de fuerza: usar los epochs E1 a E6 del repo para analizar sobreajuste y deriva de identidad, ya que se conservan todos los checkpoints intermedios.
- Flujos de trabajo en diffusers: cargar el LoRA con la libreria `diffusers` en un pipeline SDXL con la base AutismMix Pony o AutismMix Confetti.
- Ajuste de prompts y negativos: emplear la receta negativa documentada (`source_pony`, `source_furry`, `extra person`, `1boy`, `male`, `glasses`, `brown eyes`, etc.) para reducir atributos no deseados en produccion.
- Material bilingue: generar prompts en ingles o chino para equipos de contenido que trabajen en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo enuncia dos imagenes de muestra seleccionadas (E6 @ 1.0, `832×1216`, Euler a, 24 pasos, CFG 6, CLIP skip 2) y advierte que no constituyen una matriz de evaluacion completa.

## Requisitos de hardware

- El LoRA E6 pesa aproximadamente 456 MB en safetensors; el repo completo ocupa 3,2 GB.
- La inferencia requiere cargar el modelo base SDXL completo (AutismMix Pony o AutismMix Confetti), cuyo peso no se detalla en la informacion, pero que es típico de SDXL: alrededor de 6,9 GB en fp16.
- VRAM estimada (no documentada en la model card): en la practica SDXL con LoRA suele necesitar entre 8 y 12 GB en fp16 para resoluciones como 832x1216; cuantizaciones o offload pueden reducir el consumo, pero no se ofrecen datos verificados en este repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada; no se cita ninguna GPU.
- Compatibilidad con GPU de consumo: no disponible; no se documenta.
- Opciones de despliegue: libreria `diffusers` (declarada en la model card), y la receta de muestreo usa Euler a con 24 pasos, CFG 6 y CLIP skip 2, valores habituales en interfaces tipo Automatic1111/ComfyUI, aunque eso no se documenta explicitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto/prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AyameHimuro-Lora (este) | LoRA de personaje | AutismMix Pony (SDXL) | No aplica | CreativeML OpenRAIL-M | Hugging Face, repo de 3,2 GB, 0 descargas |
| LoRA de personaje sobre SDXL 1.0 | LoRA de personaje | SDXL | No aplica | Variable (según autor) | Phrozen, Civitai y repos de HF; datos concretos no disponibles en esta busqueda |
| LoRA de personaje sobre Illustrious | LoRA de personaje | Illustrious (SDXL derivado) | No aplica | Variable | La model card advierte que los pesos de este repo NO son compatibles |
| LoRA de personaje sobre MOSS-Image | LoRA de personaje | MOSS-Image | No aplica | Variable | La model card indica que los ficheros MOSS iran en `moss/` en el futuro |

No se dispone de datos numericos de rendimiento para una comparativa cuantitativa; no se han inventado.

## Limitaciones y advertencias

- Los pesos pertenecen exclusivamente a la linea AutismMix Pony; cargarlos en Illustrious o MOSS-Image no esta soportado segun la propia model card.
- `himuro.safetensors` (sin numero) corresponde al epoch E7 y no es el fichero recomendado; el recomendado es `autism_pony/himuro-000006.safetensors` (E6) a fuerza 1.0.
- El dataset es pequeno (57 imagenes fijas, 7 epocas), lo que puede provocar sobreajuste a poses concretas y poca cobertura de vestuarios.
- No existe token de vestuario: todo cambio de ropa debe describirse en el prompt; los prompts con ojos cerrados omiten el color de ojos.
- Riesgo de alucinacion visual o deriva de identidad si se cambian prompts, estilos o fuerza del LoRA; la model card solo muestra dos imagenes de muestra y advierte que no es una evaluacion completa.
- Es una obra derivada no oficial hecha por un fan: los derechos del personaje y de la obra original pertenecen a sus titulares.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con las restricciones propias de OpenRAIL sobre usos nocivos; leer la licencia completa antes de usar en produccion.
- Repositorio sin descargas (0) y sin likes (0); es un modelo recien publicado y sin validacion de la comunidad.
- La model card declara idiomas en y zh, y no documenta el comportamiento con prompts en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/AyameHimuro-Lora
- README en chino referenciado en la model card: `./README_zh.md` (relativo al repositorio)
- Carpeta de pesos recomendada: `autism_pony/himuro-000006.safetensors` (dentro del repositorio)
- Carpeta de imagenes de muestra: `showcase_autism_pony/` (dentro del repositorio: `06_sitting_coat.png`, `15_no_outfit_token.png`)
- Paper, blog, demo o repositorio adicional: no disponible en la informacion proporcionada.
