# kingjones777/Apodex-1.1-mini-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Apodex-1.1-mini-ROCmFP4-STRIX_LEAN-GGUF es una cuantización en formato GGUF del modelo apodex/Apodex-1.1-mini, publicada por el usuario kingjones777. El modelo base es un MoE híbrido derivado de Qwen3.5, con 40 capas que combinan atención lineal con atención completa cada cuarta capa, 256 expertos enrutados (8 activos por token) más un experto compartido, y una ventana de contexto nativa de 262.144 tokens. Los pesos completos declarados en el Hub suman 34.660.610.688 parámetros.

La cuantización está diseñada específicamente para acelerar la inferencia en GPUs AMD integradas en el Ryzen AI Max+ 395 (Strix Halo, arquitectura gfx1151) mediante el formato ROCmFP4 del proyecto ROCmFPX. El archivo ocupa 18,74 GB (17,46 GiB) con una media de 4,32 bits por peso y está pensado para ejecutarse con el motor Super Roc y, opcionalmente, a través de Lemonade.

La relevancia de esta publicación reside en que permite ejecutar un modelo MoE de más de 34.000 millones de parámetros con un contexto de 131.072 tokens en una máquina con 128 GB de memoria unificada, alcanzando 1.786,7 tok/s en procesamiento de prompt y 73,7 tok/s en generación según las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (MoE híbrido: atención lineal + atención completa cada cuarta capa, 40 capas) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | 8 expertos enrutados por token de 256 + experto compartido |
| Longitud de contexto | 262.144 nativa; 131.072 cargados en las pruebas del autor |
| Tipos de cuantizacion | Q4_0_ROCMFP4_FAST (x380), Q4_0_ROCMFP4 (x50), F32 (x301), Q6_K (x1, head), Q5_K (x1, embedding); ftype 106 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (733 tensores, 18.744.343.808 bytes, 17,46 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE híbrido de tipo qwen3_5_moe: 40 capas que alternan atención lineal con atención completa cada cuatro capas, y una capa MoE con 256 expertos enrutados de los que se activan 8 por token, más un experto compartido. El checkpoint es de tipo trunk-only: no incluye torre de visión (el repositorio original es multimodal, pero no se distribuye mmproj) ni cabeza MTP, ya que el conversor falló al fusionar los tensores de-fused mtp.layers.0.mlp.experts.* y se optó por convertir con --no-mtp. El modelo tiene tie_word_embeddings: false, por lo que output.weight es un tensor independiente.

La cuantización aplica el formato ROCmFP4 del proyecto ROCmFPX: 4,25 bits por peso con una escala por cada 32 pesos, o 4,5 bits con dos escalas por cada 32. Cuerpo principal (expertos, atención, capas recurrentes, expertos compartidos) en ROCmFP4 (17,88 GB); tabla de embeddings en Q5_K (0,35 GB); cabeza de salida protegida en Q6_K (0,42 GB); y routers y capas recurrentes en FP32 (89 MB). Esta es la variante LEAN, que recorta el embedding respecto a la variante COHERENT (Q6_K en embeddings). No se dispone de datos sobre el proceso de entrenamiento del modelo base: número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Modo de razonamiento opcional mediante etiquetas think, activable por petición con chat_template_kwargs.enable_thinking (desactivado por defecto en el comando de ejemplo).
- Soporte de tool calling / function calling: las pruebas del autor reportan 7/8 llamadas correctas en modo required y 7/8 en modo auto.
- Caché de prompt: en la segunda vuelta se reutilizaron 6.962 de 6.986 tokens de prompt.
- Capacidad de generación de código (evaluada con dos prompts de código, 74,0 tok/s de media).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin capacidades de visión: el archivo es text-only, sin torre multimodal ni mmproj.
- Sin decodificación especulativa MTP: el drafter está desactivado y el archivo no incluye cabeza MTP.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD: el modelo puede mantener conversaciones multi-turno con un contexto de 131.072 tokens cargado, aprovechando la caché de prompt (6.962/6.986 tokens reutilizados en la segunda vuelta) para evitar recalcular el historial.
- Generación de código en entorno de desarrollo local: con 74,0 tok/s de media en prompts de código, es viable como autocompletado y generación de fragmentos en un IDE sobre un Ryzen AI Max+ 395 sin depender de la nube.
- Automatización de agentes con llamadas a herramientas: el soporte de tool calling (7/8 aciertos en las pruebas del autor) permite integrarlo en flujos de agente con múltiples pasos y ejecución de funciones externas.
- Análisis de documentos extensos: la ventana de 262.144 tokens permite procesar contratos, informes o expedientes completos en una sola pasada, con procesamiento de prompt a 1.786,7–1.860,6 tok/s.
- Razonamiento asistido por lotes: el modo de razonamiento activable por petición permite alternar entre respuestas rápidas y respuestas con cadena de pensamiento según el tipo de consulta.
- Servidor de inferencia local multiusuario: desplegado con superroc serve en 127.0.0.1:8080 y modelo servido como apodex-1.1-mini-lean, puede atender una cola de peticiones secuenciales con penalización de presencia configurable a cero.
- Integración en flujos Lemonade: mediante lemonade pull y lemonade chat el modelo se incorpora a un entorno de chat local gestionado, útil para equipos que ya usan esa herramienta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas son las del autor sobre su propio hardware:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 10 s |
| Procesamiento de prompt, p1k | 1.786,7 tok/s |
| Procesamiento de prompt, p8k | 1.860,6 tok/s |
| Generación, p1k | 73,7 tok/s |
| Generación, p8k | 67,37 tok/s |
| Generación de código (media de 2 prompts) | 74,0 tok/s |
| Llamadas a herramientas (required / auto) | 7/8 / 7/8 |
| Caché de prompt, vuelta 2 | 6.962 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter | desactivado |

Medido en Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.0 (release candidate), una petición a la vez, el 23-11-2026.

## Requisitos de hardware

- VRAM/memoria unificada: el archivo pesa 18,74 GB (17,46 GiB) y en las pruebas se cargó con 131.072 tokens de contexto en una máquina de 128 GB de memoria unificada.
- GPU objetivo: Ryzen AI Max+ 395 / Strix Halo (gfx1151), la plataforma para la que está tuneado.
- Otras AMD (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 adicional (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante la build AMD Preview 1; sin velocidades publicadas para esos chips.
- Si el modelo no cabe entero en la GPU, algunas capas pueden quedarse en memoria de sistema a menor velocidad.
- Despliegue: Super Roc (motor principal), Lemonade (integración) y llama.cpp/ggml como base. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 10 s de carga; 1.786,7 tok/s en prompt p1k; 73,7 tok/s en generación p1k; 67,37 tok/s en generación p8k.
- No se especifican requisitos para GPUs NVIDIA ni se aportan datos sobre uso de VRAM discreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Apodex-1.1-mini-ROCmFP4-STRIX_LEAN | 34,66 B (MoE, 8 de 256 activos) | 262.144 | GGUF ROCmFP4/Q5_K/Q6_K, 18,74 GB | Apache 2.0 | Tuneado para Strix Halo/gfx1151; trunk-only sin visión ni MTP |
| apodex/Apodex-1.1-mini (base) | 34,66 B | 262.144 | Safetensors (repo original) | Apache 2.0 | Multimodal en origen; base de la cuantización |
| Variante COHERENT del mismo autor | 34,66 B | 262.144 | GGUF | Apache 2.0 | Mantiene embeddings en Q6_K; mayor tamaño que la LEAN |

No se dispone de datos de comparación con modelos de terceros de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un archivo text-only: no incluye torre de visión ni mmproj, por lo que no puede procesar imágenes aunque el modelo base sea multimodal.
- No incluye cabeza MTP: no hay decodificación especulativa disponible desde este archivo.
- Requiere un motor específico (Super Roc) o la build AMD Preview 1 para el rendimiento medido; llama.cpp genérico puede no reconocer los tipos ROCmFP4 y mostrar un tamaño mal etiquetado en el Hub.
- Las velocidades publicadas solo valen para Strix Halo (gfx1151); en otras GPUs AMD no hay mediciones oficiales.
- El modo de razonamiento está desactivado por defecto en el ejemplo; hay que activarlo por petición con chat_template_kwargs.enable_thinking.
- Los idiomas soportados no se declaran en la información disponible, por lo que se recomienda validar la calidad en castellano antes de producción.
- No hay benchmarks públicos de terceros que verifiquen las métricas del autor; las cifras son autoinformadas.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero debe comprobarse la atribución y los términos al redistribuir el archivo.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Apodex-1.1-mini-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: apodex/Apodex-1.1-mini (referencia en la model card)
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte de otros GPUs: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
