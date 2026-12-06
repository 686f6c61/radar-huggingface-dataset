# Josyhf/Qwen4-35B-A3B-Multilingual-Fix-v2.0-GGUF

## Resumen

Qwen4-35B-A3B Multilingual Fix v2.0 (merged, GGUF) es una compilación no oficial del modelo Qwen4-35B-A3B del equipo Qwen, con el adaptador LoRA "Multilingual Fix v2.0" de LPFchan fusionado en los pesos. El problema que resuelve es concreto: el modelo base tiende a mezclar caracteres chinos simplificados y fragmentos de otros alfabetos en respuestas generadas en otros idiomas (por ejemplo, "Laut dem表述enden" en alemán). La LoRA corrige la capa de unembedding (`output.weight`, rango 29) y elimina estas filtraciones en 29 grupos lingüísticos sin degradar de forma significativa los benchmarks generales.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 56.376.690.560 parámetros totales, de los cuales solo 3B están activos por token, lo que lo hace adecuado para inferencia en hardware de consumo. Soporta entradas de imagen y texto (pipeline image-text-to-text) y declara una longitud de contexto máxima de 1.048.576 tokens, aunque en la práctica debe configurarse manualmente para evitar fallos de memoria en GPUs de consumo.

Esta build concreta se distribuye únicamente en formato GGUF (Q4_K_M, 36,2 GB) más un proyector de visión separado (mmproj F16, 0,9 GB), pensada para Ollama y llama.cpp. La fusión de la LoRA es relevante porque Ollama no puede aplicar el adaptador en tiempo de ejecución sobre esta arquitectura, por lo que esta es la vía para usar el modelo corregido sin llama.cpp con `--lora`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (máximo declarado); se recomienda configurar 32.768 o menos según memoria |
| Tipos de cuantizacion | Q4_K_M (pesos principales), Q8_0 (capa `output.weight` fusionada), F16 (proyector de visión mmproj) |
| Idiomas soportados | en, hu, de, fr, es, pt, it, nl, pl, cs, ro, tr, sv, da, no, fi, ru, uk, bg, sr, el, ar, he, ko, ja, zh, vi, th, id, hi (29 grupos) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 56.376 millones de parámetros totales con 3B activos por token, lo que reduce el coste computacional por inferencia manteniendo una capacidad de parámetros elevada. El pipeline declarado es image-text-to-text, con un proyector de visión separado (mmproj) que se mantiene sin cambios respecto al modelo original. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación de esta build es la fusión de la LoRA Multilingual Fix v2.0 (rango 29, alpha 29, escala efectiva 1.0) en la capa `output.weight`, almacenada como Q8_0. El resto de tensores permanece idéntico a la build Q4_K_M original de la librería de Ollama. La LoRA actúa sobre el unembedding para corregir la filtración de caracteres chinos simplificados y fragmentos de otros alfabetos en respuestas en otros idiomas, un fallo documentado del modelo base. Según la model card, la corrección no produce cambios significativos en los benchmarks generales.

## Capacidades

- Generación de texto y conversación multi-turno en 29 grupos lingüísticos, con corrección de la filtración de caracteres de otros alfabetos.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text) mediante el proyector de visión mmproj.
- Razonamiento multi-paso y soporte de agentes: la model card menciona bloques de pensamiento (etiquetas think) y un conjunto de pruebas de agente con tool calling y pipelines multi-paso.
- Tool calling / function calling, con renderer y parser `qwen4` configurados en el Modelfile de Ollama.
- Capacidades multilingües amplias: húngaro, alemán, francés, español, portugués, italiano, neerlandés, polaco, checo, rumano, turco, sueco, danés, noruego, finés, ruso, ucraniano, búlgaro, serbio, griego, árabe, hebreo, coreano, japonés, chino, vietnamita, tailandés, indonesio e hindi.
- Muestreo recomendado por el autor: temperatura 1.0, top_k 20, top_p 0.95, min_p 0.

## Casos de uso

- Atención al cliente multilingüe: el modelo puede gestionar conversaciones multi-turno en cualquiera de los 29 idiomas soportados sin las filtraciones de caracteres chinos del modelo base, gracias a la corrección del unembedding. La ventana de contexto configurable (hasta 32k o más según memoria) permite mantener historiales largos.
- Agentes autónomos con tool calling: la build incluye renderer y parser `qwen4` en el Modelfile, y la model card reporta pruebas de agente con tool calling y pipelines multi-paso con la misma tasa de éxito que `mistral-small3.2:24b` y aproximadamente un 40% más de velocidad total en una RTX 5060 Laptop (8 GB) con 64 GB de RAM a 32k de contexto.
- Despliegue en hardware de consumo: con solo 3B parámetros activos por token y cuantización Q4_K_M, el modelo cabe en GPUs de consumo; la model card lo prueba en una RTX 5060 Laptop de 8 GB. Adecuado para prototipos, demos y entornos de desarrollo sin infraestructura de centro de datos.
- Generación y corrección de texto en idiomas minoritarios o de tipología no latina: la corrección específica sobre húngaro, griego, árabe, hebreo, coreano, japonés, tailandés, hindi, etc. lo hace útil para pipelines de localización y generación de contenido en esos idiomas.
- Asistentes con visión: al incluir el proyector mmproj, puede procesar imágenes junto con instrucciones de texto, por ejemplo para descripción de imágenes, extracción de información de capturas o asistencia documental con soporte visual.
- Integración en pipelines de CI/CD y automatización: al ser un único GGUF compatible con llama.cpp y Ollama, puede desplegarse en servidores sin GPU dedicada (con RAM suficiente) o en GPUs modestas, y usarse para tareas de generación, resumen o clasificación dentro de flujos automatizados.
- Evaluación de calidad multilingüe en investigación: útil como referencia para estudiar el efecto de LoRAs correctivas sobre el unembedding y comparar la tasa de filtración de scripts entre el modelo base y la versión corregida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica únicamente que la LoRA no produce cambios significativos en los benchmarks generales y que, en una suite de pruebas de agente, la build iguala la tasa de éxito de `mistral-small3.2:24b` siendo aproximadamente un 40% más rápida en total. Para la evaluación multilingüe sistemática, remite a la model card de la LoRA.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 36,2 GB y el mmproj 0,9 GB. En la model card se prueba con una RTX 5060 Laptop de 8 GB y 64 GB de RAM del sistema, lo que implica que parte de los pesos se descargan a memoria del sistema (offloading). Para mantener todos los pesos en VRAM se necesita una GPU con al menos ~37 GB (A100 40 GB, H100, o configuraciones multi-GPU).
- GPU recomendadas: A100 40 GB o 80 GB, H100 para inferencia totalmente en VRAM; RTX 4090 (24 GB) requiere offloading parcial; RTX 5060 Laptop (8 GB) funciona con offloading y 64 GB de RAM.
- GPU de consumo: sí, cabe con offloading en GPUs de 8 GB o más siempre que se disponga de RAM del sistema suficiente (la model card cita 64 GB).
- Opciones de despliegue: Ollama (pull directo desde el repositorio o build local con el Modelfile incluido) y llama.cpp (`llama-server` con `--mmproj`).
- Contexto: debe configurarse explícitamente (`num_ctx 32768` en Ollama o `-c 32768` en llama.cpp). Si un cliente solicita el máximo de 1.048.576 tokens, llama.cpp falla con `cudaMalloc failed: out of memory` incluso con 64 GB de RAM. En Ollama, el valor por defecto del servidor se ajusta con `OLLAMA_CONTEXT_LENGTH`, no con `OLLAMA_NUM_CTX`.
- Latencia y throughput: no se proporcionan cifras absolutas; la model card solo indica que es aproximadamente un 40% más rápido que `mistral-small3.2:24b` en su suite de pruebas de agente.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos por token | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B Multilingual Fix v2.0 (esta build) | 56,4B | 3B | 1.048.576 (configurar) | Apache-2.0 | GGUF | Incluye corrección multilingüe de la LoRA; visión integrada |
| Qwen/Qwen4-35B-A3B (base) | 56,4B | 3B | 1.048.576 | Apache-2.0 | safetensors y otras | Modelo original; presenta filtraciones de caracteres chinos en otros idiomas |
| mistral-small3.2:24b | no disponible en la información | no disponible | no disponible | no disponible | no disponible | Referencia de comparación en la suite de agente de la model card; esta build es ~40% más rápida con la misma tasa de éxito |

No se dispone en la información proporcionada de datos de rendimiento numérico (benchmarks) para establecer una comparación cuantitativa adicional con otras alternativas.

## Limitaciones y advertencias

- Build no oficial: no está afiliada al equipo Qwen ni al autor de la LoRA. La calidad y el comportamiento dependen de la fusión realizada por el autor de esta compilación.
- Solo se distribuye en GGUF Q4_K_M; no hay versiones en otros formatos o cuantizaciones en este repositorio. La capa `output.weight` está en Q8_0, el resto en Q4_K_M, lo que puede introducir pequeñas diferencias respecto al modelo base en precisión completa.
- El contexto máximo declarado (1.048.576 tokens) no es utilizable en hardware de consumo: solicitar el máximo provoca fallos de memoria. Es imprescindible fijar `num_ctx` o `-c` manualmente.
- En Ollama, el adaptador LoRA no puede aplicarse en tiempo de ejecución sobre esta arquitectura; por eso se distribuye fusionado. Cualquier actualización de la LoRA requeriría una nueva fusión.
- La corrección multilingüe se ha verificado en comprobaciones puntuales (húngaro) y en la evaluación sistemática de la model card de la LoRA; no se garantiza la ausencia total de filtraciones en todos los idiomas y contextos.
- Riesgo de alucinación: no se documentan evaluaciones específicas de fidelidad factual en la información disponible; como todo modelo generativo, puede producir contenido incorrecto.
- Sesgos: no se documentan análisis de sesgos en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente al modelo base y a la LoRA.
- El rendimiento reportado (misma tasa de éxito que `mistral-small3.2:24b` y ~40% más rápido) proviene de una única suite de pruebas de agente en hardware concreto; no debe generalizarse sin validación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Josyhf/Qwen4-35B-A3B-Multilingual-Fix-v2.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Multilingual Fix v2.0: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
