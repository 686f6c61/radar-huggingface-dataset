# it-academy/Ling-3.3-flash-MLX-2.9bit

## Resumen

Ling-3.3-flash-MLX-2.9bit es una cuantizacion comunitaria en formato MLX del modelo inclusionAI/Ling-3.3-flash, desarrollada por la Academy of Information Technologies (ANO APE «Academy IT», Magas, Rusia). No es una publicacion oficial de inclusionAI: se trata de una conversion no oficial pensada para ejecutar el modelo en un unico Mac con Apple Silicon y 256 GB de memoria unificada. El modelo base es un MoE hibrido de atencion lineal con 564.000 millones de parametros totales y 25.000 millones activos, con 512 expertos (top-8 mas 1 compartido) y pesos originales en FP8 de unos 567 GB.

La cuantizacion reduce los pesos a 204,6 GB (aproximadamente 2,9 bits por peso de media) mediante precision mixta: expertos enrutados en 2 bits (gate/up) y 3 bits (down), atencion, MLP densos y expertos compartidos en 4 bits, lm_head en 6 bits y torre de vision, projector, normas y router en BF16. Mantiene capacidades multimodales de texto, imagen y video, con torre de vision de 27 bloques, patch 16 y M-RoPE 3D. Es relevante porque permite inferencia local de un modelo de escala fronteriza en hardware de consumo profesional de Apple, sin `--trust-remote-code` y usando MLX con mlx-lm, aunque exige codigo de modelo nuevo no incluido todavia en mlx-lm upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido con atencion lineal (KDA), capas CSA con indexador de bloques disperso, torre de vision Qwen3-style y M-RoPE 3D; tipo `bailing_moe_v3_vl` |
| Parametros totales | 564B (modelo base) |
| Parametros activos | 25B (MoE, 512 expertos, top-8 + 1 compartido) |
| Longitud de contexto | No disponible en la informacion proporcionada (la medicion de 16k tokens corresponde a la prueba de VRAM, no a un maximo declarado) |
| Tipos de cuantizacion | MLX safetensors con precision mixta: expertos gate/up 2-bit, down 3-bit, grupo 64; atencion, MLP densos, expertos compartidos y embeddings 4-bit; lm_head 6-bit; vision/projector/normas/router BF16; expert_bias, A_log y dt_bias FP32; media ~2,9 bits/peso |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (204,6 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con capas MoE: 72 capas en total, de las cuales 9 (cada 8) son capas CSA con atencion MLA e indexador de bloques disperso. El indexador agrupa las claves en bloques de 4 tokens y cada query atiende a los 512 bloques principales (2048 tokens) cuando el contexto supera los 2052 tokens. Incluye demas capas de atencion lineal KDA (ya soportadas en mlx-lm bajo `bailing_moe_v3`), clipping SwiGLU en los expertos de las ultimas 8 capas, y una torre de vision estilo Qwen3 con 27 bloques, patch 16 y fusion 2x2, seguida de un projector de 2 capas. Las capas CSA emplean M-RoPE 3D (tiempo, altura, anchura); el video se procesa a 2 fps con marca de tiempo antes de cada par de fotogramas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO del modelo base. La conversion MLX omite la capa MTP. El codigo de modelo nuevo (bailing_moe_v3_vl y ling_vision) fue validado contra la implementacion de referencia en FP32 sobre modelos aleatorios pequenos: CSA con seleccion dispersa con error de ~4e-7, MoE con clipping con ~1e-7 y modelo completo con y sin cache KV con <=2e-6. El preprocesado de imagen produce los mismos pixeles y rejillas que la referencia (incluidas fotos de mas de 4 MP) y las posiciones M-RoPE coinciden con `get_rope_index`.

## Capacidades

- Generacion de texto y razonamiento; el chat template activa el modo de razonamiento por defecto ("detailed thinking on"), con etiquetas think, y se puede desactivar con `enable_thinking: false` o activar en CLI con `--think`.
- Procesamiento de imagenes (image-text-to-text), incluida reescritura de texto en fotografias y comparacion de multiples imagenes.
- Procesamiento de video a 2 fps con marcas de tiempo, mediante `scripts/ask_ling.py` (no disponible por `mlx_lm.server`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue en ingles, chino y ruso.
- Servidor compatible con OpenAI (`mlx_lm.server`) para texto e imagenes con `image_url`.

## Casos de uso

- **Gestion de documentos escaneados en local**: extraer y reescribir el texto de fotografias en un Mac con 256 GB gracias al pipeline de imagen con torre de vision y projector de 2 capas, sin subir datos a la nube.
- **Comparacion de imagenes de inspeccion**: pasar dos imagenes al CLI (`--image a.jpg --image b.jpg`) para identificar diferencias; util en control de calidad o inventario fotografico en entornos con requisitos de privacidad.
- **Analisis de video con base temporal**: describir segundo a segundo un clip de vigilancia o una demo con M-RoPE 3D y muestreo a 2 fps con marcas de tiempo.
- **Asistentes multilingues RU/EN/ZH**: atencion en idiomas ruso, ingles y chino con el modelo cuantizado ejecutandose en un unico nodo Apple Silicon.
- **Prototipado de aplicaciones con API de OpenAI**: usar `mlx_lm.server` con base_url local para migrar codigo que ya consume la API de OpenAI, incluida entrada multimodal por `image_url`.
- **Investigacion de cuantizacion extrema**: evaluar calidad de un modelo MoE de 564B con precision mixta de ~2,9 bits/peso, aunque las mediciones de calidad frente al original no se han publicado en la informacion disponible.
- **Razonamiento con presupuesto de memoria**: activar reasoning para tareas complejas y desactivarlo si se prioriza latencia; el modelo incluia la opcion `enable_thinking` en el chat template.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos de la model card corresponden a verificacion de correccion numerica frente a la implementacion de referencia (errores de 1e-7 a 2e-6 en FP32) y a la medicion de memoria: 216 GB pico con 16k tokens de contexto en un Mac Studio M3 Ultra de 512 GB.

## Requisitos de hardware

- Apple Silicon con 256 GB de memoria unificada; los pesos ocupan 205 GB y 16k tokens de contexto alcanzaron un pico de 216 GB (medido en un Mac Studio M3 Ultra de 512 GB).
- Es necesario subir el limite de memoria GPU: `sudo sysctl iogpu.wired_limit_mb=240000` (por defecto el GPU usa ~75% de la RAM, ~192 GB en un Mac de 256 GB, que no basta).
- Para Macs de 512 GB se ofrece `it-academy/Ling-3.3-flash-MLX-4bit` (expertos 4-bit, 327 GB, mejor calidad).
- Software: `mlx` >= 0.32.5 y `mlx-lm` desde el commit `c4c9c76` de git, copiando los dos archivos de `mlx_lm_models/` al directorio de modelos de mlx_lm; `opencv-python-headless` solo para video.
- No compatible todavia con LM Studio: requiere que el modelo entre en mlx-lm upstream (pull request en preparacion).
- Despliegue: `python -m mlx_lm.server` para texto e imagenes; `scripts/ask_ling.py` para texto, imagen y video; conversiones con `scripts/convert_ling33.py` (~6 min en M3 Ultra).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- No cabe en GPU consumer tradicional (RTX 4090, etc.) ni en Apple Silicon de menos de 256 GB dado que los pesos ocupan 205 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.3-flash-MLX-2.9bit | 564B totales / 25B activos | no disponible | MIT | Hugging Face (it-academy), MLX, ~205 GB |
| inclusionAI/Ling-3.3-flash (original) | 564B totales / 25B activos | no disponible | no disponible | Hugging Face, pesos FP8 ~567 GB |
| it-academy/Ling-3.3-flash-MLX-4bit | 564B totales / 25B activos | no disponible | MIT (la del repo) | Hugging Face, MLX, 327 GB, expertos 4-bit |
| Otros MoE de escala similar | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a variantes del mismo modelo base porque no se han encontrado alternativas concretas con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial y no afiliada a inclusionAI; el mantenimiento y la calidad de la cuantizacion dependen de la comunidad.
- La cuantizacion a ~2,9 bits/peso en los expertos enrutados puede degradar la calidad frente al original FP8 y a la variante de 4 bits; no se han publicado evaluaciones de calidad.
- No hay codigo de modelo en mlx-lm upstream: requiere instalar un commit concreto de git y copiar archivos manualmente; incompatible con LM Studio por ahora.
- El video no funciona a traves de `mlx_lm.server`, solo mediante `scripts/ask_ling.py`.
- Se omite la capa MTP, por lo que no hay decodificacion especulativa multicabeza.
- Requiere 256 GB de memoria unificada y ajustar un parametro del kernel (`iogpu.wired_limit_mb`) que se reinicia al arrancar.
- Idiomas declarados solo en, zh y ru; comportamiento en castellano no verificado.
- Riesgo de alusiones erroneas en contenido visual complejo: no se documenta.
- Licencia MIT en el repo de la cuantizacion; la licencia del modelo base no se indica en la informacion disponible, por lo que conviene verificarla antes de uso comercial.
- El chat template activa reasoning por defecto, lo que incrementa el consumo de tokens si no se desactiva.

## Enlaces

- Hugging Face (cuantizacion 2.9-bit): https://huggingface.co/it-academy/Ling-3.3-flash-MLX-2.9bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Variante 4-bit: https://huggingface.co/it-academy/Ling-3.3-flash-MLX-4bit
- README en ruso: https://huggingface.co/it-academy/Ling-3.3-flash-MLX-2.9bit/README.ru.md
- mlx-lm (commit de referencia): https://github.com/ml-explore/mlx-lm
- Organizacion autora de la conversion: https://ingacademy.ru/
