# AlwaysFartin/DeepSeek-V4.1-Flash-1214-IQ1S-VISION

## Resumen

DeepSeek-V4.1-Flash-1214-IQ1S-VISION es un contenedor multimodal en formato Radiance (`.rad`) publicado por el usuario AlwaysFartin en Hugging Face. Se construye a partir de la cuantizacion IQ1_S de la variante "uncensored-distilled" de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, a la que se anaden la torre de vision completa (266 tensores de encoder y aligner) y el plano "engram" completo, incluido el tensor `per_layer_token_embd.weight` de 103 GiB. El contenedor resultante ocupa 252 GiB y el repositorio 271,6 GB.

El problema que resuelve es estructural: el checkpoint donante IQ1_S solo contiene pesos de texto (cero tensores `v.*`), por lo que cualquier despliegue con vision activada fallaba en el arranque. Este contenedor incrusta la torre de vision de forma nativa y anade las cuatro constantes derivadas del plano engram que ningun lanzamiento oficial en Hugging Face incluye, permitiendo servir texto y vision con el plugin `deepseek41` estandar de Radiance 2.13 o superior.

Es relevante porque demuestra que un modelo de esta familia puede servirse en una unica GPU de consumo de 16 GiB de VRAM con unos 112 GiB de RAM de sistema, manteniendo la ventana completa de 262.144 tokens con vision activada y sin coste medible en el rendimiento de texto respecto a la variante solo-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia `hyv4flash` / `deepseek41` con torre de vision y plano engram; detalles completos no disponibles |
| Parametros totales | no disponible (el contenedor declara 30.275 pesos y 134,92 GiB de planos cargados) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (ventana completa con vision activada) |
| Tipos de cuantizacion | IQ1_S (planos cuantizados byte-copiados del donante, sin recuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Radiance `.rad` (contenedor `deepseek41-1214-ud-iq1s-vision.rad`, 252 GiB); safetensors para las constantes engram y la torre extraida |

## Arquitectura y entrenamiento

El contenedor se construye copiando byte a byte los planos cuantizados del donante IQ1_S (243 GiB, sin recuantizacion) y anadiendo de forma nativa 266 tensores de la torre de vision: 259 tensores `vision.*`, 4 `aligner.*` y 3 `image_*` en la raiz. Para que el plugin declare el encoder, se fija `vision_config.patch_size=14`; un detalle no obvio es que `vision.patch_embed.proj.weight` tiene forma `[1024, 588]` en origen y `[1024, 592]` en el contenedor, con las 4 ultimas columnas rellenadas con ceros para alinear K a 8. La torre ocupa 925,85 MiB y se fija en RAM del host.

El plano engram es la parte mas delicada: se conservan `engram_layer_ids [1,14]` (anularlos elimina silenciosamente el plano engram de mas de 103 GiB) y se aportan las cuatro constantes derivadas `engram.token_map`, `engram.layer_multipliers`, `engram.head_vocab_sizes` y `engram.head_offsets`, calculadas a partir de la configuracion y el tokenizador y verificadas de forma independiente con `scripts/engram_tables.py` de Radiance. La inferencia usa decodificacion especulativa con `num-speculative-tokens: 5` y `spec-ngram: 5`. No se dispone de datos sobre volumen o composicion de los datos de entrenamiento ni sobre procesos de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional con ventana de 262.144 tokens.
- Procesamiento de imagenes: la torre de vision admite hasta 9.216 parches por pasada (`mm-max-patches: 9216`, equivalente a `max_vit_seq_len`), es decir, 1.806.336 pixeles por pasada.
- Lectura de texto renderizado en imagenes (se verifica la recuperacion de un dato plantado, `ABYSS-8842`, desde una imagen renderizada).
- Decodificacion especulativa n-gram para acelerar la generacion.
- Planos engram por capa con embeddings de vocabulario completo (103 GiB) para la capa 1 y la 14.
- Soporte de tool calling, agentes y multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con documentos extensos: la ventana de 262.144 tokens permite cargar manuales, historiales y conversaciones multi-turno completos sin truncar, manteniendo la torre de vision en RAM del host para no consumir VRAM.
- Extraccion de datos de imagenes en pipelines internos: la torre admite hasta 1,8 millones de pixeles por pasada, suficiente para digitalizar capturas de pantalla, formularios escaneados o graficos y devolver texto estructurado.
- Asistente sobre capturas de interfaz: un desarrollador puede enviar capturas de error o paneles de monitorizacion y obtener diagnostico textual junto a contexto de codigo largo en la misma sesion.
- Despliegue local en estacion de trabajo con GPU de consumo: con 16 GiB de VRAM y 124 GiB de RAM se sirve el modelo completo con vision, adecuado para entornos air-gapped o con requisitos de privacidad.
- Analisis de documentos tecnicos mixtos: combinacion de tablas renderizadas como imagen, texto largo y preguntas de seguimiento, con el modelo leyendo directamente el contenido visual.
- Evaluacion de modelos en cuantizacion extrema: util como banco de pruebas para medir el coste real de anadir vision a un modelo de ~100 GiB comprimido a IQ1_S (segun las mediciones del autor, sin degradacion apreciable en decodificacion).

## Benchmarks y rendimiento

No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta una comparativa A/B de texto frente al donante solo-texto IQ1_S, en una RX 9070 XT de 16 GiB, plataforma AM5 de consumo y Radiance 2.13, dos pasadas por configuracion, temperatura 0:

| Metrica | IQ1_S solo texto | Vision twin (este modelo) |
|---|---|---|
| Decodificacion (t/s) | 21,6 / 24,9 | 20,8 / 24,5 |
| Prefill en frio, prompt de ~9,3k tokens (t/s) | 932 / 912 | 998 / 1026 |
| KV en tarjeta | 597,97 MiB / 262.714 tokens | 597,97 MiB / 262.714 tokens |

Datos adicionales de arranque: 30.275 pesos y 134,92 GiB de planos cargados en 33 s; torre de 925,85 MiB fijada en RAM del host.

## Requisitos de hardware

- VRAM: 16 GiB en una unica GPU (arranca con `card-headroom-mib {0: 128}`); la KV ocupa unos 0,6 GiB con la configuracion de pool indicada (597,97 MiB para 262.714 tokens).
- RAM del host: el modelo fija unos 101 GiB (`host-pool-mib: 102400`); se recomienda una maquina de clase 124 GiB o reducir `host-pool-mib`.
- Disco: 252 GiB para el contenedor; se recomienda NVMe, aunque los pesos con `weights-disk-tier: true` pueden servirse desde HDD.
- Colocacion de la torre de vision: `vision-tower-placement: ram`, con 926 MiB fijados en RAM del host para liberar VRAM para KV.
- Motor de inferencia: Radiance 2.13 o superior con el plugin `deepseek41` estandar. No disponible el soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput medidos (RX 9070 XT 16 GiB): decodificacion de 20,8 a 24,9 t/s; prefill en frio de ~9,3k tokens entre 912 y 1026 t/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 IQ1S Vision (este) | no disponible | 262.144 | Si, nativa | IQ1_S en contenedor `.rad` | no disponible | Hugging Face, 0 descargas |
| Donante IQ1_S solo texto (`deepseek41-1214-ud-iq1s.rad`) | no disponible | 262.144 | No | IQ1_S | no disponible | Referenciado en la model card |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` oficial | no disponible (checkpoint de 475,3 GiB) | no disponible | Si (torre en los shards) | Sin cuantizar | no disponible | Hugging Face |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion IQ1_S extremadamente agresiva: las implementaciones de bajo bit anaden riesgo de degradacion de calidad y de alucinacion; no hay benchmarks estandar que lo cuantifiquen.
- El autor describe la variante como "uncensored-distilled", lo que implica que las salvaguardas de contenido pueden estar reducidas; no es apto para despliegues publicos sin filtros propios.
- Dependencia exclusiva de Radiance 2.13 o superior con el plugin `deepseek41`: no se conocen conversiones a GGUF u otros formatos para este contenedor.
- El plano engram depende de cuatro constantes derivadas que no vienen en los lanzamientos oficiales; un fallo al cargarlas elimina silenciosamente mas de 103 GiB de pesos, lo que degradaria la salida sin error evidente.
- Requiere aproximadamente 101 GiB de RAM del host y 252 GiB de disco, lejos de una estacion de trabajo tipica.
- La licencia no esta declarada: no se puede confirmar el uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y se creo el mismo dia de la consulta; no hay validacion externa de terceros sobre el contenido del contenedor mas alla del sha256 publicado.
- Idiomas y sesgos no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlwaysFartin/DeepSeek-V4.1-Flash-1214-IQ1S-VISION
- Modelo base citado: `deepseek-ai/DeepSeek-V4.1-Flash-1214` (no se proporciona URL)
- Scripts y artefactos referenciados en el repositorio: `build/ds41-vision-fetch.sh`, `build/ds41-vision-build.sh`, `build/ds41-tower-extract.py`, `build/engram-const-ds41.py`, `build/engram-const-ds41.safetensors`, `serve/ds41-iq1s-vision.serve.yaml`, `serve/chat_template.jinja`, `recipe/container-tensor-names.txt`, `SHA256SUMS`
