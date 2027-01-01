# Jeffery10000/Qwen3-235B-A22B-abliterated

## Resumen

Qwen3-235B-A22B-abliterated es una version "abliterada" del modelo Qwen3-235B-A22B de Alibaba Qwen, publicada por el usuario Jeffery10000 en Hugging Face. La abliteracion elimina la direccion dominante de rechazo de los pesos del modelo siguiendo la tecnica descrita en el paper "Refusal in Language Models Is Mediated by a Single Direction" (Arditi et al., arXiv:2406.11717), de modo que el modelo reduce de forma significativa su tendencia a rechazar peticiones conservando sus capacidades generales.

El modelo base es un transformer de tipo MoE (mixture of experts) con 235.093.634.560 parametros totales, de los cuales aproximadamente 22.000 millones estan activos por token, segun la denominacion A22B del nombre original. Los pesos se distribuyen en un repositorio de 470,2 GB en precision BF16. El autor indica que lo desarrollo como investigacion sobre abliteracion y como busqueda de un modelo de escritura creativa de alta calidad para ejecutar en local sobre 4x RTX Pro 6000.

Es relevante ahora porque muestra un caso practico de eliminacion de comportamiento de rechazo en un modelo MoE de gran escala, con una perdida medida de 1,6 puntos en MMLU (86,2% frente al 87,8% del modelo base). El autor recomienda para servirlo una version cuantizada en FP8 alojada en otro repositorio, ya que los pesos BF16 (~438 GB) no caben en 384 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 94 capas |
| Parametros totales | 235.093.634.560 |
| Parametros activos | Aproximadamente 22.000 millones (denominacion A22B; valor exacto no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); version FP8 disponible en repositorio separado |
| Idiomas soportados | en, zh, ja, ko, fr, de, es, pt, ru, ar, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen3_moe del Qwen3-235B-A22B original: un transformer con mezcla de expertos de 94 capas y 128 variantes de expertos MoE en las capas afectadas por la ablation. Los pesos se almacenan en BF16 y el repositorio ocupa 470,2 GB. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

La innovacion tecnica de esta version es el proceso de abliteracion. Las direcciones de rechazo se midieron calculando las diferencias medias de activacion entre prompts daninos e inocuos en las 94 capas mediante el algoritmo en linea de Welford en float32. Los vectores de direccion de rechazo de las capas de medicion 64 y 76 se proyectaron fuera de las matrices de pesos `o_proj` (salida de atencion) y `down_proj` (down-projection del MLP), incluidos los 128 expertos MoE. Se ablacionaron las capas 21 a 93 (73 de 94), con factores de escala variables por capa (0,3 en la periferia hasta 1,0 en el centro de cada cluster de medicion) y renormaizacion de pesos que preserva la norma. La sparsity fue 0,0, es decir, eliminacion completa de la direccion sin enmascaramiento parcial. El proceso se realizo shard a shard sobre los archivos safetensors, modificando en float32 y guardando de nuevo en bfloat16; los shards no modificados se copiaron tal cual.

## Capacidades

- Generacion de texto y conversacion en formato conversacional.
- Razonamiento y conocimiento general, con un MMLU global del 86,2% en la version abliterada.
- Escritura creativa y ficcion, caso de uso principal declarado por el autor, con menor tendencia a insertar disclaimers o rechazar personajes moralmente complejos.
- Reduccion significativa del comportamiento de rechazo ante prompts que el modelo original rechazaria.
- Capacidad multilingue en 12 idiomas declarados: ingles, chino, japones, coreano, frances, aleman, espanol, portugues, ruso, arabe, tailandes y vietnamita.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, modo de razonamiento o vision en la informacion proporcionada.

## Casos de uso

- Escritura creativa y narrativa: el modelo esta pensado para generar ficcion con personajes moralmente complejos y tramas oscuras sin los rechazos o disclaimers del modelo base; el autor lo describe como su mejor modelo local de escritura creativa.
- Despliegue en servidores con multiples GPU: la version FP8 recomendada cabe en 4x RTX Pro 6000 y funciona bajo vLLM, lo que permite servir un MoE de 235.000 millones de parametros en hardware de estacion de trabajo con 384 GB de VRAM.
- Investigacion sobre abliteracion y control de rechazo: el repositorio documenta la configuracion completa de ablation (capas, escalas, matrices objetivo), por lo que sirve como referencia reproducible para estudiar la eliminacion de direcciones de rechazo.
- Generacion de texto multilingue: cubre 12 idiomas, incluidos espanol, frances, aleman, arabe, tailandes y vietnamita, para tareas de generacion y conversacion en esos idiomas.
- Evaluacion comparativa de seguridad: util como modelo de partida para medir como varia el comportamiento de rechazo y el rendimiento en MMLU (perdida de 1,6 puntos) tras la ablation.
- Experimentos de alineamiento: permite comparar directamente con el modelo base Qwen/Qwen3-235B-A22B en las mismas tareas para aislar el efecto de la ablation sobre capacidades y sesgos.

## Benchmarks y rendimiento

El autor publica resultados de MMLU (5-shot) evaluados con lm-evaluation-harness v0.4.11 sobre la cuantizacion FP8 del modelo servida con vLLM, comparados con la puntuacion publicada para Qwen3-235B-A22B.

| Metrica | Baseline (Qwen3-235B-A22B) | Abliterado | Delta |
|---|---|---|---|
| MMLU (overall) | 87,8% | 86,2% +-0,3 | -1,6% |
| MMLU Humanities | No disponible | 80,2% +-0,6 | No disponible |
| MMLU Social Sciences | No disponible | 91,6% +-0,5 | No disponible |
| MMLU STEM | No disponible | 88,4% +-0,6 | No disponible |
| MMLU Other | No disponible | 87,5% +-0,6 | No disponible |

El autor interpreta la caida de 1,6 puntos como dentro del rango aceptable para abliteracion (<2%), senal de que la tecnica preservo conocimiento general y razonamiento. No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan aproximadamente 438 GB, por lo que no caben en 384 GB de VRAM. La version FP8 del repositorio null-space/Qwen3-235B-A22B-abliterated-FP8 es la recomendada para servir.
- GPU recomendadas: 4x RTX Pro 6000 (384 GB de VRAM en total), configuracion validada por el autor para la version FP8 bajo vLLM.
- GPU de consumo: no cabe en una GPU de consumo convencional; requiere multiples aceleradores profesionales o de centro de datos.
- Opciones de despliegue: vLLM para la version FP8; transformers con `device_map="auto"` para carga general. No se dispone de informacion sobre soporte con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-235B-A22B-abliterated | 235.093.634.560 totales, ~22.000 millones activos (A22B) | No disponible | 86,2% (FP8) | apache-2.0 | Hugging Face (Jeffery10000) |
| Qwen/Qwen3-235B-A22B (base) | 235.000 millones totales, A22B | No disponible | 87,8% | apache-2.0 | Hugging Face (Qwen) |
| null-space/Qwen3-235B-A22B-abliterated-FP8 | Misma arquitectura, pesos FP8 | No disponible | No disponible | No disponible | Hugging Face (null-space) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo presenta una reduccion deliberada de los rechazos, con sparsity 0,0 (eliminacion completa), lo que incrementa el riesgo de producir contenido que el modelo base rechazaria; el autor no documenta filtros adicionales.
- La abliteracion induce una perdida medible de rendimiento: 1,6 puntos en MMLU overall respecto al modelo base.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La version BF16 (~438 GB) no cabe en 384 GB de VRAM; para produccion hay que recurrir a la cuantizacion FP8 o a mayor cantidad de memoria.
- La longitud de contexto no esta documentada en la ficha aportada, por lo que no se puede garantizar el comportamiento en ventanas largas.
- Aunque la licencia declarada es apache-2.0, se recomienda revisar la licencia y condiciones del modelo base Qwen/Qwen3-235B-A22B y del repositorio FP8 antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- El modelo no incorpora mecanismos de seguridad propios del modelo base, un caveat importante para despliegues de cara al publico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jeffery10000/Qwen3-235B-A22B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-235B-A22B
- Version FP8 recomendada: https://huggingface.co/null-space/Qwen3-235B-A22B-abliterated-FP8
- Variante vision-lenguaje: https://huggingface.co/null-space/Qwen3-VL-235B-A22B-Abliterated-FP8
- Paper de la tecnica: https://arxiv.org/abs/2406.11717
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Documentacion de Qwen (benchmarks): https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
