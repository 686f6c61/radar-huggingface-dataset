# abbuibuibui/SakunaMemoir-Lora

## Resumen

SakunaMemoir-Lora es un LoRA de personaje para modelos de difusion SDXL de la familia Illustrious, entrenado por el usuario abbuibuibui sobre la base waiIllustriousSDXL v17. Reproduce a Sakuna Memoir, protagonista de la serie *The Vexations of a Shut-In Vampire Princess*, y esta pensado para generar imagenes anime coherentes del personaje con distintos vestuarios (uniforme militar, camiseta blanca, ropa de estar por casa, pijama y bano).

El repositorio incluye siete checkpoints formales (E1-E7) del LoRA original, con E6 (`sakuna_memoir_rE6S1055-000006.safetensors`) recomendado por el autor como opcion por defecto a fuerza 0.8. Ademas, el directorio `moss/` contiene una variante independiente para la familia MOSS-Image que no debe mezclarse con la base WAI/Illustrious.

Es relevante para desarrolladores e investigadores que necesitan incorporar un personaje concreto y consistente en pipelines de generacion de imagen con SDXL, con pesos publicados, dataset de entrenamiento abierto y evaluaciones comparativas documentadas entre epocas y fuerzas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre SDXL / Illustrious; red UNet + text encoders |
| Parametros totales | No disponible (LoRA de rango 32 / alpha 16; no se detalla el numero de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion de imagen) |
| Tipos de cuantizacion | No disponible; pesos en bf16 safetensors |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (compatible con diffusers) |
| Modelo base | waiIllustriousSDXL-v17 (`waiIllustriousSDXL_v170`) |
| Tamano del repositorio | 3.1 GB |
| Dataset de entrenamiento | abbuibuibui/SakunaMemoir-Dataset (100 imagenes con captions) |
| Epocas publicadas | E1-E7 (E6 recomendado) |
| Trigger de identidad | `sakuna_memoir` |
| Triggers de vestuario | `sakuna_memoir_crimson_lord_uniform`, `sakuna_memoir_white_t_shirt`, `sakuna_memoir_loungewear`, `sakuna_memoir_sleepwear`, `sakuna_memoir_swimsuit` |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 32 y alpha 16 aplicado sobre UNet y text encoders de SDXL en la variante Illustrious. El entrenamiento se realizo con AdamW8bit en precision bf16, batch 1, latentes cacheados, atencion sdpa, buckets de 1024 y sin data augmentation (flip y color aug desactivados). Se usaron 100 imagenes curadas con sus `.txt` correspondientes, con captions que comienzan por `sakuna_memoir, <outfit>` y `keep_tokens = 2`. La distribucion de vestuarios es Crimson 80, Lounge 4, Sleep 6, Swim 3 y WhiteT 7. El regimen fue 100 imagenes x repeat 2 x 7 epocas, aproximadamente 1400 pasos de optimizador con reanudacion intermedia.

El autor documento una evaluacion comparativa entre epocas: E1-E7 se cribaron a fuerza 0.8, y E5, E6 y E7 pasaron a una matriz de 10 escenas x 4 fuerzas (120 salidas directas). E6 se selecciono como valor por defecto por su consistencia de rostro, vestuario y escenas nocturnas entre 0.6 y 0.8; E5 y E7 quedan como alternativas archivadas. Ajustes recomendados: Euler a, 28 pasos, CFG 4.5, CLIP skip 2 y resolucion 832x1216. El repositorio tambien incluye una variante MOSS-Image en `moss/`, incompatible con la base WAI/Illustrious.

## Capacidades

- Generacion de imagenes anime del personaje Sakuna Memoir con identidad consistente (pelo plateado corto, ojos azules).
- Control de vestuario mediante tokens especificos: uniforme crimson lord, camiseta blanca, loungewear, sleepwear y swimsuit.
- Composicion de escenas complejas (interiores, exteriores, escenas nocturnas) segun la evaluacion publicada.
- Integracion en pipelines diffusers y en interfaces tipo Automatic1111/ComfyUI mediante la sintaxis `<lora:nombre:peso>`.
- Soporte de prompts en ingles y chino (idiomas declarados en la model card).
- Ajuste fino de fuerza del adaptador (0.6 identifica, 0.8 recomendado, 1.0 puede sobrecocer el resultado).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion de fan art: generar retratos y escenas del personaje con consistencia de identidad usando `sakuna_memoir` a fuerza 0.8 sobre waiIllustriousSDXL v17, ideal para comunidades de la serie.
- Creacion de material promocional o thumbnails: producir variantes de vestuario (uniforme, casual, swimsuit) con los tokens especificos para portadas de videos o articulos.
- Generacion de sprites y assets para proyectos derivados: combinar el LoRA con prompts de fondo simple (`simple background`) para obtener recortes limpios destinados a juegos o visual novels.
- Prototipado rapido de personajes en pipelines de investigacion: usar el dataset abierto y las epocas publicadas para estudiar el efecto de la fuerza del LoRA y del numero de pasos en la fidelidad de identidad.
- Automatizacion de batching con diffusers: integrar el safetensors de E6 en scripts que generen conjuntos de imagenes a 832x1216 con Euler a, 28 pasos y CFG 4.5 para evaluaciones comparativas.
- Escenas narrativas o ilustraciones de ficcion: aprovechar la evaluacion publicada en escenas nocturnas y complejas para generar ilustraciones ambientadas en el universo de la obra.
- Experimentos academicos sobre LoRA de personaje: reutilizar la matriz de evaluacion (epocas x fuerzas) como referencia para comparar metodos de entrenamiento o regularizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, similitud de identidad) en la informacion disponible. El autor proporciona evaluaciones cualitativas mediante hojas comparativas de imagenes:

| Candidato | Resultado observado | Decision |
|---|---|---|
| E5 | Identidad usable; fidelidad de accesorios y uniforme ligeramente inferior a E6 | Alternativa |
| E6 | Rostro, vestuario y escenas nocturnas mas consistentes entre 0.6 y 0.8 | Recomendado por defecto a 0.8 |
| E7 | Cercano a E6; sin ganancia estable a 1.0 | Alternativa archivada |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un LoRA sobre SDXL, la VRAM depende principalmente del modelo base (tipicamente 8-12 GB en fp16 con optimizaciones, mas si se usan Hires fix o ADetailer).
- GPU recomendadas: RTX 3060 12 GB o superior para SDXL en fp16; RTX 4090 y A100/H100 para generacion por lotes a alta resolucion.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas, usando el modelo base en fp16 o cuantizado.
- Opciones de despliegue: diffusers (libreria declarada), Automatic1111/Forge, ComfyUI y otros frontends compatibles con LoRA SDXL; no se mencionan soportes para vLLM, llama.cpp ni Ollama (no aplican a modelos de difusion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SakunaMemoir-Lora (este) | LoRA de personaje | waiIllustriousSDXL v17 | 832x1216 recomendado | Evaluacion cualitativa E6 a 0.8 | creativeml-openrail-m | Hugging Face (335 descargas) |
| Otros LoRA de personaje Illustrious | LoRA de personaje | Illustrious / NoobAI | Variable | No disponible | Variable (habitualmente CreativeML OpenRAIL-M) | Hugging Face / Civitai |
| LoRA de personaje SDXL base (no Illustrious) | LoRA de personaje | SDXL 1.0 | 1024x1024 | No disponible | CreativeML OpenRAIL-M | Hugging Face / Civitai |

No se dispone de datos cuantitativos que permitan una comparacion numerica con alternativas concretas; la comparativa se limita a categoria, base y licencia.

## Limitaciones y advertencias

- Es un derivado hecho por fans, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- La licencia creativeml-openrail-m impone restricciones de uso (clausulas de uso aceptable de OpenRAIL) y requiere revisar compatibilidad para uso comercial.
- El LoRA solo funciona correctamente sobre waiIllustriousSDXL v17 o familias Illustrious/NoobAI; mezclarlo con otras bases o con la variante `moss/` produce resultados degradados.
- A fuerza 1.0 el resultado puede sobrecocerse; el rango recomendado es 0.6-0.8.
- El dataset de entrenamiento es pequeno (100 imagenes) y esta muy desbalanceado hacia el uniforme crimson (80 de 100), lo que puede limitar la fidelidad en vestuarios minoritarios (swimsuit, loungewear, sleepwear).
- No hay benchmarks cuantitativos publicados; la evaluacion es cualitativa y realizada por el propio autor.
- No se especifican sesgos ni tasas de alucinacion del modelo base; al ser un modelo de difusion, los riesgos se refieren a artefactos visuales y a la representacion del personaje.
- El repositorio ocupa 3.1 GB, por lo que conviene descargar solo el checkpoint E6 si no se necesita la comparativa completa.
- SHA-256 de E6: `4D8FF3E487ED403AA338ED771415C1B54D91A8A1529C3DEB1343CB8FBB9520A0`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/SakunaMemoir-Lora
- Dataset: https://huggingface.co/datasets/abbuibuibui/SakunaMemoir-Dataset
- Notas de evaluacion (chino): `./evaluation/横向测评记录.md` dentro del repositorio
- README en chino: `./README_zh.md` dentro del repositorio
- ModelScope: no disponible en la informacion proporcionada
- Paper: no disponible
- Demo: no disponible
