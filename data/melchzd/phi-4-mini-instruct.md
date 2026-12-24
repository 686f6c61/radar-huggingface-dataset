# melchzd/Phi-4-mini-instruct

## Resumen

Phi-4-mini-instruct es un modelo de lenguaje de 3.836 millones de parámetros (3,8B) desarrollado por Microsoft, distribuido en el Hub bajo el repositorio `melchzd/Phi-4-mini-instruct`. Se trata de un modelo afinado para instrucciones, pensado para entornos con restricciones de memoria y cómputo y para escenarios sensibles a la latencia, con un enfoque explícito en razonamiento denso (matemáticas y lógica). Soporta una ventana de contexto de 128K tokens y cobertura multilingüe en 23 idiomas.

El modelo pertenece a la familia Phi-4 y se construyó sobre datos sintéticos y contenido web público filtrado, con un vocabulario ampliado para mejorar el soporte multilingüe respecto a la serie Phi-3. Incorpora ajuste supervisado (SFT) y optimización directa de preferencias (DPO) para mejorar el seguimiento de instrucciones, el function calling y la seguridad.

Su relevancia actual radica en que ofrece capacidades de razonamiento comparables o superiores a modelos de tamaño similar (Phi-3.5-mini, Llama-3.2-3B, Qwen2.5-3B) con una licencia MIT permisiva para uso comercial e investigación, lo que lo convierte en una opción atractiva para despliegues en GPU de consumo y entornos de producción con presupuesto de VRAM limitado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-4, código `phi3` en transformers con `custom_code`) |
| Parámetros totales | 3.836.021.760 (aproximadamente 3,8B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantización | No disponible en la información proporcionada (el repo contiene pesos en safetensors; se puede cuantizar a GGUF/AWQ/GPTQ con herramientas externas, pero no se documenta en la ficha) |
| Idiomas soportados | Multilingüe: ar, zh, cs, da, nl, en, fi, fr, de, he, hu, it, ja, ko, no, pl, pt, ru, es, sv, th, tr, uk (23 idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 7,7 GB) |

## Arquitectura y entrenamiento

Phi-4-mini-instruct es un transformer denso de 3,8B parámetros que emplea una arquitectura optimizada para eficiencia, con un vocabulario ampliado que mejora el soporte multilingüe frente a la generación anterior (Phi-3). Según la documentación, el modelo se entrenó sobre datos sintéticos y sitios web públicos filtrados, con énfasis en datos de alta densidad de razonamiento (matemáticas y lógica). El proceso de alineación incluyó ajuste supervisado (SFT) y optimización directa de preferencias (DPO) para reforzar el seguimiento preciso de instrucciones, el function calling y las medidas de seguridad. No se especifican en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

La ficha de release indica que el modelo incorpora técnicas de post-entrenamiento mejoradas y datos adicionales respecto a Phi-3.5-mini, con ganancias sustanciales en capacidades clave. No se documentan innovaciones como decodificación especulativa o atención lineal en la información proporcionada. El paper asociado es arXiv:2503.01743.

## Capacidades

- Generación de texto en 23 idiomas (incluido español).
- Razonamiento matemático y lógico, con soporte de cadena de pensamiento (CoT) evaluado en BigBench Hard y MMLU-Pro.
- Generación y comprensión de código (etiqueta `code` en el Hub).
- Conversación multi-turno (etiqueta `conversational`).
- Function calling e integración en pipelines de herramientas (mencionado en las notas de release).
- Instrucciones con seguimiento preciso gracias a SFT + DPO.
- Modo thinking: la información disponible no menciona etiquetas think; el modelo es de instrucciones generales, no un modelo de razonamiento con modo de pensamiento explícito.
- Capacidades multimodales (visión/audio): no disponibles en esta variante (existe una variante separada `Phi-4-multimodal-instruct`).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 128K tokens, manteniendo el hilo de la conversación y el historial de cliente sin truncar.
- Generación de código en producción: al soportar function calling y tener etiqueta `code`, puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias, con despliegue en entornos de latencia baja.
- Razonamiento matemático y tutoría educativa: su foco en datos de razonamiento denso y su rendimiento en BigBench Hard (70,4) lo hacen adecuado para asistentes de resolución de problemas paso a paso.
- Despliegue en dispositivos con recursos limitados: con 3,8B parámetros cabe en GPU de consumo (por ejemplo, RTX 4090 o incluso inferiores con cuantización), lo que permite ejecutar asistentes locales en portátiles o edge.
- Procesamiento multilingüe de documentos: con 23 idiomas soportados, puede resumir, traducir o extraer información de documentos en árabe, chino, español, etc., en un único modelo.
- Agentes y flujos multi-paso: su capacidad de function calling permite construir agentes que llaman a APIs externas, con contexto de 128K para mantener el estado de la tarea.
- Clasificación y extracción de información estructurada: el seguimiento de instrucciones permite generar salidas en JSON o formatos definidos para pipelines de datos.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor (plataforma interna de benchmarks de Microsoft):

| Benchmark | Phi-4-mini-Ins | Phi-3.5-mini-Ins | Llama-3.2-3B-Ins | Mistral-3B | Qwen2.5-3B-Ins | Qwen2.5-7B-Ins | Mistral-8B-2410 | Llama-3.1-8B-Ins | Llama-3.1-Tulu-3-8B | Gemma2-9B-Ins | GPT-4o-mini-2024-07-18 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Arena Hard | 32,8 | 34,4 | 17,0 | 26,9 | 32,0 | 55,5 | 37,3 | 25,7 | 42,7 | 43,7 | 53,7 |
| BigBench Hard (0-shot, CoT) | 70,4 | 63,1 | 55,4 | 51,2 | 56,2 | 72,4 | 53,3 | 63,4 | 55,5 | 65,7 | 80,4 |
| MMLU (5-shot) | 67,3 | 65,5 | 61,8 | 60,8 | 65,0 | 72,6 | 63,0 | 68,1 | 65,0 | 71,3 | 77,2 |
| MMLU-Pro (0-shot, CoT) | 52,8 | 47,4 | 39,2 | 35,3 | 44,7 | 56,2 | 36,6 | 44,0 | 40,9 | 50,1 | 62,8 |

Nota: los datos de Arena Hard, BigBench Hard, MMLU y MMLU-Pro fueron medidos con una plataforma interna de evaluación de Microsoft; los resultados de terceros pueden variar según la metodología. No se publican en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks de código o matemáticas.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp16/bf16) los pesos de 3,8B ocupan aproximadamente 7,7 GB, por lo que se necesita una GPU con al menos 8-10 GB de VRAM para inferencia sin cuantizar. Con cuantización a 8 bits se reduce a unos 4 GB; a 4 bits (GGUF Q4) puede caber en torno a 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en servidor; RTX 4090 (24 GB) para desarrollo y producción de baja latencia; RTX 3090/4080 y GPUs con 12-16 GB para inferencia cuantizada.
- Cabe en GPU de consumo: sí, en GPU con 8 GB o más sin cuantización; con cuantización 4 bits cabe en GPU de 4-6 GB (por ejemplo, RTX 3050, RTX 2060).
- Opciones de despliegue: vLLM, llama.cpp, Ollama, Text Generation Inference (TGI), transformers con `custom_code` (requiere `trust_remote_code=True`).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el modelo está orientado a escenarios sensibles a la latencia según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento (MMLU 5-shot) |
|---|---|---|---|---|---|
| Phi-4-mini-instruct | 3,8B | 128K | MIT | Hub de Hugging Face (este repo y el oficial de Microsoft) | 67,3 |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | Hugging Face | 65,5 |
| Llama-3.2-3B-Instruct | 3,2B | 128K | Llama 3.2 Community License | Hugging Face | 61,8 |
| Qwen2.5-3B-Instruct | 3,1B | 32K (extensible a 128K) | Apache 2.0 | Hugging Face | 65,0 |

En razonamiento (BigBench Hard y MMLU-Pro), Phi-4-mini-instruct supera a Phi-3.5-mini, Llama-3.2-3B y Qwen2.5-3B, aunque queda por detrás de modelos de 7-9B como Qwen2.5-7B, Gemma2-9B y GPT-4o-mini. Su principal ventaja diferencial es la combinación de tamaño reducido, contexto de 128K y licencia MIT.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre datos sintéticos y web filtrada, puede heredar sesgos de esas fuentes; la model card advierte de diferencias de rendimiento entre idiomas y recomienda evaluar y mitigar sesgos antes de usar en escenarios de alto riesgo.
- Riesgo de alucinación: como cualquier modelo de lenguaje, puede generar información incorrecta o inventada, especialmente en dominios no cubiertos por sus datos de entrenamiento.
- Limitaciones de contexto o idioma: aunque soporta 23 idiomas, el rendimiento no es uniforme entre ellos; el modelo no está diseñado ni evaluado específicamente para todos los propósitos downstream.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial y de investigación; no obstante, el usuario debe cumplir las leyes aplicables (privacidad, exportación, etc.).
- Caveats para producción: requiere `trust_remote_code=True` en transformers por el uso de `custom_code`; no es un modelo de razonamiento con modo de pensamiento explícito; no incluye visión ni audio (para eso existe Phi-4-multimodal-instruct); el rendimiento en benchmarks proviene de una plataforma interna de Microsoft y puede no replicarse exactamente con otras metodologías.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/melchzd/Phi-4-mini-instruct
- Modelo oficial de Microsoft: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Paper (arXiv:2503.01743): https://huggingface.co/papers/2503.01743
- Blog de Microsoft sobre Phi-4-mini: https://aka.ms/phi4-feb2025
- Informe técnico: https://aka.ms/phi-4-multimodal/techreport
- Phi Cookbook: https://github.com/microsoft/PhiCookBook
- Portal Phi: https://azure.microsoft.com/en-us/products/phi
- Demo en Azure: https://aka.ms/phi-4-mini/azure
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/microsoft/phi-4-mini
