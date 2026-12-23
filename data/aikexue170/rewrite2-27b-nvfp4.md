# aikexue170/rewrite2-27b-nvfp4

## Resumen

Rewrite2 27B NVFP4 es una cuantizacion en formato NVFP4 (W4A4, 4 bits en pesos y activaciones) de un modelo de lenguaje especializado en reescritura y expansion de novelas en chino. Lo publica el usuario aikexue170 en Hugging Face como espejo del repositorio original de beileng, y deriva de un ajuste fino con LoRA sobre Qwen3.8-27B. Su proposito es concreto: tomar fragmentos de narrativa en chino y devolverlos reescritos de forma mas concisa (entre 0,6 y 0,8 veces la longitud original) o expandidos, sin modo de razonamiento intermedio.

El modelo se presenta explicitamente como un archivo historico ("Legacy Archive") de la segunda generacion de la familia Rewrite, y el propio autor recomienda migrar a versiones posteriores (rewrite3-27B y rewrite4-flash), que segun la model card superan a esta en calidad, estabilidad de persona y logica, soporte de textos largos y requisitos de despliegue.

Su relevancia practica es limitada pero concreta: es un ejemplo de cuantizacion NVFP4 (formato de 4 bits nativo de las GPU Blackwell de NVIDIA, gestionado con modelopt) aplicada a un modelo de 27B para caber en tarjetas de 24 GB, y de un ajuste fino muy especializado en una tarea de edicion literaria con ventana de trabajo corta (500 a 800 caracteres chinos por pasada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5/Qwen3.8, tipo `qwen3_5_text`) |
| Parametros totales | 27B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de despliegue recomendada (ventana practica de trabajo: 500-800 caracteres chinos por pasada) |
| Tipos de cuantizacion | NVFP4 W4A4 (este repo); tambien disponibles BF16, FP8 W8A8, GGUF IQ4_XS y GGUF Q3_K_M en repos hermanos |
| Idiomas soportados | Chino (zh) |
| Licencia | no disponible |
| Formato de pesos | safetensors (2 shards, 17,6 GiB; tamano de repo 18,8 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer decoder-only de la familia Qwen, y la variante publicada aqui ha sido cuantizada a NVFP4 con modelopt (formato de 4 bits para pesos y activaciones, pensado para GPU Blackwell). El ajuste fino se realizo con LoRA de rango 32 y alpha 64 sobre un dataset llamado V12 compuesto por 50.293 pares: 25.647 de reescritura y 24.646 de expansion, con `max_length = 2048`. No se documenta el numero total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO; la model card solo menciona el ajuste supervisado (SFT).

Como innovacion operativa, el modelo funciona sin modo de razonamiento: no usa etiquetas think ni rol de sistema, sino que espera una unica instruccion de usuario que debe incluir literalmente el contenido de `INSTRUCTION_rewrite.txt` o `INSTRUCTION_expand.txt` (en el caso de expansion, sustituyendo `{tier_hint}` por una indicacion de longitud objetivo). La salida es directa y comprimida. La cuantizacion NVFP4 es la caracteristica tecnica diferencial de este repositorio respecto a los formatos BF16, FP8 y GGUF de la misma familia.

## Capacidades

- Reescritura de fragmentos narrativos en chino con compresion controlada (salida de aproximadamente 0,6 a 0,8 veces el texto original).
- Expansion de texto narrativo con indicacion de factor de longitud mediante `{tier_hint}`.
- Generacion de texto en una unica pasada, sin razonamiento intermedio ni cadenas de pensamiento.
- Conversacion de un solo turno con rol `user` exclusivamente; no soporta rol `system`.
- Procesamiento por segmentos de 500 a 800 caracteres chinos; los textos mas largos deben dividirse manualmente por parrafos o escenas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del chino.

## Casos de uso

- Edicion y pulido de manuscritos de novela en chino: el modelo recibe un parrafo de 500-800 caracteres junto con `INSTRUCTION_rewrite.txt` y devuelve una version mas densa, util para autores que quieren reducir relleno sin reescribir a mano.
- Expansion de escenas breves: con `INSTRUCTION_expand.txt` y un `{tier_hint}` como "objetivo 1,6 veces la longitud actual", se puede ampliar un pasaje para alcanzar una extension editorial concreta.
- Prototipado de pipelines de edicion literaria: al ser un modelo SFT de tarea unica, se integra facilmente en un flujo por lotes que segmenta capitulos en bloques de 500-700 caracteres y encadena llamadas al endpoint compatible con OpenAI que expone vLLM.
- Investigacion sobre cuantizacion NVFP4: el repositorio sirve como referencia practica de despliegue de un modelo de 27B en 4 bits con modelopt y vLLM sobre GPU Blackwell, con comandos de arranque y parametros de muestreo documentados.
- Comparacion de formatos de cuantizacion: al existir BF16, FP8, NVFP4, IQ4_XS y Q3_K_M del mismo modelo, permite medir degradacion de calidad frente a requisitos de VRAM en un caso de uso acotado.
- Experimentos academicos de reescritura automatica en chino: el dataset V12 (50.293 pares de reescritura y expansion) y el ajuste LoRA documentado ofrecen un punto de partida reproducible para estudiar estilos de edicion y compresion narrativa.
- Generacion asistida en entornos con VRAM limitada: la version NVFP4 (17,6 GiB) permite ejecutar un modelo de 27B en tarjetas de 24 GB, algo inviable con BF16 (50,1 GiB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17,6 GiB de pesos en NVFP4; con overhead de KV cache y activaciones, el autor recomienda una GPU de 24 GB de clase Blackwell y `--gpu-memory-utilization 0.90`.
- GPU recomendadas: NVIDIA Blackwell (requisito del formato NVFP4 con `modelopt_fp4`); para las variantes hermanas, FP8 W8A8 (27,5 GiB) para GPU de 48 GB, y GGUF IQ4_XS (14,15 GiB) o Q3_K_M (12,39 GiB) para GPUs de 16 GB.
- Cabe en GPU de consumo: si, en tarjetas Blackwell de 24 GB; para tarjetas de 16 GB habria que usar las variantes GGUF.
- Opciones de despliegue: vLLM con soporte de `modelopt_fp4` y `--trust-remote-code` (comando documentado en la model card); llama.cpp para las variantes GGUF (con `--repeat-penalty 1.08`); no se documenta soporte de Ollama ni TGI.
- Latencia y throughput: no disponibles. Parametros de muestreo recomendados: `temperature = 0.7`, `top_p = 0.9`, `top_k = 50`, `repetition_penalty = 1.08`, `max_tokens <= 1200` en reescritura y `<= 1600` en expansion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rewrite2 27B NVFP4 (este) | 27B | 4096 tokens (ventana practica 500-800 caracteres) | NVFP4 W4A4, 17,6 GiB | no disponible | Hugging Face, espejo de aikexue170 |
| Rewrite2 27B BF16 | 27B | no disponible | BF16, 50,1 GiB | no disponible | Hugging Face (beileng) |
| Rewrite2 27B FP8 W8A8 | 27B | no disponible | FP8, 27,5 GiB | no disponible | Hugging Face (beileng) |
| Rewrite3 27B | no disponible | no disponible | no disponible | no disponible | Hugging Face (coleccion de beileng) |
| Rewrite4-flash | basado en Qwen4-35B-A3B (MoE) | no disponible | no disponible | no disponible | Hugging Face (coleccion de beileng) |

Los modelos comparables mas directos son las variantes de cuantizacion del mismo Rewrite2 27B y las generaciones posteriores de la familia (Rewrite3 y Rewrite4-flash), que el autor describe como superiores en calidad, estabilidad y soporte de textos largos. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo archivado: la model card lo marca como version historica y recomienda usar rewrite4-flash o rewrite3-27B en su lugar.
- Riesgo de repeticion y bucles degenerados: el autor advierte explicitamente de que no garantiza un cierre natural; es obligatorio aplicar `repetition_penalty >= 1.08` y un `max_tokens` duro.
- Ventana de trabajo muy corta: 500 a 800 caracteres chinos por pasada; los textos mas largos deben segmentarse manualmente, lo que puede romper coherencia entre fragmentos.
- Sin modo de razonamiento ni rol de sistema: solo acepta un mensaje `user` con la instruccion exacta del repositorio; un prompt distinto puede degradar la salida.
- Monolingue: solo chino; no hay soporte documentado de otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial permitido; conviene contactar con el autor antes de usarlo en produccion.
- Cuantizacion agresiva: NVFP4 (4 bits) puede introducir degradacion de calidad frente a BF16, no cuantificada en la informacion disponible.
- Requisito de hardware especifico: NVFP4 exige GPU Blackwell y una version de vLLM con soporte de `modelopt_fp4`; no funciona en GPU Ampere o Ada sin recurrir a otras variantes.
- Uso declarado: el autor indica que es solo para archivo historico e investigacion y prohibe usos ilegales o contrarios a la normativa.

## Enlaces

- Repositorio Hugging Face de esta variante: https://huggingface.co/aikexue170/rewrite2-27b-nvfp4
- Repositorio original NVFP4: https://huggingface.co/beileng/rewrite2-27b-nvfp4
- Variante BF16: https://huggingface.co/beileng/rewrite2-27b-bf16
- Variante FP8 W8A8: https://huggingface.co/beileng/rewrite2-27b-fp8
- Variante GGUF IQ4_XS: https://huggingface.co/beileng/rewrite2-27b-iq4xs
- Variante GGUF Q3_K_M: https://huggingface.co/beileng/rewrite2-27b-q3km
- Coleccion Rewrite2: https://huggingface.co/collections/beileng/rewrite2-6addc8ba5cf87498190c1ed5
- Coleccion rewrite3-27B: https://huggingface.co/collections/beileng/rewrite3-27b-6af8f9ac120d5e7caed9a94c
- Coleccion rewrite4-flash: https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
