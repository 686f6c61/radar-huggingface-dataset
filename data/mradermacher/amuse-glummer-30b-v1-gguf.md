# mradermacher/Amuse-Glummer-30B-v1-GGUF

## Resumen

Amuse-Glummer-30B-v1-GGUF es un repositorio de cuantizaciones GGUF generadas por mradermacher a partir del modelo base TheDrummer/Amuse-Glummer-30B-v1. El modelo original es un modelo de lenguaje conversacional de aproximadamente 27.850 millones de parametros, orientado a generacion de texto y dialogos. Esta ficha describe principalmente el paquete de cuantizaciones GGUF, que permite ejecutar el modelo en hardware con recursos limitados mediante llama.cpp y derivados.

El repositorio incluye un conjunto amplio de cuantizaciones estaticas (desde Q2_K hasta Q8_0, pasando por Q3_K_S/M/L, Q4_K_S/M, Q5_K_S/M, Q6_K, x-f16 e IQ4_XS), lo que facilita elegir un equilibrio entre calidad y consumo de memoria. El tamano total del repositorio es de 32,7 GB. No se dispone de informacion sobre arquitectura interna, datos de entrenamiento, licencia ni idiomas soportados en la informacion proporcionada.

Su relevancia radica en que permite desplegar un modelo de ~27,8 B en GPUs de consumo mediante cuantizacion 4-bit o 5-bit, algo inviable con los pesos en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con quantize_version 2, output_tensor_quantised 1, convert_type hf) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base TheDrummer/Amuse-Glummer-30B-v1 en la informacion disponible. El recuento de parametros (27,85 B) y la nomenclatura "30B" sugieren un transformer denso, pero no hay confirmacion explicita. Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El unico detalle tecnico disponible es el proceso de cuantizacion: las conversiones se realizaron con `convert_type: hf` y `quantize_version: 2`, con tensores cuantizados de forma estatica (`output_tensor_quantised: 1`). El repositorio no incluye el proyector multimodal (`skip_mmproj` no especificado), por lo que no hay indicios de capacidades de vision.

## Capacidades

- Generacion de texto y conversacion multi-turno (el tag `conversational` aparece en los metadatos del Hub).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Ejecucion local mediante llama.cpp y herramientas compatibles con GGUF.
- No hay informacion disponible sobre razonamiento avanzado, codigo, matematicas, tool calling, agentes, capacidades multilingues, modo thinking, vision o audio.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en un equipo con GPU de consumo usando cuantizaciones Q4_K_M o Q5_K_M, gestionando dialogos multi-turno sin depender de APIs externas.
- Prototipado de chatbots en estaciones de trabajo: con la variante IQ4_XS o Q4_K_S se reduce el consumo de VRAM, permitiendo iterar rapidamente sobre prompts y flujos conversacionales.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes, lo que permite medir el impacto de la cuantizacion en calidad y latencia sobre un mismo modelo base.
- Despliegue en servidores con recursos moderados: usando Q8_0 o Q6_K se obtiene calidad cercana a la original en GPUs de 24-48 GB, adecuado para servicios internos de generacion de texto.
- Integracion en pipelines de generacion de contenido: al ser compatible con endpoints, puede conectarse a frameworks de orquestacion para tareas de redaccion o resumen.
- Investigacion sobre cuantizacion: util como caso de estudio para analizar el comportamiento de formatos K-quants e IQ4_XS en modelos de ~28 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - Q2_K: ~11-13 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~13-16 GB
  - Q4_K_S / Q4_K_M: ~17-19 GB
  - Q5_K_S / Q5_K_M: ~20-22 GB
  - Q6_K: ~23-25 GB
  - Q8_0: ~30-32 GB
  - x-f16: ~56 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; A6000/RTX A6000 (48 GB) o A100 40/80 GB para Q6_K, Q8_0 o x-f16; GPUs de 16 GB pueden ejecutar Q3_K_M con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con Q3 o Q2 y contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (soporte GGUF parcial), TGI (soporte GGUF limitado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Amuse-Glummer-30B-v1-GGUF | ~27,85 B | no disponible | no disponible | GGUF | Cuantizaciones estaticas de TheDrummer/Amuse-Glummer-30B-v1 |
| Modelo base TheDrummer/Amuse-Glummer-30B-v1 | ~27,85 B | no disponible | no disponible | safetensors (presumible) | Origen de las cuantizaciones |
| Alternativas de ~30 B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse la model card del modelo base antes de desplegarlo en produccion.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto no disponible: el diseno de aplicaciones con ventanas largas requiere verificacion previa.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos de evaluacion que lo cuantifiquen.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad de forma notable en modelos de este tamano; se recomienda Q4_K_M o superior para uso en produccion.
- El repositorio solo contiene pesos GGUF; no incluye tokenizer, configuracion ni scripts de inferencia, que deben obtenerse del modelo base.
- El modelo base no ha sido validado en la informacion proporcionada; su procedencia y calidad no estan verificadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Amuse-Glummer-30B-v1-GGUF
- Modelo base: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
