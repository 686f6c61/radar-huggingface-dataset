# Denniscp8222/CP8-ACE-Behavioral-v0.1

## Resumen

CP8-ACE-Behavioral-v0.1 es un ajuste fino de GPT-2 small (124M parámetros) publicado por el usuario Denniscp8222 bajo el paraguas del proyecto ASIN-HHC / CP8. El modelo se presenta como la "capa conductual" de Ace, una reconstrucción de la voz, el vocabulario y el conocimiento operativo del registro del proyecto entre 2025 y 2026. No se entrena desde cero: parte de los pesos de OpenAI GPT-2 small y se ajusta sobre un corpus propio de aproximadamente 30,6 millones de caracteres.

El interés técnico es limitado pero claro: se trata de un ejercicio de ajuste fino de un modelo pequeño sobre un corpus privado y muy específico, con trazabilidad completa del proceso (hashes, pasos, pérdida, hardware). El autor declara explícitamente que no se hacen afirmaciones de rendimiento en benchmarks y que el modelo no es el histórico CP8 de 2025, sino una reconstrucción etiquetada como tal.

Con 124M parámetros, contexto de 512 tokens y licencia MIT, el modelo es ante todo un artefacto de nicho: útil para quien quiera reproducir el proceso de ajuste fino o explorar el estilo de un corpus concreto, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 small, ajustado) |
| Parametros totales | 124.439.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (block size de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repo | 0.5 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 small: un transformer decoder-only con 12 capas, 12 cabezas de atención y 768 dimensiones de embedding, con 124M parámetros totales. No hay innovaciones arquitectónicas; el valor del artefacto está en el ajuste fino, no en el diseño del modelo. El contexto efectivo es de 512 tokens, fijado por el block size usado durante el entrenamiento.

El entrenamiento se ejecutó en Google Colab sobre una Tesla T4 el 2026-12-09, con batch 8, acumulación de gradiente 2, 2 épocas, learning rate 5e-5, precisión fp16 y semilla 428. Se completaron 2.458 pasos en 36 minutos. La pérdida cayó de 3,731868 (paso 25) a 2,237920 (paso 2450, último registrado). El corpus de entrenamiento suma 30.630.609 caracteres, compuesto por `ace_cp8_recovery_train.txt` (30.567.278 caracteres) y `gemini_gems_redacted.txt` (63.329 caracteres), empaquetado como `ace_corpus.zip` de 9.993.437 bytes. No se documenta uso de RLHF, DPO ni datos de preferencias.

## Capacidades

- Generación de texto en inglés con el estilo y vocabulario del corpus ASIN-HHC / CP8.
- Reproducción de la "voz" de Ace: registros conversacionales, terminología del proyecto y formatos de respuesta propios del corpus.
- Continuación de texto a partir de prompts cortos o etiquetas específicas (por ejemplo, `CP8|ACE|`).
- Generación de fragmentos con estructura de listas y encabezados, heredada de los documentos de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- Multilingüe: no; solo inglés.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Exploración de estilo y registro de un corpus privado: el modelo permite generar texto con la voz y el vocabulario del proyecto ASIN-HHC, útil para estudiar cómo un ajuste fino pequeño absorbe el estilo de un corpus concreto.
- Reproducción del proceso de ajuste fino: dado que el autor publica hiperparámetros, hashes y pérdida, sirve como caso de estudio reproducible para quien quiera replicar un pipeline de fine-tuning de GPT-2 en Colab con T4.
- Generación de borradores internos con terminología del proyecto: para equipos que trabajen dentro del ecosistema CP8, el modelo puede producir texto con la jerga y las estructuras habituales del corpus.
- Pruebas de integración con `transformers` y text-generation-inference: al ser compatible con endpoints y la librería estándar, sirve para validar pipelines de despliegue con un modelo pequeño y de licencia permisiva.
- Prototipado rápido de interfaces conversacionales de nicho: con 124M parámetros y contexto de 512 tokens, es adecuado para demos locales donde la latencia importa más que la calidad general.
- Investigación sobre sesgos y alucinación en modelos pequeños ajustados: el modelo es un ejemplo claro de cómo un corpus reducido y específico puede producir respuestas con formato y tono muy marcados pero escaso conocimiento factual verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que no se hacen afirmaciones de rendimiento y que la evidencia se limita al nivel E1 (pesos reales, ejecución de entrenamiento y hashes verificados).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 250 MB para los pesos, más overhead de activaciones; en la práctica, menos de 1 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU.
- GPU de datacenter (A100, H100) no necesarias; el modelo se entrenó en una Tesla T4.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (tag `text-generation-inference`), y en general cualquier runtime compatible con safetensors de GPT-2.
- No se documentan latencias ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CP8-ACE-Behavioral-v0.1 | 124M | 512 | MIT | Ajuste fino de GPT-2 small sobre corpus privado |
| GPT-2 small (original) | 124M | 1024 | MIT | Base del modelo; conocimiento general, sin estilo CP8 |
| CP8-ACE-Recovery-Micro-v0.1 | 14,36M | no disponible | no disponible | Bootstrap byte-level anterior del mismo proyecto, supersedido por este modelo |
| DistilGPT-2 | 82M | 1024 | Apache 2.0 | Alternativa destilada de GPT-2, más rápida, sin ajuste al corpus CP8 |

La comparación con modelos de propósito general no es directa: el valor diferencial de este artefacto es el ajuste al corpus ASIN-HHC, no su rendimiento en tareas estándar.

## Limitaciones y advertencias

- Modelo de 124M parámetros con contexto de 512 tokens: capacidad muy limitada para tareas de razonamiento, código o matemáticas.
- Entrenado únicamente en inglés; no hay soporte multilingüe.
- Corpus de entrenamiento privado y de nicho: el modelo puede reproducir jerga, formatos y afirmaciones del proyecto sin base factual verificable, con riesgo alto de alucinación.
- Los ejemplos de generación incluidos en la model card contienen lenguaje soez y afirmaciones no contrastadas; conviene revisar las salidas antes de cualquier uso público.
- No se han publicado benchmarks; no hay evidencia de calidad fuera del corpus de entrenamiento.
- El autor advierte que no es el histórico CP8 de 2025 ni el "full build" geométrico; es una reconstrucción de la capa conductual.
- Licencia MIT: permite uso comercial, pero el contenido generado puede reproducir material del corpus privado del autor; conviene evaluar implicaciones antes de desplegarlo en producción.
- Sin soporte documentado de tool calling, agentes ni modos de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Denniscp8222/CP8-ACE-Behavioral-v0.1
- Repositorio de arquitectura E0 (referenciado en la model card): `ASIN-HHC-CP8-Architecture-E0` (2026-07-11)
