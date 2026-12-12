# abbuibuibui/kikyokushida-Lora

## Resumen

Kikyo Kushida LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes con arquitectura SDXL, entrenado específicamente para reproducir al personaje Kikyo Kushida de la serie *Classroom of the Elite*. Lo desarrolla el usuario abbuibuibui y se publica bajo licencia CreativeML OpenRAIL-M. El repositorio es en realidad un contenedor de tres linajes independientes de pesos: un LoRA principal sobre la base waiIllustriousSDXL v17 (raíz del repo), un segundo conjunto entrenado sobre AutismMix Pony (carpeta `autism_pony/`) y un tercero sobre MOSS-Image (carpeta `moss/`), cada uno con su propia base, prompts y negativos, que no deben mezclarse.

El modelo resuelve el problema de consistencia de personaje en pipelines de difusión: permite fijar rasgos concretos (bob rubio corto, cinta en el pelo, ojos rosa-violeta) y cinco variantes de vestuario mediante tokens de activación dedicados. No es un modelo de lenguaje ni un transformer de texto: es un adaptador de difusión de 6,3 GB de repo que se carga con la librería diffusers sobre un checkpoint SDXL compatible, y su relevancia práctica está en la reproducibilidad del personaje en ilustración anime con un conjunto pequeño y curado de datos (99 imágenes finales frente a 293 candidatas).

El linaje principal ofrece siete pesos completos (E1–E7) y recomienda E3 como predeterminado por su equilibrio entre uniforme escolar y ropa de gimnasia; el linaje Pony recomienda E6 a escala 1.0 y el linaje MOSS recomienda E9 a escala 1.0. El contexto, en el sentido de ventana de tokens, no aplica: aquí el parámetro análogo es la resolución de generación (768×1152 en el linaje principal) y el tamaño del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (UNet + doble text encoder); linajes secundarios sobre AutismMix Pony y MOSS-Image |
| Parametros totales | no disponible (el repo pesa 6,3 GB; los ficheros individuales publicados incluyen 456.584.204 bytes para el E6 de Pony y 148.825.840 bytes para el E9 de MOSS) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; resolución de referencia 768×1152 (linaje principal) y 832×1216 (linaje Pony) |
| Tipos de cuantizacion | no disponible; pesos en safetensors de precisión de entrenamiento (bf16) |
| Idiomas soportados | en, zh (prompts y documentación) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (carga vía diffusers) |

## Arquitectura y entrenamiento

El linaje principal es un LoRA de rango 32 y alpha 16 aplicado sobre UNet y ambos text encoders, entrenado con AdamW8bit, scheduler cosine y precisión bf16 sobre buckets de 1024, con batch size 1. La tasa de aprendizaje fue de 1e-4 para el UNet y 5e-5 para el text encoder. El dataset consta de 99 imágenes seleccionadas y revisadas manualmente con caption (64 de uniforme escolar, 14 de ropa de gimnasia, 9 de ropa casual y 12 de chándal), procedentes de un conjunto mayor de 293 candidatas que no entró en el entrenamiento ni se publicó en el repositorio de datos. El fichero de pesos publicado tiene SHA-256 `59EE56E97CA57D19E6A19F082E6EF082E1E182F7BE2C307807F8889D3B4BF7F9`.

El linaje AutismMix Pony se entrenó con los mismos 99 datos, repeats 2, 7 épocas, rango 64 y alpha 32, en torno a 347 pasos; su E6 tiene SHA-256 `AF28031F3823C63B84271903D9B3D621A1374993F318AFD56327690E283A28A4`. El linaje MOSS-Image se entrenó sobre MOSS-Image Base y se recomienda E9 (SHA-256 `412d82b59e58efe2a86690500fd1528dab475c94ee3469977e398a0c021e2657`), con E10 también publicado pero no recomendado. No se documentan innovaciones de decodificación especulativa, atención lineal ni mecanismos híbridos: es un adaptador de difusión convencional y su innovación está en la curaduría del dataset y en la evaluación por épocas con semillas fijas.

## Capacidades

- Generación de ilustración anime del personaje Kikyo Kushida con identidad estable mediante el token `kikyo_kushida`.
- Control de cinco variantes de vestuario mediante tokens dedicados: `kikyo_kushida_school_uniform`, `kikyo_kushida_gym_uniform`, `kikyo_kushida_casual` y `kikyo_kushida_tracksuit` (el conjunto de cuatro tokens de vestuario más el de identidad).
- Composición de escenas con prompts de entorno, plano y luz (interior de aula, exterior, plano medio, cuerpo entero en carrera).
- Compatibilidad con técnicas estándar de SDXL: CLIP skip 2, CFG, samplers Euler a, Hires y ADetailer (con precauciones de deriva de identidad en el retoque facial).
- Soporte de tres bases distintas con prompts incompatibles entre sí: waiIllustriousSDXL v17, AutismMix Pony y MOSS-Image.
- Prompts bilingües (inglés y chino) según los idiomas declarados.
- No dispone de tool calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking: es un modelo de imagen, no de texto.

## Casos de uso

- Ilustración de fan art consistente: usar E3 a escala 0.8 con el token de identidad y el de uniforme escolar para generar retratos de personaje reproducibles entre sesiones, gracias a la semilla fija y a los parámetros documentados.
- Creación de hojas de personaje y referencias de vestuario: generar el mismo personaje en uniforme, gimnasia, casual y chándal con los cuatro tokens de ropa para construir una guía visual coherente de un proyecto.
- Prototipado de escenas para cómic o novela ligera: componer planos medios y cuerpo entero con prompts de entorno (aula, exterior) y resolución 768×1152, adecuada para maquetación vertical.
- Integración en pipelines de difusión con diffusers: cargar el safetensors como adaptador LoRA sobre un checkpoint SDXL Illustrious y automatizar lotes de imágenes por personaje en un script de generación.
- Evaluación comparativa de bases: reutilizar los tres linajes (Illustrious, Pony y MOSS) para medir cómo cambia la fidelidad del personaje según la base subyacente, con los SHA-256 publicados como referencia de integridad.
- Reproducción de resultados de investigación: los manifiestos de evaluación incluyen parámetros y SHA-256 por imagen, lo que permite replicar las comparativas E1–E7 con las semillas `20260912` y `20260913`.
- Generación de material para comunidades de fans: producir variantes de vestuario del personaje para foros o redes, respetando las restricciones de la licencia OpenRAIL-M y los derechos del titular original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye evaluaciones cualitativas por épocas con semillas fijas, no métricas cuantitativas:

| Evaluación | Configuración | Resultado descrito |
|---|---|---|
| Ronda 1: uniforme escolar, plano medio | E1–E7, seed 20260912, LoRA 0.8 | E1–E2 no fijan el uniforme; desde E3 aparecen chaqueta roja y corbata azul correctas |
| Ronda 2: ropa de gimnasia, cuerpo entero en carrera | E3–E7, seed 20260913, LoRA 0.8 | E3 mantiene mejor camiseta blanca, ribete rojo y pantalón corto rojo; E4–E5 sobretiñen de rojo la camiseta; E6–E7 exageran el contorno del pecho |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un LoRA sobre SDXL, la inferencia requiere cargar el checkpoint base SDXL completo más el adaptador, lo que sitúa el consumo en el rango típico de SDXL (no confirmado en la información).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; depende del checkpoint base SDXL que se utilice.
- Opciones de despliegue: librería diffusers (declarada como `library_name`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles; la model card solo fija parámetros de muestreo (Euler a, 28 pasos, CFG 4.5, CLIP skip 2 en el linaje principal; Euler a, 24 pasos, CFG 6 en Pony).

## Comparativa con modelos similares

| Modelo | Base | Tipo | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kikyo Kushida LoRA (este) | waiIllustriousSDXL v17 / AutismMix Pony / MOSS-Image | LoRA de personaje, 3 linajes | 99 imágenes curadas | creativeml-openrail-m | Hugging Face, 259 descargas |
| LoRA de personaje SDXL genérico | SDXL / Illustrious | LoRA de personaje | variable | variable según autor | no disponible |
| Checkpoint de personaje completo | SDXL | checkpoint completo | variable | variable | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables concretos en la información proporcionada; la comparativa se limita a la categoría y no a métricas.

## Limitaciones y advertencias

- Los tres linajes son incompatibles entre sí: prompts, negativos y bases no se pueden mezclar; cargar un peso de Pony o MOSS sobre Illustrious produce resultados incorrectos.
- El linaje principal no es compatible con SD 1.5 ni SD 2.x; solo funciona con bases SDXL de la familia Illustrious o NoobAI.
- Riesgo de deriva de identidad al usar ADetailer: si no se repiten en el prompt facial los rasgos (pelo rubio corto, cinta, ojos rosa-violeta), el rostro puede convertirse en otro personaje.
- El LoRA no incluye tokens de vestuario en el linaje Pony: allí la ropa se describe en lenguaje natural y no hay disparadores dedicados.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de ilustración anime, puede reproducir estilos y proporciones del dataset de origen.
- Riesgo de alucinación visual: no aplica en el sentido de texto, pero sí de artefactos anatómicos (manos, dedos) que la model card mitiga con negativos explícitos.
- Restricciones de licencia: CreativeML OpenRAIL-M impone restricciones de uso (prohibición de usos ilícitos, fraudulentos, de acoso o explotación) y obliga a verificar la legislación local sobre los materiales de entrenamiento.
- El personaje y la obra original pertenecen a sus titulares; este es un derivado no oficial de fan art y su uso comercial requiere revisión legal adicional.
- La información no detalla requisitos de hardware ni latencias, por lo que la planificación de producción debe hacerse por prueba directa sobre el checkpoint base elegido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/kikyokushida-Lora
- Dataset de entrenamiento: https://huggingface.co/datasets/abbuibuibui/kikyokushida-Dataset
- README en inglés: https://huggingface.co/abbuibuibui/kikyokushida-Lora/blob/main/README_EN.md
- Comparativa ronda 1 (uniforme escolar): https://huggingface.co/abbuibuibui/kikyokushida-Lora/blob/main/evaluation/round1_epoch_compare/round1_epoch_compare.jpg
- Comparativa ronda 2 (ropa de gimnasia): https://huggingface.co/abbuibuibui/kikyokushida-Lora/blob/main/evaluation/round2_gym_compare/round2_gym_compare.jpg
- Manifiesto ronda 1: https://huggingface.co/abbuibuibui/kikyokushida-Lora/blob/main/evaluation/round1_epoch_compare/manifest.json
- Manifiesto ronda 2: https://huggingface.co/abbuibuibui/kikyokushida-Lora/blob/main/evaluation/round2_gym_compare/manifest.json
