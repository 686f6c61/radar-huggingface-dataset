# abbuibuibui/OukaShiunji-Lora

## Resumen

OukaShiunji-Lora es una LoRA de personaje no oficial para el modelo de difusion SDXL, entrenada sobre la linea AutismMix Pony por el usuario abbuibuibui. Reproduce a Ouka Shiunji, personaje de la serie *The Shiunji Family Children*, y se distribuye como un adaptador de bajo rango (rank 64, alpha 32) que se carga sobre la base AutismMix Pony mediante la libreria diffusers.

El repositorio, de 3,2 GB, aloja actualmente unicamente los pesos de la linea AutismMix Pony bajo el directorio `autism_pony/`. El archivo recomendado es `ouka-000006.safetensors` (checkpoint E6, unos 456 MB), pensado para usarse con peso 1.0. El entrenamiento se hizo con 56 imagenes fijas, 3 repeticiones y 7 epocas (385 pasos de optimizador).

Es relevante para desarrolladores que construyen pipelines de generacion de imagenes de personajes con SDXL: la LoRA sigue la convencion de Pony (etiquetas de calidad `score_9`, `score_8_up`, etc.) y las captions en prosa natural, aunque el alcance es muy acotado y no se han publicado benchmarks ni evaluaciones cuantitativas. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL, disenada para la base AutismMix Pony; rank 64, alpha 32 |
| Parametros totales | no disponible (adaptador LoRA; peso del archivo E6: 456.500.100 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision nativa del adaptador) |
| Idiomas soportados | en, zh (captions y documentacion) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (compatible con diffusers) |

## Arquitectura y entrenamiento

LoRA de personaje de bajo rango (rank 64, alpha 32) aplicada sobre el modelo base SDXL AutismMix Pony, con la linea de captions de Pony (etiquetas `score_9`, `score_8_up`, `score_7_up`, `source_anime`). Los pesos estan entrenados exclusivamente para AutismMix Pony y el propio autor advierte de que no deben cargarse sobre Illustrious ni sobre MOSS. Las imagenes de muestra se generaron sobre AutismMix Confetti.

El entrenamiento utilizo 56 imagenes fijas con 3 repeticiones y 7 epocas, completando 385 pasos de optimizador. Las captions son texto en prosa en lenguaje natural; no existe un token especifico de vestuario aparte del token de personaje `ouka`, y la identidad visual se ancla en "long pink hair, blue eyes". Cuando se omite el color de ojos en el prompt (ojos cerrados), este no se describe. El checkpoint recomendado es E6 (`ouka-000006.safetensors`), con SHA-256 `bfc929f44f4c68b94e1cdf3c2ddab5d74e546942857ff88132291c192f569956`.

## Capacidades

- Generacion de imagenes de personaje a partir de la identidad visual Ouka Shiunji (pelo rosa largo, ojos azules).
- Compatible con el ecosistema de prompts Pony/SDXL (etiquetas de calidad y negativos de control de estilo).
- Uso mediante la libreria diffusers cargando el adaptador LoRA sobre la base AutismMix Pony.
- Captions en prosa natural que permiten describir vestuario y escena directamente en el prompt.
- Idiomas de conversion y documentacion: ingles y chino.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multistep ni vision multimodal.
- No soporta otros modelos base fuera de la linea AutismMix Pony (no apto para Illustrious ni MOSS).

## Casos de uso

- Generacion de ilustraciones de fan art del personaje: cargar `ouka-000006.safetensors` sobre AutismMix Pony con peso 1.0 y prompts con las etiquetas Pony y el token `ouka` para obtener retratos consistentes.
- Prototipado de personajes para proyectos artisticos: usar la LoRA como base de identidad visual en iteraciones de diseno de escenas y vestuario descritos en el prompt.
- Aplicaciones de creacion de avatares o perfiles ilustrados: generar retratos en resoluciones como 832x1216 con parametros recomendados (Euler a, 24 pasos, CFG 6, CLIP skip 2).
- Integracion en pipelines de generacion por lotes con diffusers: automatizar la produccion de imagenes de muestra manteniendo la identidad del personaje mediante prompts consistentes.
- Investigacion sobre adaptadores LoRA de bajo rango: objeto de estudio para analizar el efecto del rank (64), alpha (32) y el numero de pasos de optimizador (385) en la fidelidad del personaje.
- Pruebas de compatibilidad de LoRAs de personaje: verificar la portabilidad de adaptadores entrenados en AutismMix Pony frente a otros derivados SDXL (como Confetti, usado en las muestras).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser una LoRA que se suma a SDXL, el requisito depende del modelo base AutismMix Pony y de la resolucion de salida (las muestras usan 832x1216).
- GPU recomendadas: no disponibles en la model card; por el peso del adaptador (456 MB) y la base SDXL, se ejecuta en GPUs CUDA con la memoria suficiente para SDXL.
- Cabe en consumer GPU: no disponible (no se especifican requisitos).
- Opciones de despliegue: diffusers (libreria declarada); el formato safetensors y los pesos bajo `autism_pony/` permiten su carga como adaptador LoRA.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| abbuibuibui/OukaShiunji-Lora | LoRA de personaje | SDXL (AutismMix Pony) | no aplica | sin benchmarks publicados | creativeml-openrail-m | Hugging Face, 0 descargas / 0 likes |
| AutismMix Pony | Checkpoint Base SDXL | SDXL | no aplica | no disponible | no disponible | no disponible |
| AutismMix Confetti | Checkpoint Base SDXL | SDXL | no aplica | no disponible | no disponible | no disponible |
| Otras LoRAs de personaje de la misma autora | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay comparativas cuantitativas publicadas con otras LoRAs de personaje en la informacion disponible.

## Limitaciones y advertencias

- Es un derivado fan-made no oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Solo contiene pesos para la linea AutismMix Pony; el propio autor advierte de que no deben cargarse sobre Illustrious ni sobre MOSS. Los archivos de WAI/Illustrious y MOSS se indican como pendientes ("later").
- El checkpoint `autism_pony/ouka.safetensors` sin numerar corresponde a E7 y no es el archivo recomendado; el recomendado es E6 (`ouka-000006`).
- Dataset muy pequeno (56 imagenes, 3 repeticiones, 7 epocas): riesgo de sobreajuste y de limitada generalizacion fuera de las poses y estilos de las muestras.
- No hay token de vestuario separado; la indumentaria debe describirse en el prompt, por lo que la fidelidad de vestuario depende del texto.
- Las captions y la documentacion estan en ingles y chino; no hay version en castellano.
- La licencia creativeml-openrail-m impone condiciones de uso comercial y restricciones de redistribucion; hay que revisarla antes de comercializar resultados o integrar la LoRA en productos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion comunitaria.
- Riesgo de alucinaciones visuales: la LoRA puede generar artefactos propios de SDXL en manos, texto o fondos no cubiertos en las 56 imagenes de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abbuibuibui/OukaShiunji-Lora
- README en chino referenciado por la model card: `./README_zh.md` (relativo al repositorio, sin URL absoluta disponible)
- Muestras locales: `./showcase_autism_pony/01_face_calm.png`, `./showcase_autism_pony/08_pink_jacket.png`, `./showcase_autism_pony/11_rain.png` (relativos al repositorio)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada
