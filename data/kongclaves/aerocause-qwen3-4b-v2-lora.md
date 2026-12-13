# kongclaves/aerocause-qwen3-4b-v2-lora

## Resumen

AeroCause-4B-v2 es un adaptador LoRA de 4B parámetros (con versión GGUF para llama.cpp) construido sobre Qwen/Qwen3-4B-Base, orientado al análisis de causa raíz de incidentes de seguridad aérea, triaje de riesgos críticos y debriefing operativo no punitivo. Lo desarrolla el usuario kongclaves y está fundamentado en la taxonomía oficial del NASA Aviation Safety Reporting System (ASRS).

El modelo resuelve un problema muy concreto: la codificación estructurada de informes de incidentes aéreos según las 11 clases oficiales de "Primary Problem" y las 10 fases de vuelo del ASRS, una tarea que normalmente requiere analistas humanos especializados. La relevancia actual radica en que demuestra que un modelo pequeño (4B) con un adaptador LoRA bien diseñado y datos verificados puede superar a modelos mucho mayores en una tarea de dominio cerrado.

El adaptador forma parte de un estudio de escalado de cuatro arquitecturas (Qwen3-4B, Llama-4-Scout-17B, Mixtral-8x7B, Llama-3.3-70B) realizado con la plataforma Adaption, donde esta versión alcanzó el primer puesto en la categoría Transportation con un 81,3% de Domain Win Rate y un Normalised Score de +1,39.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Base |
| Parametros totales | 132.120.576 (adaptador LoRA); modelo base Qwen3-4B-Base de 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Base) |
| Tipos de cuantizacion | GGUF (adaptador listo para llama.cpp); cuantizaciones específicas no disponibles |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF |

## Arquitectura y entrenamiento

El adaptador utiliza LoRA con rango r=64 y alpha=128, entrenado durante 3 épocas sobre Qwen/Qwen3-4B-Base. El conjunto de entrenamiento es un híbrido de 2.400 filas de datos estructurados de dominio más 15.000 filas de dominio de transporte y 5.000 de instrucciones generales (augmentation), lo que según el autor elevó el Domain Win Rate del 33,5% al 81,3% (+47,8 pp) manteniendo el Task Win Rate en 86,8%.

El proceso de datos incluyó un pipeline Adaption (Adaptive Data Blueprint, Hallucination Mitigation, Deduplication, Expand/Localize y Preference Pairs) y una pasada determinista de "Verified-Label Hybrid" (eval/reground_adapted.py) que, según el autor, preserva el 100% de las etiquetas verbatim de la taxonomía NASA ASRS tras detectar un 40,2% de deriva en "Primary Problem" y un 95,4% en "Contributing Factors" en los datos adaptados de forma ingenua. El dataset asociado es kongclaves/aerocause-asrs (9.562 filas, Apache-2.0).

## Capacidades

- Generación de texto conversacional y análisis estructurado de informes de incidentes.
- Codificación de causa raíz según la taxonomía NASA ASRS (11 clases de Primary Problem, 10 fases de vuelo).
- Triaje de riesgos críticos (Critical Hazard Flag).
- Debriefing operativo no punitivo.
- Razonamiento multi-paso sobre evidencia textual de informes.
- Capacidades multilingües: solo inglés declarado (existe una variante multilingual separada entrenada en en/fr/hi/es).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Codificación automática de informes ASRS: el modelo clasifica cada informe en las 11 clases oficiales de Primary Problem y las 10 fases de vuelo, reduciendo el trabajo manual de analistas de seguridad aérea.
- Triaje de riesgos críticos: identifica y marca incidentes con Critical Hazard Flag para priorizar la revisión humana en flujos de gestión de seguridad.
- Debriefing operativo no punitivo: genera resúmenes estructurados y sin sesgo punitivo a partir de narrativas de incidentes, útiles en programas de seguridad justa (just culture).
- Análisis de causa raíz asistido: descompone un incidente en factores contribuyentes y problema primario siguiendo el esquema ASRS, como apoyo a investigadores.
- Enriquecimiento de bases de datos de seguridad: procesa lotes de informes para poblar taxonomías estructuradas con etiquetas consistentes y verificadas.
- Despliegue local en entornos con requisitos de confidencialidad: al ser un adaptador de 4B con GGUF, puede ejecutarse en hardware modesto sin enviar datos sensibles a la nube.
- Prototipado rápido de asistentes de seguridad aérea: sirve como base para herramientas internas de aerolíneas u organismos reguladores gracias a su licencia Apache-2.0.

## Benchmarks y rendimiento

Datos aportados por el autor (evaluación con Gemini 3.1 Pro sobre el dominio Transportation y holdout congelado 2021-2022):

| Run | Modelo base | Config LoRA | Task WR | Domain WR | Normalised Score |
|---|---|---:|---:|---:|---:|
| AeroCause-4B-v1 | Qwen3-4B-Base | r=32, a=64, 4 ep | 87,8% | 33,5% | -0,12 |
| AeroCause-4B-v2 (este repo) | Qwen3-4B-Base | r=64, a=128, 3 ep | 86,8% | 81,3% | +1,39 |
| AeroCause-4B-Multilingual | Qwen3-4B-Base | r=64, a=128, 3 ep | 85,4% | 85,0% | +1,21 |
| AeroCause-Llama4Scout-17B-16E | Llama-4-Scout-17B-16E-Instruct | r=32, a=64, 2 ep | 72,0% | 90,5% | +1,01 |
| AeroCause-Mixtral-8x7B | Mixtral-8x7B-Instruct-v0.1 | r=64, a=128, 4 ep | 86,2% | no disponible | no disponible |
| AeroCause-Llama3.3-70B | Llama-3.3-70B-Instruct-Reference | r=8, a=8, 1 ep | 80,6% | no disponible | no disponible |

Fidelidad de etiquetas (n = 1.680 filas Task-1), según el autor:

| Métrica | Adaptive Data ingenuo | Verified-Label Hybrid |
|---|---:|---:|
| Esquema válido | 99,94% | 100,00% |
| Primary Problem preservado | 59,76% | 100,00% |
| Fase de vuelo preservada | 73,04% | 100,00% |
| Critical Hazard Flag preservado | 83,27% | 100,00% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son evaluaciones propias del autor, no verificación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA pesa 0,8 GB; el modelo base Qwen3-4B-Base requiere aproximadamente 8-9 GB en FP16 y 2,5-3,5 GB en cuantización de 4 bits, más el adaptador.
- GPU recomendadas: RTX 4090, A100, H100 para FP16; cualquier GPU consumer con 8 GB o más para cuantizaciones GGUF de 4 bits.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más usando GGUF cuantizado a 4 bits (RTX 3060, 3070, 4060, 4070, etc.).
- Opciones de despliegue: llama.cpp (adaptador GGUF incluido), PEFT con Transformers, vLLM y TGI (previa fusión del adaptador con el modelo base).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Domain WR (Transportation) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| AeroCause-4B-v2 (este) | 4B (LoRA) | no disponible | 81,3% | Apache-2.0 | Hugging Face |
| AeroCause-4B-Multilingual | 4B (LoRA) | no disponible | 85,0% | Apache-2.0 | Hugging Face |
| AeroCause-Llama4Scout-17B-16E | 17B (MoE) | no disponible | 90,5% | no disponible | Hugging Face |
| Qwen3-4B-Base (sin adaptar) | 4B | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparación se limita a la familia AeroCause del mismo autor; no se dispone de datos de modelos de terceros especializados en la misma tarea.

## Limitaciones y advertencias

- Solo soporta inglés; la variante multilingual es un repositorio separado.
- Las métricas de rendimiento son evaluaciones propias del autor (juez Gemini 3.1 Pro), sin verificación independiente; tratar con cautela.
- Riesgo de alucinación en la generación de etiquetas y racionales, mitigado según el autor por la pasada Verified-Label Hybrid, pero no eliminado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Dominio muy restringido (seguridad aérea, taxonomía ASRS); no es un modelo de propósito general.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen3-4B-Base.
- El adaptador requiere cargar el modelo base; no es un modelo autónomo.
- Longitud de contexto no especificada en la ficha; verificar en la model card de Qwen3-4B-Base antes de usarlo con informes largos.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/kongclaves/aerocause-qwen3-4b-v2-lora
- Variante multilingual: https://huggingface.co/kongclaves/aerocause-qwen3-4b-multilingual-lora
- Variante Llama-4-Scout-17B: https://huggingface.co/kongclaves/aerocause-llama4-scout-17b-lora
- Dataset: https://huggingface.co/datasets/kongclaves/aerocause-asrs
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
