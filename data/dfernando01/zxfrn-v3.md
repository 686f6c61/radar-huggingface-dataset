# dfernando01/zxfrn-v3

## Resumen

zxfrn-v3 es un LoRA (Low-Rank Adaptation) para Stable Diffusion XL entrenado sobre el modelo base Pony Diffusion V6 XL, publicado por el usuario dfernando01 en Hugging Face. Se distribuye como un unico fichero safetensors (`zxfrn_v3.safetensors`, repo de 0,2 GB) y se carga con la libreria diffusers, por lo que no es un modelo autonomo: requiere descargar y cargar Pony Diffusion V6 XL como checkpoint base para generar imagenes.

El adaptador esta pensado para text-to-image con una palabra de activacion (`zxfrn`) y se entreno durante 4.342 pasos a resolucion 1024, con rango LoRA (`dim`) 32, `alpha` 16 y descripciones de hasta 225 tokens. El autor recomienda aplicar el LoRA con una fuerza entre 0,6 y 1,0.

La relevancia practica de este repositorio es limitada: no tiene descargas ni "likes", no declara licencia ni idiomas, y la unica muestra publicada corresponde a contenido sexual explicito con la etiqueta `rating_safe` aplicada de forma incorrecta en todo el entrenamiento. Esto ultimo es un defecto conocido que el propio autor documenta y que compromete cualquier filtrado de seguridad basado en esa etiqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre difusion latente SDXL (checkpoint base Pony Diffusion V6 XL) |
| Parametros totales | No disponible (solo rango LoRA: dim 32, alpha 16) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (modelo de imagen); descripciones de entrenamiento de hasta 225 tokens |
| Tipos de cuantizacion | No disponible; pesos en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`zxfrn_v3.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de bajo rango sobre un UNet de difusion Stable Diffusion XL. El documento del repositorio indica que el entrenamiento consto de 4.342 pasos a 1024 px, con rango (`dim`) 32, `alpha` 16 y descripciones de hasta 225 tokens, bajo la palabra de activacion `zxfrn`. El modelo base declarado es `LyliaEngine/Pony_Diffusion_V6_XL`.

No se informa del dataset utilizado, del numero de imagenes, de la composicion de los datos, ni de si hubo tecnicas de refinamiento como DPO. El unico ejemplo de prompt incluido en la model card usa una fuerza de 1,0, 35 pasos de muestreo, CFG 7, semilla 1 y resolucion 1024x1024. El autor advierte de un fallo de etiquetado: todas las descripciones de entrenamiento se marcaron como `rating_safe`, incluidas las imagenes explicitas, por lo que esa etiqueta no actua como filtro de seguridad.

## Capacidades

- Generacion de imagenes text-to-image a traves de la canalizacion de diffusers, aplicando el LoRA sobre Pony Diffusion V6 XL.
- Activacion mediante la palabra clave `zxfrn`, con fuerza ajustable entre 0,6 y 1,0.
- Resolucion nativa de entrenamiento de 1024x1024.
- Compatibilidad con prompts negativos para el descarte de artefactos (anatomia incorrecta, manos o dedos de mas, texto, marcas de agua).
- No dispone de tool calling, razonamiento multi-paso, modo de pensamiento, vision ni audio: es exclusivamente un adaptador generativo de imagen.
- No se declaran capacidades multilingues; el prompt de ejemplo esta en ingles.

## Casos de uso

- Investigacion sobre ajuste fino de difusion: este repositorio sirve como referencia de configuracion LoRA (rango 32, alpha 16, 4.342 pasos a 1024) para estudiar como afecta ese rango al ajuste de un checkpoint SDXL en un nicho concreto.
- Ilustracion de caracteres estilizados: la combinacion de Pony Diffusion V6 XL con un LoRA de identidad permite generar variaciones consistentes de un personaje aplicando `zxfrn` con fuerza 0,6 a 1,0, util en previsualizacion de conceptos y guiones.
- Pruebas de pipelines de diffusers: carga del adaptador mediante la API de LoRA de diffusers para validar el flujo de carga, pesos y parametros de muestreo (CFG, pasos, semilla) en entornos de integracion continua.
- Auditoria de seguridad en generacion de imagen: el fallo de etiquetado `rating_safe` documentado lo convierte en un caso de estudio util para evaluar filtros basados en etiquetas y disenar clasificadores que no dependan de metadatos del entrenamiento.
- Generacion de material de referencia para ilustracion de adultos: el LoRA esta entrenado y documentado para contenido explicito, por lo que solo resulta aplicable en entornos con verificacion de edad y politica de contenido adecuada.
- Evaluacion de prompts negativos: el ejemplo del autor permite estudiar como los prompts negativos con `score_4`, `score_5`, `score_6` mitigan artefactos anatomicos y texto en modelos derivados de Pony.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas cuantitativas de calidad (FID, CLIP-score ni evaluaciones humanas) mas alla de la muestra generada con 35 pasos, CFG 7 y semilla 1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al cargar el LoRA sobre Pony Diffusion V6 XL se heredan los requisitos de SDXL.
- Peso del adaptador: el repositorio ocupa 0,2 GB, frente a los aproximadamente 6,5 GB en fp16 del checkpoint SDXL completo.
- GPU recomendadas: no disponibles para el adaptador; en general SDXL se ejecuta holgadamente en A100, H100 o L40S y en tarjetas de 16-24 GB como RTX 4090, RTX 4080 o RTX 3090.
- Cabe en GPU de consumo: si, el adaptador por si solo es minimo; el limite lo impone el checkpoint base SDXL en 16-24 GB de VRAM.
- Opciones de despliegue: diffusers (libreria declarada), Automatic1111/Forge o ComfyUI con soporte de LoRA sobre SDXL, y conversiones a formato compatible con llama.cpp no aplican por ser un modelo de difusion.
- Latencia y throughput: no disponibles. El autor indica 35 pasos de muestreo por imagen, lo cual da una orientacion sobre coste computacional.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zxfrn-v3 | LoRA | Pony Diffusion V6 XL | hasta 225 tokens en entrenamiento | no disponible | Hugging Face, 0 descargas |
| Pony Diffusion V6 XL (LyliaEngine) | Checkpoint SDXL | SDXL | no disponible | no disponible | Hugging Face |
| LoRA SDXL genericos de la comunidad | LoRA | SDXL | variable | variable segun autor | Hugging Face |

No se dispone de datos comparativos de rendimiento numerico entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no especifica condiciones de uso; no hay garantia de uso comercial ni de redistribucion. Ademas, las obligaciones del modelo base del que deriva el LoRA pueden aplicar.
- Etiquetado defectuoso: el autor confirma que todas las descripciones se marcaron `rating_safe`, incluidas imagenes explicitas; la etiqueta no es fiable como control de contenido.
- Contenido explicito en la documentacion: el prompt de ejemplo y la muestra publicada son material sexual, lo que limita su uso a entornos con politica de contenido y verificacion de edad.
- Sin metricas de calidad: no hay benchmarks, evaluaciones humanas ni pruebas de robustez ante prompts fuera de distribucion.
- Sin idiomas declarados: toda la evidencia disponible usa prompts en ingles, y no hay datos sobre el comportamiento con castellano.
- Riesgo de alucinacion y artefactos: los modelos de difusion derivados de Pony suelen producir artefactos anatomicos y texto ilegible, algo que el propio autor intenta mitigar con prompts negativos.
- Sesgos: no se han publicado analisis de sesgo de genero, etnia o representacion demografica para este adaptador.
- Adopcion nula: 0 descargas y 0 "likes" en el momento de la consulta; no hay evidencia externa de uso en produccion ni soporte del autor.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/dfernando01/zxfrn-v3
- Modelo base declarado: https://huggingface.co/LyliaEngine/Pony_Diffusion_V6_XL
