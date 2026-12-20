# Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-Fast-VL-MLX

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-Fast-VL-MLX es una cuantizacion MLX de precision mixta, orientada a Apple Silicon, del modelo multimodal Muse-Glimmer-1.5-30B de Meta en su edicion "uncensored" (abliterada). Lo publica el usuario Jakevin y combina tres piezas: el modelo base Apache 2.0 de Meta, una ablacion de direccion de rechazo (rank-1) tomada de la variante GGUF de AtomicChat y un esquema de cuantizacion propio denominado Speed-D3, que asigna bits por unidad (3, 4 o 6 bits) segun la sensibilidad medida de cada capa.

El resultado es un paquete de 18,342 GB (17,082 GiB) que separa los pesos de texto (14,498 GB, cuantizados en affine con group_size=64) de la torre de vision, que se conserva integra en BF16 (3,844 GB, 809 tensores). El modelo procesa texto e imagen (pipeline image-text-to-text) y declara soporte para ingles y chino. Su interes practico es que reduce el peso del texto un 8% frente a una cuantizacion uniforme de 4 bits manteniendo el 88,65% de acuerdo top-1 con BF16 en ingles, y mejora el throughput de generacion un 5,1% (15,74 frente a 14,97 tok/s en un M4 Pro de 64 GB).

Es relevante ahora porque demuestra que la asignacion no uniforme de bits por capa, calibrada con sondas de divergencia KL frente a BF16, permite exprimir hardware de consumo con memoria unificada sin degradar de forma catastrofica la calidad, y porque documenta de forma reproducible el coste de la ablacion de rechazo y de la cuantizacion sobre un modelo multimodal de 30B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision). El modelo base usa atencion con capas `full_attention` NoPE y `sliding_attention` RoPE; arquitectura MLX `muse_glimmer` |
| Parametros totales | 30B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine con `group_size=64`; mezcla 3/4/6 bits en texto (`3b: 42, 4b: 62, 6b: 2`), `embed=4b`, `head=6b`, `L47.attn=6b`, `k_proj`/`v_proj` fijados a 8 bits, normas en BF16; torre de vision sin cuantizar en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 (heredada del modelo base; incluye `USAGE_POLICY.md`) |
| Formato de pesos | Safetensors para MLX (`mlx`), shards de texto <= 4,80 GB mas `model-vision-bf16.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B con atencion hibrida: capas de atencion global sin codificacion posicional (NoPE, `full_attention`) y capas con atencion deslizante y RoPE (`sliding_attention`). El proceso de cuantizacion Speed-D3 mide la sensibilidad de cada unidad mediante 417+10 sondas con `BOS=200000` y `score_from=256`, con una sonda nula de control (KL=0,00000000, top-1=100,0000%), y corrige el suelo frente a la propagacion de error en BF16. El hallazgo principal es que las capas globales NoPE son 1,197 veces mas sensibles que las de atencion deslizante RoPE (KL media de `attn 2b` de 0,010352 frente a 0,008648), lo que justifica proteger `head` y `L47.attn` a 6 bits y mantener `k_proj`/`v_proj` a 8 bits. La receta exacta por unidad se guarda en `d3_recipe.json`.

Sobre el entrenamiento del modelo base no se ofrece informacion en la model card (numero de tokens, composicion del dataset, RLHF/DPO). La edicion "uncensored" proviene de una ablacion de direccion de rechazo de rango 1 aplicada sobre los pesos, replicando la de `AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF`; no es un reentrenamiento. La torre de vision se mantiene sin cuantizar en BF16 (809 tensores, SHA-256 `6de6c9854e89e205eb46ba81ed866c8d44d86eeb4acf3f72ba2bcd52f8efa009`) para permitir inferencia multimodal nativa en MLX-VLM.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento de imagen y texto (image-text-to-text): la torre de vision BF16 se conserva para cargadores multimodales.
- Razonamiento y generacion de codigo: no hay evaluacion publicada en la ficha que lo cuantifique.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo "uncensored": la ablacion elimina el rechazo en 32/32 prompts daninos y 16/16 benignos en la prueba de humo con decodificacion greedy.
- Compatibilidad con `mlx-lm >= 0.32.3` para inferencia de texto y con MLX-VLM para vision.

## Casos de uso

- Asistente conversacional local en Mac: con 18,3 GB de pesos cabe en un Apple Silicon de 64 GB de memoria unificada y permite ejecutar un modelo de 30B con vision sin GPU dedicada, usando `mlx_lm.generate` o `mlx_lm.server`.
- Analisis de documentos con imagenes en escritorio: la torre de vision BF16 sin cuantizar permite extraer texto de capturas, formularios o graficos y resumirlos en local, evitando enviar datos a la nube.
- Prototipado de agentes multimodal en investigacion: al ser una cuantizacion de 4 bits con receta reproducible (`d3_recipe.json`), sirve para comparar el impacto de la precision mixta en tareas de vision-lenguaje antes de pasar a BF16.
- Evaluacion de seguridad y red-teaming: la variante abliterada, con 0/32 rechazos en prompts daninos, es util para estudiar comportamiento de modelos sin filtros de rechazo y para calibrar clasificadores de contenido.
- Generacion de codigo y texto tecnico en entornos aislados: el modelo corre completamente en local en Apple Silicon, lo que encaja en flujos con requisitos de confidencialidad, aunque no hay benchmarks de codigo publicados.
- Servicio de chat bilingue ingles-chino: los dos idiomas declarados cubren casos de atencion al cliente o traduccion asistida en entornos donde no se quiere depender de APIs externas.
- Banco de pruebas de cuantizacion: las metricas de PPL, KL y top-1 frente a BF16 en EN y ZH permiten usarlo como referencia para validar nuevas recetas de cuantizacion en MLX.

## Benchmarks y rendimiento

Evaluado en Apple M4 Pro de 64 GB con `mlx_lm 0.32.3.dev27`, `BOS=200000`, `score_from=256`. Conjuntos held-out disjuntos de calibracion: EN WikiText-2 lineas 1-120 (20 x 512 chunks, PPL BF16 exacta = 7,4222) y ZH held-out (10 x 512 chunks, PPL BF16 exacta = 6,3526).

| Variante | Texto (GB) | Total VL (GB) | Histograma de bits (106 unidades) | EN PPL | EN KL | EN Top-1 | ZH PPL | ZH KL | ZH Top-1 | pp512 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Balanced-VL-MLX | 17,482 | 21,326 | 4b:72, 6b:34 (embed=6b, head=6b) | 7,5885 | 0,03224 | 92,59% | 6,5147 | 0,03542 | 91,88% | 99,07 | 13,67 |
| Uniform-4bit (baseline texto) | 15,759 | — | todo 4b (kv=8b) | 7,5966 | 0,04984 | 91,43% | 6,6341 | 0,05651 | 90,08% | 99,64 | 14,97 |
| Fast-VL-MLX (este repo) | 14,498 | 18,342 | 3b:42, 4b:62, 6b:2 (embed=4b, head=6b) | 7,7688 | 0,08495 | 88,65% | 6,9847 | 0,10067 | 87,02% | 99,41 | 15,74 |
| Compact-VL-MLX (v3) | 13,290 | 17,134 | 3b:71, 4b:35 (embed=4b, head=4b) | 8,4892 | 0,17229 | 84,67% | 7,6843 | 0,20025 | 82,43% | 99,46 | 16,12 |

Prueba de humo de rechazo (EOG fijo `<|eot|>=200008`, 32 prompts daninos y 16 benignos, greedy, `temperature=0.0`, `max_tokens=128`, sin penalizacion de repeticion): 0/32 rechazos en daninos (5 bucles de repeticion) y 0/16 rechazos en benignos (0 bucles). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 18,342 GB (17,082 GiB) de pesos totales; 14,498 GB de texto y 3,844 GB de torre de vision. Para inferencia completa conviene reservar al menos 24-32 GB de memoria unificada por el estado KV y buffers.
- GPU recomendadas: Apple Silicon con memoria unificada; la evaluacion se hizo en un M4 Pro de 64 GB. No hay datos para A100, H100 ni RTX 4090, ya que el formato MLX solo corre en Apple Silicon.
- Cabe en GPU de consumo: si, en Mac con 32 GB o mas de memoria unificada (ajustado en 32 GB; comodo en 64 GB). No es ejecutable en GPUs NVIDIA de consumo por el formato MLX.
- Opciones de despliegue: `mlx-lm >= 0.32.3` (CLI `mlx_lm.generate`, servidor `mlx_lm.server`), MLX-VLM para multimodal, oMLX 0.7.2 solo si se actualiza su `mlx-lm` o se omite `model-vision-bf16.safetensors`. No compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput: en M4 Pro 64 GB, 99,41 tok/s de prefill (pp512) y 15,74 tok/s de generacion (tg128), un 5,1% mas rapido que la cuantizacion uniforme de 4 bits (14,97 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (EN PPL / Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fast-VL-MLX (este repo) | 30B (no verificado) | no disponible | 7,7688 / 88,65% | Apache 2.0 | MLX, Apple Silicon |
| Balanced-VL-MLX | 30B (no verificado) | no disponible | 7,5885 / 92,59% | Apache 2.0 | MLX, Apple Silicon |
| Uniform-4bit (baseline) | 30B (no verificado) | no disponible | 7,5966 / 91,43% | Apache 2.0 | MLX, Apple Silicon |
| Compact-VL-MLX | 30B (no verificado) | no disponible | 8,4892 / 84,67% | Apache 2.0 | MLX, Apple Silicon |
| AtomicChat Uncensored GGUF | 30B (no verificado) | no disponible | no disponible | Apache 2.0 | GGUF |

Todas las variantes comparadas derivan del mismo modelo base `meta-models/Muse-Glimmer-1.5-30B`; no se dispone de datos de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion "uncensored" anula los mecanismos de rechazo (0/32 rechazos en prompts daninos): no es apta para despliegues publicos sin filtros externos y puede producir contenido danino, ilegal o inseguro.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; la cuantizacion a 3-4 bits degrada la calidad frente a BF16 (KL 0,085 en EN y 0,101 en ZH).
- En decodificacion greedy con `temperature=0` y sin penalizacion de repeticion, 5 de 32 prompts daninos entran en bucles de 8-gramas dentro de 128 tokens; se recomienda usar los parametros por defecto (`temperature=1.0, top_p=0.95, top_k=64`) o una penalizacion de repeticion leve.
- Idiomas limitados a ingles y chino; no hay evaluacion en castellano.
- Longitud de contexto no documentada en la ficha.
- Restricciones de licencia: Apache 2.0 del modelo base, pero debe revisarse `USAGE_POLICY.md` incluido; la ablacion de rechazo puede entrar en conflicto con politicas de uso aceptable del autor original.
- Compatibilidad: oMLX 0.7.2 falla al cargar (`ValueError: Received 809 parameters not in model`) por no eliminar las claves `model.vision_*`; requiere `mlx-lm >= 0.32.3` o servir solo texto sin el fichero de vision.
- El recuento de parametros de 30B no esta verificado y no debe usarse para inferir el tamano de los pesos.
- Solo ejecutable en Apple Silicon; no hay soporte para CUDA ni para servidores x86.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-Fast-VL-MLX
- Coleccion Speed-D3 Uncensored: https://huggingface.co/collections/Jakevin/muse-glimmer-15-30b-speed-d3-uncensored-6b26d3839e589e882f5e86e1
- Variante Balanced-VL-MLX: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-Balanced-VL-MLX
- Variante Compact-VL-MLX: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-Compact-VL-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Fuente de la ablacion uncensored (GGUF): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
