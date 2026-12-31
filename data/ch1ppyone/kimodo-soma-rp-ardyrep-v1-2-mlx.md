# Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX

## Resumen

Kimodo-SOMA-RP-ArdyRep-v1.2-MLX es un port independiente a MLX del checkpoint de generacion de movimiento humano `nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2`, desarrollado por el usuario Ch1ppyone para ejecucion en Apple Silicon con Metal. No es un modelo de lenguaje conversacional: es un modelo de motion generation que convierte prompts en ingles en secuencias de movimiento esqueletico de 77 joints a 30 Hz, con una representacion de 366 caracteristicas por frame donde ArdyRep predice directamente la traslacion de la pelvis. El checkpoint genera movimiento de forma independiente del controlador ARDY standalone.

Su relevancia practica radica en que permite ejecutar inferencia de generacion de movimiento completamente en local sobre Macs con chip de Apple, sin GPU NVIDIA ni descargas de Llama, mediante el paquete PyPI `kimodo-mlx` (version 0.3.0) y la interfaz de linea de comandos `kimodo-mlx`. La integracion con Qwen3-Embedding-0.6B como text encoder (via LoRA y projector entrenados por Ubaada) reduce el consumo de memoria: las mediciones reportadas alcanzan un pico de 0.950-0.957 GB de footprint en macOS en tres procesos frescos sobre un M4 Max con 90 frames y 30 steps, aunque la cuantizacion de movimiento sigue marcada como experimental.

El modelo se distribuye bajo la licencia NVIDIA Open Model License, heredada del checkpoint base, y esta etiquetado solo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de generacion de movimiento (motion generation) con text encoder acoplado; no disponible el detalle arquitectonico interno del checkpoint base |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la salida se especifica en duracion y frames: ejemplos de 3 a 5 segundos y 40-50 steps de inferencia) |
| Tipos de cuantizacion | BF16 y FP32 para el text encoder; cuantizacion de adaptador y movimiento a 8 bits experimental (`--adapter-bits 8 --motion-bits 8`) |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Open Model License (`license: other`, `nvidia-open-model-license`) |
| Formato de pesos | Formato MLX; exportacion de resultados a GLB y acciones de juego con nombre |

Datos adicionales: salida de 77 joints a 30 Hz, 366 caracteristicas por frame, libreria `mlx`, tamano del repo 0.0 GB, creado el 2026-12-12 y actualizado el 2026-12-26.

## Arquitectura y entrenamiento

La informacion disponible describe el sistema como un pipeline de generacion de movimiento condicionada por texto: un text encoder (Llama en BF16 por defecto, o Qwen3-Embedding-0.6B mediante un LoRA y un projector entrenados por Ubaada) codifica el prompt en ingles y el checkpoint SOMA RP ArdyRep produce la secuencia de movimiento. ArdyRep predice la traslacion de pelvis de forma directa con 366 caracteristicas por frame, y la salida cubre 77 joints a 30 Hz. El port anade inferencia de Qwen3 nativa sobre Metal, streaming, cuantizacion y generacion integrada en Blender.

No se detallan en la informacion proporcionada la arquitectura interna del checkpoint original, el numero de tokens o frames de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor indica que este checkpoint genera movimiento independientemente del controlador ARDY standalone. Las innovaciones que si documenta el port son: streaming del text encoder, cuantizacion de adaptador y movimiento, foot-lock para animacion de personajes, ranking de multiples seeds por deriva de contacto y suavidad, y soporte de transferencia Humanoid experimental en Unity.

## Capacidades

- Generacion de movimiento humano a partir de prompts en ingles: caminar, correr y detenerse, saltar obstaculos, saludar con la mano, bailar, con duraciones de 3 a 5 segundos en los ejemplos publicados.
- Salida esqueletica de 77 joints a 30 Hz con 366 caracteristicas por frame, incluyendo traslacion de pelvis predicha por ArdyRep.
- Exportacion a GLB y generacion de acciones de juego con nombre; reproduccion de marcha en el sitio (loop in place).
- Animacion de personajes existentes: aplicacion de movimiento generado sobre un GLB riggeado (por ejemplo, un FBX de Mixamo con skin procesado mediante un Blender local).
- Foot-lock para fijar el apoyo de los pies y ranking de seeds alternativas por deriva de contacto y suavidad.
- Encoders de texto alternativos: Llama BF16 (por defecto) y Qwen3-Embedding-0.6B con adaptador y projector LoRA.
- Inferencia en streaming del text encoder y cuantizacion en 8 bits (experimental en movimiento).
- Integracion con Blender y scripts opcionales de Unity para transferencia Humanoid y colocacion por pie en escaleras regulares (experimental).
- No es un modelo de lenguaje: no se documentan capacidades de razonamiento general, codigo, matematicas ni tool calling.

## Casos de uso

- Animacion de personajes para videojuegos: generar clips de movimiento (saludar, caminar, correr, saltar, bailar) a partir de una frase en ingles y exportarlos como acciones con nombre o GLB para motor de juego, aprovechando la salida de 77 joints a 30 Hz.
- Prototipado rapido en Blender: usar la CLI `kimodo-mlx animate` con un personaje `hero.glb` propio para previsualizar secuencias antes de pasar a animacion manual, con foot-lock para evitar deslizamiento de pies.
- Retargeting en Unity: aplicar transferencia Humanoid experimental a esqueletos de personaje y ajustar la colocacion de cada pie en escaleras regulares.
- Previsualizacion local en Apple Silicon: ejecutar el demo completo sobre un Mac con Metal y Python 3.12 o 3.13 sin depender de GPU NVIDIA, util en estudios pequenos o flujos de trabajo individuales.
- Generacion de variantes y seleccion de calidad: lanzar varios seeds de un mismo prompt y ordenarlos por deriva de contacto y suavidad para elegir la toma final sin edicion manual.
- Flujos offline con Qwen: inferencia completamente local con Qwen3-Embedding-0.6B y cuantizacion en 8 bits, sin descargar Llama, para entornos con requisitos de memoria ajustados (pico medido en torno a 0.95 GB de footprint en macOS en las pruebas del autor).
- Investigacion en generacion de movimiento: comparar el comportamiento del checkpoint ArdyRep con el controlador ARDY standalone y evaluar el efecto de encoder de texto (Llama BF16 frente a Qwen3) sobre la fidelidad al prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (tipo MMLU, HumanEval o GSM8K, no aplicables a un modelo de motion generation) en la informacion disponible. El autor reporta una comprobacion de acuerdo numerico: 13 de 50 clips alcanzaron el objetivo de 1 mm con texto BF16 por defecto y 50 de 50 con texto FP32 en ambos runtimes. Tambien se reporta que la configuracion de baja memoria alcanzo un pico de 0.950-0.957 GB de footprint en macOS en tres procesos frescos sobre un M4 Max, con 90 frames y 30 steps, evaluando ambos checkpoints. La evaluacion de SOMA RP con 64 captions se presenta separada de las pruebas de checkpoint.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon con Metal; Python 3.12 o 3.13 y entorno virtual.
- Memoria: en configuracion de baja memoria (Qwen3-Embedding-0.6B, adaptador y movimiento a 8 bits) se midieron 0.950-0.957 GB de pico de footprint en macOS sobre un M4 Max con 90 frames y 30 steps.
- GPU recomendadas: chips de Apple Silicon (las pruebas publicadas usan M4 Max); no se documenta soporte para A100, H100 ni RTX 4090 porque la implementacion es especifica de MLX/Metal.
- Cabe en hardware de consumo: si, en Macs con Apple Silicon; no se ha documentado ejecucion en GPU discretas de consumo.
- Despliegue: paquete PyPI `kimodo-mlx==0.3.0` (tambien wheel en GitHub), CLI `kimodo-mlx demo` y `kimodo-mlx animate`, integracion con Blender y scripts de Unity.
- Latencia y throughput: no disponibles; el demo de referencia ejecuta 40-50 steps de inferencia para clips de 3 a 5 segundos.

## Comparativa con modelos similares

| Modelo | Tipo | Plataforma | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX | Port MLX de motion generation | Apple Silicon (Metal) | 77 joints a 30 Hz, 366 caracteristicas/frame | NVIDIA Open Model License | Port independiente con Qwen3, streaming y cuantizacion |
| Ch1ppyone/Kimodo-SOMA-RP-v1.2-MLX | Port MLX de motion generation | Apple Silicon (Metal) | No disponible | No disponible | Variante SOMA RP del mismo autor, enlazada en la model card |
| nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2 | Checkpoint base | No disponible | 366 caracteristicas/frame, ArdyRep predice traslacion de pelvis | NVIDIA Open Model License | Checkpoint original de NVIDIA del que deriva este port |

No se dispone de datos sobre otros modelos comparables de generacion de movimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: NVIDIA Open Model License; conviene revisar los terminos del archivo LICENSE enlazado del checkpoint base y las condiciones de atribucion del port antes de uso comercial.
- Idiomas: solo ingles; los prompts en otros idiomas no estan soportados de forma documentada.
- Cuantizacion de movimiento experimental: el propio autor la marca como experimental y recomienda separar las pruebas de cuantizacion de las evaluaciones completas.
- Fidelidad numerica: con texto BF16 por defecto solo 13 de 50 clips cumplieron el objetivo de 1 mm, frente a 50 de 50 con texto FP32; en aplicaciones sensibles a precision puede ser necesario usar FP32.
- Funciones Unity experimentales: la transferencia Humanoid y la colocacion por pie en escaleras regulares se documentan con limitaciones y setup adicional.
- Dependencia de componentes de terceros: el port depende del checkpoint de NVIDIA, del adaptador y projector de Qwen entrenados por Ubaada y de un Blender local para animar personajes con FBX de Mixamo; el autor remite a los terminos de cada componente.
- Riesgo de alucinacion: no se reporta una tasa de evaluacion; el modelo puede generar movimientos que no correspondan al prompt (los obstaculos, por ejemplo, solo existen en el texto del prompt).
- Compatibilidad de Python: se indica Python 3.12 o 3.13 y una dependencia compatible de Tokenizers; versiones distintas no estan cubiertas por la documentacion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta y tamano de repo 0.0 GB: la disponibilidad de pesos y activos en el repositorio debe verificarse antes de depender de el en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX
- Checkpoint base: https://huggingface.co/nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2
- Licencia del checkpoint base: https://huggingface.co/nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2/blob/032d1ee4725587b04615d765243a9ce40ad17915/LICENSE
- Repositorio origen: https://github.com/ch1ppyone/kimodo-mlx
- Release v0.3.0: https://github.com/ch1ppyone/kimodo-mlx/releases/tag/v0.3.0
- PyPI: https://pypi.org/project/kimodo-mlx/
- Guia de uso: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.3.0/docs/USAGE.md
- Documentacion de Blender: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.3.0/docs/BLENDER.md
- Informe de resultados con personajes: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.3.0/reports/characters/README.md
- Informe de Qwen y mediciones: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.3.0/reports/QWEN.md
- Atribucion y terminos de componentes: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.3.0/ATTRIBUTION.md
- Ejemplos de acciones de juego: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.3.0/examples/game-actions.json
- Scripts de Unity 0.3.0: https://github.com/ch1ppyone/kimodo-mlx/releases/download/v0.3.0/Kimodo-MLX-0.3.0-Unity.zip
- Comparativa 3D offline: https://github.com/ch1ppyone/kimodo-mlx/releases/download/v0.2.1/Kimodo-MLX-0.2.1-Compare.zip
- Adaptador Qwen3: https://huggingface.co/ubaada/kimodo-qwen3-0.6b-adapter
- Repositorio del adaptador: https://github.com/ubaada/kimodo-qwen-adapter
- Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Variante SOMA RP del port: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-v1.2-MLX
- Hashes de movimiento del demo: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX/blob/main/pure_demo.json
- Reproduccion del render: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX/blob/main/PURE_DEMO.md
