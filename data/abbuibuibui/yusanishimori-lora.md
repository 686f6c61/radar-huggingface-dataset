# abbuibuibui/YusaNishimori-Lora

## Resumen

Yusa Nishimori (Charlotte) es un LoRA de personaje para modelos de difusion SDXL de la familia Illustrious, desarrollado por el usuario abbuibuibui. Reproduce a Yusa Nishimori, personaje de la serie de anime *Charlotte*, sobre el modelo base waiIllustriousSDXL v17. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de bajo rango que se carga junto al checkpoint base para condicionar la generacion de imagenes hacia la identidad y el vestuario del personaje.

El repositorio contiene tres linajes distintos de LoRA en subcarpetas: los archivos de la raiz corresponden al LoRA original sobre WAI/Illustrious, `autism_pony/` contiene una variante para AutismMix Pony y `moss/` una variante para MOSS-Image. Cada linaje requiere su propio modelo base y sus propios prompts, y no deben mezclarse. En la raiz se publican los pesos formales de las epocas E1 a E7, con E6 recomendado como opcion por defecto a fuerza 0.8.

El modelo resuelve un problema acotado: generar imagenes consistentes de un personaje concreto con control de vestuario mediante tokens de activacion especificos (`yusa_nishimori` y variantes de outfit). Es relevante para quienes trabajan con pipelines de generacion de personajes en Illustrious/NoobAI y necesitan un adaptador con evaluacion comparativa publicada entre epocas y fuerzas de LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre UNet y text encoders de SDXL |
| Parametros totales | no disponible (rango 32, alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion) |
| Tipos de cuantizacion | no disponible; pesos en bf16 |
| Idiomas soportados | en, zh (prompts en ingles y chino) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 32 y alpha 16 aplicado a la UNet y a los text encoders de SDXL, entrenado sobre waiIllustriousSDXL v17. El entrenamiento uso AdamW8bit en bf16, batch 1, latents cacheados, atencion sdpa y buckets de 1024. Se desactivaron el flip y el aumento de color. El dataset consta de 90 imagenes curadas con sus correspondientes archivos `.txt`, con captions que comienzan por `yusa_nishimori, <outfit>` y `keep_tokens = 2`. La distribucion de outfits es: Winter 32, Summer 30, Idol 15, PinkTank 8 y Sports 5.

El entrenamiento se ejecuto con 90 imagenes, repeticion 2 y 7 epocas, lo que equivale a aproximadamente 1260 pasos de optimizador, con reanudacion y conservacion de las epocas formales E1 a E7. No se menciona RLHF, DPO ni tecnicas de alineacion, algo esperable en un adaptador de difusion. La innovacion practica del repositorio es metodologica: una evaluacion horizontal publicada con matrices de epocas frente a fuerzas de LoRA (10 escenas x 4 fuerzas = 120 salidas directas) para seleccionar E6 a 0.8 como configuracion por defecto.

## Capacidades

- Generacion de imagenes de personaje con identidad consistente (rubia, pelo largo, coleta lateral, ojos azules) mediante el token `yusa_nishimori`.
- Control de vestuario mediante tokens dedicados: `yusa_nishimori_winter_school_uniform`, `yusa_nishimori_summer_school_uniform`, `yusa_nishimori_idol_outfit`, `yusa_nishimori_pink_tank_top` y `yusa_nishimori_sportswear`.
- Retratos de cara, plano de tres cuartos, perfil y cuerpo completo, segun la evaluacion publicada.
- Escenas complejas, como calle nocturna, con resultados evaluados en la matriz de fuerzas.
- Generacion sin token de outfit y sin trigger, documentada en la evaluacion (columnas 10 y 11).
- Ajuste fino de fuerza del adaptador entre 0.4 y 1.0, con 0.6 ya suficiente para identificar al personaje y 1.0 mas nitido pero con riesgo de sobrecoccion.
- No soporta tool calling, agentes, razonamiento multi-step ni otras capacidades de modelos de lenguaje; es exclusivamente un adaptador de generacion de imagenes.
- Compatibilidad declarada con waiIllustriousSDXL v17 y con la familia Illustrious/NoobAI.

## Casos de uso

- Ilustracion de fan art: cargar E6 a 0.8 sobre waiIllustriousSDXL v17 con el prompt de ejemplo (Euler a, 28 pasos, CFG 4.5, CLIP skip 2, 832x1216) para obtener retratos consistentes del personaje sin retoque posterior.
- Generacion de hojas de personaje: usar los distintos tokens de outfit para producir variantes de vestuario (invierno, verano, idol, tank top, sportswear) manteniendo la misma identidad facial gracias al token `yusa_nishimori`.
- Prototipado de escenas narrativas: la evaluacion incluye escenas nocturnas complejas, utiles para ilustrar momentos concretos de una historia con iluminacion y fondo elaborados.
- Comparacion de checkpoints: el repositorio conserva E1 a E7 y una matriz de evaluacion, lo que permite a un equipo reproducir el proceso de seleccion de epoca y fuerza antes de fijar un pipeline de produccion.
- Integracion en pipelines de difusion: al ser un LoRA en safetensors para diffusers, se puede cargar dinamicamente en servicios de generacion de imagenes que ya sirvan SDXL Illustrious, intercambiando adaptadores por personaje.
- Experimentacion con linajes alternativos: las subcarpetas `autism_pony/` y `moss/` permiten probar el mismo personaje sobre AutismMix Pony y MOSS-Image, siempre con su modelo base y prompts correspondientes.
- Docencia y evaluacion de LoRA: el repositorio sirve como ejemplo de evaluacion horizontal documentada (epocas x fuerzas, con salidas directas) para quienes aprenden a validar adaptadores de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (tipo FID, CLIP score o similares) en la informacion disponible. La evaluacion publicada es cualitativa y comparativa entre epocas y fuerzas:

| Candidato | Resultado observado | Decision |
|---|---|---|
| E5 | Identidad usable; fidelidad de accesorios y uniforme algo inferior a E6 | Alternativa |
| E6 | Mayor consistencia de cara, outfit y escenas nocturnas a 0.6-0.8 | Recomendado por defecto a 0.8 |
| E7 | Cercano a E6; sin ganancia estable a 1.0 | Alternativa archivada |

La ronda 1 evaluo E1-E7 a 0.8 (retrato frontal, uniforme de invierno y de verano). La ronda 3 evaluo E5, E6 y E7 a fuerzas 0.4, 0.6, 0.8 y 1.0 en diez escenas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un LoRA sobre SDXL, el requisito lo marca el checkpoint base (tipicamente 8-12 GB en fp16 con optimizaciones de atencion, y menos con cuantizacion del base).
- GPU recomendadas: no especificadas por el autor; para SDXL son habituales RTX 3090, RTX 4090, A100 y H100 en entornos de servidor.
- Compatibilidad con GPU de consumo: si, en tarjetas con VRAM suficiente para ejecutar SDXL (gama RTX 30/40 con 8 GB o mas, segun backend y optimizaciones).
- Opciones de despliegue: libreria diffusers (declarada en el repo); tambien es habitual el uso en AUTOMATIC1111/Forge mediante la sintaxis `<lora:...:0.8>` que aparece en el ejemplo del autor. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a difusion.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 6.3 GB, que incluye los tres linajes y los archivos de evaluacion.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto/parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YusaNishimori-Lora (este) | LoRA de personaje | waiIllustriousSDXL v17 | rango 32, alpha 16 | creativeml-openrail-m | Hugging Face, 252 descargas |
| LoRA de personaje generico en Illustrious | LoRA de personaje | Illustrious/NoobAI | variable | variable | ecosistema Civitai/HF |
| LoRA de personaje en Pony | LoRA de personaje | AutismMix Pony | variable | variable | ecosistema Civitai/HF |

No se dispone de datos de benchmarks comparativos frente a otros LoRA de personaje en la informacion proporcionada; la comparacion se limita a categoria, base y licencia. Este repositorio destaca por publicar tres linajes en un mismo espacio y una evaluacion horizontal documentada, algo poco habitual en LoRA de personaje.

## Limitaciones y advertencias

- Es un derivado no oficial: los derechos del personaje y de la obra original pertenecen a sus titulares; el autor lo declara explicitamente.
- Licencia creativeml-openrail-m: permite uso comercial con restricciones; conviene revisar sus clausulas antes de integrarlo en productos.
- Riesgo de sobreajuste a fuerza 1.0, con posible "sobrecoccion" de la imagen; el autor recomienda 0.8 y advierte que 0.6 ya identifica al personaje.
- Dependencia estricta del modelo base: usar un checkpoint distinto de waiIllustriousSDXL v17 o de la familia Illustrious/NoobAI puede degradar el resultado.
- No mezclar linajes: los archivos de `autism_pony/` y `moss/` requieren sus propios modelos base y prompts; mezclarlos produce resultados incorrectos.
- Dataset pequeno (90 imagenes) y desbalanceado entre outfits (Sports solo 5 imagenes), lo que puede limitar la fidelidad en esas variantes.
- Sin datos de benchmarks cuantitativos ni de latencia; la evaluacion es cualitativa y basada en inspeccion visual.
- Idioma: los prompts estan pensados para ingles y chino; no hay soporte documentado para prompts en castellano.
- Es un adaptador de difusion, no un modelo de lenguaje: no ofrece razonamiento, codigo, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/YusaNishimori-Lora
- Dataset: https://huggingface.co/datasets/abbuibuibui/YusaNishimori-Dataset
- Notas de evaluacion en chino: `evaluation/横向测评记录.md` (dentro del repositorio)
- README en chino: `README_zh.md` (dentro del repositorio)
- ModelScope: mencionado en la model card como repositorio relacionado, sin URL completa en la informacion disponible
