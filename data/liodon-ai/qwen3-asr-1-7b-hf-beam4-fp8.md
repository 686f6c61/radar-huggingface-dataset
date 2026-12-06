# liodon-ai/Qwen3-ASR-1.7B-hf-beam4-FP8

## Resumen

Qwen3-ASR-1.7B-hf-beam4-FP8 es una version cuantizada en FP8 del modelo de reconocimiento automatico del habla (ASR) bosonai/Qwen3-ASR-1.7B-hf-beam4, publicada por el usuario liodon-ai en Hugging Face. El modelo base deriva de la familia Qwen3-ASR de 1.7B parametros, orientada a transcripcion de audio a texto, y esta version aplica cuantizacion de pesos en float8 (formato e4m3) con escala por canal de salida, replicando la matematica de `Float8WeightOnlyConfig` de torchao.

La relevancia de esta publicacion es practica: reduce el peso de los parametros lineales a 8 bits para facilitar el despliegue en hardware con memoria limitada, manteniendo una similitud coseno de 1.0 frente a la referencia previa a la cuantizacion segun la model card. El repositorio ocupa 2.7 GB y contiene 2.350.168.064 parametros en formato safetensors.

Se trata de una ficha de cuantizacion, no de un modelo nuevo: el autor no aporta datos propios de entrenamiento, benchmarks ni evaluacion extendida. La informacion disponible se limita a la metodologia de cuantizacion y al procedimiento de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para ASR (derivada de Qwen3-ASR), pesos lineales cuantizados a FP8 |
| Parametros totales | 2.350.168.064 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float8 e4m3 weight-only, escala por canal de salida (amax(|w|) / 448) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (float8_e4m3fn para pesos, float32 para escalas) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR de la familia Qwen3-ASR con 1.7B parametros nominales (2.350.168.064 parametros reales en safetensors). Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento de solo pesos sobre cada capa `nn.Linear`, convirtiendo los pesos a float8 e4m3 con una escala por canal de salida calculada como amax(|w|) / 448, la misma formulacion que `Float8WeightOnlyConfig` de torchao.

La particularidad tecnica es el formato de serializacion: torchao usa una subclase `Float8Tensor` que `save_pretrained` y safetensors no pueden serializar, por lo que el autor almacena cada peso como dos tensores planos, `<key>` en float8_e4m3fn y `<key>_scale` en float32, y proporciona un script `load_fp8.py` con la funcion `load_fp8_state_dict` para reconstruir el state dict y cargarlo con `strict=True`. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO, ya que corresponden al modelo base y no se reproducen aqui.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto), heredado del modelo base Qwen3-ASR.
- El sufijo "beam4" del modelo de origen sugiere decodificacion por busqueda en haz con ancho 4, orientada a mejorar la calidad de transcripcion.
- La model card menciona tipos de tarea ASR y TTS-2 en el contexto de la comprobacion de recarga, lo que apunta a que el modelo base cubre tanto transcripcion como sintesis de voz; no se detalla el alcance exacto.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo puede convertir audio de reuniones en texto para generar resumenes posteriores; la cuantizacion FP8 reduce la memoria necesaria para servirlo junto a otros componentes del pipeline.
- Subtitulado automatico de video: integrado en un pipeline de procesamiento por lotes, permite generar subtitulos a partir de pistas de audio; el formato FP8 facilita ejecutar varias instancias en una sola GPU.
- Atencion al cliente con voz: transcripcion de llamadas o mensajes de voz en sistemas de soporte, donde el ahorro de VRAM permite co-ubicar el ASR con el modelo de lenguaje de respuesta.
- Archivado y busqueda de contenido hablado: conversion de grabaciones (podcasts, entrevistas) a texto indexable; el menor peso del modelo abarata el procesamiento masivo.
- Accesibilidad: generacion de transcripciones en directo para personas con discapacidad auditiva en entornos con hardware modesto.
- Prototipado e investigacion en ASR: punto de partida cuantizado para experimentar con decodificacion beam search y evaluar el impacto de FP8 en la calidad de transcripcion, dado que el autor reporta igualdad de transcripcion frente a la referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la comprobacion de recarga: similitud coseno de 1.0 frente a la referencia previa a la cuantizacion, con igualdad de transcripcion para tareas ASR y misma duracion en TTS-2.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 2.7 GB en FP8; en la practica se necesita algo mas para activaciones, cache de atencion y el codificador de audio, por lo que un presupuesto de 4-6 GB de VRAM es razonable, aunque no se documenta oficialmente.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPUs de consumo con 8 GB o mas.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060/4060 de 8 GB en adelante, aunque no esta verificado por el autor.
- Opciones de despliegue: carga mediante `transformers` con el script `load_fp8.py` incluido. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el formato float8 e4m3 con tensores de escala separados puede no ser compatible directamente con esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liodon-ai/Qwen3-ASR-1.7B-hf-beam4-FP8 | 2.350.168.064 | no disponible | safetensors FP8 | no disponible | Hugging Face |
| bosonai/Qwen3-ASR-1.7B-hf-beam4 (origen) | 2.350.168.064 | no disponible | safetensors (precision original) | no disponible | Hugging Face |
| Whisper large-v3 (referencia ASR) | 1.550 millones | 30 s de audio por ventana | safetensors, GGUF | MIT | Hugging Face, ecosistema amplio |

La comparacion con Whisper large-v3 se incluye como referencia de categoria ASR; no se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio sin descargas ni likes y publicado por un usuario no verificado; no hay evidencia de uso en produccion.
- Licencia no especificada: no se puede confirmar el uso comercial. La licencia del modelo base (bosonai/Qwen3-ASR) debe consultarse antes de desplegar.
- La cuantizacion FP8 weight-only puede degradar la calidad en casos limite aunque el autor reporte similitud 1.0; no hay evaluacion independiente.
- El formato de pesos no es estandar: requiere el script `load_fp8.py` y no carga con `from_pretrained` convencional sin pasos adicionales.
- No se documentan sesgos, cobertura de idiomas ni tasas de alucinacion en transcripcion.
- El modelo base es de 1.7B parametros: su calidad en audio ruidoso o con acentos marcados sera inferior a la de sistemas ASR de mayor tamano.
- La fecha de creacion del repositorio (2026-12-06) no coincide con la informacion publica de la familia Qwen3-ASR; conviene verificar la procedencia antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liodon-ai/Qwen3-ASR-1.7B-hf-beam4-FP8
- Modelo base: https://huggingface.co/bosonai/Qwen3-ASR-1.7B-hf-beam4
