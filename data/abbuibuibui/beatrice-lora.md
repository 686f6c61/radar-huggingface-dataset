# abbuibuibui/Beatrice-Lora

## Resumen

Beatrice-Lora es un LoRA de personaje no oficial para Beatrice, personaje de la serie *Re:Zero − Starting Life in Another World*, distribuido por el usuario abbuibuibui en Hugging Face. No es un modelo de lenguaje, sino un adaptador de difusion entrenado sobre el modelo base waiIllustriousSDXL v17, una variante de la familia SDXL/Illustrious orientada a generacion de imagenes anime. El repositorio contiene, ademas, una segunda linea de adaptadores entrenada sobre MOSS-Image, un modelo base distinto que no debe confundirse con SDXL.

El modelo resuelve el problema de consistencia de personaje en generacion de imagenes: permite reproducir de forma fiable el diseno de Beatrice (cabello rubio con twin drills, ojos azules, lazo y corona) mediante tokens de activacion especificos. Se publican siete epocas formales (E1-E7) para la linea WAI/Illustrious y diez para la linea MOSS-Image, con recomendaciones explicitas de uso: E6 a fuerza 0.8 para la primera y E9 a fuerza 1.0 para la segunda.

Su relevancia es practica para quienes generan arte fan o ilustracion de personaje con SDXL: ofrece pesos evaluados publicamente con matrices de escenas y fuerzas, hashes SHA-256 verificables y una receta de prompt documentada. El repositorio ocupa 3,1 GB e incluye tanto los safetensors de cada epoca como imagenes de muestra y registros de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet + text encoder de SDXL (linea WAI/Illustrious); LoRA sobre MOSS-Image (linea moss/) |
| Parametros totales | no disponible (adaptador LoRA, no modelo completo) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible; pesos en bf16 durante entrenamiento |
| Idiomas soportados | en, zh (prompts) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (diffusers) |
| Modelo base | waiIllustriousSDXL-v17 (linea raiz); MOSS-Image Base (linea moss/) |
| Dimension LoRA / alpha | dim 32 / alpha 16 (linea WAI) |
| Tamano del repositorio | 3,1 GB |
| Epocas publicadas | E1-E7 (WAI/Illustrious); E1-E10 (MOSS-Image) |
| Fuerza recomendada | 0.8 (E6, WAI); 1.0 (E9, MOSS) |
| Tokens de activacion | `beatrice_rezero`, `beatrice_red_dress` (WAI); `beatrice_rezero.` (MOSS) |

## Arquitectura y entrenamiento

La linea principal es un LoRA de rango 32 con alpha 16 aplicado sobre el UNet y el text encoder de waiIllustriousSDXL v17. El entrenamiento uso AdamW8bit con learning rate de 1e-4 para el UNet y 5e-5 para el text encoder, precision bf16 y buckets de 1024 px. El dataset consta de 70 imagenes fijas de un unico conjunto de ropa, con captions que comienzan por `beatrice_rezero, beatrice_red_dress`, `keep_tokens=2` y repeticiones 2. Se entrenaron siete epocas; la E7 proviene de una reanudacion identificada como `beatrice_rE7S868`. No se documenta uso de RLHF ni de tecnicas de refinamiento posteriores, algo esperable en un LoRA de difusion.

La segunda linea, bajo `moss/`, se entreno sobre MOSS-Image Base con un formato de prompt distinto, basado en una frase descriptiva precedida por `beatrice_rezero.` y sin la cadena de tags estilo WAI. La model card advierte explicitamente de que no se deben mezclar bases ni recetas de prompt entre ambas lineas. La evaluacion publicada incluye una matriz de nueve escenas por cuatro fuerzas (0.4, 0.6, 0.8 y 1.0) para las epocas E5, E6 y E7, de la que se concluye que E6 ofrece el mejor equilibrio global a 0.8.

## Capacidades

- Generacion de imagenes de personaje consistente: reproduce el diseno de Beatrice (rubio, twin drills, ojos azules, lazo, corona) con los tokens de activacion.
- Control de identidad y vestuario mediante dos tokens separados: `beatrice_rezero` para identidad y `beatrice_red_dress` para el conjunto rojo.
- Estilizacion anime compatible con el ecosistema Illustrious/SDXL, incluyendo tags de calidad como `masterpiece`, `best quality` o `absurdres`.
- Composicion de escenas variadas: retrato frontal, tres cuartos, perfil, cuerpo completo, sentada, fondos simples y escenas complejas, segun la matriz de evaluacion.
- Funcionamiento sin token de vestuario (imagen 10 de la evaluacion) y sin token de activacion (imagen 11), aunque con menor fidelidad.
- Linea alternativa para MOSS-Image con prompts en lenguaje natural y control de muestreo especifico (Euler, 50 pasos, CFG 3, shift 5, SLG skip 22/24/26).
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje: es un adaptador de difusion.

## Casos de uso

- Ilustracion fan de personaje: generar retratos y escenas de Beatrice con identidad estable usando E6 a 0.8 sobre waiIllustriousSDXL v17, aprovechando la receta de prompt documentada.
- Creacion de hojas de personaje: producir vistas frontal, tres cuartos y perfil con el mismo LoRA para mantener coherencia de diseno entre angulos.
- Composicion de escenas narrativas: la matriz de evaluacion cubre exteriores, interiores, fondos simples y escenas complejas, lo que permite planificar ilustraciones de distinta densidad visual.
- Integracion en pipelines de generacion por lotes: al ser un safetensors compatible con diffusers, se puede cargar en scripts de inferencia o en interfaces como ComfyUI y Automatic1111 para producir variaciones masivas.
- Prototipado de arte para proyectos derivados: util para maquetas de fan art, portadas o material promocional no comercial, dado el caracter fan y la licencia OpenRAIL-M.
- Experimentacion con MOSS-Image: la linea `moss/` permite probar el mismo personaje sobre una base distinta con prompts en lenguaje natural, util para comparar familias de modelos.
- Investigacion sobre evaluacion de LoRA: el repositorio publica matrices de escenas por fuerza y hashes SHA-256, lo que facilita reproducir y auditar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, similitud facial) en la informacion disponible. La evaluacion es cualitativa y se limita a matrices visuales por escena y fuerza, con la conclusion de que E6 a 0.8 ofrece el mejor equilibrio y E7 queda cerca.

## Requisitos de hardware

- VRAM estimada: al ser un LoRA sobre SDXL, la inferencia requiere cargar el modelo base completo; se estima en torno a 8-10 GB en fp16 y menos con cuantizacion del base, aunque no se documenta en la informacion disponible.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para el modelo base SDXL; el LoRA en si anade una sobrecarga minima.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas segun la cuantizacion del base, aunque el dato no se confirma en la model card.
- Opciones de despliegue: diffusers (libreria declarada), ComfyUI, Automatic1111 y otros frontends compatibles con safetensors de SDXL.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Epocas publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beatrice-Lora (este) | waiIllustriousSDXL v17 / MOSS-Image | LoRA de personaje | 7 (WAI) + 10 (MOSS) | CreativeML OpenRAIL-M | Hugging Face y ModelScope |
| LoRA de personaje SDXL generico | SDXL / Illustrious | LoRA de personaje | variable | depende del autor | Hugging Face, Civitai |
| LoRA de estilo Illustrious | Illustrious | LoRA de estilo | variable | depende del autor | Hugging Face, Civitai |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con otros LoRA de personaje en la informacion proporcionada.

## Limitaciones y advertencias

- Es un LoRA de personaje, no un modelo de lenguaje: no genera texto, codigo ni razona; cualquier uso conversacional queda fuera de su alcance.
- Solo funciona correctamente sobre waiIllustriousSDXL / familia Illustrious (linea raiz) o sobre MOSS-Image (linea `moss/`); mezclar bases o recetas de prompt degrada el resultado.
- Un unico token de vestuario: no hay conjuntos alternativos en este set, lo que limita la variedad de indumentaria.
- A fuerzas bajas puede perderse la corona pequena, segun advierte la propia model card.
- Riesgo de sobreajuste al dataset de 70 imagenes: poses y composiciones pueden repetirse.
- Diseno infantil estilizado: la model card pide uso responsable.
- Licencia CreativeML OpenRAIL-M para los pesos, con derechos del personaje en manos de sus titulares; la model card indica uso fan no comercial, lo que conviene verificar antes de un despliegue comercial.
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica a difusion), pero la fidelidad al personaje depende de la fuerza y del prompt.
- Los pesos E6 y E9 incluyen hash SHA-256 verificable; conviene comprobarlo tras la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/Beatrice-Lora
- Dataset en Hugging Face: https://huggingface.co/datasets/abbuibuibui/Beatrice-Dataset
- Modelo en ModelScope: https://www.modelscope.cn/models/abbuibuibui/Beatrice-Lora
- Dataset en ModelScope: https://www.modelscope.cn/datasets/abbuibuibui/Beatrice-Dataset
- README en chino: https://huggingface.co/abbuibuibui/Beatrice-Lora/blob/main/README_zh.md
- Registro de evaluacion: https://huggingface.co/abbuibuibui/Beatrice-Lora/blob/main/evaluation/横向测评记录.md
