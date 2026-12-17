# longyu1315/king-balance-preview

## Resumen

`king-balance-preview` es un checkpoint de generacion de musica a partir de texto desarrollado por el usuario de Hugging Face `longyu1315`, construido como ajuste fino (fine-tune) del modelo base `ACE-Music/ACE-Music-V1-Flash`. El modelo resuelve el problema de la perdida de diversidad en post-entrenamiento: segun el autor, los metodos convencionales colapsan la distribucion de preferencias humanas hacia una unica moda promedio, mientras que este checkpoint modela la distribucion multimodal de preferencias directamente, preservando la variacion dentro de un mismo prompt.

Se trata de uno de los dos checkpoints de vista previa publicados (junto a `king-diverse-preview`, entrenado a escala de 1.5k frente a los 10k de este). El modelo genera canciones completas en formato de audio de 48 kHz / 24 bits, con mejoras declaradas en escena sonora espacial, textura vocal y fidelidad instrumental respecto al modelo base, manteniendo calidad musical y diversidad estilistica. El repositorio ocupa 15.3 GB y se distribuye en formato safetensors bajo la licencia comunitaria `ace-music-v1-flash-community-license`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion musical derivado de ACE-Music-V1-Flash; solo se actualiza el componente `lm/` en modo `no-abc`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | ace-music-v1-flash-community-license (etiqueta `other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base `ACE-Music-V1-Flash` ni del checkpoint ajustado. Se sabe que el ajuste solo modifica el componente `lm/` (modelo de lenguaje) y que la inferencia debe ejecutarse en modo `no-abc`. El entrenamiento se realizo a escala de 10k (frente a los 1.5k del checkpoint hermano `king-diverse-preview`), partiendo del modelo base y aplicando un metodo de post-entrenamiento que modela de forma explicita la distribucion multimodal de preferencias humanas en lugar de promediarla en una unica distribucion unimodal.

La innovacion tecnica declarada es precisamente ese enfoque de post-entrenamiento multimodal: el autor sostiene que las preferencias de los oyentes son irreconciliables y multimodales, y que modelarlas como un todo (en vez de como una media) permite obtener limites estilisticos mas marcados y mayor variacion dentro de un mismo prompt. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de musica a partir de texto (text-to-music) y generacion de canciones completas con letra (song-generation).
- Generacion de audio de alta fidelidad: muestras de escucha en 48 kHz / 24 bits en formato FLAC sin perdida.
- Control estilistico por prompt: la model card cita ejemplos como "Electro House x Techno Pop - Glitchy Robotic Vocoder, 120-125 BPM".
- Diversidad intra-prompt: multiples generaciones del mismo prompt producen canciones distintas (metrica MuQ IntraDist de 0.1867 frente a 0.0921 de Suno v6.1).
- Mejoras declaradas en escena sonora espacial, textura vocal y fidelidad instrumental.
- Cobertura de 20 estilos segun la sala de escucha interactiva publicada por el autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision.

## Casos de uso

- Composicion musical asistida: generar canciones completas a partir de una descripcion de estilo, BPM y letra, util para productores que necesitan bocetos rapidos con variacion estilistica real entre tomas.
- Generacion de bandas sonoras para videojuegos y medios: producir multiples variaciones del mismo tema para evitar repeticion en loops y transiciones, aprovechando la diversidad intra-prompt medida.
- Prototipado de identidad sonora de marca: explorar varias direcciones musicales a partir de un mismo brief y comparar textura vocal y fidelidad instrumental.
- Creacion de contenido para redes y publicidad: generar piezas musicales originales con control de genero y tempo, con audio de 48 kHz / 24 bits apto para mezcla posterior.
- Investigacion sobre preferencias multimodales: el checkpoint sirve como referencia empirica para estudiar post-entrenamiento multimodal, con metricas reproducibles (MuQ-large 1024D, similitud coseno intra-prompt).
- Evaluacion comparativa de modelos de musica: la sala de escucha de 1,200 pistas y las muestras FLAC permiten comparaciones ciegas frente a Suno v6.1 y el checkpoint hermano.
- Generacion de variaciones en produccion musical: obtener 5 tomas distintas del mismo prompt para seleccionar la mejor o combinarlas en un arreglo.

## Benchmarks y rendimiento

Los unicos datos cuantitativos publicados comparan la diversidad intra-prompt mediante embeddings acusticos MuQ-large de 1024 dimensiones (similitud coseno media por pares `IntraCos`, menor es mejor; distancia `IntraDist = 1 - IntraCos`, mayor es mejor), sobre 5 generaciones por modelo del prompt `WSB #126` (10 pares):

| Modelo (5 generaciones / 10 pares) | MuQ IntraCos (menor mejor) | MuQ IntraDist (mayor mejor) |
|---|---|---|
| Suno v6.1 | 0.9079 | 0.0921 |
| king-diverse-preview (1.5k) | 0.8037 | 0.1963 (2.13x) |
| king-balance-preview (10k) | 0.8133 | 0.1867 (2.03x) |

No se han publicado resultados de benchmarks adicionales (calidad musical subjetiva, MOS, fidelidad vocal cuantitativa) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio pesa 15.3 GB en safetensors, lo que da una cota inferior orientativa del orden de 16 GB solo para cargar los pesos en precision de almacenamiento, sin margen para activaciones ni el resto del pipeline.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano del repositorio, las GPU de consumo con 16 GB o menos requeririan cuantizacion, que no esta documentada.
- Opciones de despliegue: libreria `ace-music` (segun `library_name`); no se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Diversidad intra-prompt (MuQ IntraDist) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| king-balance-preview | Text-to-music (fine-tune de ACE-Music-V1-Flash) | no disponible | no disponible | 0.1867 | ace-music-v1-flash-community-license | Hugging Face (4 descargas) |
| king-diverse-preview | Text-to-music (fine-tune de ACE-Music-V1-Flash, 1.5k) | no disponible | no disponible | 0.1963 | ace-music-v1-flash-community-license | Hugging Face |
| ACE-Music-V1-Flash | Text-to-music (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Suno v6.1 | Text-to-music (servicio propietario) | no disponible | no disponible | 0.0921 | propietaria | servicio comercial |

## Limitaciones y advertencias

- Es un checkpoint de vista previa: el propio autor indica que quedan "muchos desafios abiertos" y que se publica para recabar feedback de la comunidad.
- Solo se actualiza el componente `lm/` y en modo `no-abc`; usar otra configuracion de inferencia puede degradar los resultados.
- La licencia `ace-music-v1-flash-community-license` es de tipo comunitario con restricciones no detalladas en la informacion disponible; es necesario revisar el archivo `LICENSE` antes de cualquier uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, aunque en generacion musical se traduce en posibles desviaciones de estilo o letra respecto al prompt.
- No hay datos publicados de parametros, contexto, cuantizacion ni requisitos de hardware, lo que dificulta planificar el despliegue en produccion.
- Traccion muy baja (4 descargas, 0 likes) y fecha de creacion reciente; no hay evidencia externa de estabilidad en produccion.
- Los benchmarks publicados son unicamente de diversidad intra-prompt con una metrica acustica concreta (MuQ), no de calidad musical subjetiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/longyu1315/king-balance-preview
- Model card en chino: https://huggingface.co/longyu1315/king-balance-preview/blob/main/README_zh.md
- Checkpoint hermano: https://huggingface.co/longyu1315/king-diverse-preview
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Sala de escucha interactiva (1,200 pistas): https://huggingface.co/spaces/longyu1315/king-preview-showcase
