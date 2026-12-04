# BananaMind/BananaMind-2.6-Pro-Preview-Private

## Resumen

BananaMind-2.6-Pro-Preview-Private es un modelo de lenguaje causal de tipo base, desarrollado por BananaMind, que se presenta como una versión preliminar y privada (acceso restringido) de la familia BananaMind 2.6 Pro. Con 139.893.696 parámetros (aproximadamente 140 millones), se posiciona en la categoría de modelos pequeños (small language models) y se distribuye como un fine-tune del modelo BananaMind-2.5-Pro. Su propósito declarado es la generación de texto en inglés, con un enfoque técnico en atención nativa dispersa (native sparse attention, NSA) y soporte de contexto largo de hasta 32k tokens.

La relevancia del modelo reside en su combinación de tamaño reducido, contexto extendido y una arquitectura personalizada que requiere `trust_remote_code`. Esto lo hace interesante para escenarios de despliegue con recursos limitados donde se necesita manejar documentos largos, aunque su naturaleza de "preview" y su licencia comunitaria restrictiva limitan su uso en producción sin una evaluación adicional.

El modelo se publica bajo la licencia `bananamind-community-license-1.0` y solo declara soporte para inglés. El acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de poder descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención nativa dispersa (NSA), arquitectura personalizada (`custom-code`) |
| Parametros totales | 139.893.696 (≈140M) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32k tokens (según tags: `32k-context`, `long-context`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | bananamind-community-license-1.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal con una innovación destacable: atención nativa dispersa (native sparse attention, NSA), según los tags del repositorio. Esta técnica está orientada a reducir el coste computacional de la atención en secuencias largas, lo que explica el soporte declarado de 32k tokens de contexto. El modelo requiere código personalizado (`trust_remote_code`) para cargarse, lo que indica que la arquitectura no es estándar en transformers y depende de implementaciones propias del autor.

El modelo es un fine-tune de BananaMind-2.5-Pro, según los metadatos de `base_model`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o destilación. El tag `distilled` sugiere que se empleó destilación en algún punto del pipeline, pero no se detalla el proceso. Tampoco hay información sobre la tokenización más allá del tag `digit-tokenizer`, que indica un tratamiento específico de dígitos.

## Capacidades

- Generación de texto en inglés como modelo base (no ajustado para instrucciones, según el tag `base-model`).
- Manejo de contexto largo de hasta 32k tokens, adecuado para documentos extensos.
- Atención nativa dispersa (NSA) para eficiencia en secuencias largas.
- Tokenizador con tratamiento específico de dígitos (`digit-tokenizer`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (solo inglés declarado).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Procesamiento de documentos largos: el modelo puede ingerir hasta 32k tokens en una sola pasada, lo que permite resumir o extraer información de contratos, informes o artículos extensos sin fragmentación.
- Generación de texto asistida en inglés: como modelo base, es adecuado para fine-tuning posterior en tareas específicas de redacción, completado o paráfrasis.
- Experimentación con atención dispersa: investigadores pueden estudiar el comportamiento de NSA en un modelo de 140M parámetros, con un coste de hardware muy bajo.
- Prototipado rápido en entornos con recursos limitados: su tamaño permite iterar en GPU de consumo, útil para validar pipelines antes de escalar a modelos mayores.
- Análisis de logs o trazas largas: la ventana de 32k facilita el procesamiento de registros extensos en tareas de clasificación o extracción.
- Base para destilación o fine-tuning en dominios concretos: al ser un modelo pequeño y base, sirve como punto de partida para adaptaciones especializadas en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ≈140M parámetros; en fp16 requiere aproximadamente 0,3 GB de pesos, y en fp32 unos 0,6 GB. Con overhead de activaciones y contexto de 32k, la VRAM necesaria puede aumentar de forma notable, aunque sigue siendo moderada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer con al menos 4-8 GB de VRAM, dependiendo de la longitud de contexto y la precisión.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía principal; no se confirma soporte para vLLM, llama.cpp, Ollama o TGI, y la arquitectura personalizada probablemente requiera adaptaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BananaMind-2.6-Pro-Preview-Private | ≈140M | 32k | bananamind-community-license-1.0 | Gated en Hugging Face |
| BananaMind-2.5-Pro (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de ≈140M (p. ej., GPT-2 small, Pythia-160M) | 124M–160M | 1k–2k | MIT / Apache 2.0 | Públicas |

La comparativa con modelos de la misma categoría es limitada porque no se han publicado datos de rendimiento de BananaMind-2.6-Pro-Preview-Private. Frente a modelos pequeños de referencia como GPT-2 small o Pythia-160M, la diferencia principal es la ventana de contexto de 32k y la atención dispersa, aunque la licencia restrictiva y el acceso gated reducen su atractivo frente a alternativas de licencia permisiva.

## Limitaciones y advertencias

- Modelo base: no está ajustado para instrucciones, por lo que puede producir respuestas incoherentes en formato conversacional sin fine-tuning.
- Solo inglés declarado: no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Riesgo de alucinación: como todo modelo generativo, puede inventar hechos, especialmente en contextos largos.
- Licencia restrictiva: `bananamind-community-license-1.0` puede imponer condiciones al uso comercial; es necesario revisar el texto completo antes de usarlo en producción.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la automatización de descargas.
- Arquitectura personalizada: depende de `trust_remote_code`, lo que implica revisar el código remoto por motivos de seguridad y compatibilidad.
- Versión preview: al ser una versión preliminar y privada, puede contener comportamientos no documentados y no se garantiza su mantenimiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a alternativas.
- Sesgos conocidos: no disponibles, pero al entrenarse presumiblemente con datos web en inglés, es probable que herede sesgos de ese corpus.

## Enlaces

- Hugging Face: https://huggingface.co/BananaMind/BananaMind-2.6-Pro-Preview-Private
- Modelo base: https://huggingface.co/BananaMind/BananaMind-2.5-Pro
