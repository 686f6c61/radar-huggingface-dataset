# ITLL/Phi-4-mini-instruct

## Resumen

Phi-4-mini-instruct es un modelo de lenguaje de 3.836 millones de parámetros desarrollado por Microsoft Research, publicado originalmente en febrero de 2025 y redistribuido en este repositorio por el usuario ITLL. Pertenece a la familia Phi-4 y está diseñado específicamente para entornos con restricciones de memoria y cómputo, así como para escenarios sensibles a la latencia, manteniendo un enfoque fuerte en razonamiento denso, matemáticas y lógica. Emplea una arquitectura transformer densa (no MoE) con una ventana de contexto de 128.000 tokens y un vocabulario ampliado que da soporte a 23 idiomas.

El modelo se entrenó sobre datos sintéticos combinados con sitios web públicos filtrados, priorizando la calidad y la densidad de razonamiento sobre el volumen bruto. Tras el preentrenamiento recibió un proceso de ajuste supervisado (SFT) y optimización directa de preferencias (DPO) para mejorar la adherencia a instrucciones, el function calling y las salvaguardas de seguridad. Su licencia MIT permite uso comercial sin restricciones significativas, lo que lo convierte en una opción atractiva para despliegues en producción de bajo coste.

Su relevancia actual radica en la relación calidad/tamaño: con menos de 4.000 millones de parámetros compite con modelos de 7-9B en benchmarks de razonamiento como BigBench Hard y MMLU-Pro, y puede ejecutarse en GPUs de consumo con cuantización adecuada. Es un candidato natural para asistentes locales, agentes embebidos y pipelines donde el coste por token y la huella de VRAM son críticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-4, tipo phi3 en transformers) |
| Parámetros totales | 3.836.021.760 (~3,8B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantización | No especificados en la información disponible; compatible con cuantizaciones estándar de la librería transformers (INT8, INT4 vía bitsandbytes) y formatos derivados (GGUF/ONNX en repositorios hermanos de Microsoft) |
| Idiomas soportados | 23 idiomas: árabe, chino, checo, danés, neerlandés, inglés, finés, francés, alemán, hebreo, húngaro, italiano, japonés, coreano, noruego, polaco, portugués, ruso, español, sueco, tailandés, turco y ucraniano |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 7,7 GB); existen variantes ONNX en repositorios oficiales de Microsoft |

## Arquitectura y entrenamiento

Phi-4-mini-instruct es un transformer denso decoder-only con arquitectura revisada respecto a la serie Phi-3, orientada a la eficiencia computacional. Incorpora un vocabulario ampliado que mejora el soporte multilingüe (23 idiomas) y técnicas de post-entrenamiento refinadas. El modelo se entrenó sobre una mezcla de datos sintéticos generados por modelos mayores y datos de sitios web públicos filtrados por calidad, con énfasis en contenido de razonamiento denso (matemáticas, lógica, código). No se han publicado en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

El post-entrenamiento combina ajuste supervisado (SFT) con optimización directa de preferencias (DPO), lo que mejora la adherencia a instrucciones, el function calling y los mecanismos de seguridad. La model card menciona que esta versión incorpora mejoras sustanciales en capacidades clave respecto a Phi-3, incluyendo un mejor rendimiento en instrucciones y en llamadas a herramientas. No se documentan innovaciones como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 128K tokens.
- Razonamiento matemático y lógico reforzado mediante datos de entrenamiento densos en razonamiento.
- Generación y comprensión de código en múltiples lenguajes de programación.
- Soporte de function calling / tool calling para integración en pipelines y agentes.
- Capacidades multilingües en 23 idiomas, con vocabulario ampliado respecto a Phi-3.
- Razonamiento multi-paso y seguimiento de instrucciones complejas gracias al ajuste con SFT y DPO.
- Modo de razonamiento con etiquetas think disponible en variantes relacionadas de la familia (mini-reasoning), no confirmado en esta versión instruct.
- No dispone de capacidades de visión ni audio (existen variantes multimodales separadas en la familia Phi-4).

## Casos de uso

- Asistentes locales en dispositivos de consumo: con 3,8B parámetros y cuantización INT4 el modelo cabe en GPUs de 8 GB de VRAM, permitiendo asistentes conversacionales offline con contexto largo de 128K tokens para resumir documentos extensos.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con historial largo gracias a la ventana de 128K, manteniendo coherencia en diálogos prolongados y soportando 23 idiomas para despliegues internacionales.
- Generación de código en CI/CD: el soporte de function calling permite integrarlo en pipelines que invocan herramientas externas (linters, ejecutores de tests) y generan parches automáticos con bajo coste por token.
- Agentes de razonamiento multi-paso: adecuado para tareas de planificación y descomposición de problemas donde la latencia es crítica, como asistentes de terminal o bots de automatización de tareas.
- Procesamiento de documentos largos: resumen y extracción de información de contratos, informes o artículos de hasta 128K tokens en una sola pasada, sin necesidad de chunking.
- Educación y tutoría: explicaciones paso a paso de problemas matemáticos y lógicos, con capacidad multilingüe para estudiantes de distintos países.
- Clasificación y extracción de entidades en entornos con restricciones de memoria: el tamaño reducido permite desplegar múltiples instancias en una sola GPU para procesamiento por lotes de alto throughput.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación interna de Microsoft):

| Benchmark | Phi-4-mini-Ins | Phi-3.5-mini-Ins | Llama-3.2-3B-Ins | Mistral-3B | Qwen2.5-3B-Ins | Qwen2.5-7B-Ins | Llama-3.1-8B-Ins | Gemma2-9B-Ins | GPT-4o-mini |
|---|---|---|---|---|---|---|---|---|---|
| Arena Hard | 32,8 | 34,4 | 17,0 | 26,9 | 32,0 | 55,5 | 25,7 | 43,7 | 53,7 |
| BigBench Hard (0-shot, CoT) | 70,4 | 63,1 | 55,4 | 51,2 | 56,2 | 72,4 | 63,4 | 65,7 | 80,4 |
| MMLU (5-shot) | 67,3 | 65,5 | 61,8 | 60,8 | 65,0 | 72,6 | 68,1 | 71,3 | 77,2 |
| MMLU-Pro (0-shot, CoT) | 52,8 | 47,4 | 39,2 | 35,3 | 44,7 | 56,2 | 44,0 | 50,1 | 62,8 |

El modelo supera a Phi-3.5-mini, Llama-3.2-3B y Mistral-3B en BigBench Hard, MMLU y MMLU-Pro, y se acerca a modelos de 7-9B en razonamiento, aunque queda por debajo en Arena Hard frente a Phi-3.5-mini. La información disponible no incluye resultados de HumanEval, GSM8K ni otros benchmarks de código o matemáticas.

## Requisitos de hardware

- VRAM estimada para inferencia: ~7,7 GB en FP16/BF16; ~4 GB en INT8; ~2,5 GB en INT4.
- GPUs recomendadas: A100 o H100 para despliegues de alto throughput; RTX 4090, RTX 3090 o L4 para producción de gama media; RTX 4060 Ti (16 GB) o RTX 4070 para desarrollo.
- Cabe en GPUs de consumo: sí, en cualquier GPU con 8 GB o más en FP16, y en GPUs de 4-6 GB con cuantización INT4.
- Opciones de despliegue: transformers (nativo), vLLM, TGI (text-generation-inference), llama.cpp, Ollama y ONNX Runtime (existe variante ONNX oficial de Microsoft).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tamaño reducido y la ventana de 128K sugieren buen throughput en GPUs modernas, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Phi-4-mini-instruct | 3,8B | 128K | 67,3 | 52,8 | MIT | Hugging Face, Azure, ONNX |
| Phi-3.5-mini-instruct | 3,8B | 128K | 65,5 | 47,4 | MIT | Hugging Face, Azure |
| Llama-3.2-3B-Instruct | 3,2B | 128K | 61,8 | 39,2 | Llama 3.2 Community | Hugging Face, Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32K | 65,0 | 44,7 | Apache 2.0 | Hugging Face, Alibaba |
| Qwen2.5-7B-Instruct | 7,6B | 128K | 72,6 | 56,2 | Apache 2.0 | Hugging Face, Alibaba |

Phi-4-mini-instruct ofrece la mejor relación calidad/tamaño del grupo de ~3-4B en MMLU y MMLU-Pro, con contexto de 128K y licencia MIT permisiva. Qwen2.5-7B lo supera en rendimiento bruto a costa de duplicar parámetros.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a modelos de lenguaje; la model card advierte que no está evaluado para todos los propósitos downstream y que debe validarse antes de uso en producción.
- Diferencias de rendimiento entre idiomas: aunque soporta 23 lenguas, el rendimiento no es uniforme y los idiomas con menos datos de entrenamiento pueden degradarse.
- El modelo no está diseñado ni evaluado específicamente para escenarios de alto riesgo (salud, legal, financiero) sin evaluación y mitigación adicionales.
- Sesgos potenciales derivados de los datos web filtrados y sintéticos; la model card recomienda evaluar precisión, seguridad y equidad antes de desplegar.
- Este repositorio concreto (ITLL) tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria de la integridad de los pesos; se recomienda contrastar con el repositorio oficial de Microsoft.
- La licencia MIT permite uso comercial sin restricciones, pero el usuario debe cumplir la legislación aplicable en privacidad y comercio.
- Aunque la familia incluye variantes con modo de razonamiento (etiquetas think), esta versión instruct no documenta dicho modo en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ITLL/Phi-4-mini-instruct
- Repositorio oficial de Microsoft: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Blog de Microsoft: https://aka.ms/phi4-feb2025
- Informe técnico: https://aka.ms/phi-4-multimodal/techreport
- Paper: https://huggingface.co/papers/2503.01743
- Phi Cookbook: https://github.com/microsoft/PhiCookBook
- Portal Phi: https://azure.microsoft.com/en-us/products/phi
- Demo en Azure: https://aka.ms/phi-4-mini/azure
- Demo en Hugging Face: https://huggingface.co/spaces/microsoft/phi-4-mini
- Variante ONNX: https://huggingface.co/microsoft/Phi-4-mini-instruct-onnx
- Variante multimodal: https://huggingface.co/microsoft/Phi-4-multimodal-instruct
- Variante reasoning: https://huggingface.co/microsoft/Phi-4-mini-reasoning
