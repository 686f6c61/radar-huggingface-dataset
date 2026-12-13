# abbuibuibui/NaoTomori-Lora

## Resumen

NaoTomori-Lora es un LoRA de personaje no oficial para **Nao Tomori**, protagonista del anime *Charlotte*. Lo desarrolla el usuario abbuibuibui y está entrenado sobre el modelo base **waiIllustriousSDXL v17**, una variante de SDXL orientada a la generación de ilustración anime dentro de la familia Illustrious/NoobAI. El repositorio contiene siete pesos formales (E1–E7), de los cuales el autor recomienda **E6** como opción por defecto a una fuerza de 0,8.

El modelo resuelve un problema muy concreto: la generación consistente de un personaje concreto con sus variantes de vestuario (uniforme escolar de invierno y verano, jersey navy, sudadera rosa, camiseta de tirantes rosa y chándal) mediante tokens de activación específicos. No es un modelo de lenguaje ni un modelo generalista: es un adaptador de difusión de tipo LoRA que se carga junto al checkpoint SDXL base y modifica únicamente las capas del UNet y de los text encoders.

Es relevante para quienes construyen pipelines de generación de imágenes de personajes con identidad consistente en Stable Diffusion XL, porque documenta de forma explícita el proceso de entrenamiento, la evaluación comparativa entre épocas y las fortalezas recomendadas. El repositorio incluye además dos linajes adicionales (AutismMix Pony y MOSS-Image) que no deben mezclarse con el linaje principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet y text encoders de SDXL (modelo base waiIllustriousSDXL v17) |
| Parametros totales | no disponible (adaptador LoRA de rango 32 / alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusión; resolución de entrenamiento 1024 px) |
| Tipos de cuantizacion | no disponible (pesos en bf16; el LoRA se aplica sobre el checkpoint base) |
| Idiomas soportados | en, zh (prompts en inglés y chino) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (archivos LoRA individuales por época) |

## Arquitectura y entrenamiento

El adaptador es un LoRA clásico inyectado en el UNet y en los text encoders de SDXL, con rango 32 y alpha 16. Se entrenó con AdamW8bit en bf16, batch 1, latents cacheadas, atención sdpa y buckets de 1024 px, sin aumento de datos por volteo ni por color. El dataset consta de 108 imágenes curadas con sus correspondientes archivos `.txt`; las leyendas comienzan con `nao_tomori, <outfit>` y se usó `keep_tokens = 2`. La distribución de vestuario es: Winter 40, Summer 25, PinkTank 15, Tracksuit 15, NavyJumper 8 y PinkHoodie 5.

El entrenamiento se ejecutó con 108 imágenes × repetición 2 × 7 épocas, aproximadamente 1512 pasos de optimizador, reanudado a mitad de ejecución y conservando las épocas formales E1–E7. El autor realizó una evaluación comparativa en tres rondas: una criba de las siete épocas a fuerza 0,8, una matriz de pesos con E5/E6/E7 en diez escenas y cuatro fuerzas (120 salidas directas) y una selección final. E6 se eligió por su consistencia de rostro, vestuario y escenas nocturnas en el rango 0,6–0,8.

## Capacidades

- Generación de imágenes de un personaje concreto (Nao Tomori) con identidad consistente entre generaciones.
- Control de vestuario mediante tokens de activación dedicados: `nao_tomori_winter_school_uniform`, `nao_tomori_summer_school_uniform`, `nao_tomori_navy_jumper_uniform`, `nao_tomori_pink_hoodie`, `nao_tomori_pink_tank_top`, `nao_tomori_tracksuit`.
- Composición de escenas: retrato frontal, tres cuartos, perfil, plano completo, escena sentada, fondo simple y escena nocturna compleja.
- Integración con pipelines SDXL de la familia Illustrious/NoobAI mediante la sintaxis `<lora:nombre:fuerza>`.
- Soporte de prompts en inglés y chino.
- No incluye tool calling, agentes, razonamiento multi-paso, visión, audio ni etiquetas think: es exclusivamente un adaptador de difusión de imagen.

## Casos de uso

- **Generación de ilustraciones de personaje para fan art**: cargar E6 a fuerza 0,8 sobre waiIllustriousSDXL v17 con el token `nao_tomori` y el token de vestuario correspondiente permite obtener retratos consistentes del personaje sin reentrenar.
- **Producción de hojas de personaje**: combinando los distintos tokens de vestuario se pueden generar variantes del mismo personaje con uniforme de invierno, de verano, jersey navy, sudadera, tirantes y chándal para documentación o referencias de diseño.
- **Escenas narrativas multi-encuadre**: la evaluación del autor cubre retrato frontal, tres cuartos, perfil, plano completo, sentado y escena nocturna, lo que permite construir secuencias ilustradas con encuadres variados manteniendo la identidad.
- **Prototipado de cómics o webtoons**: el LoRA permite iterar rápidamente sobre paneles con el mismo personaje a 832×1216 con Euler a, 28 pasos, CFG 4,5 y CLIP skip 2, parámetros documentados y reproducibles.
- **Pruebas de pipelines de difusión**: sirve como caso de estudio de integración de LoRA en flujos SDXL con diffusers, incluyendo la gestión de fuerza del adaptador (0,6 ya identifica; 1,0 puede sobrecocinar).
- **Comparación de linajes de modelo base**: el repositorio incluye variantes para AutismMix Pony y MOSS-Image, lo que permite evaluar el mismo personaje sobre tres familias de checkpoints distintos (sin mezclar prompts ni modelos base).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, etc.) en la información disponible. El autor aporta una evaluación cualitativa comparativa entre épocas:

| Candidata | Resultado observado | Decisión |
|---|---|---|
| E5 | Identidad usable; fidelidad de accesorios y uniforme algo más blanda que E6 | Alternativa |
| E6 | Rostro, vestuario y escenas nocturnas más consistentes a 0,6–0,8 | **Opción por defecto a 0,8** |
| E7 | Cercana a E6; sin ganancia estable a 1,0 | Alternativa archivada |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un LoRA sobre SDXL, los requisitos son los del checkpoint base waiIllustriousSDXL v17 (típicamente 8–12 GB en fp16 para inferencia a 1024 px, según implementación).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; depende del checkpoint base y del backend.
- Opciones de despliegue: la librería declarada es `diffusers`; el formato safetensors permite su uso en pipelines SDXL compatibles (por ejemplo, ComfyUI o Automatic1111/Forge con soporte Illustrious), aunque estos backends no se citan explícitamente en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de otros LoRA de personaje comparables en la información disponible. La comparación interna relevante es entre las tres familias incluidas en el mismo repositorio:

| Linaje | Modelo base | Ubicación en el repo |
|---|---|---|
| Principal | waiIllustriousSDXL v17 | Raíz del repositorio |
| AutismMix Pony | AutismMix Pony | `autism_pony/` |
| MOSS-Image | MOSS-Image | `moss/` |

No se dispone de parámetros, contexto ni rendimiento de alternativas externas para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un derivado hecho por fans, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- La licencia creativeml-openrail-m impone restricciones de uso comercial; conviene revisar sus términos antes de utilizarlo en producción.
- Riesgo de sobreajuste a fuerza 1,0: el autor advierte que puede "sobrecocinar" la imagen; el rango recomendado es 0,6–0,8.
- Dependencia estricta del modelo base: mezclar los linajes (WAI/Illustrious, AutismMix Pony y MOSS-Image) o sus prompts produce resultados incorrectos.
- No debe usarse sin el token de activación `nao_tomori`; la evaluación incluye un caso sin trigger que documenta el comportamiento en esa situación.
- El prompt negativo recomendado excluye colores de pelo y ojos ajenos al personaje, lo que indica sensibilidad a la fuga de identidad hacia otros personajes.
- No es un modelo de lenguaje: no soporta razonamiento, código, tool calling ni agentes; cualquier uso en esos dominios queda fuera de su alcance.
- El tamaño del repositorio (6,3 GB) incluye los tres linajes y las imágenes de evaluación, no solo el LoRA principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/NaoTomori-Lora
- Dataset de entrenamiento: https://huggingface.co/datasets/abbuibuibui/NaoTomori-Dataset
- Notas de evaluación en chino: `evaluation/横向测评记录.md` (dentro del repositorio)
- README en chino: `README_zh.md` (dentro del repositorio)
- ModelScope: no disponible (la model card menciona una columna ModelScope pero el enlace está truncado en la información proporcionada)
