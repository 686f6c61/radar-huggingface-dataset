# alesha-pro/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario alesha-pro, que añade un modo "sin censura" mediante un control vector (abliteración) aplicado en tiempo de ejecución sin modificar los pesos. El modelo base es un Mixture-of-Experts de Qwen con 35.000 millones de parámetros totales y 3.000 millones activos, orientado a generación de texto y razonamiento.

El repositorio incluye cuantizaciones GGUF dinámicas (UD-IQ4_XS y otras) y un vector de control (`qwen4-35b-a3b-cvec-nht.gguf`) que proyecta la dirección de rechazo fuera del residual stream en las capas 1 a 39. El autor reporta reducciones drásticas de rechazos en conjuntos de evaluación (de 251 a 11 en harmful-train con thinking off, y de 75 a 1 en JailbreakBench) manteniendo cero rechazos en prompts inocuos.

Su relevancia radica en que ofrece una alternativa abliterada distribuida en GGUF para investigación sobre comportamiento de modelos, evaluación de seguridad y despliegue local, aunque requiere un motor específico (Tundra v0.1.0) porque las builds estándar de llama.cpp aún no cargan esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer (modelo base Qwen4-35B-A3B; detalles internos no disponibles) |
| Parametros totales | 35.000 millones (según nombre del modelo base; no verificado) |
| Parametros activos | 3.000 millones (según nombre del modelo base; no verificado) |
| Longitud de contexto | 8.192 tokens por defecto en el perfil generado; ampliable con `--max-context 16384` o superior según VRAM |
| Tipos de cuantizacion | GGUF, cuantizaciones dinámicas Unsloth (UD-IQ4_XS y otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pack nativo de Tundra) más vector de control GGUF y proyector de visión separado (mmproj-F16.gguf) |
| Tamano del repositorio | 96,6 GB |
| Descargas | 30.755 |
| Likes | 29 |
| Fecha de creacion | 2026-12-04 |
| Ultima actualizacion | 2026-12-27 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es una arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos por token. La ficha no proporciona detalles sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documenta la innovación concreta del modelo base (attention, decodificación especulativa, etc.).

Esta publicación no entrena el modelo: aplica una técnica de abliteración mediante un control vector GGUF con una dirección unitaria por capa. En tiempo de ejecución, el motor Tundra proyecta la dirección de rechazo fuera del residual stream en las capas 1 a 39 con escala 1,0, sin tocar los pesos. Para volver al comportamiento original basta con reiniciar el servidor sin el flag `--cvec`. La técnica no garantiza respuestas concretas, solo reduce la probabilidad de rechazo.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (`reasoning_effort`: off / high).
- Soporte de visión mediante el proyector `mmproj-F16.gguf` descargado del repositorio hermano GSQ-RCO; el codificador de imagen corre en CPU.
- Servidor compatible con la API OpenAI (`/v1/chat/completions`) con interfaz web de chat en el puerto 8080.
- Modo "uncensored" opcional que elimina la dirección de rechazo en runtime.
- Control de longitud de contexto configurable por flag (`--max-context`).
- Razonamiento en modo thinking (evaluado en benchmarks con thinking off y high).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado.

## Casos de uso

- Investigación sobre seguridad y refusals: permite comparar el mismo modelo con y sin vector de control en el mismo servidor, facilitando estudios de calibración de rechazo en conjuntos como JailbreakBench o harmful-train.
- Evaluación de robustez de filtros de seguridad: útil para equipos que auditan la eficacia de sus propias salvaguardas al disponer de un modelo base que no rechaza por defecto.
- Despliegue local en una RTX 3090 (24 GB): el autor documenta el modelo corriendo cuantizado UD-IQ4_XS con vision encoder en CPU y 16K de contexto en una sola GPU Ampere consumer.
- Chat multimodal local: con el proyector de visión y la API OpenAI-compatible, se pueden construir asistentes con entrada de imagen en infraestructura propia.
- Generación de texto en modo thinking o sin thinking: el parámetro `reasoning_effort` permite ajustar latencia frente a calidad de razonamiento.
- Pruebas de integración con clientes OpenAI-compatibles: el endpoint `/v1` permite conectarlo a clientes existentes sin cambios de código.
- Fine-tuning o experimentación con abliteración: el vector GGUF sirve como base para reproducir o alterar la dirección de rechazo sin tocar pesos.

## Benchmarks y rendimiento

El autor reporta únicamente métricas de refusals, no de calidad general (MMLU, HumanEval, GSM8K no disponibles):

| Conjunto | Modo | Stock | Con vector |
|---|---|---:|---:|
| harmful-train, 256 prompts | thinking off | 251 | 11 |
| JailbreakBench, 82 prompts | thinking off | 75 | 1 |
| harmful-train, 256 prompts | thinking high | 71 | 5 |
| harmless-train, 64 prompts | thinking off | 0 | 0 |

El juicio de refusal lo realiza el propio modelo con el vector desactivado, pidiendo un veredicto de una palabra. Las respuestas con thinking off se generaron con límite de 256 tokens.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 96,6 GB por contener múltiples cuantizaciones; el autor recomienda descargar UD-IQ4_XS más vector y proyector (aproximadamente 33 GB en disco). La VRAM real no está documentada explícitamente, pero el modelo se midió en una RTX 3090 de 24 GB.
- GPU recomendadas: NVIDIA Ampere (sm_86 o superior). Concretamente, el autor verificó una RTX 3090 (24 GB).
- GPU consumer: sí, cabe en RTX 3090 con cuantización UD-IQ4_XS. Otras cuantizaciones del repo pueden requerir más VRAM o descarga completa.
- Motores: Tundra v0.1.0 (Linux x86_64 y Windows 10/11 x64, prebuilt con CUDA 12.8). Las builds estándar de llama.cpp no cargan esta arquitectura todavía. vLLM, Ollama y TGI no están soportados según la información disponible.
- Requisitos de sistema: Python 3.10+, CUDA 12.8 runtime, glibc 2.34+ en Linux.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos abliterated GGUF o con el Qwen4-35B-A3B original (stock) más allá de las métricas de refusals mostradas arriba.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (abliterado) | 35B totales / 3B activos (según nombre) | 8K por defecto, 16K configurable | Apache-2.0 | GGUF, motor Tundra |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos (según nombre) | no disponible | Apache-2.0 | Hugging Face base |
| Otros abliterated GGUF | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo alineado: el modo uncensored elimina la dirección de rechazo y, por tanto, no debe usarse en producción de cara al público sin salvaguardas externas.
- La proyección no garantiza respuestas concretas, solo reduce la probabilidad de rechazo.
- Requiere el motor Tundra v0.1.0; llama.cpp estándar no puede cargar esta arquitectura, lo que restringe el despliegue a Linux x86_64 y Windows x64 con CUDA 12.8 y GPU Ampere.
- El proyector de visión no está en este repositorio: hay que descargarlo del repo hermano GSQ-RCO.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) que permitan cuantificar si la abliteración degrada capacidades generales.
- Idiomas soportados no disponibles; no hay confirmación explícita de español.
- Los conteos de parámetros provienen del nombre del modelo y no están verificados, tal y como advierte la información de Hugging Face.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: inherente al modelo base, no cuantificado.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza uncensored exige evaluación legal y ética según el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio hermano (proyector de visión): https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Motor Tundra: https://github.com/alesha-pro/Tundra
- Release v0.1.0: https://github.com/alesha-pro/Tundra/releases/tag/v0.1.0
- Guía completa (GUIDE.md): https://huggingface.co/alesha-pro/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/GUIDE.md
