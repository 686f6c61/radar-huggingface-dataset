# abbuibuibui/Kanade-Lora

## Resumen

Kanade-Lora es un LoRA de personaje no oficial para Kanade, personaje de la serie *BOFURI: I Don't Want to Get Hurt, so I'll Max Out My Defense*, publicado por el usuario abbuibuibui en Hugging Face. El adaptador se ha entrenado sobre la linea AutismMix Pony, un modelo base SDXL orientado a ilustracion anime, y se distribuye en la libreria `diffusers` con pesos en formato safetensors.

El repositorio contiene unicamente la variante AutismMix Pony (carpeta `autism_pony/`); segun la model card, los archivos para WAI/Illustrious y MOSS-Image se anadiran mas adelante en la raiz y en `moss/`, respectivamente. El checkpoint recomendado por el autor es `kanade-000006.safetensors` (E6) con fuerza 1.0, entrenado durante 7 epocas sobre 50 imagenes fijas con rango 64 y alpha 32.

Su relevancia es limitada: se trata de un adaptador de nicho para generacion de imagenes de un personaje concreto, con 0 descargas y 0 likes en el momento de la consulta, y sin evaluacion cuantitativa publicada. Es util para quien necesite reproducir el personaje en flujos SDXL/Pony, no como modelo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea AutismMix Pony); red de difusion con adaptadores de bajo rango |
| Parametros totales | No disponible (adaptador LoRA; rank 64 / alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh (etiquetas de prompt y documentacion) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (checkpoint E6: 456.493.652 bytes) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 32 aplicado sobre la linea AutismMix Pony de SDXL. El entrenamiento empleo 50 imagenes fijas con 3 repeticiones por imagen, 7 epocas y 343 pasos de optimizador. Las leyendas (captions) estan redactadas en prosa en lenguaje natural, sin token de atuendo separado: la ropa se describe directamente en el prompt.

El autor identifica el personaje mediante la descripcion corta "short red hair, red eyes, red and white hat". Los archivos `kanade-000001` a `kanade-000006` corresponden a las epocas E1 a E6; el archivo sin numerar `autism_pony/kanade.safetensors` corresponde a E7 y no esta recomendado. No se documentan datos sobre composicion del dataset, tecnicas de regularizacion ni procesos de RLHF/DPO (no aplicables a un LoRA de difusion).

## Capacidades

- Generacion de imagenes de personaje (Kanade de BOFURI) sobre modelos base de la linea AutismMix Pony.
- Control de atuendo mediante descripcion en lenguaje natural (por ejemplo, abrigo rojo y blanco o uniforme escolar).
- Control de encuadre y composicion mediante prompts (plano medio, mirando al espectador).
- Soporte de prompts negativos para excluir atributos incorrectos del personaje (color de pelo, ojos, genero).
- Generacion en resolucion 832x1216 con muestreador Euler a, 24 pasos, CFG 6 y CLIP skip 2, segun la receta del autor.
- Documentacion bilingue en ingles y chino.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un adaptador de difusion.

## Casos de uso

- Ilustracion de fan art: generar imagenes de Kanade en poses y encuadres variados usando el prompt de activacion documentado, con el checkpoint E6 a fuerza 1.0.
- Creacion de variantes de vestuario: describir en el prompt atuendos concretos (abrigo, uniforme escolar) sin necesidad de tokens adicionales, gracias al etiquetado en prosa.
- Produccion de hojas de personaje: combinar el LoRA con prompts de plano medio para obtener referencias consistentes del personaje.
- Integracion en pipelines de difusion: cargar el safetensors con `diffusers` y aplicar el adaptador sobre AutismMix Pony o AutismMix Confetti en un flujo automatizado de generacion por lotes.
- Prototipado de escenas nocturnas o ambientaciones: usar los prompts de ejemplo del autor (escena nocturna) como base para composiciones mas complejas.
- Filtrado de atributos erroneos: emplear el prompt negativo documentado para evitar confusiones con otros personajes de la serie (pelo azul claro, ojos azules, etc.).
- Experimentacion comparativa de checkpoints: evaluar E1-E6 y E7 para estudiar la evolucion del ajuste al personaje a lo largo de las epocas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye cuatro imagenes de muestra del checkpoint E6 y advierte explicitamente de que no constituyen una matriz de evaluacion completa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador E6 ocupa 456.493.652 bytes (aproximadamente 0,46 GB) y se suma a los requisitos del modelo base SDXL/Pony.
- GPU recomendadas: no disponibles en la informacion proporcionada; al tratarse de un LoRA sobre SDXL, la VRAM dependera del modelo base empleado.
- Cabe en GPU de consumo: no confirmado en la documentacion; depende del modelo base SDXL y de la precision usada.
- Opciones de despliegue: `diffusers` (libreria declarada en el repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles.
- Ajustes de inferencia documentados: 832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kanade-Lora (abbuibuibui) | LoRA sobre SDXL Pony | No disponible (rank 64 / alpha 32) | No aplica | Sin benchmarks publicados | creativeml-openrail-m | Hugging Face, 0 descargas |
| Otros LoRA de personaje sobre AutismMix Pony | LoRA sobre SDXL Pony | No disponible | No aplica | No disponible | Variable | No disponible |
| AutismMix Pony (modelo base) | SDXL fine-tuned | No disponible en esta ficha | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos verificables de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo contiene la linea AutismMix Pony: el autor advierte de que no se carguen estos archivos sobre Illustrious ni MOSS.
- El archivo `autism_pony/kanade.safetensors` corresponde a E7 y no es el recomendado; usar E6 (`kanade-000006.safetensors`).
- Las imagenes de muestra se generaron sobre AutismMix Confetti, no sobre el checkpoint exacto de entrenamiento, por lo que el comportamiento puede variar.
- Evaluacion muy limitada: solo cuatro imagenes seleccionadas, sin matriz de pruebas ni metricas.
- Riesgo de deriva hacia otros personajes si no se aplica el prompt negativo documentado.
- Sin datos sobre sesgos del adaptador; al ser un LoRA de personaje anime, hereda los sesgos y limitaciones del modelo base.
- Licencia creativeml-openrail-m: restringe usos comerciales y requiere revisar sus terminos antes de produccion.
- Es un derivado hecho por fans, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Repositorio recien creado (29 de diciembre de 2026) y sin validacion de la comunidad (0 descargas, 0 likes).

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/Kanade-Lora
- README en chino referenciado en la model card: `README_zh.md` (dentro del repositorio)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
