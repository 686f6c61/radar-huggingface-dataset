# abbuibuibui/Mismis-Lora

## Resumen
Mismis-Lora es una LoRA de personaje para modelos de difusion basados en SDXL, concretamente entrenada sobre la linea AutismMix Pony. La publica el usuario abbuibuibui en Hugging Face y representa a Mismis, personaje de la serie *Our Last Crusade or the Rise of a New World*. Su proposito es fijar la identidad visual del personaje (pelo corto plateado, lazo azul, ojos rojos) mediante un token de disparo y un conjunto de prompts negativos, de modo que el generador pueda reproducirla de forma consistente sin reentrenar el modelo base.

El repositorio pesa 3,2 GB, aunque cada archivo individual de pesos ronda los 456 MB, y sus pesos se distribuyen en la carpeta `autism_pony/`. El autor indica que los pesos son incompatibles con las lineas Illustrious y MOSS, y recomienda cargar la version E6 a peso 1.0 en AutismMix Pony, con imagenes de demostracion renderizadas en AutismMix Confetti. El modelo se registra con la libreria diffusers y licencia CreativeML OpenRAIL-M.

El entrenamiento documentado es pequeno y de caracter etnico-fan: 57 imagenes fijas, tres repeticiones por imagen, siete epocas, rango 64 y alpha 32, lo que da 392 pasos de optimizador. Se trata de una LoRA de uso artistico y de nicho, no de un modelo de proposito general.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64, alpha 32) sobre modelo base de difusion SDXL (linea AutismMix Pony) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (diffusers; pesos en `autism_pony/`) |

## Arquitectura y entrenamiento
La pieza es una red de adaptacion de bajo rango (LoRA) en formato safetensors destinada a un checkpoints frontal de SDXL. Los archivos disponibles son `autism_pony/mismis-000001.safetensors` a `mismis-000006.safetensors`, correspondientes a las epocas E1-E6, mas un `autism_pony/mismis.safetensors` sin numerar que es E7 y que el autor desaconseja. La configuracion documentada es rank 64 y alpha 32.

El entrenamiento se realizo sobre AutismMix Pony con 57 imagenes fijas del personaje, tres repeticiones y siete epocas, totalizando 392 pasos de optimizador. Las leyendas son en prosa natural y el token de identidad se define como "short silver hair, blue bow, red eyes". No se documentan proceso de RLHF, DPO ni metodos de refinamiento adicionales. Las imagenes de muestra del autor corresponden a salidas directas de E6 a peso 1.0 en AutismMix Confetti, resueltas a 832x1216 con muestreador Euler a, 24 pasos, CFG 6 y CLIP skip 2.

## Capacidades
- Generacion de imagenes de personaje (fan art) sobre checkpoints SDXL de la linea Pony.
- Reproduccion fiable de rasgos del personaje mediante token de disparo `mismis`.
- Soporte de prompts positivos multilinea y negativos extensos para control de estilo y anatomia.
- Funcionamiento en resoluciones propias de SDXL, con ejemplo documentado a 832x1216.
- Capacidades de edicion o inpainting no documentadas por el autor.
- Multilingue en lo referente a la documentacion (ingles y chino), no a capacidades del modelo.
- No es un modelo de texto: no tiene tool calling, agentes ni razonamiento conversacional.

## Casos de uso
- Ilustracion fan art de Mismis: activar la LoRA a peso 1.0 con el prompt de ejemplo y ajustar vestuario o plano mediante texto, aprovechando la consistencia del token de identidad.
- Produccion de hojas de personaje: generar variaciones de plano y vestuario con los prompts negativos documentados para evitar mezclas de rostros o cabello.
- Prototipado de escenas para proyectos de ficcion o webcomic: usar 832x1216 y muestreo Euler a a 24 pasos como receta base.
- Generacion de contenido para comunidades de la serie: reutilizar el set de negativos (`source_pony`, `source_furry`, `multiple girls`, etc.) para mantener el estilo objetivo.
- Experimentacion con LoRA sobre linaje Pony: analizar el numero de pasos y epocas del repo como referencia para entrenamientos equivalentes.
- Base para futuras variantes: los pesos de E1-E6 permiten elegir el nivel de sobreentrenamiento segun se desee un personaje mas fiel o mas adaptable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; depende del checkpoint SDXL base cargado junto con la LoRA.
- Cada archivo de pesos ocupa 456.493.532 bytes, por lo que la carga de la LoRA supone una sobrecarga de memoria pequena frente al modelo base.
- GPUs recomendadas: no documentadas por el autor; en general, un checkpoint SDXL completo requiere GPUs de gama alta o consumer con suficiente VRAM, aunque el dato concreto no se especifica.
- Opciones de despliegue: diffusers (libreria declarada), junto con los flujos habituales de SDXL (ComfyUI, A1111) si son compatibles con la linea Pony.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mismis-Lora (este) | 3,2 GB de repo; ~456 MB por archivo E | no aplica | sin benchmarks; showcase de 3 imagenes E6 | creativeml-openrail-m | Hugging Face, 0 descargas |
| Alternativas LoRA de personaje SDXL/Pony | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de datos comparativos publicados para realizar una comparativa cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias
- Conexion limitada a un linaje: los pesos solo funcionan sobre AutismMix Pony; el autor advierte explicitamente de que no deben cargarse en Illustrious o MOSS.
- Archivo recomendado concreto: debe usarse `autism_pony/mismis-000006.safetensors` (E6) a peso 1.0; el archivo sin numerar `mismis.safetensors` (E7) no es el recomendado.
- Dataset muy pequeno (57 imagenes), lo que puede limitar la generalizacion a poses, expresiones y vestuarios no vistos.
- No hay matriz de evaluacion: las imagenes mostradas son tres salidas seleccionadas, no una bateria exhaustiva, por lo que la fiabilidad en casos fuera de ejemplo no esta verificada.
- Rasgos del personaje que dependen del prompt: el vestuario se describe textualmente y no tiene token separado; los prompts de ojos cerrados omiten el color de ojos.
- Uso comercial sujeto a CreativeML OpenRAIL-M, con las restricciones de uso que impone esa licencia; ademas es un derivado fan no oficial sin derechos sobre el personaje.
- Riesgo de sesgo y alucinacion visual: como modelo de difusion, puede producir artefactos anatomicos y mezclas de rasgos si no se aplican los negativos documentados.
- Reintentos y ajuste de CFG/steps recomendados (Euler a, 24 pasos, CFG 6, CLIP skip 2) para reproducir el resultado del autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/Mismis-Lora
- Readme en chino: https://huggingface.co/abbuibuibui/Mismis-Lora/blob/main/README_zh.md
- Directorio de pesos AutismMix Pony: https://huggingface.co/abbuibuibui/Mismis-Lora/tree/main/autism_pony
- Directorio de imagenes de muestra: https://huggingface.co/abbuibuibui/Mismis-Lora/tree/main/showcase_autism_pony
