# DICPlay/RusMind-Zernyshko-2.0.1-GGUF

## Resumen

RusMind Zernyshko 2.0.1 (Зёрнышко, "semillita" en ruso) es un modelo de lenguaje compacto de 342 millones de parámetros desarrollado por DICPlay, entrenado desde cero y especializado en ruso. Forma parte de la familia RusMind, una línea de modelos de tamano creciente que va desde este Zernyshko hasta modelos mayores como Malysh, Momentum, Vspyshka, Sokol y Znanie. La versión 2.0.1 es un ajuste fino de la 2.0 orientado a mejorar el mantenimiento de conversaciones multi-turno, el cálculo aritmético dentro del diálogo y la explicación de conceptos cotidianos.

El modelo emplea una arquitectura transformer decoder estándar con RMSNorm, RoPE, SwiGLU y atención GQA con proporción 16/4, sobre 26 capas de dimensión 1024. Incorpora un tokenizador propio de 48.000 tokens entrenado específicamente para ruso y un contexto de 4096 tokens. Se distribuye principalmente en formato GGUF (Q8_0, Q4_K_M y F16) para su uso con llama.cpp, LM Studio y Ollama, lo que permite ejecutarlo completamente offline en portátiles e incluso teléfonos.

Su relevancia radica en ser un modelo de entrenamiento propio (no un fine-tuning de un modelo occidental) con licencia restrictiva para uso comercial y un enfoque explícito en el idioma ruso y en tareas prácticas de pequeno tamano: cálculo, generación de JSON, llamada de herramientas y respuestas honestas ante desconocimiento. Es un ejemplo de la tendencia hacia modelos compactos y soberanos para mercados lingüísticos específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (RMSNorm, RoPE, SwiGLU, GQA 16/4), 26 capas x 1024 |
| Parametros totales | 342.283.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | Q8_0, Q4_K_M, F16 (GGUF); bf16 en safetensors |
| Idiomas soportados | Ruso (ru) |
| Licencia | RusMind License (DICPlay) — uso no comercial libre, comercial bajo contrato |
| Formato de pesos | GGUF, safetensors |
| Vocabulario | 48.000 tokens, tokenizador propio entrenado en ruso |
| Formato de dialogo | ChatML |
| Tamano de archivos | 219 MB (Q4_K_M), 367 MB (Q8_0), 688 MB (F16), 685 MB (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 26 capas con dimensión oculta de 1024, normalización RMSNorm, embeddings posicionales rotatorios (RoPE), activación SwiGLU y atención con query grouping (GQA) en proporción 16 cabezas de query por 4 de key/value. Tanto los pesos como el tokenizador (48.000 tokens, entrenado sobre ruso) y los datos de entrenamiento son propios, sin partir de un modelo preexistente. Para compatibilidad con llama.cpp, LM Studio y Ollama, la versión GGUF usa la disposición estándar de llama.

El entrenamiento se realizó sobre 4.500 millones de tokens compuestos por Wikipedia en ruso, web en ruso, diálogos propios, código y problemas. Posteriormente se aplicó un ajuste fino orientado a habilidades prácticas: cálculo, generación de código, salida en JSON, traducción, llamada de herramientas, cortesía y honestidad epistémica (decir "no lo sé" cuando corresponde). La versión 2.0.1 es un refinamiento adicional sobre la 2.0 centrado en la coherencia conversacional multi-turno. No se documenta el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en ruso con formato ChatML y soporte multi-turno (mantiene el hilo en el segundo y tercer mensaje).
- Razonamiento aritmético básico dentro del diálogo (sumas, cálculo de velocidad, etc.).
- Generación de código y salida estructurada en JSON con campos definidos.
- Llamada de herramientas / function calling: emite objetos JSON con nombre de herramienta y argumentos (por ejemplo, `{"tool": "weather", "args": {"city": "..."}}`).
- Explicación de conceptos cotidianos (familia, amistad, volcán, espacio) en ruso.
- Honestidad epistémica: declara desconocimiento en lugar de inventar.
- Capacidad de traducción mencionada en el ajuste fino.
- Sin soporte de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente conversacional offline en ruso: el modelo puede mantener diálogos multi-turno con 4096 tokens de contexto y ejecutarse en un portátil o teléfono sin conexión, ideal para aplicaciones de privacidad o entornos sin red.
- Extracción de datos estructurados: convertir texto libre en ruso (por ejemplo, "El portátil cuesta 55.000 rublos") en JSON con campos definidos, útil en pipelines de procesamiento de documentos o formularios.
- Enrutamiento de herramientas en agentes ligeros: el modelo emite llamadas a funciones en JSON, lo que permite integrarlo como planificador de bajo coste en sistemas de agentes que consultan APIs (clima, calendario, etc.).
- Educación y tutoría básica: resuelve operaciones aritméticas paso a paso y explica conceptos cotidianos, adecuado para aplicaciones educativas en ruso en dispositivos de gama baja.
- Prototipado rápido y pruebas de concepto: su tamano (219 MB en Q4_K_M) permite iterar en local con llama.cpp u Ollama sin infraestructura GPU.
- Filtrado y clasificación de texto en ruso: por su bajo coste de inferencia, puede usarse para tareas de etiquetado o respuestas cortas en grandes volúmenes dentro de entornos con recursos limitados.
- Demostraciones de soberanía tecnológica: como modelo entrenado desde cero en ruso, sirve para evaluar la viabilidad de modelos nacionales compactos en investigación lingüística.

## Benchmarks y rendimiento

| Benchmark | RusMind Zernyshko 2.0.1 | RusMind Zernyshko 2.0 (antes de ajuste) |
|---|---|---|
| Prueba práctica interna (120 preguntas) | 74 puntos (versión 2.0) | 53,5 puntos |
| MERA 2.0 (puntuación global) | 0,054 (versión 2.0) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden de la model card y corresponden a la versión 2.0; la 2.0.1 no presenta métricas propias desglosadas.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en Q4_K_M (219 MB de pesos más overhead de contexto y KV cache), aproximadamente 0,5-1 GB en Q8_0 y 1-1,5 GB en F16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU y CPUs. No requiere A100 ni H100.
- Cabe en GPU consumer y en dispositivos móviles: el autor indica que funciona en portátiles y teléfonos.
- Opciones de despliegue: llama.cpp (`llama-cli -hf DICPlay/RusMind-Zernyshko-2.0.1-GGUF -cnv`), Ollama (`ollama run hf.co/DICPlay/RusMind-Zernyshko-2.0.1-GGUF`), LM Studio (buscando "RusMind Zernyshko"), y Transformers con los pesos safetensors del repositorio base.
- Latencia y throughput: no disponible en la información proporcionada; por tamano, se espera inferencia en tiempo real incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Zernyshko 2.0.1 | 342 M | 4096 | Ruso | RusMind License (no comercial libre, comercial bajo contrato) | GGUF y safetensors en Hugging Face |
| Qwen2.5-0.5B | 494 M | 32.768 | Multilingüe (incluye ruso) | Apache 2.0 | Hugging Face, GGUF, amplia adopción |
| SmolLM2-360M | 362 M | 8192 | Principalmente inglés | Apache 2.0 | Hugging Face, GGUF |
| TinyLlama-1.1B | 1,1 B | 2048 | Inglés | Apache 2.0 | Hugging Face, GGUF |

La comparativa se basa en categoría (modelos compactos sub-1B). No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la elección dependerá del idioma objetivo (Zernyshko está especializado en ruso) y de la licencia (los alternativos son Apache 2.0, más permisivos para uso comercial).

## Limitaciones y advertencias

- Modelo especializado exclusivamente en ruso; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea muy limitado.
- Tamano muy reducido (342 M) que limita el razonamiento complejo, el conocimiento factual y la calidad en tareas de código avanzado; los benchmarks estándar no están publicados.
- Riesgo de alucinación inherente a modelos pequenos, aunque el autor enfatiza la honestidad epistémica; no hay evaluación independiente que lo confirme.
- Contexto de 4096 tokens, corto para documentos largos o conversaciones extensas.
- Licencia RusMind License: uso comercial, reventa, distribución de versiones modificadas e integración en productos requieren contrato escrito con DICPlay; no es una licencia de código abierto.
- Sin soporte de visión, audio ni modo de razonamiento extendido.
- La puntuación MERA 2.0 de 0,054 es muy baja en términos absolutos, lo que sugiere un rendimiento limitado en evaluaciones académicas en ruso.
- Los datos de rendimiento proceden de pruebas internas del autor, no de evaluaciones independientes.
- Fecha de creación del repositorio (2026) y ausencia de likes/descargas moderadas (845 descargas) indican adopción limitada y poca validación externa.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1-GGUF
- Hugging Face (safetensors): https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Archivo Q8_0: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1-GGUF/blob/main/RusMind-Zernyshko-2.0.1-Q8_0.gguf
- Archivo Q4_K_M: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1-GGUF/blob/main/RusMind-Zernyshko-2.0.1-Q4_K_M.gguf
- Archivo F16: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1-GGUF/blob/main/RusMind-Zernyshko-2.0.1-F16.gguf
- Licencia: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1-GGUF/blob/main/LICENSE
- Modelo de la familia Malysh: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo de la familia Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo de la familia Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo de la familia Sokol: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo de la familia Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto comercial (Telegram): https://t.me/DanKirillin
- Contacto comercial (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
