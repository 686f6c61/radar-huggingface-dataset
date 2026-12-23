# meetara-lab/meetara-rhythm

## Resumen

meeTARA Rhythm es un repositorio de pesos (weights-only) que reempaqueta el modelo ACE Music v1 Flash, un sistema de generacion de musica y canciones a partir de texto. Lo publica meetara-lab como parte del proyecto meeTARA, pero no introduce cambios, fine-tuning, conversion ni recuantizacion respecto al modelo original: se limita a preservar la estructura de componentes del upstream. El modelo base declarado es Qwen/Qwen3.5-2B-Base, sobre el que se construye un language model en bucle (looped transformer) que trabaja junto a un modelo borrador (drafter), un diffusion transformer (DiT) y un decoder de audio.

La relevancia practica del modelo reside en su pipeline de text-to-audio orientado a canciones completas: genera audio vocal o instrumental de hasta 10 minutos en estereo a 48 kHz a partir de una descripcion textual y, opcionalmente, una letra. El repositorio ocupa 26,5 GB e incluye variantes de precision del language model para GPU (BF16, INT8, INT4, FP8 y MXFP8) y para Apple MLX (4 y 8 bits), lo que facilita el despliegue en entornos muy distintos. La licencia es la ACE Music v1 Flash Community License, que permite uso comercial por debajo de un umbral de ingresos y exige atribucion y cumplimiento de su politica de uso aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (language model en bucle) con drafter, diffusion transformer (DiT) y decoder de audio |
| Parametros totales | no disponible (el repositorio ocupa 26,5 GB e incluye multiples variantes de precision) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, INT8, INT4, FP8, MXFP8 (GPU); MLX 4-bit y 8-bit (Apple) |
| Idiomas soportados | en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (licencia "other") |
| Formato de pesos | safetensors (layout upstream con directorios `lm/`, `drafter/`, `dit/`, `decoder/`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de ACE Music v1 Flash, que combina un language model en bucle (looped transformer) con un modelo borrador (drafter) para acelerar la generacion, un diffusion transformer (DiT) que modela la parte acustica y un decoder de audio que convierte la representacion intermedia en audio estereo a 48 kHz. El language model se apoya en Qwen/Qwen3.5-2B-Base como modelo base declarado. El repositorio de meeTARA preserva exactamente la configuracion upstream (`config.json`) y no altera los pesos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales mas alla de las inherentes al esquema looped transformer con drafter y al pipeline de difusion para audio. El empaquetado de meeTARA es un reempaquetado literal de pesos con trazabilidad explicita (commit upstream `24af681c6be59f85cca8213a898de2e0b854ea04`, `provenance.json`, `NOTICE.txt` y `LICENSE`).

## Capacidades

- Generacion de canciones completas, vocales o instrumentales, a partir de una descripcion textual.
- Generacion con letra opcional proporcionada por el usuario (fichero de letras).
- Salida de audio estereo a 48 kHz con duraciones de hasta 10 minutos.
- Soporte de 30 idiomas declarados en los metadatos, incluido hindi (`hi`); telugu (`ta`) y tamil (`te`) no estan declarados ni verificados.
- Pipeline `text-to-audio` compatible con la libreria `ace-music`.
- Variantes de precision para GPU y para Apple MLX que permiten ejecucion en hardware heterogeneo.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio de entrada.

## Casos de uso

- Composicion musical asistida para creadores: el modelo permite generar una cancion completa (hasta 10 minutos) a partir de una descripcion de estilo e instrumentacion, lo que sirve como borrador rapido para productores que necesitan maquetas antes de grabar.
- Generacion de bandas sonoras para videojuegos y audiovisual: con descripciones de ambiente y duracion, se pueden producir pistas instrumentales en estereo a 48 kHz que encajen en escenas o menus.
- Creacion de contenido para redes y publicidad: el pipeline text-to-audio con letra opcional permite iterar rapidamente sobre jingles y piezas cortas con distintos estilos.
- Prototipado de experiencias interactivas: la aplicacion meeTARA (Space y repositorio) puede usar el modelo como backend para generar musica dinamica en funcion de la interaccion del usuario.
- Investigacion en generacion musical: el repositorio ofrece variantes cuantizadas (INT8, INT4, FP8, MXFP8, MLX) que facilitan experimentos comparativos de calidad frente a coste computacional.
- Localizacion de contenido musical multilingue: el soporte declarado de 30 idiomas permite generar letras y voces en idiomas distintos del ingles, aunque la calidad por idioma no esta verificada.
- Despliegue en estaciones de trabajo Apple: las variantes MLX 4-bit y 8-bit permiten ejecutar el modelo en equipos con chip de Apple sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio completo ocupa 26,5 GB e incluye multiples variantes; la variante BF16 del language model es la mas exigente y las variantes INT8, INT4, FP8 y MXFP8 reducen el consumo.
- GPU recomendadas: no disponibles en la documentacion. El pipeline upstream se distribuye para Windows mediante `install.ps1`, lo que sugiere soporte de GPU de consumo, pero no se detallan modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: probable gracias a las variantes cuantizadas, pero sin confirmacion documentada.
- Opciones de despliegue: programa upstream ACE Music (`acemusic run ...`), con variantes MLX para Apple. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meeTARA Rhythm (ACE Music v1 Flash) | no disponible | no disponible | no disponible | ACE Music v1 Flash Community License | Hugging Face (meetara-lab/meetara-rhythm) |
| ACE Music v1 Flash (upstream) | no disponible | no disponible | no disponible | ACE Music v1 Flash Community License | Hugging Face (ACE-Music/ACE-Music-V1-Flash) |
| Qwen/Qwen3.5-2B-Base (modelo base) | ~2B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas de generacion musical en la informacion proporcionada, por lo que la comparativa se limita a identidad de origen y licencia.

## Limitaciones y advertencias

- El repositorio es un reempaquetado de pesos sin cambios: cualquier limitacion del modelo upstream ACE Music v1 Flash aplica integramente.
- La licencia ACE Music v1 Flash Community License permite uso comercial solo por debajo del umbral de ingresos indicado y exige atribucion con enlace a acemusic.ai, inclusion de NOTICE y del acuerdo completo, y una licencia escrita separada para ofrecer un servicio o API de generacion musical independiente.
- Restricciones de uso aceptable: prohibicion de imitar voces o artistas reales sin consentimiento, contenido danino, ilegal o sexualmente explotativo.
- Riesgo de alucinacion y de contenido no fiel a la descripcion textual: no se documentan metricas de fidelidad.
- Soporte de idiomas declarado pero no verificado por idioma; telugu y tamil no estan soportados ni testeados.
- La calidad y coherencia de letras y voces en idiomas distintos del ingles no esta documentada.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.
- El modelo no ofrece tool calling, agentes ni entrada multimodal (solo texto y letra opcional).
- Es responsabilidad del usuario revisar implicaciones de derechos de autor sobre letras y composiciones generadas.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/meetara-lab/meetara-rhythm
- ACE Music upstream: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Proyecto ACE Music: https://acemusic.ai
- Codigo fuente ACE Music: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Aplicacion MeeTARA: https://github.com/rbasina/meetara
- Space MeeTARA: https://huggingface.co/spaces/meetara-lab/meetara
- Licencia ACE Music v1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
