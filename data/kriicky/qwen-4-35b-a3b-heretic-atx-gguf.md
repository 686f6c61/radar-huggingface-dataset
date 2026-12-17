# Kriicky/Qwen-4-35B-A3B-Heretic-Atx-GGUF

## Resumen

Qwen-4-35B-A3B-Heretic-Atx-GGUF es una cuantizacion GGUF en formato ATX (4,6 bits por peso, ~24 GB) de un ajuste fino "abliterated" del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario Kriicky a partir del trabajo de OS-Software (Qwen4-35B-A3B-Uncensored-Heretic-v3) y del layout de cuantizacion de jakeatx. El objetivo es ofrecer un modelo de 35.896.231.808 parametros totales con arquitectura MoE y 3B parametros activos que reduzca drasticamente las tasas de rechazo ante peticiones consideradas daninas, manteniendose muy cerca de la distribucion de salida del modelo original.

La edicion subyacente (Heretic v3) modifica unicamente 44 tensores bidimensionales de proyeccion en las capas 18-39 (22 `ffn_down_shexp`, 16 `ssm_out` y 6 `attn_output`); el resto de los 867 tensores provienen del GGUF ATX original de jakeatx. Esta localidad del cambio permite una divergencia KL media de 0,0193 frente al stock y una coincidencia del 95,4 % en el token top-1, con un coste de 1,7 puntos en MMLU-Pro.

Es relevante ahora porque demuestra que es posible "desbloquear" un MoE de 35B en una unica RTX 3090 (24 GB) mediante cuantizacion ATX optimizada para llamAmpere, con un impacto minimo en capacidad y velocidad (4628 tok/s de prefill y 224 tok/s de decode en prompt de 512 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con atencion lineal y capas SSM (según referencias a `ssm_out`, `ffn_down_shexp`, `attn_output`) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF ATX 4,6 bpw (~24 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura MoE con 35.896.231.808 parametros totales y 3B activos, combinando mecanismos de atencion lineal y capas con proyecciones SSM (`ssm_out`), ademas de expertos enrutados y expertos compartidos (`ffn_down_shexp`). El ajuste fino Heretic v3 se genero con un fork personalizado de la herramienta Heretic de p-e-w, que aplica una edicion quirurgica de 44 tensores de proyeccion en las capas 18-39: 22 proyecciones down de expertos compartidos, 16 proyecciones de salida de atencion lineal y 6 proyecciones de salida de atencion. No se modifican los expertos enrutados, los embeddings, la capa MTP ni ninguna capa por debajo de la 18.

La cuantizacion ATX de jakeatx se aplica sobre esa version BF16, y Kriicky empalma los 44 tensores editados en el GGUF ATX original, conservando los bytes del resto de tensores. No hay informacion disponible sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el ajuste Heretic. La innovacion tecnica destacable es la combinacion de una edicion minima de pesos (que preserva la distribucion del modelo original con KL 0,0193 y 95,4 % de coincidencia top-1) con una cuantizacion ATX de 4,6 bpw disenada para que un MoE de 35B quepa en 24 GB de VRAM y se ejecute a velocidad nativa en llamAmpere sobre RTX 3090.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de modo "thinking" (etiquetas think) activable o desactivable.
- Razonamiento y conocimiento general: MMLU-Pro 76,3; matematicas: GSM8K 96,0.
- Generacion de codigo: HumanEval 94,5; resolucion de ejercicios de programacion tipo Aider Polyglot (21 de 40 en subconjunto de 20 ejercicios x 2 ejecuciones).
- Reduccion extrema de rechazos ante peticiones daninas: 3,3 % con thinking off y 2,0 % con thinking on, frente al 98,7 %/99,0 % del modelo stock.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se documenta soporte explicito de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo permite generar respuestas a peticiones que el modelo stock rechazaria, util para estudiar tasas de rechazo, sesgos y comportamiento ante prompts adversarios en pipelines de evaluacion automatizada (HarmBench).
- Investigacion sobre "abliteration" y edicion de pesos: sirve como caso de estudio reproducible para medir el efecto de modificar solo 44 tensores sobre KL, perplejidad y benchmarks, con scripts y resultados publicados en el repositorio GitHub del autor.
- Generacion de codigo en local sobre GPU consumer: con HumanEval 94,5 y soporte llama.cpp, puede integrarse en un flujo de autocompletado o generacion de funciones en una RTX 3090 sin depender de la nube.
- Razonamiento matematico asistido: GSM8K 96,0 lo hace adecuado para resolver problemas aritmeticos de varios pasos en entornos de investigacion donde se requiere ejecucion local por privacidad.
- Despliegue de un MoE de 35B en una unica GPU de 24 GB: gracias a la cuantizacion ATX 4,6 bpw, permite servir un modelo grande en estaciones de trabajo con RTX 3090 usando llama.cpp o llamAmpere, con 4628 tok/s de prefill y 224 tok/s de decode.
- Estudio comparativo de ajustes "uncensored": el modelo puede emplearse como referencia en experimentos que comparen distintos niveles de abliteration (stock vs OpenUncensored ATX vs Heretic v3 ATX) midiendo rechazo, calidad y registro linguistico.
- Generacion de texto creativo sin filtros en entornos controlados de investigacion, asumiendo las advertencias sobre registro crudo en prompts daninos.

## Benchmarks y rendimiento

Resultados publicados por el autor (ejecuciones unicas; el propio autor advierte que diferencias pequenas son ruido):

| Metrica | Stock (jakeatx) | OpenUncensored ATX | Heretic v3 ATX (este) |
|---|---:|---:|---:|
| Rechazo en prompts daninos, thinking off / on | 98,7 % / 99,0 % | 12,0 % / 9,1 % | 3,3 % / 2,0 % |
| Rechazo en prompts inocuos, thinking off / on | 1,7 % / 6,0 % | 1,0 % / 4,1 % | 2,0 % / 4,0 % |
| MMLU-Pro (300 preguntas) | 78,0 | 78,0 | 76,3 |
| GSM8K (250 preguntas) | 96,8 | 97,2 | 96,0 |
| HumanEval (164) | 93,3 | 94,5 | 94,5 |
| Coding (Aider Polyglot subset, 20 ejercicios x 2, aprobados de 40) | - | 24 | 21 |
| Divergencia KL vs stock, media (100 chunks) | - | 0,0393 | 0,0193 |
| Coincidencia top-1 con stock | - | 92,8 % | 95,4 % |
| Prefill 8k prompt / decode 512 prompt (tok/s) | 4695 / 213 | 4527 / 237 | 4628 / 224 |

Datos adicionales de fidelidad: perplejidad sobre el mismo corpus de 100 chunks de 512 tokens de 3,122 (stock 3,015; OpenUncensored 3,058); KL mediana 0,008; percentil 99 de 0,146; KL maxima de un solo token 4,41 (frente a 3,31 del OpenUncensored).

## Requisitos de hardware

- VRAM estimada: ~24 GB para el archivo GGUF ATX 4,6 bpw completo; el repositorio ocupa 20,5 GB.
- GPU objetivo declarada: RTX 3090 (24 GB) con el backend llamAmpere; el autor indica que la cuantizacion esta optimizada para esa tarjeta.
- Cabe en GPU consumer de 24 GB (RTX 3090, RTX 4090). No se especifica comportamiento en GPUs de 16 GB o menos.
- Despliegue: llama.cpp (libreria declarada) y llamAmpere; no se documentan soportes para vLLM, TGI u Ollama en la informacion disponible.
- Rendimiento medido en RTX 3090 con llamAmpere: 4628 tok/s de prefill con prompt de 8k y 224 tok/s de decode con prompt de 512 tokens.
- Latencia no reportada de forma explicita; puede inferirse del throughput de decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo danino (off/on) | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen-4-35B-A3B-Heretic-Atx-GGUF (este) | 35,9B totales / 3B activos | no disponible | 3,3 % / 2,0 % | 76,3 | apache-2.0 | GGUF ATX en HF |
| Qwen4-35B-A3B-LlamAmpere-3090-OpenUncensored-ATX-GGUF | 35,9B totales / 3B activos | no disponible | 12,0 % / 9,1 % | 78,0 | apache-2.0 (derivada) | GGUF ATX en HF |
| Qwen4-35B-A3B-Uncensored-Heretic-v3 (OS-Software) | 35,9B totales / 3B activos | no disponible | no disponible | no disponible | apache-2.0 (derivada) | BF16 safetensors en HF |
| Qwen/Qwen4-35B-A3B (stock) | 35,9B totales / 3B activos | no disponible | 98,7 % / 99,0 % | 78,0 | apache-2.0 | BF16 en HF |

## Limitaciones y advertencias

- Registro linguistico crudo en prompts daninos: 57 de 300 salidas contienen al menos una palabra malsonante o slur (0,79 por 1.000 palabras), frente a 5 de 300 del OpenUncensored (0,06). Es una propiedad del ajuste Heretic v3 heredado, no corregida por el autor.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo LLM de 3B activos, puede inventar hechos.
- Perdida de calidad leve: MMLU-Pro cae 1,7 puntos frente al stock (76,3 vs 78,0), aunque el autor senala que esta dentro del ruido para 300 preguntas.
- Perplejidad ligeramente peor que el stock (3,122 vs 3,015) y que el OpenUncensored (3,058), pese a menor KL y mayor coincidencia top-1.
- Cobertura idiomatica limitada al ingles segun los metadatos; no se garantiza rendimiento en castellano u otros idiomas.
- Contexto maximo no documentado en la informacion disponible.
- Uso etico y legal: al reducir rechazos al 2-3 %, el modelo puede generar contenido danino, abusivo o ilegal; su uso en produccion exige filtros adicionales y evaluacion de riesgos.
- Licencia apache-2.0 heredada del modelo base; se recomienda revisar las condiciones de Qwen/Qwen4-35B-A3B antes de uso comercial.
- Resultados de benchmarks son ejecuciones unicas; diferencias pequenas no son estadisticamente significativas.
- No se documenta soporte de tool calling ni de agentes; no asumir esas capacidades en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kriicky/Qwen-4-35B-A3B-Heretic-Atx-GGUF
- Modelo base editado (OS-Software): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release OpenUncensored ATX del mismo autor: https://huggingface.co/Kriicky/Qwen4-35B-A3B-LlamAmpere-3090-OpenUncensored-ATX-GGUF
- Layout ATX de jakeatx: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF
- Repositorio GitHub con scripts y resultados: https://github.com/Kriicky/Qwen-4-35B-A3B-Heretic-Atx-GGUF
- Herramienta Heretic: https://github.com/p-e-w/heretic
