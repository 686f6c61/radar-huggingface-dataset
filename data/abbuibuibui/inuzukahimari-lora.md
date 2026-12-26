# abbuibuibui/InuzukaHimari-Lora

## Resumen

InuzukaHimari-Lora es un LoRA de personaje de caracter no oficial para Inuzuka Himari, personaje de la obra *Can a Boy-Girl Friendship Survive?*, desarrollado por el usuario abbuibuibui. El LoRA esta entrenado sobre la linea **AutismMix Pony**, una variante de SDXL orientada a ilustracion anime, y se publica bajo la libreria `diffusers`. El problema que resuelve es la reproduccion consistente de un personaje concreto (cabello azul, ahoge y ojos azules) en pipelines de generacion de imagen SDXL/Pony, sin necesidad de reentrenar el modelo base.

El repositorio contiene actualmente solo los pesos de la linea AutismMix Pony, ubicados en el subdirectorio `autism_pony/`. El autor advierte explicitamente de que estos archivos no deben cargarse sobre Illustrious ni sobre MOSS; los pesos para WAI/Illustrious y MOSS-Image se publicaran mas adelante en la raiz y en `moss/` respectivamente. El archivo recomendado es `autism_pony/himari_inuzuka-000006.safetensors` (epoch E6), de 456.533.788 bytes, con hash SHA-256 `15f3c6fd052a7c2e5a29f494a2726a17283406504568f26555b9ba5ec129b1d9`.

Es relevante porque documenta de forma inusualmente explicita la receta de entrenamiento, el epoch recomendado, los prompts de activacion y negativos, y el entorno de evaluacion (AutismMix Confetti), lo que facilita su reproduccion por terceros. Se trata de un derivado hecho por fans, sin relacion oficial con los titulares de derechos del personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre SDXL, linea AutismMix Pony |
| Parametros totales | No disponible como cifra absoluta; LoRA con rank 64 y alpha 32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion de imagen) |
| Tipos de cuantizacion | No disponible; pesos en safetensors (precision no especificada) |
| Idiomas soportados | en, zh (segun metadatos del repositorio) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (directorio `autism_pony/`), libreria `diffusers` |

## Arquitectura y entrenamiento

El LoRA se aplica sobre un modelo base SDXL de la familia Pony (AutismMix Pony), empleando rank 64 y alpha 32. Los datos de entrenamiento son 61 imagenes fijas (stills), con 2 repeticiones por imagen, 7 epochs y 308 pasos de optimizacion. Las leyendas (captions) estan redactadas en prosa en lenguaje natural y no existe un token separado para la ropa: la vestimenta se describe directamente en el prompt.

La identidad del personaje se activa mediante el token `himari_inuzuka`, con los rasgos identificativos "blue hair, ahoge, blue eyes". En los prompts de ojos cerrados se omite el color de ojos. Se recomienda usar el archivo E6 (`himari_inuzuka-000006.safetensors`) con fuerza 1.0; los archivos `himari_inuzuka-000001` a `000006` corresponden a los epochs E1-E6, mientras que el archivo sin numerar `himari_inuzuka.safetensors` corresponde a E7 y no es el recomendado.

Receta de prompt indicada por el autor:

```text
score_9, score_8_up, score_7_up, source_anime, 1girl, solo, himari_inuzuka, blue hair, ahoge, blue eyes, medium shot, school blazer, red tie, looking at viewer, indoor
```

Prompt negativo indicado: `source_pony, source_furry, monochrome, greyscale, extra person, 1boy, male, multiple girls, 2girls, long dark brown hair, blunt bangs, violet eyes, red flower pins, short black hair, brown eyes, asymmetrical bangs`.

Ajustes de generacion de las imagenes de muestra: resolucion 832x1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2.

## Capacidades

- Generacion de imagenes de personaje consistente en pipelines SDXL/Pony (ilustracion anime).
- Reproduccion del diseno de Inuzuka Himari: cabello azul, ahoge y ojos azules, distinguible mediante el token `himari_inuzuka`.
- Variacion de vestuario y pose mediante descripcion en lenguaje natural (por ejemplo, blazer escolar, tie rojo, sunhat).
- Control de encuadre y pose (medium shot, waving, looking aside, perfil) a traves de prompts de texto.
- Prompting negativo para suprimir atributos erroneos de otros personajes (bangs, colores de ojos o pelo no deseados).
- Documentacion bilingue (ingles y chino) en el repositorio.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling ni agentes: es exclusivamente un adaptador de difusion de imagen.

## Casos de uso

- Generacion de fan art consistente del personaje: usar el token `himari_inuzuka` con la receta recomendada permite obtener variaciones de pose y ropa manteniendo rasgos canonicos, algo dificil de lograr solo con prompting sobre el modelo base.
- Ilustracion de portada y escenas para ficcion o dojinshi: la combinacion de prompts natural-language para vestuario permite cambiar el atuendo sin tokens adicionales, agilizando la produccion de ilustraciones de escenas concretas.
- Prototipado de pipelines de imagen SDXL con `diffusers`: al estar empaquetado como LoRA en formato safetensors y bajo la libreria `diffusers`, puede integrarse en scripts de inferencia y en entornos tipo ComfyUI o Automatic1111 como adaptador del modelo base.
- Generacion por lotes de assets de personaje (avatars, banners, ilustraciones de perfil): con resolucion 832x1216 y Euler a a 24 pasos se obtienen imagenes de calidad razonable sin ajustes finos, aunque no se han documentado metricas de throughput.
- Evaluacion comparativa de epochs de LoRA en investigacion practica: el repositorio publica seis checkpoints (E1-E6) y un septimo sin numerar (E7), lo que permite estudiar el sobreajuste a lo largo del entrenamiento con un caso real documentado (61 imagenes, 308 pasos).
- Base para ajustes posteriores de personaje: el LoRA puede usarse como punto de partida para LoRAs derivados (por ejemplo, variantes de vestuario o de estilo) sobre la misma linea Pony.
- Material educativo sobre entrenamiento de LoRAs de personaje: la model card detalla repeticiones, epochs, rank, alpha, captions y prompts negativos, constituyendo una referencia concreta para quienes entrenan adaptadores similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial. El archivo LoRA ocupa unos 456 MB (E6), pero la inferencia requiere cargar tambien el modelo base SDXL/Pony completo; el requisito de VRAM vendra determinado por ese modelo base, no por el adaptador.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; no se especifica un umbral de VRAM.
- Opciones de despliegue: libreria `diffusers` (formato safetensors). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponibles; las imagenes de muestra se generaron con Euler a, 24 pasos, CFG 6 y CLIP skip 2 a 832x1216, sin tiempos reportados.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada; los tres campos aplicables se marcan como no disponibles.

| Modelo | Parametros del adaptador | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InuzukaHimari-Lora (abbuibuibui) | LoRA rank 64, alpha 32 | No aplica; imagenes 832x1216 documentadas | No disponible | creativeml-openrail-m | HF: abbuibuibui/InuzukaHimari-Lora |
| Alternativas LoRA de personaje sobre Pony/SDXL | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos actuales son exclusivos de la linea AutismMix Pony y el autor advierte de que no deben cargarse sobre Illustrious ni sobre MOSS; hacerlo producira resultados invalidos.
- El archivo sin numerar `autism_pony/himari_inuzuka.safetensors` corresponde a E7 y no es el recomendado; el autor recomienda explicitamente E6 a fuerza 1.0.
- La evaluacion publicada consiste solo en 6 imagenes seleccionadas de E6, no en una matriz completa de evaluacion, por lo que el rendimiento en otras poses, expresiones o estilos no esta verificado.
- Es un derivado no oficial hecho por fans; los derechos del personaje y de la obra original pertenecen a sus titulares, lo que introduce riesgo legal en usos comerciales.
- La licencia es `creativeml-openrail-m`, que impone restricciones de uso comercial y de redistribucion; conviene revisar sus terminos antes de cualquier uso en produccion.
- Al tratarse de un LoRA de personaje anime, existe riesgo de deriva hacia rasgos de otros personajes; el propio autor incluye un prompt negativo extenso para mitigarlo.
- El conjunto de entrenamiento es pequeno (61 imagenes), lo que puede limitar la generalizacion a vestuarios, angulos o expresiones no representados.
- La informacion sobre cuantizaciones, parametros totales del adaptador y requisitos de VRAM no esta disponible en la documentacion.
- Los campos de pipeline, descargas y likes aparecen vacios o a cero; no hay senales de adopcion ni de mantenimiento por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/InuzukaHimari-Lora
- README en chino: ./README_zh.md (referenciado en la model card del repositorio)
- Directorio de pesos AutismMix Pony: `autism_pony/` dentro del repositorio
- Directorio de imagenes de muestra: `showcase_autism_pony/` dentro del repositorio
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
