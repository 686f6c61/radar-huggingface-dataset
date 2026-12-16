# Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac

## Resumen

Qwen4-35B-A3B-Trellis-2.5bit-Mac es una cuantizacion de 2,5 bits del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario Micrinf y disenada especificamente para ejecutarse en Apple Silicon mediante el runtime Micrinf con backend Metal. El modelo mantiene la arquitectura original de 35B parametros totales con 3B activos, pero comprime los pesos del cuerpo a 12,6 GB (37,8 GB en disco incluyendo cabezales y tablas auxiliares), lo que permite ejecutarlo en Macs con 32 GB de memoria unificada.

La relevancia de esta ficha radica en que Micrinf publica una evaluacion propia (KLD-11) frente a cuantizaciones GGUF de Unsloth e ISTA-DASLab, mostrando que su esquema Trellis de 2,5 bits obtiene un KLD de 0,1991 y una coincidencia top-1 del 85,1% frente a BF16, superando a cuantizaciones GGUF de tamano similar como UD-IQ2_XXS (KLD 0,2834, 81,8%). Incluye ademas un modelo borrador DFlash 2 para decodificacion especulativa con verificacion en arbol, y cabezales de salida diferenciados (`korean` y `global`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 35B (heredados del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (heredados del modelo base) |
| Longitud de contexto | 64K (usado en evaluacion de 2.5bit y 3.8bit); 36K en evaluacion de 5.2bit |
| Tipos de cuantizacion | Trellis 2,5 bits (esta edicion); la serie Micrinf incluye tambien 3,8 bits, 5,2 bits y all-INT8 experts |
| Idiomas soportados | Coreano (ko) e ingles (en); el cabezal `korean` esta optimizado para coreano, ingles y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `trellis`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos de 35B parametros totales y 3B activos por token. Sobre ese modelo base, Micrinf aplica una cuantizacion propietaria denominada Trellis en formato de 2,5 bits, con pesos organizados de forma jerarquica ("tiered Trellis weights") que el motor Metal del runtime Micrinf consume directamente.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la documentacion proporcionada. Como innovaciones tecnicas destacables, la edicion incluye un modelo borrador DFlash 2 de Inco AI (distribuido sin modificar) para decodificacion especulativa con verificacion en arbol, siguiendo los trabajos publicados de SpecInfer, EAGLE-2 y DDTree. El runtime Micrinf expone ademas dos cabezales de salida: `korean` (vocabulario reducido a coreano, ingles y codigo) y `global` (vocabulario completo). La evaluacion KLD-11 compara la distribucion del siguiente token frente a vLLM BF16 usando los 63 tokens mas probables de la referencia y un bucket agregado para el resto.

## Capacidades

- Generacion de texto en coreano e ingles, con cabezal `korean` optimizado para codigo y ambos idiomas.
- Razonamiento y respuesta a preguntas de dominio general y coreano (evaluado en MMLU-Pro y KMMLU-Pro).
- Generacion de codigo, con velocidades de generacion superiores en codigo que en texto natural segun las mediciones del autor.
- Decodificacion especulativa con DFlash 2 y verificacion en arbol, y modo MTP (multi-token prediction) alternativo.
- Modo de pensamiento ("thinking") configurable; las evaluaciones publicadas se realizaron con thinking desactivado.
- API local compatible con OpenAI y Anthropic para conectar herramientas de programacion.
- Ejecucion local en Apple Silicon con backend Metal.

## Casos de uso

- Asistente de programacion local en Mac: el modelo se integra mediante la API local compatible con OpenAI y Anthropic del runtime Micrinf, permitiendo conectar editores y herramientas de codigo sin salida a la nube; la velocidad de generacion en codigo (92,5 tok/s en greedy con DFlash 2) lo hace adecuado para autocompletado interactivo.
- Chat en coreano e ingles en equipos de 32 GB: con un peso de cuerpo de 12,6 GB y 64K de contexto, cabe en MacBook Air M5 de 32 GB y permite conversaciones multi-turno largas sin depender de servidores externos.
- Evaluacion de cuantizaciones y reproducibilidad: investigadores pueden usar la tabla KLD-11 publicada y el runtime Micrinf para comparar el impacto de la cuantizacion Trellis frente a GGUF en tareas de siguiente token y en KMMLU-Pro/MMLU-Pro.
- Procesamiento de documentos largos en local: la ventana de 64K y un prefill medido de 1.003 tok/s con 20.480 tokens de entrada permiten resumir o analizar documentos extensos en un portatil Apple Silicon.
- Despliegue de agentes con tool calling en entornos sin GPU dedicada: el runtime expone API compatible con OpenAI/Anthropic, lo que facilita integrar el modelo en flujos de agentes que ya hablan esos protocolos.
- Prototipado de decodificacion especulativa: el modelo incluye el borrador DFlash 2 y soporte MTP, util para experimentar con verificacion en arbol (SpecInfer, EAGLE-2, DDTree) en hardware Apple.

## Benchmarks y rendimiento

Calidad de cuantizacion (KLD-11, vocabulario completo, referencia vLLM BF16):

| Modelo | Pesos del cuerpo | KLD-11 `global` (menor mejor) | Coincidencia top-1 (mayor mejor) |
|---|---:|---:|---:|
| Unsloth UD-IQ1_S | 9,8 GB | 0,4079 | 77,8% |
| Unsloth UD-IQ1_M | 10,8 GB | 0,3543 | 79,8% |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2834 | 81,8% |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1991 | 85,1% |
| ISTA GSQ-RCO IQ2_S | 12,90 GB | 0,2837 | 81,5% |
| Unsloth UD-IQ2_XS | 13,0 GB | 0,2410 | 83,4% |
| ISTA GSQ-RCO IQ3_XXS | 15,05 GB | 0,1883 | 85,6% |
| Unsloth UD-Q2_K_XL | 16,2 GB | 0,1474 | 87,0% |
| Micrinf 3.8bit-Mac | 20,2 GB | 0,0915 | 90,8% |
| Unsloth UD-IQ4_XS | 20,5 GB | 0,0978 | 89,9% |
| Micrinf 5.2bit-Mac | 25,8 GB | 0,0653 | 92,5% |
| Unsloth UD-Q5_K_S | 25,9 GB | 0,0742 | 91,6% |
| Micrinf all-INT8 experts (referencia) | 36,4 GB | 0,0587 | 92,7% |

Precision en tareas (500 preguntas por benchmark, modo `korean`, thinking desactivado):

| Modelo | KMMLU-Pro | MMLU-Pro |
|---|---:|---:|
| vLLM BF16 | 339/500 (67,8%) | 406/500 (81,2%) |
| Micrinf 2.5bit-Mac | 324/500 (64,8%) | 407/500 (81,4%) |
| Micrinf 3.8bit-Mac | 329/500 (65,8%) | 409/500 (81,8%) |
| Micrinf 5.2bit-Mac | 343/500 (68,6%) | 405/500 (81,0%) |

Velocidad en MacBook Air M5 de 32 GB, una peticion, thinking desactivado, 512 tokens generados:

| Modo de generacion (tok/s) | Ingles | Coreano | Codigo |
|---|---:|---:|---:|
| DFlash 2 greedy | 69,4 | 65,8 | 92,5 |
| DFlash 2 sampling | 64,5 | 55,9 | 77,2 |
| MTP | 66,4 | 64,5 | 68,5 |

Prefill medido: 1.110 tok/s con 2.048 tokens de entrada y 1.003 tok/s con 20.480 tokens. Muestreo con temperature 0,7, top-p 0,8 y top-k 20. En la evaluacion de 2.5bit-Mac, tres respuestas alcanzaron el limite de generacion.

## Requisitos de hardware

- VRAM/memoria unificada: el cuerpo de pesos ocupa 12,6 GB; el repositorio completo mide 37,8 GB en disco (incluye tablas n-gram y el borrador DFlash 2). El autor lo ejecuta en un MacBook Air M5 de 32 GB.
- GPU recomendadas: Apple Silicon con Metal (serie M, probado en M5). No hay datos publicados para GPU NVIDIA, AMD o CUDA.
- Cabe en GPU de consumo: si, en Macs Apple Silicon con al menos 32 GB de memoria unificada segun la configuracion de referencia del autor.
- Opciones de despliegue: runtime Micrinf (Mac Metal, con app de chat y API local compatible con OpenAI y Anthropic). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: generacion de 69,4 tok/s (ingles, greedy, DFlash 2), 65,8 tok/s (coreano) y 92,5 tok/s (codigo) en M5 de 32 GB; prefill de 1.110 y 1.003 tok/s con 2.048 y 20.480 tokens respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros / cuantizacion | Contexto | KLD-11 `global` | Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Micrinf 2.5bit-Mac | 35B MoE (3B activos), Trellis 2,5 bits | 64K | 0,1991 | 85,1% | Apache-2.0 | Hugging Face, runtime Micrinf |
| Unsloth UD-IQ2_XXS | 35B MoE, GGUF IQ2_XXS | no disponible | 0,2834 | 81,8% | Apache-2.0 (modelo base) | Hugging Face, llama.cpp |
| ISTA GSQ-RCO IQ2_S | 35B MoE, GGUF GSQ-RCO | no disponible | 0,2837 | 81,5% | Apache-2.0 (modelo base) | Hugging Face, llama.cpp |
| Micrinf 3.8bit-Mac | 35B MoE, Trellis 3,8 bits | 64K | 0,0915 | 90,8% | Apache-2.0 | Hugging Face, runtime Micrinf |

La comparativa se limita a cuantizaciones del mismo modelo base Qwen4-35B-A3B; no se han publicado datos de modelos de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para el runtime Micrinf con backend Metal en Apple Silicon; no se documenta compatibilidad con llama.cpp, vLLM u otros motores, lo que limita su portabilidad.
- El esquema Trellis 2,5 bits es propietario y la evaluacion KLD-11 la realiza el propio autor, por lo que los resultados no son independientes.
- La perdida de precision frente a BF16 es apreciable: KLD 0,1991 y coincidencia top-1 del 85,1%, con una caida de 3 puntos en KMMLU-Pro (64,8% frente a 67,8% en BF16).
- El cabezal `korean` esta optimizado para coreano, ingles y codigo; para otros idiomas debe usarse el cabezal `global`, y no hay evaluacion multilingue publicada fuera de esos dos idiomas.
- Las evaluaciones se realizaron con thinking desactivado, modo `korean`, muestreo por defecto y sin semilla fija; los resultados no son directamente reproducibles.
- Tres respuestas de 2.5bit-Mac alcanzaron el limite de generacion durante la evaluacion, lo que indica riesgo de truncamiento en tareas largas.
- El modelo base Qwen4-35B-A3B no incluye informacion sobre sesgos, datos de entrenamiento ni riesgos de alucinacion en la documentacion disponible; deben asumirse los riesgos habituales de los modelos de lenguaje.
- La licencia Apache-2.0 permite uso comercial, pero el borrador DFlash 2 se distribuye sin modificar desde Inco AI y debe verificarse su licencia y atribucion en despliegues derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac
- Repositorio del runtime Micrinf: https://github.com/Micrinf/micrinf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GGUF de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF#available-files
- Modelo borrador DFlash 2 de Inco AI: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Edicion Micrinf 3.8bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Edicion Micrinf 5.2bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Mac
