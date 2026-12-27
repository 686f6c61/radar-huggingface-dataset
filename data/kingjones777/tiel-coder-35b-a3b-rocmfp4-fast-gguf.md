# kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF

## Resumen

Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF es una cuantización en formato GGUF del modelo Tiel-Coder-35B-A3B, un modelo de mezcla de expertos (MoE) de 34.660.610.688 parámetros (unos 35B totales) orientado a programación agéntica. El autor del repositorio, kingjones777, ha recuantizado la conversión GGUF original de peculiar-ragdoll, que a su vez parte del modelo base ornith-ai/Ornith-1.5-35B-A3B. El objetivo es ofrecer una variante de 17,37 GiB que pueda ejecutarse en la GPU integrada de un AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) con memoria unificada.

La relevancia de esta ficha radica en su especialización de hardware: emplea el formato ROCmFP4 (4,25 bits por peso, un scale por cada 32 pesos) diseñado para GPUs AMD y se distribuye junto con el motor de inferencia Super Roc. El modelo está etiquetado para llama.cpp y contextos de 131.072 tokens, y su cuantización deja el output head en Q6_K para reducir el error en el muestreo. La licencia es Apache 2.0.

Es importante advertir sobre la procedencia: esta cuantización se construyó aplicando `--allow-requantize` sobre un GGUF ya cuantizado en UD‑Q8_K_XL (35,81 GiB), no sobre pesos en BF16 o FP32, por lo que la pérdida de precisión es mayor que la de una cuantización directa desde precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE, tipo `qwen35moe` en GGUF) |
| Parametros totales | 34.660.610.688 (≈35B) |
| Parametros activos | no disponible (etiqueta A3B, sin cifra explícita en la información) |
| Longitud de contexto | 131.072 tokens (contexto cargado en las mediciones; comandos con `--context 131072`) |
| Tipos de cuantizacion | ROCmFP4 (TYPE_101, 4,251 bpw) en expertos, atención, embedding de entrada y capas recurrentes; Q6_K (6,56 bpw) en `output.weight` (lm head); F32 en routers y capas recurrentes/normas/sesgos. `general.file_type` = 103 (`Q4_0_ROCMFP4_FAST`). Media: 4,3 bits por peso (18,64 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamaño del repo: 18,6 GB; 17,37 GiB el archivo FAST) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) denominado internamente `qwen35moe`, con capas recurrentes y routers en precisión de 32 bits. La arquitectura activa solo una fracción de sus 35B parámetros por token, aunque la información proporcionada no detalla qué porcentaje. El modelo base es ornith-ai/Ornith-1.5-35B-A3B, sobre el que peculiar-ragdoll produjo el fine‑tune Tiel‑Coder y la conversión GGUF en tier UD‑Q8_K_XL; kingjones777 ha recuantizado dicho archivo a ROCmFP4 para GPUs AMD.

No se dispone en la información proporcionada de datos sobre el volumen o la composición del dataset de entrenamiento, ni sobre el uso de RLHF/DPO u otros métodos de alineamiento. La innovación técnica destacable de este repositorio es el uso de ROCmFP4 (4 bits con un scale por cada 32 pesos) implementado en el fork ROCmFPX de llama.cpp, junto con el motor Super Roc optimizado para Ryzen AI Max+ 395. El modo de razonamiento (etiquetas think) está desactivado en el comando de ejemplo y puede activarse por petición mediante `chat_template_kwargs.enable_thinking`.

## Capacidades

- Generación de texto y programación: orientado a "agentic coding", con mediciones específicas de generación de código (74,9 tok/s de media en dos prompts de código).
- Tool calling / function calling: medido con éxito en 7/8 llamadas en modo requerido y 7/8 en modo automático.
- Razonamiento con modo "thinking" opcional: se activa mediante `chat_template_kwargs.enable_thinking`; desactivado por defecto en el comando de ejemplo.
- Contexto largo: ventana de 131.072 tokens cargada, con caché de prompt verificada (turno 2: 6962 tokens cacheados de 6986 en el prompt).
- Conversacional y multi‑turno (etiqueta `conversational`).
- Razonamiento multi‑paso y uso en agentes: etiqueta `agentic-coding` y soporte de tool calling.
- Capacidades multilingües: no disponibles en la información.
- No se indican capacidades de visión ni audio.

## Casos de uso

- **Asistente de programación agéntico en estación de trabajo local**: el modelo puede ejecutar bucles de razonamiento multi‑paso y llamadas a herramientas (tool calling) dentro de entornos de desarrollo locales sobre GPU AMD integrada. Es adecuado por su contexto de 131.072 tokens, que permite manejar repositorios y conversaciones largas sin recurrir a la nube.
- **Gestión de conversaciones de soporte técnico multi‑turno**: con una ventana de 131.072 tokens y caché de prompt funcional (6962/6986 tokens reutilizados en el segundo turno), puede mantener historiales extensos y responder de forma contextualizada en un servidor local.
- **Generación de código en pipelines de CI/CD**: soporta tool calling (7/8 en modo requerido) y puede integrarse en flujos automatizados de revisión o generación de parches mediante el endpoint HTTP (`superroc serve`), evitando enviar código a servicios externos.
- **Prototipado rápido en Ryzen AI Max+ 395**: por su cuantización ROCmFP4 de 17,37 GiB y 74,82 tok/s de decodificación en prompt de 1K, es adecuado para experimentar con agentes de código en un equipo con 128 GB de memoria unificada sin necesidad de GPU discreta.
- **Desarrollo de agentes con razonamiento controlado**: el modo "thinking" activable por petición permite alternar entre respuestas rápidas y razonamiento extenso en función de la tarea (por ejemplo, depuración compleja frente a autocompletado).
- **Laboratorio de cuantización y formato ROCmFP4**: el archivo documenta exactamente las capas en ROCmFP4, Q6_K y F32, lo que lo convierte en referencia práctica para evaluar la pérdida de precisión y el rendimiento del formato en GPUs RDNA 3/3.5/4 (preview).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Se incluyen, sin embargo, mediciones de rendimiento de inferencia realizadas con Super Roc 0.20.0 en Ryzen AI Max+ 395:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 20 |
| Prompt tok/s (p1k) | 1740,2 |
| Prompt tok/s (p8k) | 1841,5 |
| Generacion tok/s (p1k) | 74,82 |
| Generacion tok/s (p8k) | 68,04 |
| Generacion de codigo tok/s | 74,9 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / total prompt) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Drafter | off |

Mediciones en un solo request a la vez, fecha 2026‑11‑23, sobre Ryzen AI Max+ 395 con 128 GB.

## Requisitos de hardware

- Tamaño de archivo: 17,37 GiB (18,64 GB en el repo de 18,6 GB); requiere al menos ese espacio en memoria unificada o VRAM.
- GPU principal: AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) con memoria unificada; sin VRAM discreta, accede a RAM del sistema mediante la apertura GTT (ancho de banda medido ~215 GB/s).
- Otras GPUs AMD en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas.
- Si la GPU tiene menos memoria que el modelo, puede mantener algunas capas en memoria del sistema con menor velocidad.
- No está diseñado ni documentado para GPUs NVIDIA/consumer tipo RTX 4090; la información disponible solo cubre AMD.
- Opciones de despliegue: Super Roc (motor recomendado, con `superroc serve`), Lemonade (`lemonade pull`/`chat`), ROCmFPX (fork de llama.cpp con soporte de tensor ROCmFP4), llama.cpp con el fork ROCmFPX (commit d3ca537).
- Latencia/throughput: prompt 1740–1841 tok/s y generación 68–74,8 tok/s según contexto; carga en 20 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad en GPU AMD |
|---|---|---|---|---|---|
| Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF (este) | 34,66B | 131.072 | GGUF ROCmFP4 + Q6_K (4,3 bpw) | Apache 2.0 | Si (Super Roc, ROCmFPX) |
| peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF | ≈35B | no disponible | GGUF (tier UD‑Q8_K_XL y otros; fuente de esta cuantizacion) | no disponible (base Apache 2.0) | GGUF estándar en llama.cpp |
| ornith-ai/Ornith-1.5-35B-A3B | ≈35B | no disponible | safetensors | no disponible | Requiere cuantización propia para GGUF/AMD |

No hay datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- **Proveniencia de la cuantización**: construida con `--allow-requantize` sobre un GGUF UD‑Q8_K_XL (35,81 GiB), no sobre BF16/FP32. La pérdida es mayor que una cuantización desde precisión completa; conviene sopesarlo frente a un Q4 generado desde pesos sin cuantizar.
- **Rendimiento no comparable con GPU discreta**: todas las métricas son de una GPU integrada con memoria unificada (~215 GB/s medidos); los números de tok/s no son intercambiables con los de una GPU dedicada.
- **Soporte de hardware limitado**: el rendimiento publicado solo aplica a gfx1151 (Ryzen AI Max+ 395). Otras RDNA 3/3.5/4 están en preview sin velocidades publicadas.
- **Compatibilidad de formatos**: los tipos de tensor ROCmFP4 no son conocidos por Hugging Face; las herramientas estándar pueden mostrar cifras erróneas o no cargar el archivo. Requiere Super Roc o el fork ROCmFPX de llama.cpp.
- **Tool calling:** se mide 7/8, no 8/8; no es totalmente fiable en todos los casos.
- **Idiomas**: no disponible; no se puede garantizar calidad multilingüe.
- **Benchmarks de calidad ausentes**: no hay datos de MMLU, HumanEval, GSM8K, etc., por lo que la calidad de razonamiento y código no está verificada mediante métricas publicadas.
- **Sesgos y alucinaciones**: no hay información específica sobre sesgos; como cualquier modelo generativo, puede alucinar, especialmente en contexto amplio y con cuantización agresiva.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estándar (conservar avisos y licencia).

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF
- Modelo base GGUF: https://huggingface.co/peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF
- Modelo base original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Preview AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
