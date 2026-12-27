# FP8Enjoyer/Agent-Venus-35B-A3B-Basalt

## Resumen

Agent Venus 35B A3B for Basalt es un paquete AutoContained para el runtime Basalt de Agent Venus, un ajuste fino orientado al uso de herramientas (tool calling) sobre Qwen4-35B-A3B, desarrollado por el equipo Venus de inclusionAI. Esta release comunitaria la publica el usuario FP8Enjoyer en Hugging Face y no entrena modelos: se limita a convertir, verificar y evaluar localmente dos variantes cuantizadas a partir del GGUF Sakura Q4_K_M de terceros.

El modelo es un MoE de 35B parametros totales y 3B activos, con ventana de contexto nativa de 262 144 tokens y soporte de entrada imagen-texto. La relevancia de este empaquetado reside en que integra en un unico archivo `.basalt` el tokenizador, el codificador de vision y un drafter DFlash 2 para decodificacion especulativa, ademas de permitir KV cache en NVFP4 independiente de los pesos.

La release se apoya en Apache-2.0 y se distribuye con dos variantes: NVFP4 (32,02 GiB), que recuantiza los expertos enrutados a NVFP4 para mayor rendimiento, y Q4_K_M nativa (33,81 GiB), que conserva los 912 tensores originales y los bloques nativos Q4_K y Q6_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre Qwen4, con codificador de vision (image-text-to-text) |
| Parametros totales | 35B (denominacion 35B en el identificador; no se detalla el recuento exacto) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | 262 144 tokens en configuracion de servidor (benchmarks hasta 262 144 totales) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados) y Q4_K_M nativa (bloques Q4_K / Q6_K); KV cache seleccionable en NVFP4 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (Basalt runtime); origen previo GGUF Sakura Q4_K_M |

Notas adicionales: tamano del repo 70,7 GB (incluye ambas variantes); variante NVFP4 32,02 GiB; variante Q4_K_M 33,81 GiB; libreria `basalt`; pipeline `text-generation`; 45 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con capas Mixture of Experts en los componentes enrutados: 35B parametros totales con 3B activos por token. Es un ajuste fino de inclusionAI sobre Qwen4-35B-A3B especializado en agentes y en invocacion de herramientas. La release incorpora ademas un codificador de vision (entrada imagen-texto) y un drafter DFlash 2 para decodificacion especulativa, ambos empaquetados dentro del archivo `.basalt`.

El entrenamiento no lo realizan los autores de esta ficha: el ajuste fino original corresponde al equipo Venus y al proyecto inclusionAI; la cuantizacion a Q4_K_M procede de un release comunitario (Sakura GGUF de webmp3); y esta release comunitaria solo documenta conversion, verificacion y evaluacion local. No se han facilitado datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. Se afirma que la variante Q4_K_M conserva los 912 tensores del GGUF fuente y los bloques cuantizados nativos.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento avanzado, configurable mediante el parametro `reasoning_effort` (por ejemplo `xhigh`), con etiquetas think.
- Invocacion de herramientas y function calling, orientado a entornos de agentes.
- Razonamiento multi-paso y uso de herramientas encadenadas (confirmado por los benchmarks BFCL y AutomationBench).
- Entrada multimodal imagen-texto: el paquete incluye el codificador de vision; el modo de vision es dinamico (`--vision dynamic`).
- Decodificacion especulativa mediante el drafter DFlash 2, integrado en el archivo `.basalt`.
- Contexto largo extensible hasta 262 144 tokens con KV cache configurable en precision NVFP4.
- Servidor inferencia compatible con la API OpenAI (`/v1/chat/completions`).

## Casos de uso

- Agente de atencion al cliente: gestion de conversaciones multi-turno con contexto de hasta 262 144 tokens permite arrastrar historial extenso sin truncar; el soporte de function calling permite consultar sistemas internos (pedidos, cuentas, devoluciones) mediante herramientas.
- Automatizacion de flujos de negocio (workflows): el modelo se ha evaluado especificamente en AutomationBench, lo que indica un diseno para orquestar tareas multi-paso con estados intermedios y herramientas.
- Generacion y mantenimiento de codigo en entornos de agentes: el tool calling y el razonamiento multi-paso lo hacen apto para integrarse en pipelines de CI/CD donde el modelo invoca scripts, ejecuta tests o consulta documentacion.
- Extraccion y analisis de documentos con imagenes (facturas, formularios, capturas): el codificador de vision embebido y el contexto largo permiten procesar documentos mixtos texto/imagen sin preprocesado externo.
- Asistente de desarrollo local en portatil con GPU de gama alta: en una RTX 5070 Ti Laptop (12 GB) alcanza 130-133 tokens/s en NVFP4 con 64K tokens, suficiente para copiloto de codigo en local sin depender de la nube.
- Evaluacion de agentes con BFCL: el empaquetado permite comparar directamente la fidelidad de la cuantizacion NVFP4 frente a Q4_K_M en conversaciones de function calling dentro de un entorno reproducible.
- Despliegue con API compatible OpenAI: el servidor Basalt expone `http://127.0.0.1:8005/v1` con ID de modelo `agent-venus`, facilitando la integracion en aplicaciones existentes que ya usan la API de OpenAI.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card y fueron medidos localmente por el autor de la release en un portatil con GeForce RTX 5070 Ti Laptop GPU (12 GB VRAM), Intel Core Ultra 9 275HX, 32 GB de RAM y SSD, usando Basalt 0.7.3 con DFlash 2, vision dinamica, KV cache NVFP4 y un presupuesto de 9 GiB de expertos residentes. Los prompts de prueba son de texto.

### Velocidad de inferencia (prompts cortos; procesado / generacion en tokens/s)

| Tokens de entrada | Qwen4 NVFP4 | Venus NVFP4 | Venus Q4_K_M |
|---:|---:|---:|---:|
| 1 024 | 1 715 / 141,0 | 1 743,6 / 130,6 | 1 233 / 109,0 |
| 16 384 | 6 289 / 142,1 | 5 603,9 / 128,7 | 1 880,5 / 100,6 |

Nota: decodificacion greedy, razonamiento desactivado, 512 tokens generados, mediana de tres ejecuciones en caliente.

### Contexto largo (generacion en tokens/s)

| Tokens totales | Tokens de entrada | Qwen4 NVFP4 | Venus NVFP4 | Venus Q4_K_M |
|---:|---:|---:|---:|---:|
| 32 768 (ilustrativo) | 28 672 | 153,3 | 124,6 | 104,3 |
| 65 536 | 61 440 | 142,4 | 133,4 | 103,5 |
| 131 072 | 126 976 | 135,2 | 116,8 | 101,5 |
| 262 144 | 258 048 | 115,5 | 112,2 | 86,4 |

Nota: 4 096 tokens de salida incluidos en cada total; una ejecucion greedy por celda; razonamiento desactivado. La fila de 32K corresponde a un reintento con prompt distinto y se marca como ilustrativa.

### Evaluaciones de tareas

| Tarea | Venus NVFP4 | Venus Q4_K_M |
|---|---|---|
| BFCL (conversaciones pasadas) | - | +10 respecto a NVFP4 |
| AutomationBench (workflows pasados) | +4 respecto a Q4_K_M | - |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM disponible: 12 GB en la GPU de pruebas (RTX 5070 Ti Laptop), con parte de la ejecucion y de los expertos en RAM y disco. El presupuesto de expertos residentes se configura por parametro (`--resident-budget-gib 9`).
- RAM recomendada: 32 GB de sistema en la configuracion probada.
- GPU: NVIDIA Blackwell con drivers actuales, CUDA 13 y cuBLAS en `PATH`, segun los requisitos de plataforma documentados para Basalt. Las GPU Blackwell de portatil con 12 GB son el escenario verificado; GPU de escritorio Blackwell y A100/H100 se presuponen compatibles por la plataforma CUDA, pero no se han probado en la informacion disponible.
- Cabe en GPU consumer Blackwell de 12 GB (RTX 5070 Ti Laptop); no se documenta su ejecucion en GPU consumer de arquitectura anterior (RTX 4090/A100/H100) en los datos proporcionados.
- Almacenamiento: SSD recomendado, ya que Basalt lee la tabla de n-gramas directamente y puede paginar expertos a disco.
- Software: Python 3.12 o superior, Basalt 0.7.3 (Windows x64 en la configuracion de pruebas).
- Despliegue: servidor Basalt compatible con la API OpenAI. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI con los archivos `.basalt`.
- Rendimiento: 133,4 tokens/s (NVFP4, 64K, contexto largo) y 103,5 tokens/s (Q4_K_M, 64K); 141-143 tokens/s en prompts cortos de 1K (NVFP4 frente a Qwen4 NVFP4). Latencia de primer token y prefill completos se remiten a los ficheros CSV de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (64K, generacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent Venus 35B A3B NVFP4 | 35B totales / 3B activos | 262 144 | 133,4 tok/s | Apache-2.0 | Repo Hugging Face, descargas bajas (45) |
| Agent Venus 35B A3B Q4_K_M | 35B / 3B activos | 262 144 | 103,5 tok/s | Apache-2.0 | Repo Hugging Face |
| Qwen4-35B-A3B Basalt (referencia) | 35B / 3B activos | 262 144 | 142,4 tok/s | Apache-2.0 (base) | Repo Hugging Face (jesdga/Qwen4-35B-A3B-Basalt) |
| inclusionAI/Agent-Venus-35BA3B | 35B / 3B activos | no disponible en la informacion | no disponible | Apache-2.0 | Repo Hugging Face |

La comparacion principal es con la referencia Qwen4 NVFP4 del mismo autor y con el modelo base sin empaquetar. En tareas de function calling (BFCL), la variante Q4_K_M supera a NVFP4 en 10 conversaciones; en workflows (AutomationBench), NVFP4 supera a Q4_K_M en 4.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; como modelo entrenado con datos web de en y zh, es probable que herede sesgos, pero no hay evidencia publicada.
- Riesgo de alucinacion: no se han medido tasas de alucinacion; la naturaleza de agente con tool calling puede amplificar errores si las herramientas no validan las salidas.
- Cobertura idiomatica limitada: solo en y zh; el rendimiento en castellano no esta evaluado ni documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar la licencia de la cadena original (Qwen4 y Agent Venus) y de la cuantizacion intermedia (Sakura GGUF de webmp3).
- Requisitos de plataforma: el empaquetado se ha probado solo en Windows x64 con Basalt 0.7.3, CUDA 13 y GPU Blackwell; el soporte en otros entornos (Linux, GPU anteriores) no esta documentado.
- Rendimiento dependiente del disco y de la RAM: al paginar expertos y leer la tabla de n-gramas en SSD, la latencia puede degradarse con almacenamiento lento.
- Un prompt de 32K en NVFP4 termino prematuramente en una de las ejecuciones; el autor marca esa fila como ilustrativa.
- Los benchmarks provienen de una unica maquina portatil y de una o tres ejecuciones por celda, sin repeticiones extensas; los numeros no deben extrapolarse a otros sistemas.
- La release lleva muy pocas descargas (45) y un like: validacion comunitaria escasa en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FP8Enjoyer/Agent-Venus-35B-A3B-Basalt
- Modelo base (Agent Venus): https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF fuente (Sakura Q4_K_M): https://huggingface.co/webmp3/Sakura-Agent-Venus-35BA3B-GGUF
- Referencia Qwen4 NVFP4 en Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Runtime Basalt (repositorio): https://github.com/jesdga95/basalt
- Estado del runtime Basalt (repositorio de soluciones): https://github.com/jesdga95/basalt-troubleshooting
- Release Basalt 0.7.3: https://github.com/jesdga95/basalt/releases/tag/v0.7.3
