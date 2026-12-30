# abbuibuibui/SakiSaki-Lora

## Resumen

SakiSaki-Lora es un LoRA de personaje no oficial para el modelo de difusion SDXL, entrenado sobre la linea AutismMix Pony, que representa a Saki Saki del anime y manga *Girlfriend, Girlfriend*. Lo publica el usuario abbuibuibui en Hugging Face como un derivado hecho por fans, sin vinculacion con los titulares de derechos de la obra.

El repositorio se distribuye con la libreria `diffusers` y ocupa 3,2 GB. El autor indica que actualmente solo contiene los pesos de la linea AutismMix Pony, ubicados en la carpeta `autism_pony/`, y advierte de que no deben cargarse en Illustrious ni en MOSS-Image. El archivo recomendado es `autism_pony/saki-000006.safetensors` (epoch 6), con un peso de 456.497.812 bytes y hash SHA-256 `449b16eda73f663aab85d6fb42cb330bec4e6a0a3f095404ee725aef534e5384`.

Es relevante para desarrolladores e investigadores que trabajen con personalizacion de personajes en SDXL y quieran evaluar LoRA de rango 64 entrenados con un conjunto de datos pequeno (60 imagenes fijas, 7 epochs y 301 pasos de optimizador). La ficha refleja que el autor no ha publicado evaluaciones exhaustivas: solo una imagen de muestra seleccionada para la epoch 6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea AutismMix Pony) |
| Parametros totales | no disponible (rango 64, alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (archivos `saki-000001` a `saki-000006` y `saki.safetensors`) |

Datos adicionales del repositorio:

| Dato | Valor |
|---|---|
| ID en Hugging Face | abbuibuibui/SakiSaki-Lora |
| Autor | abbuibuibui |
| Libreria | diffusers |
| Tamano del repositorio | 3,2 GB |
| Archivo recomendado | `autism_pony/saki-000006.safetensors` (E6) |
| Peso del archivo E6 | 456.497.812 bytes |
| SHA-256 de E6 | `449b16eda73f663aab85d6fb42cb330bec4e6a0a3f095404ee725aef534e5384` |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-30 |
| Fecha de actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo es un LoRA de adaptacion de bajo rango disenado para SDXL, especificamente para la linea AutismMix Pony. El autor indica un rango de 64 y un alpha de 32, con 301 pasos de optimizador. Los archivos `saki-000001` a `saki-000006` corresponden a las epochs E1 a E6; el archivo `autism_pony/saki.safetensors` sin numeracion es E7 y no es la version recomendada. La identidad capturada se describe en la model card como "pink hair, pink eyes".

El conjunto de entrenamiento consistio en 60 imagenes fijas, con repeticiones 2 y 7 epochs. Las leyendas (captions) son prosa en lenguaje natural; no existe un token de activacion separado para ropa, por lo que el atuendo debe describirse en el prompt. Para prompts con ojos cerrados, el autor indica omitir el color de ojos.

La receta de inferencia recomendada en la model card es E6 a fuerza 1.0, con prompt:

`score_9, score_8_up, score_7_up, source_anime, 1girl, solo, saki, pink hair, pink eyes, standing indoors, school uniform, looking at viewer`

Prompt negativo:

`source_pony, source_furry, monochrome, greyscale, extra person, 1boy, male, multiple girls, 2girls, purple twintails, purple eyes, blonde hair, green eyes, silver hair`

Para la imagen de muestra se uso resolucion 832×1216, muestreador Euler a, 24 pasos, CFG 6 y CLIP skip 2. El autor no detalla datos adicionales del dataset, tecnicas de regularizacion ni procesos de RLHF/DPO, que no aplican a este tipo de adaptador.

## Capacidades

- Generacion de imagenes fotorrealistas o de estilo anime dentro de la familia SDXL, condicionada por prompts de texto.
- Personalizacion de personaje: Saki Saki con pelo rosa y ojos rosas, con ropa y escenarios controlados por el prompt.
- Soporte de prompts en ingles y captura de datos en ingles y chino (`en`, `zh`), segun los metadatos.
- Integracion con la libreria `diffusers` y con los flujos habituales de carga de LoRA en SDXL.
- No dispone de tool calling, agentes, razonamiento multi-paso, modo de pensamiento, vision ni audio, porque es un adaptador de difusion de imagenes.
- No incluye tokens de activacion independientes para vestuario; el control de ropa es puramente textual.

## Casos de uso

- Ilustracion de fan art con control de identidad: cargar `autism_pony/saki-000006.safetensors` a fuerza 1.0 en un pipeline SDXL con base AutismMix Pony y describir escena y atuendo en el prompt. Adecuado porque el LoRA esta entrenado sobre esa linea concreta.
- Generacion de paneles para comics o webtoon de fans: el LoRA permite mantener coherencia de cabello y ojos rosa entre escenas cambiando solo pose y fondo en el prompt.
- Prototipado de avatares para foros o comunidades: el modelo genera retratos 832×1216 en pocos pasos (la muestra usa 24 pasos, CFG 6 y CLIP skip 2).
- Evaluacion de LoRA de rango 64: util para investigadores que comparan el efecto de rangos altos en SDXL con datasets de 60 imagenes y 7 epochs.
- Base para fine-tuning posterior: el repositorio incluye las epochs E1 a E7, lo que permite analizar sobreajuste e iterar con el checkpoint intermedio mas adecuado.
- Pruebas de pipeline en `diffusers`: el formato safetensors y la estructura de carpetas `autism_pony/` permiten integrar el adaptador en scripts de generacion por lotes.
- Referencia para flujos en chino e ingles: los tags y la model card bilingue (README.md y README_zh.md) sirven como ejemplo de documentacion en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo incluye una imagen de muestra seleccionada de la epoch 6, no una matriz de evaluacion completa.

## Requisitos de hardware

- El repositorio ocupa 3,2 GB, pero el archivo recomendado E6 pesa 456.497.812 bytes (unos 456 MB). El LoRA se suma a la VRAM del modelo base SDXL.
- Para inferencia con SDXL en precision fp16 se recomienda al menos 8 GB de VRAM; con cuantizacion o con el modelo base en fp8 puede ejecutarse en GPU de 6-8 GB.
- GPU recomendadas para produccion: A100, H100 o L40S con SDXL; en consumidor, RTX 4090, RTX 4080 o RTX 3090 con 12-24 GB de VRAM.
- Compatible con GPU de consumo de gama media (RTX 3060 12 GB, RTX 4060 Ti 16 GB) si se usa SDXL en fp16 y resolucion moderada.
- Opciones de despliegue: `diffusers` (libreria declarada en el repositorio), Automatic1111/Forge, ComfyUI y Stable Diffusion WebUI con soporte de LoRA; no consta compatibilidad con llama.cpp, Ollama ni vLLM, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles en la informacion proporcionada. La receta de muestra usa 24 pasos con Euler a y CFG 6, lo que orienta el coste de inferencia.

## Comparativa con modelos similares

| Aspecto | SakiSaki-Lora (E6) | LoRA de personaje SDXL generico | Modelo base AutismMix Pony |
|---|---|---|---|
| Tipo | LoRA de personaje | LoRA de personaje | Modelo base SDXL |
| Parametros | no disponible (rank 64, alpha 32) | no disponible | no disponible en esta ficha |
| Contexto | no aplica (imagen) | no aplica | no aplica |
| Licencia | creativeml-openrail-m | variable segun autor | variable segun autor |
| Disponibilidad | Hugging Face, 0 descargas, 0 likes | variable | variable |
| Rendimiento comparado | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otras fichas comparables en la informacion proporcionada; la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un derivado creado por fans; los derechos del personaje y de la obra original pertenecen a sus titulares. El autor lo declara explicito.
- Licencia `creativeml-openrail-m`: conviene revisar sus restricciones antes de cualquier uso comercial o de despliegue en produccion.
- El repositorio solo contiene la linea AutismMix Pony. El autor advierte de que no se carguen estos archivos en Illustrious ni en MOSS-Image; los pesos de WAI/Illustrious y MOSS-Image llegarian en el futuro.
- El archivo `autism_pony/saki.safetensors` sin numeracion es E7 y no es la version recomendada; usar E6 a 1.0 segun la model card.
- Dataset pequeño (60 imagenes, 2 repeticiones, 7 epochs, 301 pasos): riesgo de sobreajuste a las poses y atuendos de entrenamiento y de escasa variedad en expresiones o encuadres.
- No hay token de ropa; si el atuendo no se describe en el prompt, el modelo puede mezclar elementos de las imagenes de entrenamiento.
- El autor recomienda prompt negativo con terminos para evitar rasgos de otros personajes (purple twintails, blonde hair, green eyes, silver hair), lo que indica confusiones frecuentes con personajes similares.
- Evaluacion insuficiente: solo una imagen de muestra seleccionada, sin matriz de evaluacion ni metricas.
- Idiomas declarados `en` y `zh`; los prompts fuera de ingles pueden degradar la adherencia del LoRA.
- Riesgo de alucinacion visual y de artefactos propios de SDXL, especialmente en manos y coherencia de detalles a resoluciones altas o con pasos bajos.
- Descargas y likes nulos en el momento de la consulta: no hay evidencia comunitaria de estabilidad ni de calidad en distintos entornos.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/SakiSaki-Lora
- Documentacion en chino del autor: `./README_zh.md` (referenciada en la model card)
- Carpeta de pesos AutismMix Pony: `autism_pony/` dentro del repositorio
- Imagen de muestra E6: `./showcase_autism_pony/05_standing_uniform.png`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la busqueda web.
