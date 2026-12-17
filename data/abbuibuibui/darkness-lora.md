# abbuibuibui/Darkness-Lora

## Resumen

Darkness-Lora es un LoRA de personaje para modelos de difusion SDXL, concretamente entrenado sobre el checkpoint waiIllustriousSDXL v17 (familia Illustrious / NoobAI). Lo publica el usuario abbuibuibui en Hugging Face y representa al personaje Darkness (Lalatina Dustiness Ford) de la serie KonoSuba. No es un modelo de lenguaje: es un adaptador de bajo rango que se carga sobre un modelo base SDXL para generar imagenes del personaje con alta fidelidad de identidad.

El repositorio incluye tres linajes distintos de LoRA en subcarpetas: el original para WAI/Illustrious en la raiz, una variante para AutismMix Pony en `autism_pony/` y otra para MOSS-Image en `moss/`. Cada linaje requiere su propio modelo base y sus propios prompts, y no deben mezclarse. El autor publica siete checkpoints formales de epoch (E1-E7) y recomienda E6 con fuerza 0.8 como ajuste por defecto.

El modelo es relevante para la comunidad de generacion de imagenes anime porque documenta un proceso de evaluacion comparativa relativamente riguroso (120 imagenes en 10 escenas y 4 intensidades) y porque separa tokens de identidad y de vestuario, lo que facilita controlar la apariencia del personaje sin contaminar la ropa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL / Illustrious |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | en, zh (prompts y documentacion) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (libreria diffusers) |

Datos adicionales del repositorio: tamano total de 6,3 GB, 278 descargas, 0 likes, modelo base `waiIllustriousSDXL-v17`, dataset de entrenamiento `abbuibuibui/Darkness-Dataset`.

## Arquitectura y entrenamiento

Se trata de un LoRA de personaje, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de atencion y proyeccion de un modelo de difusion SDXL. El modelo base es waiIllustriousSDXL v17, un checkpoint de la familia Illustrious (derivada de SDXL y orientada a ilustracion anime). El LoRA no modifica la arquitectura del UNet ni del VAE; solo anade adaptadores entrenados para asociar los tokens de disparo con la identidad y el vestuario del personaje.

El entrenamiento se realizo sobre el dataset `abbuibuibui/Darkness-Dataset`, con captions que usan `keep_tokens = 2`. El autor separa un token de identidad (`darkness_konosuba`) y varios tokens de vestuario (`darkness_konosuba_armor_outfit`, `darkness_konosuba_white_dress`, `darkness_konosuba_dark_casual`, `darkness_konosuba_black_top_orange_skirt`, `darkness_konosuba_maid_outfit`). No se especifican el numero de imagenes, el numero de pasos de entrenamiento, la tasa de aprendizaje ni si hubo tecnicas adicionales como regularizacion o dropout. El autor publica siete epochs formales (E1-E7) y descarta los checkpoints intermedios de reanudacion.

## Capacidades

- Generacion de imagenes de personaje anime con identidad consistente de Darkness (rubia, ojos azules, pelo largo, ahoge, horquillas rojas en X).
- Control de vestuario mediante tokens especificos: armadura de paladin, vestido blanco formal, ropa casual oscura, top negro con falda naranja y uniforme de doncella.
- Compatibilidad con modelos de la familia Illustrious y NoobAI, y variantes separadas para AutismMix Pony y MOSS-Image.
- Funciona con prompts en ingles y en chino (la documentacion incluye un README en chino).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto: es exclusivamente un adaptador de generacion de imagenes.
- No tiene modo de pensamiento ni capacidades de vision o audio.

## Casos de uso

- Generacion de fan art de personaje: el LoRA permite producir ilustraciones de Darkness con identidad estable usando el token `darkness_konosuba` y un token de vestuario, con ajustes recomendados de Euler a, 28 pasos, CFG 4.5, CLIP skip 2 y resolucion 832x1216.
- Creacion de hojas de personaje y referencias visuales: al separar identidad y vestuario, se pueden generar variantes de ropa manteniendo el rostro y el peinado, util para diseno de personajes o fichas de referencia.
- Ilustracion para proyectos derivados de KonoSuba: el LoRA sirve para producir escenas coherentes con el personaje en contextos como armadura de paladin o vestido formal, con control de la fuga de ropa entre tokens.
- Pruebas de comparacion de checkpoints: el repositorio documenta una evaluacion horizontal con 120 imagenes en 10 escenas y 4 intensidades, util como referencia metodologica para evaluar LoRAs de personaje.
- Integracion en pipelines de diffusers: al estar en formato safetensors y libreria diffusers, se puede cargar en scripts de Python con `load_lora_weights` para generacion por lotes.
- Experimentacion con fuerza de LoRA: el autor documenta el efecto de las intensidades 0.4, 0.6, 0.8 y 1.0, lo que permite calibrar el equilibrio entre fidelidad de identidad y saturacion o fuga de vestuario.
- Uso en interfaces como Automatic1111, ComfyUI o Forge: el formato safetensors y la sintaxis `<lora:nombre:peso>` son compatibles con las interfaces habituales de SDXL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. El autor incluye una evaluacion cualitativa comparativa entre los epochs E1-E7 y entre las intensidades 0.4, 0.6, 0.8 y 1.0, con 120 imagenes generadas en 10 escenas fijas, pero no se reportan metricas cuantitativas como FID, CLIP score ni similitud de identidad.

La evaluacion cualitativa concluye que E6 es el checkpoint recomendado a fuerza 0.8, con el mejor equilibrio entre retrato, armadura, vestido blanco, escena sentada y calle nocturna. E5 es una alternativa con vestido blanco ligeramente mas seguro a 1.0, y E7 es muy similar a E6 pero con mas fuga de armadura en vestido blanco a 1.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Al ser un LoRA sobre SDXL, los requisitos son los del modelo base SDXL (tipicamente 8-12 GB en fp16 para generacion a 832x1216, y menos con optimizaciones).
- GPU recomendadas: no disponible en la informacion. Por el modelo base SDXL, son adecuadas GPU consumer de gama alta como RTX 3090, RTX 4090 o superiores, y GPU de datacenter como A100 o H100.
- Cabe en GPU consumer: previsiblemente si, en GPU con al menos 8-12 GB de VRAM, aunque el dato no esta confirmado en la ficha del autor.
- Opciones de despliegue: diffusers (libreria declarada), y por compatibilidad de formato safetensors, interfaces habituales de SDXL como Automatic1111, ComfyUI o Forge. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el LoRA se compara implicitamente con otros LoRAs de personaje de la familia Illustrious/NoobAI y con las variantes del mismo personaje en AutismMix Pony y MOSS-Image incluidas en el propio repositorio, pero no se aportan metricas ni tablas comparativas con terceros.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darkness-Lora (E6) | no disponible | no aplica | evaluacion cualitativa, sin metricas | creativeml-openrail-m | Hugging Face |
| Alternativas de la misma categoria | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un derivado fan-made no oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- La licencia creativeml-openrail-m impone restricciones de uso comercial y requiere revisar sus terminos antes de usar el modelo en productos.
- Riesgo de fuga de vestuario: el autor documenta que a fuerza 1.0 los prompts de vestido blanco pueden derivar hacia armadura, y que E3 presenta este problema de forma mas acusada.
- A fuerza 1.0 los retratos pueden sobresaturarse; el autor recomienda 0.8 como valor por defecto.
- Los tres linajes del repositorio (WAI/Illustrious, AutismMix Pony y MOSS-Image) no son intercambiables; mezclar modelos base o prompts puede degradar el resultado.
- Si se usa ADetailer en el rostro, hay que incluir `darkness_konosuba` junto con rubio, ojos azules y ahoge en el prompt facial para evitar perdida de identidad.
- No hay datos publicados sobre sesgos, tasa de alucinacion (no aplica a difusion) ni evaluacion cuantitativa de fidelidad.
- El modelo solo genera imagenes; no es adecuado para tareas de texto, codigo, razonamiento o agentes.
- El tamano del repositorio (6,3 GB) incluye los tres linajes y las imagenes de evaluacion, no solo el LoRA recomendado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/Darkness-Lora
- Dataset de entrenamiento: https://huggingface.co/datasets/abbuibuibui/Darkness-Dataset
- README en chino: ./README_zh.md (relativo al repositorio)
- Evaluacion horizontal en chino: ./evaluation/横向测评记录.md (relativo al repositorio)
- Modelo base: waiIllustriousSDXL-v17 (no se proporciona URL en la informacion disponible)
