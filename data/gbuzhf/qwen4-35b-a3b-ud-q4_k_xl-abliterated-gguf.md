# gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura híbrida con mezcla de expertos (MoE), distribuido en formato GGUF. Este repositorio concreto, publicado por el usuario gbuzhf, contiene la cuantización UD-Q4_K_XL de Unsloth del modelo base con una edición de "abliteración" (eliminación direccional de la dirección de rechazo) extraída de OpenUncensored/Qwen4-35B-A3B-Uncensored. El resultado es una variante sin censura orientada a ejecución local en hardware modesto.

El paquete incluye, además de los pesos GGUF en dos fragmentos (36,2 GB), un llama.cpp parcheado (`llama-q4-cp10`), lanzadores para Windows y Linux y una plantilla de chat denominada Arrow 4.2.2. Su propuesta principal es servir el modelo con 262.144 tokens de contexto (ampliable a 425.984) sobre una GPU de 8 GB de VRAM y 32 GB de RAM del sistema, lo que lo hace relevante para desarrolladores que quieren contexto muy largo y ejecución local sin infraestructura de servidor.

La edición de abliteración afecta a 78 tensores (salida de Gated DeltaNet, salida de atención, down de expertos compartidos y down de los 256 expertos enrutados, capas 8-33) mediante `W' = W - 1.5 B Bᵀ W` con dos direcciones ortonormales por tensor. El resto del archivo es idéntico byte a byte al de Unsloth.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida transformer con mezcla de expertos (MoE), capas de atención y capas Gated DeltaNet (SSM lineal) |
| Parámetros totales | 35B (según el identificador del modelo; recuento no verificado) |
| Parámetros activos | 3B (según el identificador del modelo; recuento no verificado) |
| Longitud de contexto | 262.144 tokens con los lanzadores incluidos; hasta 425.984 tokens con la configuración de contexto máximo |
| Tipos de cuantización | GGUF UD-Q4_K_XL (mezcla de Q8_0, Q6_K y Q5_K por tensor, con imatrix de Unsloth); variantes adicionales IQ3_S, IQ3_XXS y una build de alta precisión con K/V en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF en dos fragmentos (`-00001-of-00002.gguf`, `-00002-of-00002.gguf`), 36,2 GB en total |

## Arquitectura y entrenamiento

El modelo combina bloques de atención clásicos con bloques Gated DeltaNet, un mecanismo de estado recurrente de tipo SSM lineal que reduce el coste de contexto largo. La parte MoE consta de 256 expertos enrutados más expertos compartidos; el repositorio menciona explícitamente las salidas `ssm_out`, `attn_output`, `ffn_down_shexp` y `ffn_down_exps` (256 expertos) en las capas 8-33. La tabla de n-gramas de Unsloth (shard 2) facilita la decodificación especulativa por n-gramas, aunque el autor indica que no se usa MTP (multi-token prediction).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original utilizó RLHF o DPO. La innovación principal de este repositorio no está en el entrenamiento, sino en el procedimiento de edición: los 78 tensores afectados se tomaron en BF16 del GGUF BF16 de Unsloth, se editaron en float64 y se recuantizaron con el cuantizador de ggml al mismo tipo y con la misma imatrix que Unsloth asignó a cada tensor. El autor justifica no dequantizar-editar-recuantizar alegando que ese atajo introduce un 37% más de error de redondeo medido en un tensor de experto de la capa 20 (Q6_K). La verificación previa reproduce los 52 tensores Q8_0 byte a byte y los 26 tensores K de expertos con una coincidencia del 97,7-99,9% de bytes.

## Capacidades

- Generación de texto y razonamiento multi-paso; el autor reporta uso de modo de pensamiento ("thinking") con velocidades de 24,5 t/s en su banco de pruebas.
- Generación de código a gran escala: en la demo, una pasada de diseño de 15k tokens, una escritura de 1.781 líneas (71 KB) y 19 parches en un juego three.js.
- Contexto muy largo (262k-425k tokens) para agentes con memoria persistente.
- Soporte de plantilla de chat Arrow 4.2.2 (plantilla propia del repositorio).
- Decodificación especulativa por n-gramas (tabla Q8_0 de Unsloth), sin MTP.
- Comportamiento "uncensored" por la abliteración: el modelo es menos propenso a respuestas de rechazo.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la information; la demo emplea un agente ("Hermes Agent") que ejecuta código y bucle de compilación/prueba, lo que sugiere uso agéntico, pero no se documenta el mecanismo de llamada a herramientas.

## Casos de uso

- Agentes de programación autónomos en local: con 262k-425k tokens de contexto y la plantilla Arrow, el modelo puede mantener el estado de una sesión larga (diseño, escritura de ficheros, ejecución de pruebas y parches) sin compactación frecuente, como demuestra la demo de 73 minutos.
- Edición de repositorios de código grandes: el contexto de 262k tokens permite cargar varios ficheros y el historial de cambios en una única ventana, útil para refactorizaciones y revisiones de código.
- Asistentes conversacionales con memoria extendida: adecuado cuando la conversación debe retener miles de turnos previos sin resumir, gracias al coste reducido de las capas Gated DeltaNet a longitudes largas.
- Despliegue en portátiles o estaciones de trabajo con GPU de 8 GB: el repositorio está optimizado para RTX 3070 Ti Laptop 8 GB + 32 GB de RAM, dentro de un presupuesto de memoria de gama de consumo.
- Procesamiento de documentos extensos (informes, expedientes, transcripciones): el contexto efectivo de hasta 425.984 tokens permite análisis global sin troceado agresivo.
- Investigación sobre abliteración y alineamiento: el repositorio documenta con precisión el número de tensores editados, la dirección `W' = W - 1.5 B Bᵀ W` y las comprobaciones de reconstrucción, lo que lo convierte en una referencia reproducible para estudiar el efecto de la ablación direccional en MoE.
- Evaluación de rendimiento de llama.cpp: la carpeta `benchmarks/stock-vs-cp10/` incluye datos y scripts para comparar el build estándar con el parcheado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de rendimiento de decodificación medidas por el autor con el build parcheado frente a llama.cpp estándar (RTX 5060 Ti 16 GB, Xeon E5-2696 v4, 63 GB de RAM, Linux, modelo IQ3_S de ISTA GSQ-RCO con el lanzador de este repositorio, 262k de contexto, K/V en q8_0):

| Métrica | llama.cpp estándar | llama-q4-cp10 | Variación |
|---|---|---|---|
| Decodificación, chat | 29,0 t/s | 36,9 t/s | +27% |
| Decodificación tras prompt de 93k tokens | 22,1 t/s | 29,6 t/s | +34% |
| Copia literal (verbatim copy) | 61,0 t/s | 138,9 t/s | +128% |
| Prefill de prompt de 93k tokens | 1.070 t/s | 911 t/s | -15% |

En la demo con RTX 3070 Ti Laptop 8 GB se reportan 27,1 t/s generando código, 24,5 t/s en modo *thinking* y 19 t/s con aproximadamente 140k tokens de contexto.

## Requisitos de hardware

- VRAM: la configuración de referencia funciona con 8 GB de VRAM y 32 GB de RAM del sistema para 262.144 tokens; la configuración de contexto máximo (425.984 tokens) requiere 8 GB de VRAM + 32 GB de RAM con K/V en q4_1.
- Los pesos UD-Q4_K_XL ocupan 36,2 GB en disco, por lo que parte del modelo se mapea desde RAM; el cuello de botella es la memoria del sistema, no solo la VRAM.
- GPU de referencia citadas: RTX 3070 Ti Laptop (8 GB), RTX 5060 Ti (16 GB). No se documentan pruebas con A100, H100 ni RTX 4090.
- La variante de alta precisión (`high-precision/`) añade 10,6 GB de disco (K/V en F16, puertas de DeltaNet en F32).
- Opciones de despliegue: el repositorio incluye binarios precompilados de `llama-q4-cp10` para Windows y Linux; se menciona llama.cpp como base. No se documenta vLLM, Ollama ni TGI.
- Latencia/throughput: ver la tabla de benchmarks anterior. El prefill empeora un 15% con el parche frente al llama.cpp estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF | 35B totales / 3B activos (MoE) | 262k-425.984 | Apache-2.0 | GGUF | Este repositorio (102.437 descargas) |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | 35B / 3B (MoE) | no disponible aquí (es el origen de la cuantización) | Apache-2.0 | GGUF | Hugging Face, referenciado como base_model |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | safetensors (edit.safetensors, 427 KB de direcciones) | Hugging Face; origen de la edición de rechazo |
| ISTA-DASLab Qwen4-35B-A3B GSQ-RCO IQ3_S / IQ3_XXS | 35B / 3B (MoE) | 425.984 en la demo | no disponible | GGUF | Copias dentro de este mismo repositorio |

Las diferencias relevantes frente al base de Unsloth son la edición de 78 tensores y el ecosistema de ejecución (build parcheado, lanzadores, plantilla Arrow). Frente a la versión de OpenUncensored, este repositorio no distribuye pesos editados en safetensors, sino GGUF recuantizado desde BF16 con la imatrix de Unsloth.

## Limitaciones y advertencias

- La abliteración elimina parcialmente la dirección de rechazo; el modelo puede producir contenido sensible o inapropiado. En producción conviene filtrar salidas o combinar con guardarraíles externos.
- La edición introduce una desviación respecto al modelo original que no está evaluada con benchmarks estándar; el impacto en calidad global es desconocido.
- El autor advierte de que la variante de alta precisión provoca compactaciones de contexto más frecuentes en sesiones agénticas largas.
- El prefill es un 15% más lento con el build parcheado que con llama.cpp estándar; para cargas con prompts largos y poca generación puede ser un inconveniente.
- La cuantización UD-Q4_K_XL es una recuantización desde BF16, con error de redondeo K de entre 0,018 y 0,036 relativo según tensor; esperar degradación menor respecto al modelo en BF16.
- No hay información sobre idiomas soportados, sesgos, alucinación o rendimiento multilingüe en la documentación disponible.
- La licencia Apache-2.0 se hereda de los pesos originales, pero el repositorio no detalla los términos de la edición de OpenUncensored ni de los binarios `llama-q4-cp10` incluidos; conviene revisar la sección "Licenses and credits" del repositorio antes de uso comercial.
- La relación de cuantización UD-Q4_K_XL y el procedimiento de edición dependen de la imatrix de Unsloth; reproducir el resultado con otro pipeline de cuantización no dará los mismos archivos.
- Los datos de rendimiento publicados corresponden al autor y no han sido replicados de forma independiente en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Edición de rechazo de origen (OpenUncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Demo interactiva (Space): https://huggingface.co/spaces/gbuzhf/torchlight-depths
- Carpeta de la demo y transcripción: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF/tree/main/demo_dungeon-crawler
- Benchmarks stock vs cp10: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF/tree/main/benchmarks/stock-vs-cp10
- Variante de alta precisión: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF/tree/main/high-precision
- Variante ISTA IQ3_XXS sin censura: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF/tree/main/ISTA-GSQ-RCO-IQ3_XXS-Uncensored
