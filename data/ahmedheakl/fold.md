# ahmedheakl/FOLD

## Resumen

FOLD (Fold) es una colección de adaptadores ligeros de 2 bits que añaden capacidad de decisión (verificación con puntuaciones de log-probabilidad sobre opciones) a modelos de tarea abiertos ya existentes. Lo desarrolla el autor de Hugging Face ahmedheakl y se publica como repo `ahmedheakl/FOLD`, con 13,7 GB en total repartidos entre 24 add-ons. Cada add-on se asocia a un modelo base concreto (etiquetas `base_model_relation: adapter` sobre `vllm-sr/d3-lite`, `vllm-sr/d3-nano` y `vllm-sr/d3-mini`) y la etiqueta `qwen3_5` indica que la familia base es Qwen 3.5.

El problema que resuelve es separar generación de verificación: el modelo de tarea conserva sus pesos para escribir y FOLD actúa como un modelo de decisión que puntúa opciones (`fold.decide(state, question, options)` devuelve la log-probabilidad de cada opción). Los deltas cuantizados a 2 bits pesan entre 133 MB y 1.142 MB por add-on, por lo que el coste adicional sobre el modelo base es muy bajo en disco y en memoria en comparación con duplicar o reentrenar el modelo completo.

Es relevante ahora porque cubre dominios muy dispares (GUI grounding, OCR, VQA médico, conducción, seguridad, finanzas, SQL, matemáticas, uso de herramientas, multilingüe) con el mismo mecanismo de adaptador. No hay información publicada sobre arquitectura interna, longitudes de contexto, datos de entrenamiento ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de 2 bits (weight deltas) sobre modelos base Qwen 3.5; arquitectura interna no disponible |
| Parametros totales | No disponible (los modelos base asociados van de 0,8B a 4B) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 2 bits para los deltas del add-on |
| Idiomas soportados | No disponible (hay add-ons específicos para japonés, árabe, polaco, griego y africano) |
| Licencia | per-add-on (cada add-on hereda la licencia de su modelo de tarea; predomina Apache 2.0, con casos MIT, CC BY 4.0 y CC BY-NC 4.0) |
| Formato de pesos | No disponible (repositorio de Hugging Face descargable con `snapshot_download`) |

## Arquitectura y entrenamiento

El enfoque descrito en el repositorio GitHub del proyecto ("Adding Decision Capabilities to LLMs with 2-Bit Weight Deltas") consiste en aprender deltas de pesos cuantizados a 2 bits y aplicarlos como add-ons sobre un modelo de tarea público. El modelo base mantiene sus pesos para generar texto; el add-on añade la capacidad de decisión y se invoca mediante la clase `Fold` con el método `decide`, que devuelve la log-probabilidad de cada opción candidata dado un estado y una pregunta.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, si se empleó RLHF/DPO, ni innovaciones de decodificación o atención. Los add-ons están vinculados a modelos base Qwen 3.5 de entre 0,8B y 4B parámetros y cubren 24 dominios de tarea distintos.

## Capacidades

- Decisión y verificación por log-probabilidad sobre un conjunto de opciones (`decide(state, question, options)`).
- Separación de la generación (modelo de tarea) de la verificación (add-on FOLD).
- Cobertura de dominios: `gui_grounding`, `gui_element`, `gui_agents`, `ocr`, `medical_vqa`, `embodied`, `text_to_sql`, `math`, `search`, `code`, `geospatial`, `driving`, `safety`, `finance`, `african`, `claims`, `tool_use`, `news`, `japanese`, `fraud`, `arabic`, `polish`, `greek`, `nli`.
- Soporte multilingüe indirecto a través de add-ons específicos (japonés, árabe, polaco, griego).
- No consta soporte de tool calling, modo thinking, visión o audio en la información disponible.

## Casos de uso

- Verificación de grounding de interfaz: el add-on `gui_grounding` o `gui_element` puntúa opciones candidatas de elementos de GUI antes de ejecutar una acción, reduciendo clics erróneos en agentes de automatización.
- Control de contenido en producción: `safety` permite puntuar políticas o respuestas candidatas y filtrar antes de enviarlas al usuario, manteniendo el modelo de tarea separado para la redacción.
- Validación de respuestas médicas visuales: `medical_vqa` actúa como verificador sobre candidatos generados por el modelo base de 2B en flujos de apoyo clínico con revisión humana.
- Generación y revisión de SQL: `text_to_sql` evalúa consultas candidatas y el modelo de tarea de 2B produce la consulta final, útil en asistentes de análisis de datos.
- Comprobación matemática y de código: `math` y `code` permiten descartar soluciones candidatas antes de mostrarlas, en pipelines donde la exactitud es crítica.
- Detección de fraude y clasificación de noticias: `fraud` y `news` sirven como clasificadores de decisión sobre los modelos base de 4B y 0,8B respectivamente.
- Conducción autónoma y robótica encarnada: `driving` y `embodied` verifican decisiones de alto nivel en el contexto de su modelo de tarea.
- Fact-checking de afirmaciones: `claims` puntúa afirmaciones candidatas respecto a evidencia antes de publicarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende del add-on; los deltas de 2 bits ocupan entre 133 MB (0,8B) y 1.142 MB (4B), más el espacio del modelo base (0,8B–4B parámetros en cuantización estándar o superior).
- GPU recomendadas: por modelo base, una GPU consumer con 8–12 GB puede alojar los modelos base de 0,8B–2B junto con el add-on; para los modelos de 4B se recomienda 12–16 GB. No se especifican GPUs concretas como A100, H100 o RTX 4090 en la información disponible.
- Compatible con GPU consumer para los modelos base de 0,8B y 2B; para los de 4B es posible en GPUs consumer de gama alta con suficiente VRAM.
- Opciones de despliegue: el repositorio describe descarga con `huggingface_hub` y uso mediante la librería `fold`. No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se han proporcionado modelos comparables en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FOLD (add-ons 2-bit) | No disponible (base 0,8B–4B) | No disponible | No disponible | per-add-on | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia `per-add-on`: cada add-on hereda la licencia de su modelo de tarea. Hay casos CC BY-NC 4.0 (por ejemplo `gui_agents`), CC BY 4.0 (`african`), MIT (`search`) y Apache 2.0; el uso comercial puede estar restringido según el add-on elegido.
- No hay información sobre sesgos, alucinación o comportamiento en producción.
- No se especifican longitudes de contexto ni idiomas soportados por el mecanismo base, solo add-ons específicos por idioma.
- El repositorio ocupa 13,7 GB y contiene 24 add-ons; conviene descargar solo el subconjunto necesario con `allow_patterns`.
- Al ser adaptadores de 2 bits, el rendimiento del modelo de decisión puede degradarse en tareas fuera del dominio para el que se entrenó cada add-on.
- No consta que el proyecto haya publicado evaluación reproducible ni benchmarks, por lo que la adopción en producción requeriría evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedheakl/FOLD
- Repositorio GitHub: https://github.com/ahmedheakl/FOLD
- Licencia: https://huggingface.co/ahmedheakl/FOLD#add-ons
- Modelos base asociados: https://huggingface.co/vllm-sr/d3-lite, https://huggingface.co/vllm-sr/d3-nano, https://huggingface.co/vllm-sr/d3-mini
- Modelos de tarea referenciados: https://huggingface.co/Hcompany/Holo-3.1-0.8B, https://huggingface.co/ATH-MaaS/OvisOCR3, https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL, https://huggingface.co/Alibaba-DAMO-Academy/RynnBrain1.1-2B, https://huggingface.co/AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B, https://huggingface.co/XINLI1997/DN-MOPD-Qwen3.5-2B-teacher-math, https://huggingface.co/pantomiman/qwen3.5-0.8b-grpo-musique-m5_1_s44, https://huggingface.co/XINLI1997/DN-MOPD-Qwen3.5-2B-teacher-code, https://huggingface.co/georevis/GeoReVis, https://huggingface.co/zcyyyds/Qwen3.5-4B-GUI-Edge, https://huggingface.co/Qwen/Qwen-Drive-1.0-4B, https://huggingface.co/astroware/HaloGuard2-Gen-0.8B, https://huggingface.co/tunedtensor/qwen3.5-2b-financial-sentiment, https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B, https://huggingface.co/ThakiCloud/FactGuard-4B, https://huggingface.co/ajvikram/toolcall-2b, https://huggingface.co/kingabzpro/qwen35-small-news-class, https://huggingface.co/Takenoko12345678/Qwen3.5-0.8B-Japanese-SFT-v3, https://huggingface.co/darshanhv296/kavach-lm-qwen3.5-4b, https://huggingface.co/sovythoslab/SYTHS-1.0, https://huggingface.co/Synaptivo/Synaps-PL-Small-4B, https://huggingface.co/KIEFERSA/Qwen3.5-2B-Greek, https://huggingface.co/dleemiller/AbsoluteZero-nli-2b
