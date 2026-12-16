# abbuibuibui/Aqua-Lora

## Resumen

Aqua-Lora es un LoRA de personaje para modelos de difusion SDXL, concretamente entrenado sobre la base waiIllustriousSDXL v17 (familia Illustrious/NoobAI). Lo desarrolla el usuario abbuibuibui y reproduce a Aqua, personaje de la serie KonoSuba. El repositorio incluye tres linajes de LoRA distintos: el original WAI/Illustrious en la raiz, una variante para AutismMix Pony en el directorio `autism_pony/` y otra para MOSS-Image en `moss/`. No es un modelo de lenguaje, sino un adaptador de pesos para generacion de imagenes anime.

El LoRA resuelve la generacion consistente de un personaje concreto con identidad y vestuario controlables mediante tokens de disparo (`aqua_konosuba` para identidad y tokens especificos para cada atuendo). El repositorio conserva todos los checkpoints unicos de dos rondas de entrenamiento y recomienda R2E6 (`aqua_rE5S846-000006.safetensors`) a fuerza 0.8 como opcion por defecto, tras una evaluacion comparativa de 120 imagenes en 10 escenas fijas.

El tamano del repositorio es de 6.5 GB, con licencia CreativeML OpenRAIL-M y soporte de prompts en ingles y chino. Es relevante para quienes generan fan art o ilustraciones de personajes anime con SDXL y necesitan un adaptador afinado con documentacion de evaluacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (base waiIllustriousSDXL v17; variantes para AutismMix Pony y MOSS-Image) |
| Parametros totales | no disponible (adaptador LoRA; el archivo recomendado es `aqua_rE5S846-000006.safetensors`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | en, zh (prompts y documentacion) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de bajo rango aplicado sobre un modelo de difusion SDXL. El entrenamiento se realizo sobre waiIllustriousSDXL v17, con las imagenes y captions publicados en el dataset `abbuibuibui/Aqua-Dataset`. Las captions usaron `keep_tokens = 2`, lo que permite separar el token de identidad (`aqua_konosuba`) de los tokens de vestuario (`aqua_konosuba_standard_outfit`, `aqua_konosuba_white_dress`, `aqua_konosuba_travel_cloak`, `aqua_konosuba_sleepwear`).

El repositorio documenta dos rondas de entrenamiento con reanudacion, conservando ocho checkpoints unicos (R1E1 a R1E4, R1Final, R2E5, R2E6 y R2Final). La seleccion del checkpoint por defecto se baso en una evaluacion en dos fases: cribado a fuerza 0.8 en tres escenas y una matriz de 10 escenas fijas por 4 fuerzas (0.4, 0.6, 0.8 y 1.0) para los tres candidatos finalistas, con 120 salidas directas. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al no ser aplicables a un modelo de difusion.

## Capacidades

- Generacion de imagenes anime del personaje Aqua (KonoSuba) con identidad consistente.
- Control de vestuario mediante tokens especificos: vestido de diosa estandar, vestido blanco, capa de viaje y ropa de dormir.
- Funciona sobre modelos de la familia Illustrious/NoobAI y tiene variantes para AutismMix Pony y MOSS-Image.
- Soporte de prompts en ingles y chino.
- Compatible con pipelines de diffusers y con interfaz tipo Automatic1111/ComfyUI mediante etiquetas LoRA.
- Ajuste de fuerza del adaptador (0.4 a 1.0) para equilibrar identidad y composicion.
- Compatible con ADetailer si se incluyen los tokens de identidad y rasgos faciales en el prompt de cara.

## Casos de uso

- Generacion de fan art de personaje: usar `aqua_konosuba` junto con el token de vestuario y la receta recomendada (Euler a, 28 pasos, CFG 4.5, CLIP skip 2, 832x1216) para obtener retratos y cuerpos completos consistentes.
- Ilustracion de escenas narrativas: combinar el token de identidad con prompts de escena (calle nocturna, interior, etc.) para mantener la coherencia del personaje entre paneles de una historia.
- Creacion de hojas de personaje: generar variantes de vestuario controladas por tokens para construir una referencia visual del personaje.
- Prototipado de portadas o banners para proyectos de fans: el LoRA permite iterar rapidamente sobre composiciones con un personaje reconocible.
- Integracion en pipelines de diffusers: el formato safetensors y la libreria diffusers permiten cargar el adaptador en scripts de generacion por lotes.
- Experimentacion comparativa de checkpoints: el repositorio incluye ocho checkpoints y matrices de evaluacion para estudiar el efecto de la fuerza del LoRA y del epoch en la fidelidad de identidad.
- Uso en modelos derivados: las variantes para AutismMix Pony y MOSS-Image permiten reutilizar el personaje en otras familias de SDXL, siempre que no se mezclen bases ni prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye evaluaciones cualitativas (matrices de imagenes por epoch y fuerza) y una recomendacion de R2E6 a fuerza 0.8, pero no metricas numericas estandarizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base SDXL sobre el que se aplique el LoRA (tipicamente 8-12 GB en tarjetas consumer con optimizaciones).
- GPU recomendadas: no disponible; al ser un LoRA sobre SDXL, se aplican los requisitos del modelo base.
- Compatibilidad con GPU consumer: no disponible de forma explicita, pero el uso de SDXL con LoRA es viable en GPUs consumer con VRAM suficiente para el modelo base.
- Opciones de despliegue: diffusers (libreria declarada), y por extension del formato safetensors, interfaces compatibles con LoRA de SDXL como Automatic1111 o ComfyUI (no confirmado en la informacion).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un derivado hecho por fans, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (uso responsable, prohibicion de usos daninos); revisar los terminos antes de uso comercial.
- El repositorio contiene tres linajes de LoRA con bases distintas; mezclar bases o prompts entre linajes produce resultados incorrectos.
- A fuerza 0.4 la identidad se reconoce pero el vestido blanco sale verdoso; a fuerza 1.0 suele recortar el cuello en primeros planos.
- Los checkpoints de la ronda 1 presentan defectos documentados (vestido blanco verdoso, pelo sucio en recortes de cara, lazos debiles).
- Riesgo de deriva de identidad fuera de las escenas evaluadas; la evaluacion se limita a 10 escenas fijas.
- No hay datos de sesgos, alucinacion ni rendimiento en produccion al no ser un modelo de lenguaje.
- El LoRA esta orientado a un unico personaje y vestuarios concretos; no es un modelo generalista.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/Aqua-Lora
- Dataset: https://huggingface.co/datasets/abbuibuibui/Aqua-Dataset
- README en chino: ./README_zh.md (referenciado en la model card)
- Evaluacion comparativa en chino: ./evaluation/横向测评记录.md (referenciado en la model card)
