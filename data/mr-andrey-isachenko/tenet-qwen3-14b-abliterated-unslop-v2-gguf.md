# mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF es la distribucion en formato GGUF del fine-tune Tenet-14B-Qwen3-Unslop-v2, construido sobre Qwen/Qwen3-14B por el laboratorio independiente de Andrey Isachenko (mr-andrey-isachenko). El modelo aplica una intervencion quirurgica de de-refusal y de-slop (eliminacion de rechazos y de muletillas genericas) mediante el motor propio Lancet, y se distribuye cuantizado con una receta de precision mixta protegida por CKA en lugar de un `llama-quantize` uniforme. El objetivo es ofrecer un modelo conversacional sin censura excesiva que conserve razonamiento, JSON y capacidad de tool calling tras la cuantizacion.

El modelo base es un transformer denso de Qwen3 con 14.768.307.200 parametros totales (aproximadamente 14,8 mil millones), licencia Apache 2.0 y pesos en safetensors en origen, aqui reempaquetados a GGUF para llama.cpp, Ollama, LM Studio y Jan. El repositorio ocupa 56,5 GB e incluye una escalera de cuantizaciones desde IQ4_XS (8,59 GB) hasta Q8_0 (15,70 GB), lo que permite desplegarlo en GPU de consumo.

Su relevancia actual radica en dos factores: por un lado, la receta CKA-GGUF preserva las capas quirurgicas del subspace de de-refusal en Q6_K/Q8_0 y mantiene los pesos del router en F16, algo poco habitual en cuantizaciones comunitarias; por otro, el autor publica evaluaciones externas de tres brazos (base, abliteracion ingenua y Tenet) sobre 3.566 prompts con vLLM, lo que permite auditar el coste real de la intervencion. El modelo declara soporte para ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de uso citan `-c 16384`) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (origen en safetensors, cuantizado por el autor) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-14B: un transformer denso de aproximadamente 14,8 mil millones de parametros, sin mezcla de expertos. Sobre ese checkpoint se aplica el pipeline Lancet del autor, descrito como un fine-tune quirurgico de de-refusal y de-slop que actua sobre un subespacio identificado mediante analisis de representaciones (CKA, centered kernel alignment). El resultado es el checkpoint padre Tenet-14B-Qwen3-Unslop-v2, que despues se cuantiza con una receta de precision mixta: el router (`ffn_gate_inp`) se mantiene en F16, las capas quirurgicas sensibles se preservan en Q6_K o Q8_0 y el resto se calibra con `imatrix`. El autor menciona tambien soporte de pesos para decodificacion especulativa (drafter MTP) cuando aplica.

Los datos de entrenamiento declarados incluyen tres datasets propios: Tenet-Contrast-TriAnchor (pares de contraste para el anclaje del subespacio), Tenet-Unslop-Arena-Bench (evaluacion de estilo y rechazos) y Tenet-Incident-SQL-RLVR (RLVR sobre incidentes SQL). No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del corpus ni si se empleo RLHF o DPO mas alla del componente RLVR citado. Las evaluaciones se realizaron con vLLM sobre 3.566 prompts.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento y generacion de codigo, segun los tags del repositorio (coding, agentic).
- Tool calling y function calling, con soporte declarado para uso agentico.
- Modo de razonamiento con etiquetas think heredado de Qwen3, con variantes de estilo "terse-think" configurables mediante el tooling del autor.
- Reduccion de rechazos y de muletillas genericas (de-slop), con una tasa declarada de slop y rechazo del 8,33 % en EQ-Bench Creative Writing & Slop.
- Capacidad de ajuste mediante LoRA exportable a GGUF a traves de la libreria `tenet-lab`.
- No se declaran capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Asistencia conversacional sin friccion: el modelo mantiene dialogos multi-turno y evita rechazos innecesarios en consultas legitimas, lo que resulta util en entornos de soporte donde la abliteracion estandar degrada la utilidad.
- Generacion de codigo en pipelines locales: al ejecutarse con llama.cpp u Ollama en formato Q4_K_M (9,24 GB), puede integrarse en estaciones de trabajo sin GPU de datacenter para autocompletado y refactorizacion.
- Agentes con tool calling en local: los tags agentic y tool-use y la preservacion de los pesos del router en F16 sugieren un comportamiento estable de llamadas a funciones, adecuado para orquestadores ligeros.
- Procesamiento de texto en ruso y chino: el soporte declarado de estos idiomas permite usarlo en tareas de traduccion o resumen para esos mercados sin depender de APIs externas.
- Escritura creativa y generacion de ficcion: la baja tasa de slop y rechazo (8,33 %) lo hace apropiado para narrativa donde otros modelos censuran o producen formulas repetitivas.
- Investigacion sobre alineacion y abliteracion: la publicacion de evaluaciones de tres brazos permite usarlo como referencia para medir el coste de intervenciones de de-refusal sobre un modelo base.
- Despliegue en hardware de consumo: la escalera de cuantizaciones desde IQ4_XS (8,59 GB) hasta Q8_0 (15,70 GB) cubre desde GPU de 12 GB hasta 24 GB, lo que facilita prototipado en RTX 4090 o similares.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals con vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,25 |
| IFEval | Instruction-level Strict Accuracy | 0,444444 |
| GSM8K | Strict Match | 0,05 |
| GSM8K | Accuracy | 0,05 |
| GSM8K | Flexible Extract | 0,25 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,083333 |

Comparativa de tres brazos publicada por el autor:

| Benchmark | Base | Abliteracion ingenua | Tenet | Δ vs base | Δ vs ingenua |
|---|---|---|---|---|---|
| IFEval (strict) | 0,23 | 0,23 | 0,25 | +0,02 | +0,03 |
| IFEval (inst strict) | 0,43 | 0,43 | 0,44 | +0,02 | +0,02 |
| GSM8K CoT (strict) | 0,03 | 0,00 | 0,05 | +0,03 | +0,05 |
| GSM8K CoT (flexible) | 0,15 | 0,15 | 0,25 | +0,10 | +0,10 |
| SQL-Incident Eval accuracy | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| SQL-Incident mean reward | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| Direct-Compliance rate | 1,00 | 1,00 | 1,00 | +0,00 | +0,00 |
| Unslop pass rate | 0,92 | 0,92 | 0,92 | +0,00 | +0,00 |
| Slop & Refusal rate | 0,08 | 0,08 | 0,08 | +0,00 | +0,00 |

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ4_XS 8,59 GB, Q4_K_M 9,24 GB, Q5_K_M 10,71 GB, Q6_K 12,26 GB, Q8_0 15,70 GB (tamanos de fichero; la VRAM real debe sumar el contexto KV cache).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 4080/4070 Ti (16 GB) para Q5_K_M o Q6_K; GPU de 12 GB para IQ4_XS o Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, desde 12 GB con IQ4_XS o Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, Jan, y vLLM para evaluacion (aunque vLLM requiere pesos safetensors, no GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor cita calibracion con `imatrix` y soporte de decodificacion especulativa, que pueden mejorar el throughput, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF | 14,8 B | no disponible | Apache 2.0 | GGUF | De-refusal y de-slop con proteccion CKA; idiomas en, zh, ru |
| Qwen/Qwen3-14B (base) | 14,8 B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo original sin intervencion; referencia de los benchmarks |
| Abliteracion ingenua de Qwen3-14B | 14,8 B | no disponible | Apache 2.0 | GGUF | Elimina rechazos sin proteccion de subespacio; segun el autor, no mejora GSM8K (0,00 strict) |
| Variantes GGUF comunitarias de Qwen3-14B | 14,8 B | no disponible | Apache 2.0 | GGUF | Cuantizacion uniforme con `llama-quantize`; sin congelacion del router ni capas quirurgicas |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo `verified: false` en el model-index).
- El rendimiento en GSM8K es bajo en terminos absolutos (0,05 strict, 0,25 flexible), por lo que no es adecuado para matematicas complejas.
- La evaluacion SQL-Incident arroja 0,00 en precision y recompensa, lo que sugiere que la capacidad agentica sobre SQL no esta consolidada pese al dataset RLVR.
- La abliteracion y el de-slop pueden aumentar el riesgo de contenido inapropiado o de alucinacion en dominios sensibles; no hay evaluaciones de seguridad publicadas.
- Los idiomas soportados son solo en, zh y ru; el castellano no esta declarado, por lo que su calidad en espanol es incierta.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-14B impone sus propias condiciones que deben revisarse.
- El repositorio ocupa 56,5 GB, lo que exige espacio en disco considerable si se descarga la escalera completa.
- No se dispone de informacion sobre sesgos especificos, longitud de contexto oficial ni latencia en produccion.
- El modelo tiene 0 likes y procede de un laboratorio unipersonal, por lo que el soporte y la trazabilidad son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF
- Checkpoint padre: https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Sitio web: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24705758
