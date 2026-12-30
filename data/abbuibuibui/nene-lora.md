# abbuibuibui/Nene-Lora

## Resumen

Nene-Lora es un LoRA de personaje no oficial para Nene, el personaje de la serie *Our Last Crusade or the Rise of a New World*, entrenado sobre la linea AutismMix Pony (una variante de Stable Diffusion XL afinada para el estilo Pony). Lo publica el usuario abbuibuibui en Hugging Face como una derivada hecha por fans, sin relacion oficial con los titulares de los derechos del personaje.

El repositorio contiene exclusivamente los pesos de la linea AutismMix Pony, situados en el directorio `autism_pony/`. El autor indica que los archivos de WAI/Illustrious se anadiran mas adelante en la raiz y que los de MOSS-Image iran en `moss/`, aunque en el momento de la ultima actualizacion esos directorios no contienen pesos. El LoRA se entreno con 56 imagenes fijas, 3 repeticiones y 7 epocas, con rango 64 y alpha 32.

Su relevancia es limitada y muy especifica: se trata de un adaptador de personaje para generacion de imagenes con SDXL en el ecosistema Pony, con licencia CreativeML OpenRAIL-M, sin descargas ni likes registrados y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea AutismMix Pony); red neuronal de difusion |
| Parametros totales | No disponible (LoRA con rango 64 y alpha 32; el archivo recomendado ocupa 456 492 692 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precision estandar; el tamano del archivo es coherente con fp16) |
| Idiomas soportados | Ingles (en) y chino (zh) en las etiquetas del repositorio; las leyendas de entrenamiento son prosa en ingles |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango aplicado sobre un modelo base SDXL de la familia AutismMix Pony. Los hiperparametros publicados son rango 64, alpha 32, 3 repeticiones por imagen y 7 epocas, lo que dio lugar a 385 pasos de optimizador. El conjunto de entrenamiento consta de 56 imagenes fijas con leyendas en prosa en lenguaje natural. No se especifica el modelo base exacto con el que se entreno (el autor solo indica AutismMix Pony y que las imagenes de muestra se generaron con AutismMix Confetti), ni la tasa de aprendizaje, ni el optimizador, ni si se aplico algun tipo de regularizacion o tecnica de aumento de datos.

El autor documenta una serie de checkpoints por epoca: `nene-000001` a `nene-000006` corresponden a E1-E6, mientras que `autism_pony/nene.safetensors` (sin numero) es E7 y no se recomienda. El archivo recomendado es `autism_pony/nene-000006.safetensors` (E6) con权重 1.0, y se proporciona su SHA-256: `675dbe41245b8ef7cf0e3e405b0b7ed7ad7b0eea7769aa4f7606ee9f3204e9b3`. El autor advierte explicitamente de que estos archivos no deben cargarse sobre Illustrious ni MOSS. La identidad del personaje se captura mediante los descriptores "long red hair, ponytail, blue eyes", sin token de ropa independiente; la ropa debe describirse en el prompt.

## Capacidades

- Generacion de imagenes de Nene (personaje femenino de *Our Last Crusade*) con SDXL mediante LoRA.
- Control de atributos fisicos del personaje: pelo rojo largo, coleta y ojos azules, segun las leyendas de entrenamiento.
- Generacion de variaciones de ropa y pose describiendolas en el prompt (no existe token de vestuario separado).
- Soporte de prompts negativos para suprimir estilos o personajes no deseados (por ejemplo `source_pony, source_furry, 1boy, long blonde hair, red eyes`).
- Compatibilidad con la sintaxis de calidad de Pony (`score_9, score_8_up, score_7_up, source_anime`).
- Generacion de imagenes de retrato y cuerpo entero en resoluciones de SDXL; las muestras del autor se hicieron a 832x1216.
- Solo linea AutismMix Pony: no soporta Illustrious, WAI ni MOSS-Image en el estado actual del repositorio.
- No es un modelo de texto: no ofrece generacion de lenguaje, codigo, tool calling ni razonamiento.

## Casos de uso

- Generacion de ilustraciones de fan art del personaje: con el prompt de activacion `nene, long red hair, ponytail, blue eyes` y una descripcion de ropa y escena, el LoRA produce imagenes coherentes con el diseno del personaje a 832x1216.
- Creacion de hojas de personaje y referencia visual: el mismo LoRA permite generar poses y expresiones distintas del personaje para documentar su diseno en un proyecto de arte.
- Prototipado de escenas narrativas: combinando el LoRA con prompts de escena (interior, abrigo beige, mirando al espectador) se pueden producir ilustraciones de historia con un personaje consistente.
- Produccion de material para fan fiction ilustrada: al mantener la identidad del personaje entre prompts, sirve para generar portadas o capitulos ilustrados de forma iterativa.
- Estudio de tecnicas de LoRA de personaje: el repositorio documenta la receta completa (56 imagenes, rango 64, alpha 32, 7 epocas, 385 pasos), lo que lo convierte en un ejemplo reproducible para quien quiera entrenar adaptadores de personaje sobre SDXL Pony.
- Evaluacion comparativa de checkpoints por epoca: al publicar E1-E7 con nombres y hashes, permite analizar el efecto de las epocas en el sobreajuste y en la fidelidad del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta dos imagenes de muestra de E6 (retrato sonriente y personaje sentado con abrigo) generadas con Euler a, 24 pasos, CFG 6 y CLIP skip 2 a 832x1216, y aclara que no constituyen una matriz de evaluacion completa.

## Requisitos de hardware

- Tamanos: el checkpoint E6 ocupa 456 492 692 bytes (unos 435 MiB), coherente con un LoRA de rango 64 en precision fp16; el repo completo pesa 3,2 GB porque incluye las imagenes de muestra y los distintos checkpoints.
- VRAM para inferencia: no disponible como cifra oficial; al ser un LoRA sobre SDXL, la VRAM necesaria la determina sobre todo el modelo base SDXL, no el adaptador.
- GPU recomendadas: no se especifican; para SDXL a 832x1216 con 24 pasos son habituales tarjetas de gama alta, y las cuantizaciones del modelo base permiten ejecucion en GPUs de consumo.
- Cabe en GPU de consumo: la parte LoRA no anade carga notable; el limite lo marca el modelo base SDXL, no este adaptador.
- Opciones de despliegue: la libreria declarada es diffusers; el formato safetensors es compatible con las interfaces que cargan LoRA sobre SDXL (por ejemplo, la extension de LoRA de Automatic1111/Forge o ComfyUI), si bien el autor no documenta ninguna en concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nene-Lora (abbuibuibui) | LoRA de personaje | AutismMix Pony (SDXL) | No aplica | Sin benchmarks publicados | CreativeML OpenRAIL-M | Hugging Face, 0 descargas, 0 likes |
| Otros LoRA de personaje sobre SDXL Pony | LoRA de personaje | SDXL / Pony | No aplica | No disponible | Variable (muchos CreativeML OpenRAIL-M) | Comunidad de Hugging Face y Civitai |
| Modelos base SDXL Pony (AutismMix Pony, Confetti) | Modelo completo (difusion) | SDXL | No aplica | No disponible en la informacion | Variable | Hugging Face / Civitai, muy populares |
| Illustrious / WAI | Modelo completo (difusion) | SDXL | No aplica | No disponible en la informacion | Variable | Hugging Face / Civitai |

Nota: no se dispone de datos de rendimiento ni de parametros comparables en la informacion proporcionada; la comparativa se limita a categoria, base y disponibilidad.

## Limitaciones y advertencias

- Solo funciona sobre la linea AutismMix Pony; el autor advierte de que cargar estos archivos sobre Illustrious o MOSS puede dar resultados incorrectos.
- Se trata de una obra derivada hecha por fans, sin relacion oficial con los titulares de los derechos del personaje ni de la serie.
- Conjunto de entrenamiento muy pequeno (56 imagenes), con riesgo de sobreajuste y de rigidez en poses, angulos y fondos; los checkpoints por epoca publicados permiten elegir el punto de fidelidad deseado.
- No es un modelo de lenguaje: ni textos, ni codigo, ni tool calling; cualquier expectativa en ese sentido queda fuera de su ambito.
- Las leyendas de entrenamiento estan en ingles; el soporte de chino se declara a nivel de etiquetas del repositorio, no hay evidencia en la model card de prompts en chino.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (uso responsable, prohibicion de ciertos fines ilicitos y obligacion de propagar la licencia en derivados); conviene revisar los terminos antes de un uso comercial.
- El autor indica que el archivo sin numero (`nene.safetensors`) es E7 y no se recomienda; usar E6 (`nene-000006.safetensors`) a peso 1.0.
- No hay benchmarks ni evaluacion sistematica; las dos imagenes de muestra no son representativas de todos los prompts.
- Repositorio sin usuarios registrados (0 descargas, 0 likes), por lo que no hay validacion de la comunidad sobre la calidad o consistencia del LoRA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/Nene-Lora
- Documentacion en chino citada en la model card: ./README_zh.md (relativa al repositorio)
- Directorio de pesos de la linea Pony: `autism_pony/` (relativa al repositorio)
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
