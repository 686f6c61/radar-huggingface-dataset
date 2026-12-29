# abbuibuibui/Mii-Lora

## Resumen

Mii-Lora es un LoRA de personaje para modelos de difusion Stable Diffusion XL (SDXL), concretamente entrenado sobre la linea AutismMix Pony. Lo publica el usuario abbuibuibui en Hugging Face y reproduce a Mii, personaje de la serie anime *BOFURI: I Don't Want to Get Hurt, so I'll Max Out My Defense*. El repositorio ocupa 3,2 GB e incluye pesos en formato safetensors bajo el subdirectorio `autism_pony/`, con la version E6 (`mii-000006.safetensors`, 456.494.460 bytes) marcada como recomendada por el autor.

El modelo resuelve un caso muy concreto: generar imagenes consistentes de un personaje concreto (pelo largo rojo, cinta negra en la cabeza, ojos rojos) sobre checkpoints derivados de Pony Diffusion, sin necesidad de reentrenar el modelo base. Es relevante para la comunidad de generacion de imagenes porque los LoRA de personaje permiten fijar identidad visual con pocos recursos de entrenamiento (54 imagenes, 7 epocas, 371 pasos de optimizador) y se pueden combinar con otros LoRA y estilos en pipelines de difusion.

El autor advierte explicitamente de que los pesos actuales solo son compatibles con la linea AutismMix Pony y no deben cargarse sobre Illustrious ni MOSS. Es un derivado hecho por fans, no un producto oficial, y la licencia es CreativeML OpenRAIL-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea AutismMix Pony); red de adaptacion de bajo rango sobre el UNet del modelo base |
| Parametros totales | no disponible (LoRA con rank 64 y alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (prompts y documentacion) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (subdirectorio `autism_pony/`) |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 64 con alpha 32 aplicado sobre un checkpoint SDXL de la familia AutismMix Pony. El entrenamiento se realizo con 54 imagenes fijas (stills), 3 repeticiones por imagen, 7 epocas y un total de 371 pasos de optimizador. Las leyendas (captions) son prosa en lenguaje natural, sin token de activacion separado para la ropa; el autor indica que la identidad se describe mediante "long red hair, black headband, red eyes" y que para prompts con ojos cerrados se omite el color de ojos.

El repositorio contiene varias versiones: `mii-000001` hasta `mii-000006` corresponden a E1-E6, y el archivo sin numerar `autism_pony/mii.safetensors` corresponde a E7, que el autor senala como no recomendado. La version recomendada es E6 a fuerza 1.0, con SHA-256 `6ccf197393e03042cafe44e36323c3f5554e0458ff5ce7d480310dadfca16e9e`. El autor menciona que en el futuro se anadiran archivos WAI/Illustrious en la raiz y archivos MOSS-Image en `moss/`, pero no estan disponibles actualmente.

## Capacidades

- Generacion de imagenes de un personaje concreto (Mii de BOFURI) sobre checkpoints AutismMix Pony.
- Control de identidad visual mediante prompt (pelo largo rojo, cinta negra, ojos rojos).
- Compatibilidad con prompts en lenguaje natural en ingles y chino.
- Combinacion con otros LoRA y estilos propios de la familia Pony (tags `score_9`, `score_8_up`, `score_7_up`, `source_anime`).
- No dispone de capacidades de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso: es exclusivamente un adaptador de difusion.

## Casos de uso

- Ilustracion de fan art de BOFURI: generar imagenes de Mii con receta de prompt documentada (`score_9, score_8_up, score_7_up, source_anime, 1girl, solo, mii, long red hair, black headband, red eyes, ...`) sobre AutismMix Confetti, que es el checkpoint usado en las imagenes de muestra.
- Creacion de hojas de personaje consistentes: usar E6 a fuerza 1.0 en resolucion 832x1216 con Euler a, 24 pasos, CFG 6 y CLIP skip 2 para mantener coherencia facial entre tomas (rostro, capa superior, iluminacion roja, etc.).
- Prototipado rapido de escenas para proyectos de fan fiction o comics: combinar el LoRA con prompts de escena (sentada en el cielo, orbes de fuego) y estilos de iluminacion.
- Integracion en pipelines de difusion con `diffusers`: cargar el adaptador desde el subdirectorio `autism_pony/` y aplicarlo a un pipeline SDXL/Pony para generacion por lotes.
- Experimentacion con tecnicas de LoRA de personaje: el repositorio documenta hiperparametros (rank 64, alpha 32, 54 imagenes, 7 epocas, 371 pasos) utiles como referencia para quien quiera entrenar adaptadores similares.
- Evaluacion de compatibilidad entre checkpoints derivados de Pony: comparar resultados de E1-E6 frente a E7 para decidir que version usar en produccion de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta cinco imagenes de muestra renderizadas con E6 a fuerza 1.0 en AutismMix Confetti (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2), que no constituyen una matriz de evaluacion completa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el LoRA; depende del checkpoint SDXL base sobre el que se aplique (tipicamente 8-12 GB para inferencia en precision FP16 en SDXL).
- GPU recomendadas: no disponible en la informacion proporcionada; para SDXL se suelen usar RTX 3060 12 GB o superiores, RTX 4090, A100 o H100, pero el autor no lo especifica.
- Compatibilidad con GPU de consumo: no confirmada por el autor; el LoRA en si ocupa unos 456 MB (E6), por lo que el cuello de botella es el modelo base.
- Opciones de despliegue: `diffusers` (libreria declarada), y en general cualquier runtime compatible con LoRA SDXL (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mii-Lora (abbuibuibui) | LoRA de personaje sobre SDXL / AutismMix Pony | rank 64, alpha 32 (E6: 456 MB) | no aplica | creativeml-openrail-m | Hugging Face, 0 descargas, 0 likes |
| LoRA de personaje genericos de Pony Diffusion | LoRA de personaje sobre SDXL | no disponible | no aplica | variable (habitualmente CreativeML OpenRAIL-M) | no disponible en la informacion |
| Checkpoint AutismMix Pony / Confetti | Modelo base SDXL | no disponible | no aplica | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con otros LoRA de personaje en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el autor advierte de que los pesos actuales solo funcionan con la linea AutismMix Pony y no deben cargarse sobre Illustrious ni MOSS.
- Version recomendada: usar E6 (`autism_pony/mii-000006.safetensors`) a fuerza 1.0; el archivo `autism_pony/mii.safetensors` (E7) no es el recomendado.
- Sin token de activacion para ropa: la vestimenta debe describirse en el prompt en lenguaje natural.
- Dataset muy pequeno (54 imagenes, 371 pasos): riesgo de sobreajuste y de generalizacion limitada a poses, angulos o expresiones no vistas.
- Las imagenes de muestra son solo cinco y no constituyen una evaluacion completa; no hay benchmarks publicados.
- Riesgo de sesgos y de alucinacion visual propio de los modelos de difusion SDXL/Pony, no evaluado por el autor.
- Restricciones de licencia: CreativeML OpenRAIL-M impone condiciones de uso (uso comercial permitido con restricciones de la licencia OpenRAIL); el personaje y la obra original pertenecen a sus titulares, y el modelo es un derivado hecho por fans, no un producto oficial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 2026-12-29, sin historial de mantenimiento.
- El propio autor anuncia cambios futuros (WAI/Illustrious en la raiz, MOSS-Image en `moss/`) que aun no estan disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/Mii-Lora
- README en chino referenciado por el autor: ./README_zh.md (relativo al repositorio)
- Subdirectorio de pesos: `autism_pony/` dentro del repositorio
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
