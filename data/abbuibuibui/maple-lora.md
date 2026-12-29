# abbuibuibui/Maple-Lora

## Resumen

Maple-Lora es un LoRA de personaje no oficial para el modelo de difusion SDXL, entrenado sobre la linea AutismMix Pony por el usuario abbuibuibui. Representa a Maple, protagonista del anime *BOFURI: I Don't Want to Get Hurt, so I'll Max Out My Defense*, y su proposito es condicionar la generacion de imagenes para reproducir de forma consistente la identidad visual del personaje.

El repositorio contiene exclusivamente los pesos de la variante AutismMix Pony, ubicados en la carpeta `autism_pony/`. El autor advierte de que los archivos no deben cargarse sobre Illustrious ni sobre MOSS-Image, y de que en el futuro se anadiran pesos especificos para esas lineas en el directorio raiz y en `moss/` respectivamente.

El archivo recomendado es `autism_pony/maple-000006.safetensors` (epoch E6) a escala 1.0, de 456.497.156 bytes. El archivo sin numerar `autism_pony/maple.safetensors` corresponde a E7 y no es la version recomendada. Se trata de un derivado hecho por fans y no de un producto oficial. El repo ocupa 3.2 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea AutismMix Pony) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp16, sin indicacion explicita) |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |

Detalles adicionales del entrenamiento y de los archivos:

| Parametro | Valor |
|---|---|
| Rank / alpha | 64 / 32 |
| Pasos de optimizacion | 350 |
| Epocas | 7 |
| Repeticiones por imagen | 3 |
| Imagenes de entrenamiento | 50 |
| Fichero recomendado | `autism_pony/maple-000006.safetensors` (E6) |
| Tamano del fichero E6 | 456.497.156 bytes |
| SHA-256 (E6) | 9e1ca5ee469e1cfc9e22d1c50c14a2fceb2da10cad3496a842147a902edff797 |
| Tamano del repositorio | 3.2 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre el modelo base o checkpoint SDXL derivado de AutismMix Pony (un checkpoint de la comunidad orientada a Pony). La interfaz de inferencia sigue el esquema de difusion: prompt positivo, prompt negativo, resolucion, sampler y CFG. El LoRA se entreno con 50 imagenes fijas, 3 repeticiones por imagen, 7 epocas, rank 64, alpha 32 y 350 pasos de optimizacion.

Las descripciones (captions) son prosa en lenguaje natural y cubren la identidad del personaje: pelo negro corto, pinza con cruz blanca y ojos grises. No hay un token de vestuario separado: la ropa debe describirse en el prompt. En prompts con los ojos cerrados se omite el color de ojos. La receta recomendada por el autor usa prompt de calidad `score_9, score_8_up, score_7_up, source_anime` y parametros de muestreo Euler a, 24 pasos, CFG 6 y CLIP skip 2 a resolucion 832x1216, con LoRA a peso 1.0.

## Capacidades

- Generacion de imagenes de personaje consistentes sobre SDXL con la linea AutismMix Pony.
- Reproduccion de la identidad visual codificada en las captions: pelo negro corto, pinza con cruz blanca, ojos grises.
- Control de escena y vestuario mediante prompt en lenguaje natural (por ejemplo, "black and red armor", "medium shot", "looking at viewer").
- Control de estilo mediante prompt negativo dirigido (el autor incluye una lista con exclusiones como `source_pony`, `source_furry`, `monochrome`, personajes masculinos y rasgos de otros personajes).
- Compatible con el ecosistema diffusers y con flujos de ComfyUI/WebUI de la comunidad que soportan LoRA sobre Pony.
- Cobertura linguistica declarada: en, zh.
- No dispone de tool calling, razonamiento, codigo, vision ni audio: es un adaptador de generacion de imagen.

## Casos de uso

- Fichas de personajes para proyectos de fan art: generacion repetida de Maple en distintos encuadres usando la receta recomendada (E6, peso 1.0, 832x1216, CFG 6) para mantener su identidad entre multiples variantes.
- Ilustracion de escenas narrativas: el LoRA permite fijar al personaje mientras el prompt describe la accion y el entorno, util para webcomics o storyboards gestionados por un mismo equipo.
- Creacion de disenos de vestuario alternativos: al no existir token de vestuario, se puede describir "black and red armor" u otras combinaciones en el prompt y mantener el rostro y el pelo del personaje.
- Generacion de key art y miniaturas para canales de contenido sobre BOFURI: a partir de prompt de calidad (`score_9, score_8_up, score_7_up`) y prompt negativo del autor, se obtienen imagenes coherentes de forma consistente.
- Pruebas A/B de estilo sobre AutismMix Confetti: el autor indica que las imagenes de muestra se renderizaron sobre AutismMix Confetti, por lo que sirve como referencia comparativa de resultados sobre esa configuracion.
- Dataset sintetico para otros LoRA: usar el LoRA para producir imagenes del personaje en multiples angulos y luego etiquetarlas para entrenar variantes sobre otras lineas (Illustrious, MOSS-Image), dado que el autor anuncia que publicara archivos especificos para esas bases.
- Experimentacion con escalas y epocas: los archivos E1 a E7 permiten comparar el efecto del entrenamiento sobre la fidelidad del personaje y el sobreajuste a partir de la sexta epoca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta 4 imagenes de muestra seleccionadas de E6 y no describe una matriz de evaluacion completa ni metricas numericas de fidelidad, FID o similitud de personaje.

## Requisitos de hardware

- El fichero recomendado (E6) ocupa 456.497.156 bytes (aproximadamente 435 MiB) en safetensors, por lo que se puede cargar sobre una instancia SDXL completa; la carga principal recae en el checkpoint base.
- VRAM estimada para inferencia sobre SDXL en fp16: no disponible de forma explicita, aunque un LoRA de este tamano no anade requisitos significativos por encima del modelo base.
- GPU recomendadas por encima del modelo base: no disponible en la model card; no se indican A100, H100 ni modelos consumer concretos.
- Comportamiento en GPU de consumo (RTX 4090, 3090, etc.): no disponible en la informacion proporcionada.
- Opciones de despliegue: `diffusers` (declarado como libreria), y por extension los runners que soportan LoRA sobre SDXL/Pony; la model card no enumera vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponible.
- Ajustes de referencia indicados por el autor: 832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Estado |
|---|---|---|---|---|
| abbuibuibui/Maple-Lora (este) | LoRA de personaje | AutismMix Pony (SDXL) | creativeml-openrail-m | Publicado, 0 descargas, 0 likes |
| Variantes de la misma autoria para Illustrious | LoRA de personaje | Illustrious (anunciado) | anunciado en el mismo repo | No disponibles todavia; el autor indica que iran en la raiz |
| Variantes de la misma autoria para MOSS-Image | LoRA de personaje | MOSS-Image (anunciado) | anunciado en el mismo repo | No disponibles todavia; el autor indica que iran en `moss/` |
| Otros LoRA de personajes SDXL | LoRA de personaje | SDXL / Pony / Illustrious | variable | No disponible en la informacion proporcionada |

No se dispone de datos comparativos de fidelidad, parametros ni contexto de LoRA alternativos en la informacion suministrada.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos actuales solo funcionan en la linea AutismMix Pony; el autor pide explicitamente no cargarlos sobre Illustrious ni sobre MOSS-Image.
- El archivo sin numerar `autism_pony/maple.safetensors` corresponde a E7 y no es el recomendado; usar E6 a escala 1.0 salvo prueba propia.
- Riesgo de sobreajuste a partir de ciertas epocas: hay siete epochs entrenados con solo 50 imagenes, por lo que conviene comparar E6 frente a otras versiones antes de produccion.
- Riesgo de aparicion de rasgos de otros personajes: el prompt negativo del autor incluye un filtro largo de rasgos ajenos, lo que sugiere que el modelo base puede introducirlos. Sin ese filtro los resultados empeoran.
- Alucinacion o artefactos propios de los modelos de difusion: no hay datos cuantitativos en la model card; el autor solo muestra 4 imagenes seleccionadas.
- Cobertura linguistica limitada a en y zh, con captions en lenguaje natural; los prompts en otras lenguas no estan documentados.
- Licencia CreativeML Open RAIL-M: impone restricciones de uso (clausulas de uso aceptable); es necesario revisar los terminos antes de uso comercial y no se permite el uso como producto oficial.
- El modelo es un derivado hecho por fans: los derechos del personaje y de la obra original pertenecen a sus titulares, lo que limita el uso comercial de las imagenes generadas.
- No hay informacion sobre sesgos, composicion del dataset ni evaluacion independiente; el archivo de modelo no cuenta con descargas ni likes que permitan inferir validacion de la comunidad.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/abbuibuibui/Maple-Lora
- README en chino referenciado por el autor: ./README_zh.md (relativo al repo)
- Carpeta de pesos Pony: `autism_pony/` (relativa al repo)
- Imagenes de muestra citadas: `./showcase_autism_pony/01_face_calm.png`, `02_looking_aside.png`, `04_upper_armor.png`, `15_no_outfit_token.png`
- Enlace a paper, blog o demo: no disponible en la informacion proporcionada.
