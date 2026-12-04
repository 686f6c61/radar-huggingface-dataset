# FastFlowLM/Qwen3.5-4B-DFlash2-NPU2

## Resumen

FastFlowLM/Qwen3.5-4B-DFlash2-NPU2 es un modelo borrador (draft model) de decodificacion especulativa DFlash 2, derivado de vllm/Qwen3.5-4B-DFlash2 y construido sobre el modelo base Qwen/Qwen3.5-4B. Lo desarrolla FastFlowLM y no es un modelo autonomo: funciona como la segunda mitad del tag `qwen3.5-dflash2:4b`, cuyos pesos principales son el paquete existente `qwen3.5:4b` (Qwen3.5-4B-NPU2). Su unica funcion es acelerar la decodificacion del modelo principal en la NPU AMD XDNA 2 mediante el runtime `flm`.

El modelo resuelve el problema de la latencia en inferencia local sobre NPU: en lugar de generar un token por paso, el borrador propone 7 tokens en una sola pasada y el modelo principal verifica los 8 candidatos en un unico paso de 8 filas, conservando el prefijo mas largo aceptado mas un token propio. El resultado es una mejora media de 1,37x en velocidad de decodificacion, con picos de 2,53x en matematicas y 2,12x en tool calls, manteniendo practicamente la misma calidad de salida que el modelo base.

La relevancia actual esta en que permite ejecutar un modelo de 4B con contexto largo y capacidades multimodales en hardware de consumo con NPU (AMD Ryzen AI MAX+), sin renunciar a la velocidad. Los pesos estan en formato propietario `q4nx` de FLM y no son cargables por otros runtimes; requiere FLM >= v1.0.15.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa: 5 capas Qwen3-style con sliding window de 2048, convoluciones dinamicas de dos tomas y selector de candidatos |
| Parametros totales | no disponible (pesos del borrador: 588 MB en q4nx) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; las mediciones cubren hasta 16k tokens, con degradacion del speedup a partir de 8k y decodificacion token a token por encima de ~16k |
| Tipos de cuantizacion | Q4_K para las matrices; BF16 para normas, tensores de convolucion dinamica y selector |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3.5-4B) |
| Licencia | Apache-2.0 |
| Formato de pesos | `q4nx` (formato propietario de FastFlowLM; no cargable por otros runtimes) |

## Arquitectura y entrenamiento

El borrador consta de 5 capas estilo Qwen3 con ventana deslizante de 2048 tokens, dimension oculta 2560, FFN de 9216, dimension de cabeza 256 y un bloque de 16 tokens entrenado del que se draftean 7 por paso. Incorpora convoluciones dinamicas de dos tomas y un selector de candidatos con top 16 y rango 256. Lee las features del modelo principal tras las capas 2, 10, 17, 24 y 29. El vocabulario del borrador se limita a los 64k token ids mas frecuentes (`draft_vocab.txt`), usando esas filas del lm_head del modelo principal; el modelo principal verifica igualmente cada token sobre el vocabulario completo, por lo que esto solo afecta a la tasa de aceptacion, nunca a la salida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica principal es el esquema de verificacion: el borrador propone 7 tokens en una pasada, el modelo principal verifica el ultimo token y las 7 conjeturas en una pasada de 8 filas en la NPU y conserva el prefijo mas largo coincidente mas un token propio (entre 1 y 8 tokens por paso, ~4 de media). Las matrices del borrador, la atencion, la proyeccion de salida, las 32 capas de verificacion y el lm_head de 8 filas corren en la NPU; la actualizacion de estado delta-net de los tokens aceptados corre en CPU. Cuando la respuesta es impredecible (menos de 2 tokens por paso tras 8 pasos, con umbral mas alto en contexto largo), el motor decodifica token a token.

## Capacidades

- Generacion de texto, razonamiento, codigo, matematicas y traduccion, heredadas del modelo base Qwen3.5-4B.
- Soporte de tool calling / function calling, con el mayor speedup medido tras matematicas (2,12x).
- Modo de razonamiento (`think` on/off), con speedup de 1,83x cuando esta activo.
- Entrada de imagen (vision tower heredada del modelo principal).
- Capacidades multilingues, incluyendo chino, japones y coreano (CJK), aunque sin ganancia de velocidad en esos idiomas.
- No es un modelo autonomo: no genera salida por si mismo, solo acelera la decodificacion del modelo principal.

## Casos de uso

- Razonamiento matematico interactivo: el mayor speedup (2,53x) se obtiene en prompts de matematicas, por lo que es adecuado para asistentes de resolucion de problemas donde el usuario espera respuesta rapida.
- Pipelines de tool calling y agentes: con 2,12x en tool calls, encaja en flujos de agentes multi-paso donde cada llamada a herramienta requiere generar argumentos estructurados y el coste de latencia se acumula.
- Generacion de codigo en produccion: 1,63x en prompts de codigo permite integrar el modelo en asistentes de IDE o revision de codigo donde la latencia por token importa.
- Razonamiento con thinking mode: 1,83x cuando el modelo genera cadenas de razonamiento largas, util para tareas de analisis que requieren pasos intermedios.
- Chat conversacional de baja latencia: 1,19x en chat, adecuado para atencion al cliente automatizada en hardware local con NPU.
- Procesamiento de documentos largos: 1,14x en documentos largos hasta 3k tokens, util para resumen y extraccion sobre textos extensos, aunque el speedup decrece con el contexto.
- Despliegue local en estaciones AMD Ryzen AI MAX+: permite servir el modelo con `flm serve` en hardware de consumo con NPU, sin GPU dedicada.

## Benchmarks y rendimiento

Mediciones de FastFlowLM en caja AMD Ryzen AI MAX+ (XDNA 2), Linux, modo de energia NPU Performance, greedy, tokens/s de decodificacion, 104 prompts de hasta 256 tokens nuevos en 10 grupos:

| Grupo | Prompts | `qwen3.5:4b` | `qwen3.5-dflash2:4b` | Speedup |
|---|--:|--:|--:|--:|
| Matematicas | 16 | 20,2 | 51,1 | 2,53x |
| Tool calls | 8 | 20,2 | 42,8 | 2,12x |
| Razonamiento (thinking on) | 6 | 20,2 | 36,9 | 1,83x |
| Codigo | 16 | 20,2 | 32,9 | 1,63x |
| Chat | 14 | 20,2 | 24,1 | 1,19x |
| Documentos largos | 7 | 19,0 | 21,8 | 1,14x |
| Codigo largo | 3 | 19,1 | 21,1 | 1,10x |
| Traduccion | 10 | 20,2 | 21,1 | 1,04x |
| Chino / japones / coreano | 10 | 20,2 | 19,8 | 0,98x |
| Escritura creativa | 14 | 20,2 | 19,6 | 0,97x |
| **Total 104 (tokens totales / tiempo total)** | 104 | **20,1** | **27,6** | **1,37x** |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU AMD XDNA 2 (probado en AMD Ryzen AI MAX+ con Linux).
- Requiere FLM >= v1.0.15.
- Memoria: superior a la de `qwen3.5:4b` en 588 MB (pesos del borrador) mas sus caches y el lm_head de 8 filas.
- Modo de energia NPU Performance recomendado (`xrt-smi configure --pmode performance`, requiere root en Linux); en modo por defecto cada paso es algo mas lento.
- Carga de CPU: parte del paso corre en CPU (actualizacion delta-net, partes elementales del borrador); carga pesada de CPU ajena durante la decodificacion ralentiza cada paso.
- Despliegue exclusivamente mediante `flm run qwen3.5-dflash2:4b` o `flm serve qwen3.5-dflash2:4b`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~0,16 s por paso a 8k tokens de contexto frente a 0,06 s por token en decodificacion normal; el coste por token de contexto crece con la longitud.
- A partir de ~16k tokens de contexto el tag decodifica token a token a la velocidad de `qwen3.5:4b`; entre 8k y 16k el speedup esperado es de 0,93x a 1,2x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Speedup / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastFlowLM/Qwen3.5-4B-DFlash2-NPU2 | Borrador sobre Qwen3.5-4B | Hasta ~16k con ganancia | 1,37x medio; 2,53x en matematicas | Apache-2.0 | Hugging Face, solo runtime FLM |
| FastFlowLM/Qwen3.5-4B-NPU2 (`qwen3.5:4b`) | 4B | No disponible | 20,1 tokens/s de referencia | Apache-2.0 | Hugging Face, runtime FLM |
| vllm/Qwen3.5-4B-DFlash2 | Borrador DFlash 2 | No disponible | Origen de los pesos (BF16 safetensors) | Apache-2.0 | Hugging Face |

No se dispone de datos de otros borradores de decodificacion especulativa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el paquete `qwen3.5:4b` no hace nada; `flm pull qwen3.5-dflash2:4b` descarga ambos.
- Los pesos en formato `q4nx` no son cargables por otros runtimes; dependencia total del ecosistema FastFlowLM.
- El speedup depende de la previsibilidad del texto: en escritura creativa y CJK el borrador acierta rara vez y el rendimiento cae ligeramente por debajo del modelo base (0,97x y 0,98x).
- En contexto largo el speedup se reduce y desaparece por encima de ~16k tokens.
- Casi-empates: la verificacion de 8 posiciones en una pasada redondea de forma distinta a la decodificacion token a token; la salida greedy es identica hasta que los dos tokens mas probables estan a pocos pasos de redondeo bf16, momento en que los textos pueden divergir por caminos igualmente probables (87 de 104 respuestas difieren en algun punto; divergencia KL top-100 media de 0,0016). El primer token se calcula de forma distinta (prefill conjunto de los ultimos 4 tokens del prompt), con divergencia KL top-20 media de 0,013 frente a `qwen3.5:4b`, mientras ambos estan a ~0,065 del modelo BF16.
- Con `FLM_DISABLE_SPECULATION=1` la salida es bit a bit la de `qwen3.5:4b`.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; heredados del modelo base Qwen3.5-4B.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia del runtime FLM y del formato `q4nx` condiciona el despliegue en produccion.
- El modo de energia Performance requiere root en Linux; en modo por defecto el rendimiento es menor.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Qwen3.5-4B-DFlash2-NPU2
- Modelo base (principal): https://huggingface.co/FastFlowLM/Qwen3.5-4B-NPU2
- Origen de los pesos (BF16): https://huggingface.co/vllm/Qwen3.5-4B-DFlash2
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
