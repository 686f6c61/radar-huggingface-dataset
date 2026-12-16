# Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac

## Resumen
Qwen4-35B-A3B-Trellis-3.8bit-Mac es una edicion cuantizada a 3,8 bits del modelo MoE Qwen4-35B-A3B de Qwen, publicada por Micrinf y optimizada para ejecucion local en Apple Silicon mediante el motor Metal del runtime Micrinf. El modelo base es un transformer de tipo mixture-of-experts con 35.000 millones de parametros totales y 3.000 millones activos por token, y esta distribucion en formato Trellis por capas.

La cuantizacion se evalua con KLD-11, una metrica propia de Micrinf sobre 382 documentos de 11 dominios y vocabulario completo: esta edicion obtiene KLD 0,0915 y un 90,8 % de acuerdo top-1 frente a la referencia BF16 en vLLM, superando a Unsloth UD-IQ4_XS (0,0978 y 89,9 %) con un tamano similar de pesos base (20,2 GB frente a 20,5 GB). El repositorio ocupa 86,6 GB e incluye el modelo de borrador DFlash 2 para decodificacion especulativa con verificacion en arbol.

Su relevancia radica en que permite ejecutar un MoE de 35B en equipos Apple Silicon de 32 GB con velocidades de generacion de 64-75 tok/s y prefill superior a 1.000 tok/s, manteniendo una fidelidad al BF16 cercana a la de cuantizaciones de 4 bits en formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 64K en las evaluaciones de 2.5bit y 3.8bit; 36K en la evaluacion de 5.2bit |
| Tipos de cuantizacion | Trellis 3.8 bits (edicion evaluada); la familia Micrinf ofrece 2.5bit, 3.8bit, 5.2bit y all-INT8 como referencia |
| Idiomas soportados | Coreano (ko) e ingles (en), con soporte de codigo; cabezal de salida `korean` para coreano, ingles y codigo, y `global` para vocabulario completo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con cuantizacion Trellis; libreria `trellis` |

## Arquitectura y entrenamiento
El modelo es una cuantizacion del Qwen4-35B-A3B original, un transformer MoE con 35B parametros totales y 3B activos. Micrinf aplica una cuantizacion Trellis por capas (tiered Trellis weights) que el motor Metal del runtime Micrinf ejecuta de forma nativa en Apple Silicon. El paquete incluye ademas un modelo de borrador DFlash 2 (Apache-2.0, distribuido sin modificar) para decodificacion especulativa mediante verificacion en arbol, siguiendo los trabajos publicados de SpecInfer, EAGLE-2 y DDTree. Tambien se menciona soporte de MTP (multi-token prediction).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; esa informacion no aparece en la model card. La innovacion principal de esta edicion es la propia cuantizacion Trellis y su integracion con el motor Metal, junto con la evaluacion KLD-11 disenada por Micrinf para medir la fidelidad de la cuantizacion frente a BF16 usando los 63 tokens mas probables y un bucket para el resto de la probabilidad.

## Capacidades
- Generacion de texto en coreano e ingles, con soporte adicional de codigo mediante el cabezal `korean`.
- Razonamiento y respuesta a preguntas de conocimiento general y dominio (evaluado en MMLU-Pro y KMMLU-Pro).
- Generacion y asistencia de codigo, con velocidades especificas medidas para la tarea de codigo (hasta 74,7 tok/s en modo greedy).
- Decodificacion especulativa con DFlash 2 y verificacion en arbol, y modo MTP alternativo.
- API local compatible con OpenAI y Anthropic para conectar herramientas de programacion.
- Aplicacion de chat para Mac y ejecucion local mediante el runtime Micrinf.
- Modo de razonamiento con etiquetas think, desactivable (las evaluaciones se realizaron con thinking off).
- Seleccion de cabezal de salida: `korean` (coreano, ingles y codigo) o `global` (vocabulario completo).
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso
- Asistente de programacion local en Mac: el modelo se integra con herramientas de codigo mediante la API local compatible con OpenAI y Anthropic, y su velocidad en tareas de codigo (74,7 tok/s en greedy con DFlash 2) lo hace adecuado para autocompletado y generacion de codigo en un portatil Apple Silicon de 32 GB.
- Chat multilingue coreano-ingles en local: el cabezal `korean` cubre coreano, ingles y codigo, y las evaluaciones KMMLU-Pro (65,8 % en 3.8bit) muestran un rendimiento cercano al BF16 (67,8 %) en conocimiento coreano, lo que permite desplegar un asistente privado sin conexion.
- Razonamiento de dominio con contexto largo: con 64K de contexto en las evaluaciones de esta edicion, el modelo puede procesar documentos extensos y mantener conversaciones multi-turno con historial amplio en tareas de analisis.
- Evaluacion de calidad de cuantizacion en pipelines de investigacion: la metrica KLD-11 y los datos de acuerdo top-1 permiten comparar ediciones de cuantizacion y elegir el equilibrio tamano-fidelidad adecuado para cada despliegue.
- Servidor de inferencia local para equipos de desarrollo: el runtime Micrinf expone una API compatible con OpenAI y Anthropic, de modo que herramientas existentes pueden apuntar a un endpoint local sin cambios de codigo.
- Prototipado de agentes con decodificacion especulativa: el modelo de borrador DFlash 2 incluido y la verificacion en arbol permiten acelerar la generacion en escenarios de multiples pasos donde la latencia por token es critica.
- Despliegue en portatiles con memoria limitada: la edicion 3.8bit usa 20,2 GB de pesos base (sin tabla n-gram ni MTP), lo que permite ejecutarla en un MacBook Air de 32 GB junto con el resto del sistema.

## Benchmarks y rendimiento

Calidad de cuantizacion (KLD-11, vocabulario completo, referencia vLLM BF16):

| Modelo | Pesos base | KLD-11 `global` (menor es mejor) | Acuerdo top-1 (mayor es mejor) |
|---|---:|---:|---:|
| Unsloth UD-IQ1_S | 9,8 GB | 0,4079 | 77,8 % |
| Unsloth UD-IQ1_M | 10,8 GB | 0,3543 | 79,8 % |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2834 | 81,8 % |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1991 | 85,1 % |
| ISTA GSQ-RCO IQ2_S | 12,90 GB | 0,2837 | 81,5 % |
| Unsloth UD-IQ2_XS | 13,0 GB | 0,2410 | 83,4 % |
| ISTA GSQ-RCO IQ3_XXS | 15,05 GB | 0,1883 | 85,6 % |
| Unsloth UD-Q2_K_XL | 16,2 GB | 0,1474 | 87,0 % |
| **Micrinf 3.8bit-Mac** | **20,2 GB** | **0,0915** | **90,8 %** |
| Unsloth UD-IQ4_XS | 20,5 GB | 0,0978 | 89,9 % |
| Micrinf 5.2bit-Mac | 25,8 GB | 0,0653 | 92,5 % |
| Unsloth UD-Q5_K_S | 25,9 GB | 0,0742 | 91,6 % |
| Micrinf all-INT8 experts (referencia) | 36,4 GB | 0,0587 | 92,7 % |

Precision en tareas (500 preguntas por benchmark, Micrinf v0.3.1, modo `korean`, thinking off):

| Modelo | KMMLU-Pro | MMLU-Pro |
|---|---:|---:|
| vLLM BF16 | 339/500 (67,8 %) | 406/500 (81,2 %) |
| 2.5bit-Mac | 324/500 (64,8 %) | 407/500 (81,4 %) |
| **3.8bit-Mac** | **329/500 (65,8 %)** | **409/500 (81,8 %)** |
| 5.2bit-Mac | 343/500 (68,6 %) | 405/500 (81,0 %) |

Velocidad (32 GB M5 MacBook Air, una peticion, thinking off, 512 tokens generados, v0.3.0):

| Metodo | Ingles (tok/s) | Coreano (tok/s) | Codigo (tok/s) |
|---|---:|---:|---:|
| DFlash 2 greedy | 67,6 | 64,3 | 74,7 |
| DFlash 2 sampling | 61,7 | 64,4 | 70,2 |
| MTP | 56,0 | 54,7 | 56,4 |

Prefill medido: 1.127 tok/s con 2.048 tokens de entrada y 1.071 tok/s con 20.480 tokens. El muestreo uso temperature 0,7, top-p 0,8 y top-k 20.

## Requisitos de hardware
- VRAM/memoria unificada: los pesos base de esta edicion ocupan 20,2 GB (sin tabla n-gram ni MTP); el repositorio completo ocupa 86,6 GB en disco, que incluye el modelo de borrador DFlash 2 y otros artefactos.
- Hardware objetivo: Apple Silicon con Metal; las mediciones de velocidad se realizaron en un MacBook Air M5 con 32 GB de memoria unificada.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 32 GB o superiores; no se documentan requisitos para GPU NVIDIA o AMD.
- Opciones de despliegue: runtime Micrinf (motor Metal para Mac, aplicacion de chat y API local compatible con OpenAI y Anthropic); la libreria de pesos es `trellis`. No se menciona soporte de vLLM, llama.cpp, Ollama o TGI para esta edicion.
- Latencia y throughput: generacion de 64-75 tok/s con DFlash 2 greedy y 55-56 tok/s con MTP; prefill de 1.127 tok/s (2K de entrada) y 1.071 tok/s (20K de entrada) en el M5 de 32 GB.
- Contexto en produccion: las evaluaciones de 3.8bit usaron 64K de contexto; la edicion 5.2bit uso un contexto de evaluacion de 36K con buffer de prefill de 256 filas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD-11 | Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Micrinf 3.8bit-Mac | 35B totales / 3B activos | 64K (evaluacion) | 0,0915 | 90,8 % | Apache-2.0 | Hugging Face, runtime Micrinf |
| Unsloth UD-IQ4_XS | 35B / 3B | no disponible | 0,0978 | 89,9 % | Apache-2.0 (heredada del base) | Hugging Face, GGUF |
| ISTA GSQ-RCO IQ3_XXS | 35B / 3B | no disponible | 0,1883 | 85,6 % | Apache-2.0 (heredada del base) | Hugging Face, GGUF |
| Micrinf 2.5bit-Mac | 35B / 3B | 64K (evaluacion) | 0,1991 | 85,1 % | Apache-2.0 | Hugging Face, runtime Micrinf |

La edicion 3.8bit-Mac mejora en KLD y acuerdo top-1 a Unsloth UD-IQ4_XS con un tamano de pesos base ligeramente menor (20,2 GB frente a 20,5 GB), y supera ampliamente a ISTA GSQ-RCO IQ3_XXS (15,05 GB) a costa de unos 5 GB mas de pesos. Frente a la edicion 2.5bit de la misma familia, gana 7,6 GB de pesos a cambio de reducir el KLD a menos de la mitad.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la model card; al ser una cuantizacion del Qwen4-35B-A3B base, hereda los sesgos del modelo original, no evaluados aqui.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion para esta edicion.
- Limitaciones de idioma: el soporte declarado se limita a coreano e ingles (mas codigo); el cabezal `korean` restringe el vocabulario de salida a esos dominios, y para otros idiomas debe usarse el cabezal `global`.
- Restricciones de licencia: Apache-2.0 permite uso comercial; el modelo de borrador DFlash 2 se distribuye sin modificar y tambien es Apache-2.0.
- Dependencia de plataforma: el motor Metal y la libreria `trellis` estan orientados a Apple Silicon; no hay evidencia de soporte en GPU NVIDIA, AMD o CPU generica.
- Caveats de evaluacion: los resultados de KMMLU-Pro y MMLU-Pro se obtuvieron con thinking off, muestreo por defecto de la aplicacion y sin semilla fija, por lo que no son estrictamente reproducibles; en 2.5bit-Mac tres respuestas alcanzaron el limite de generacion.
- La edicion 5.2bit se evaluo con contexto reducido (36K) y buffer de prefill de 256 filas, por lo que sus cifras no son directamente comparables con las de 3.8bit a 64K.
- Los pesos base de Micrinf excluyen la tabla n-gram y el MTP; el tamano real en disco del repositorio (86,6 GB) es mucho mayor que los 20,2 GB de pesos base.
- No se documentan capacidades de tool calling, vision ni audio, por lo que no deben asumirse en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Repositorio del runtime Micrinf: https://github.com/Micrinf/micrinf
- Edicion 2.5bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac
- Edicion 5.2bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Mac
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo de borrador DFlash 2 de Inco AI: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
