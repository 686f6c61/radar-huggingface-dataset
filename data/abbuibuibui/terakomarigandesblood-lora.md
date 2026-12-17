# abbuibuibui/TerakomariGandesblood-Lora

## Resumen

TerakomariGandesblood-Lora es un LoRA de personaje para modelos de difusion SDXL de la familia Illustrious, entrenado por el usuario abbuibuibui sobre la base waiIllustriousSDXL v17 (habitualmente guardada como `waiIllustriousSDXL_v170`). Reproduce a Terakomari Gandesblood, protagonista del anime y novela ligera *The Vexations of a Shut-In Vampire Princess*, con tokens de activacion separados para identidad y para cada uno de sus atuendos principales.

El repositorio incluye los siete checkpoints formales de entrenamiento (E1-E7) y una evaluacion comparativa publica que recomienda E6 como opcion por defecto a fuerza 0.8. Ademas, el repositorio aloja en la subcarpeta `moss/` una segunda variante de LoRA para MOSS-Image, con modelos base y prompts incompatibles con la rama principal.

Es relevante porque documenta de forma inusualmente transparente el proceso de seleccion de epoca (matriz de 10 escenas x 4 fuerzas = 120 imagenes directas) y porque separa identidad de vestuario mediante tokens, lo que permite control fino de la apariencia sin reentrenar. El repo ocupa 3.1 GB y acumula 276 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet y text encoders de SDXL (red de difusion latente) |
| Parametros totales | no disponible (LoRA de rango 32 / alpha 16; no se indica el numero exacto de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bf16 durante entrenamiento) |
| Idiomas soportados | en, zh (prompts y documentacion) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un LoRA de personaje (rango 32, alpha 16) aplicado tanto al UNet como a los text encoders de un modelo SDXL. El modelo base es waiIllustriousSDXL v17, de la familia Illustrious/NoobAI, orientada a ilustracion anime. El entrenamiento uso AdamW8bit en precision bf16 con buckets de 1024 px.

El dataset consta de 101 imagenes curadas con sus correspondientes ficheros `.txt` de caption, publicadas en `abbuibuibui/TerakomariGandesblood-Dataset`. Los captions comienzan con `terakomari_gandesblood, <outfit>` y se entrenaron con `keep_tokens = 2`. La distribucion de atuendos es: Crimson 61, Sleep 12, Gala 10, Bikini 7, Sailor 7 y PinkBlouse 4. Se realizaron 2 repeticiones por imagen durante 7 epocas, lo que supone aproximadamente 1414 pasos de muestra. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un LoRA de difusion.

La innovacion practica del proyecto es el esquema de tokens: un token de identidad (`terakomari_gandesblood`) y seis tokens de vestuario independientes (`terakomari_gandesblood_crimson_lord_uniform`, `_sailor_uniform`, `_gala_dress`, `_pink_blouse`, `_red_bikini`, `_sleepwear`), lo que permite invocar la identidad con o sin atuendo especifico.

## Capacidades

- Generacion de imagenes de personaje consistente: rostro, pelo rubio largo, ojos rojos, cuernos y colmillo, segun los tokens de identidad.
- Control de vestuario mediante tokens dedicados para seis atuendos distintos, incluido el uniforme militar Crimson Lord.
- Composicion de escenas simples y complejas (retrato frontal, tres cuartos, perfil, sentada, fondo simple, calle nocturna).
- Funcionamiento con y sin token de atuendo, y con y sin token de activacion (evaluado en las hojas `10_no_outfit.jpg` y `11_no_trigger.jpg`).
- Compatibilidad declarada con waiIllustriousSDXL v17 y con la familia Illustrious / NoobAI.
- Ajuste de fuerza del LoRA entre 0.4 y 1.0 (0.6 ya identifica; 0.8 es el valor recomendado; 1.0 puede sobrecocinar la imagen).
- Prompts positivos y negativos documentados con parametros de muestreo concretos: Euler a, 28 pasos, CFG 4.5, CLIP skip 2, resolucion 832x1216.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o video: es un modelo de difusion de imagenes.

## Casos de uso

- Ilustracion de fan art de personaje: generar retratos y escenas de Terakomari Gandesblood con identidad estable usando el token de identidad y, opcionalmente, uno de los seis tokens de vestuario, a fuerza 0.8 sobre waiIllustriousSDXL v17.
- Creacion de hojas de personaje (character sheets): combinar el token de identidad con distintas vistas (frontal, tres cuartos, perfil) documentadas en la evaluacion publica para producir material de referencia coherente.
- Generacion de variantes de vestuario: cambiar entre uniforme Crimson Lord, uniforme marinero, vestido de gala, blusa rosa, bikini rojo o ropa de dormir simplemente sustituyendo el token de atuendo, sin reentrenar el LoRA.
- Escenas nocturnas y fondos complejos: la evaluacion incluye una escena de calle nocturna (`09_complex.jpg`) que valida el comportamiento del LoRA en composiciones con iluminacion dificil.
- Integracion en pipelines de difusion con `diffusers`: el repositorio declara `library_name: diffusers`, por lo que puede cargarse como LoRA de SDXL en flujos programaticos de generacion por lotes.
- Prototipado de contenido para proyectos derivados no comerciales o sujetos a la licencia CreativeML OpenRAIL-M: el LoRA es una obra derivada fan-made y puede usarse como base para explorar estilos o variaciones del personaje.
- Evaluacion comparativa de epocas: los siete checkpoints E1-E7 permiten reproducir la matriz de evaluacion (10 escenas x 4 fuerzas) para estudios de sensibilidad a la fuerza del LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (FID, CLIP score, etc.) en la informacion disponible. La evaluacion publicada es cualitativa y se organiza en hojas comparativas:

| Ronda | Candidatos | Condiciones | Resultado observado |
|---|---|---|---|
| Ronda 1 | E1-E7 | Fuerza 0.8, retrato frontal + uniforme Crimson + uniforme marinero | E5, E6 y E7 avanzan a la matriz de pesos |
| Ronda 3 | E5, E6, E7 | 10 escenas x 4 fuerzas (0.4, 0.6, 0.8, 1.0) = 120 salidas directas | E6 recomendado por defecto a 0.8 |

| Candidato | Resultado observado | Decision |
|---|---|---|
| E5 | Identidad usable; fidelidad de accesorios y uniforme ligeramente inferior a E6 | Alternativa |
| E6 | Rostro, vestuario y escenas nocturnas mas consistentes a 0.6-0.8 | Recomendado por defecto a 0.8 |
| E7 | Cercano a E6; sin ganancia estable a 1.0 | Alternativa archivada |

SHA-256 de E6: `E5BED7867ABA666224A9E6ED3B3F93A0EDC41F18FF15917E9372EB97FFFCD337`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un LoRA sobre SDXL, la inferencia depende del modelo base waiIllustriousSDXL v17, no del LoRA en si. El repo completo ocupa 3.1 GB, pero solo se carga un fichero de epoca.
- GPU recomendadas: no disponible en la informacion proporcionada. SDXL en general requiere GPUs con al menos 8-12 GB de VRAM en fp16, pero el autor no publica requisitos.
- Cabe en GPU de consumo: no confirmado por el autor; no se indica.
- Opciones de despliegue: `diffusers` (declarado como `library_name`), y por extension los runners compatibles con LoRA SDXL (ComfyUI, Automatic1111, Forge) siempre que soporten la familia Illustrious, aunque el autor no los menciona explicitamente.
- Latencia y throughput estimados: no disponible.
- Parametros de muestreo recomendados por el autor: Euler a, 28 pasos, CFG 4.5, CLIP skip 2, resolucion 832x1216, Hires y ADetailer desactivados en las muestras de showcase.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, este LoRA comparte categoria con otros LoRA de personaje para SDXL/Illustrious, pero no se han encontrado cifras de parametros, contexto ni rendimiento de alternativas en la busqueda.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TerakomariGandesblood-Lora | no disponible (LoRA rango 32 / alpha 16) | no aplica | Evaluacion cualitativa E6 recomendado a 0.8 | creativeml-openrail-m | Hugging Face, 276 descargas |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una obra derivada fan-made, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (uso responsable y prohibicion de determinados fines); conviene revisar sus clausulas antes de un uso comercial.
- El repositorio contiene dos familias de modelos: los ficheros de la raiz son el LoRA para WAI/Illustrious y la carpeta `moss/` es un LoRA para MOSS-Image. Mezclar modelos base o prompts entre ambas ramas produce resultados incorrectos.
- A fuerza 1.0 la imagen puede sobrecocinarse; el autor recomienda 0.8 y advierte de que 0.6 ya identifica al personaje.
- El prompt negativo documentado excluye explicitamente colores de pelo y ojos alternativos (marron, negro, rosa, azul, verde, plateado, blanco), lo que limita variaciones cromaticas si no se ajusta.
- El dataset es pequeno (101 imagenes) y esta desbalanceado hacia el uniforme Crimson (61 de 101), por lo que los atuendos minoritarios (PinkBlouse con 4 imagenes) pueden tener menor fidelidad.
- No se han publicado metricas cuantitativas de calidad ni evaluaciones independientes; la seleccion de E6 se basa en evaluacion cualitativa del propio autor.
- No hay informacion sobre sesgos, tasas de alucinacion (no aplica a difusion) ni comportamiento en idiomas distintos de en y zh.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/TerakomariGandesblood-Lora
- Dataset de entrenamiento: https://huggingface.co/datasets/abbuibuibui/TerakomariGandesblood-Dataset
- Notas de evaluacion en chino: `evaluation/横向测评记录.md` (dentro del repositorio)
- README en chino: `./README_zh.md` (dentro del repositorio)
- Showcase y hojas de evaluacion: carpetas `showcase/` y `evaluation/` del repositorio
