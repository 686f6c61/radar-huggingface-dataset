# luxfi/zen6-mlx

## Resumen

Zen 6 27B MLX (edicion Lux Network) es la variante cuantizada para Apple Silicon del modelo denso Zen 6 27B, distribuida por luxfi a partir de los pesos canonicos de zenlm/zen6-mlx. Se publica en formato MLX con cuantizacion afin mixta (4 y 8 bits) y esta pensada para inferencia sobre memoria unificada en equipos Mac con chip de la serie M, mediante `mlx-lm` o el motor `hanzo-engine`.

El modelo emplea una arquitectura transformer densa de 64 capas con tamano oculto de 5.120 y una ventana de contexto maxima de 262.144 tokens, lo que lo sitúa en la gama de modelos de contexto largo para tareas de generacion de texto y conversacion. La licencia Apache 2.0 y la disponibilidad de ediciones complementarias (NVIDIA NVFP4/FP8 y GGUF ternario) facilitan su integracion en distintos entornos de despliegue.

Su relevancia actual radica en la combinacion de contexto muy largo con un empaquetado especifico para hardware de Apple, orientado a nodos L0/L1 de Lux Network, atestacion post-cuantica e inferencia verificable on-chain, un nicho poco cubierto por otras ediciones del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 64 capas, hidden size 5.120, 262.144 posiciones maximas |
| Parametros totales | 27B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MLX affine mixta con `group_size=64`: 384 modulos en 4 bits y 114 modulos en 8 bits (capas 40-63) |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX, 1.847 tensores en 4 shards (18.939.374.677 bytes) |

## Arquitectura y entrenamiento

Se trata de un transformer denso de 64 capas con dimension oculta de 5.120 y ventana de contexto de 262.144 tokens, segun el `config.json` referenciado en la model card. La distribucion de cuantizacion es mixta: las capas 0 a 39 se almacenan en 4 bits (384 modulos) y las capas 40 a 63 en 8 bits (114 modulos), una estrategia que preserva precision en las capas superiores donde el impacto de la cuantizacion suele ser mayor.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El modelo base es zenlm/zen6-mlx con relacion de finetune declarada, y esta edicion concreta es una redistribucion Lux Network derivada del maestro canonico. Existen ediciones complementarias: zenlm/zen6 (NVIDIA NVFP4/FP8) y zenlm/zen6-gguf (GGUF ternario).

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Ventana de contexto de 262.144 tokens, adecuada para documentos extensos y analisis de codigo de gran volumen.
- Soporte de inferencia nativa mediante `mlx-lm` y `hanzo-engine`.
- Capacidades multilingues: ingles, chino y multilingue.
- Orientado a atestacion post-cuantica e inferencia verificable on-chain en el contexto de Lux Network.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode), vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios y ficheros extensos: con 262.144 tokens de contexto, el modelo puede procesar arboles de codigo completos o multiples ficheros en una sola pasada para tareas de revision, resumen o busqueda semantica.
- Asistente de documentacion tecnica en Mac: la cuantizacion mixta 4/8 bits permite ejecutar el modelo en memoria unificada de equipos Apple Silicon, lo que resulta adecuado para desarrolladores que trabajan en local sin GPU dedicada.
- Conversacion multilingue ingles-chino: los idiomas declarados (en, zh, multilingual) permiten atender soporte o generacion de contenido en ambos idiomas dentro de un mismo flujo.
- Procesamiento de contratos o documentos legales largos: la ventana de contexto permite cargar expedientes completos y formular preguntas sobre ellos sin fragmentar el texto.
- Inferencia verificable en nodos L0/L1 de Lux Network: la edicion esta disenada para atestacion post-cuantica e inferencia verificable on-chain, por lo que encaja en despliegues que requieran trazabilidad criptografica del resultado.
- Integracion en pipelines de generacion de texto con `mlx-lm`: la API de linea de comandos (`mlx_lm.generate`) permite automatizar tareas de resumen, reescritura o generacion de codigo en scripts locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 19,0 GB en pesos safetensors MLX; la memoria necesaria en inferencia sera superior por el estado KV asociado a un contexto de 262.144 tokens, que no se ha cuantificado en la informacion disponible.
- Hardware objetivo: Apple Silicon con memoria unificada (la model card indica que es la edicion MLX para Apple Silicon). No se especifican chips concretos (M1/M2/M3/M4 ni configuraciones de RAM).
- GPU dedicadas (A100, H100, RTX 4090): no aplica a esta edicion; para NVIDIA existen las ediciones zenlm/zen6 (NVFP4/FP8) y zenlm/zen6-gguf.
- Cabe en GPU de consumo: no disponible como dato explicito; al estar orientada a memoria unificada de Apple, la viabilidad depende de la configuracion de RAM del equipo, que no se detalla.
- Opciones de despliegue: `hanzo-engine serve` y `mlx-lm`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| luxfi/zen6-mlx (este modelo) | 27B (sin verificar) | 262.144 | MLX safetensors (4/8 bits mixto) | Apache 2.0 | Edicion Lux Network para Apple Silicon |
| zenlm/zen6-mlx | 27B (sin verificar) | 262.144 | MLX safetensors | Apache 2.0 (segun model card base) | Maestro canonico del que deriva |
| zenlm/zen6 | 27B (sin verificar) | 262.144 | NVFP4/FP8 | No disponible en la informacion | Edicion para NVIDIA |
| zenlm/zen6-gguf | 27B (sin verificar) | 262.144 | GGUF ternario | No disponible en la informacion | Edicion GGUF |

No se dispone de datos de rendimiento comparativo entre estas ediciones en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros (27B) procede de la denominacion del modelo y la informacion indica explicitamente que el recuento no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No hay benchmarks publicados, por lo que el rendimiento real frente a otros modelos de contexto largo no esta documentado.
- La cuantizacion mixta 4/8 bits puede degradar la precision respecto a los pesos en punto flotante originales; no se aportan evaluaciones de la perdida de calidad.
- La model card no detalla sesgos conocidos, composicion del dataset ni evaluaciones de seguridad.
- El contexto de 262.144 tokens exige una gestion cuidadosa de la memoria: no se documenta el consumo del estado KV a esa longitud.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; deben respetarse los avisos de NOTICE y las atribuciones de terceros.
- Esta edicion esta vinculada a Lux Network (nodos L0/L1, atestacion post-cuantica) y puede arrastrar dependencias del ecosistema `hanzo-engine`; su uso fuera de ese ecosistema no esta documentado.
- Idiomas declarados limitados a ingles, chino y multilingue generico; no hay evaluacion especifica para castellano.

## Enlaces

- Hugging Face: https://huggingface.co/luxfi/zen6-mlx
- Modelo base: https://huggingface.co/zenlm/zen6-mlx
- Edicion NVIDIA: https://huggingface.co/zenlm/zen6
- Edicion GGUF: https://huggingface.co/zenlm/zen6-gguf
- SHA256SUMS: https://huggingface.co/zenlm/zen6-mlx/raw/main/SHA256SUMS
- NOTICE: https://huggingface.co/zenlm/zen6-mlx/raw/main/NOTICE
- LICENSE: https://huggingface.co/zenlm/zen6-mlx/raw/main/LICENSE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Lux Network: https://lux.network
