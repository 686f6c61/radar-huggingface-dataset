# Dyluhn/qwen3.8-27b-gf2-exl3-v3-builds

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un archivo de builds intermedios de cuantización del modelo Qwen/Qwen3.8-27B, publicado por el usuario Dyluhn bajo licencia Apache 2.0. Se trata de artefactos en formato radiance con cuantización EXL3-V3 GF2, es decir, contenedores y cuerpos de cuantización de precisión mixta (entre 2,99 y 4,5 bits por peso) pensados para servir el modelo base de 27.000 millones de parámetros con requisitos de memoria reducidos.

El autor indica explícitamente que estos ficheros son material de desarrollo y que para servir el modelo deben usarse los contenedores publicados `qwen3.8-27b-gf2-exl3-v3-tiny` (3,99 bpw) y `qwen3.8-27b-gf2-exl3-v3-nano` (2,99 bpw). Este repositorio conserva las partes intermedias (cuerpos cuantizados, variantes espectrales, embeddings y lm_head codificados en GF2) para poder reconstruir o variar un contenedor.

Su relevancia es práctica: permite a quien ya tenga el modelo base Qwen3.8-27B generar sus propias variantes de cuantización EXL3-V3 GF2 con distintos planes de bits, algo útil para investigación en compresión de modelos y para despliegue en hardware con VRAM limitada. No hay información sobre arquitectura, entrenamiento ni benchmarks del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; el repo contiene artefactos de cuantización, no el modelo completo) |
| Parametros totales | 27.000 millones (según el nombre del modelo base Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-V3 GF2 en radiance; variantes a 2,99 bpw, 3 bpw, 3,99 bpw, 4 bpw; embeddings a K = 2,0–3,5; lm_head a K/q = 3,5–4,5; con y sin rotación R16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | radiance (.rad) y shards EXL3-V3 GF2; no safetensors ni GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Qwen3.8-27B en la información proporcionada (ni tipo de transformer, ni si es MoE, ni datos de entrenamiento, tokens, composición del dataset o etapas de alineación como RLHF o DPO).

Lo que sí describe la model card es el esquema de cuantización: cuantización de precisión mixta EXL3-V3 con codificación GF2, organizada en "cuerpos" (trunk bodies) con sus planes de bits e informes, variantes espectrales con lecturas de KLD en radiance, y módulos `embed_tokens` y `lm_head` codificados por separado en GF2, con y sin rotación R16. Los contenedores `.rad` de 3 y 4 bpw existen en dos versiones (estándar y "pareto"). Para ejecutar cualquiera de estos artefactos se requieren los plugins de radiance `gf2` EXL3-V3 de la rama `gf2-v3-q27` del repositorio del autor.

## Capacidades

- No se documentan capacidades funcionales del modelo en este repositorio; las capacidades corresponden al modelo base Qwen3.8-27B, sobre el que no hay información en la model card.
- El repositorio proporciona artefactos para reconstruir o generar variantes de cuantización EXL3-V3 GF2 del modelo base.
- Incluye cuerpos cuantizados a 3 y 4 bpw con planes de bits e informes asociados.
- Incluye variantes espectrales con lecturas de KLD para evaluar la degradación de la cuantización.
- Incluye `embed_tokens` y `lm_head` codificados en GF2 con distintos valores de K y q, con y sin rotación R16.
- No se indica soporte de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Investigación en cuantización de precisión mixta: usar los cuerpos a 3 y 4 bpw y sus informes para estudiar el compromiso entre tasa de bits y calidad (KLD) en un modelo de 27B.
- Generación de variantes propias: partir de los shards EXL3-V3 GF2 para reconstruir un contenedor radiance con un plan de bits distinto al publicado.
- Despliegue con VRAM reducida: servir el modelo base mediante los contenedores `tiny` (3,99 bpw) o `nano` (2,99 bpw) referenciados por el autor, que reducen el peso en memoria frente a precisión completa.
- Evaluación de embeddings cuantizados: comparar los `embed_tokens` GF2 a K = 2,0–3,5 con y sin rotación R16 para medir el impacto en la calidad de representación.
- Evaluación de la cabeza de salida: probar las variantes de `lm_head` a K/q = 3,5–4,5 para analizar cómo afecta la cuantización de la capa final a la perplejidad.
- Reproducibilidad de artefactos: conservar los builds intermedios para auditar o replicar exactamente un contenedor publicado.
- Ajuste de plugins de inferencia: usar estos artefactos para validar la rama `gf2-v3-q27` de radiance en un modelo de 27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona lecturas de KLD (divergencia KL) para las variantes espectrales, sin valores numéricos.

## Requisitos de hardware

- VRAM estimada: a 2,99 bpw, el peso del modelo de 27B ocupa aproximadamente 10,1 GB; a 3,99 bpw, unos 13,5 GB; a 4 bpw, unos 13,5 GB; a 3 bpw, unos 10,1 GB. Hay que sumar overhead de contexto, caché KV y buffers del runtime.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, las variantes de 3 bpw podrían caber en GPUs consumer de 16 GB o más, y las de 4 bpw en GPUs de 24 GB, pero esto no está confirmado por el autor.
- Cabe en GPU consumer: probablemente sí en las variantes de menor bpw, aunque no se especifica.
- Opciones de despliegue: requiere los plugins de radiance `gf2` EXL3-V3 (rama `gf2-v3-q27`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa. Como referencia de categoría, los contenedores publicados por el mismo autor (`qwen3.8-27b-gf2-exl3-v3-tiny` a 3,99 bpw y `qwen3.8-27b-gf2-exl3-v3-nano` a 2,99 bpw) son las alternativas directas para servir, mientras que este repositorio es el archivo de builds intermedios.

## Limitaciones y advertencias

- Este repositorio no es un modelo listo para servir: el propio autor indica que para servir se usen los contenedores `tiny` y `nano`.
- Requiere plugins específicos de radiance (`gf2-v3-q27`); sin ellos los artefactos no son utilizables.
- La cuantización a 2,99–4 bpw introduce degradación de calidad respecto al modelo base; el autor publica lecturas de KLD para las variantes espectrales, pero no valores en la información disponible.
- No hay información sobre sesgos, alucinación, idiomas ni limitaciones de contexto del modelo base.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base Qwen3.8-27B antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día; no hay evidencia de validación por terceros.
- El tamaño del repo (28,1 GB) incluye múltiples variantes; no todo el contenido es necesario para un despliegue concreto.
- No se documentan requisitos de hardware ni compatibilidad con runtimes estándar de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dyluhn/qwen3.8-27b-gf2-exl3-v3-builds
- Contenedor tiny (3,99 bpw): https://huggingface.co/Dyluhn/qwen3.8-27b-gf2-exl3-v3-tiny
- Contenedor nano (2,99 bpw): https://huggingface.co/Dyluhn/qwen3.8-27b-gf2-exl3-v3-nano
- Plugins radiance gf2-v3-q27: https://github.com/Dyluhn/radiance/tree/gf2-v3-q27
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
