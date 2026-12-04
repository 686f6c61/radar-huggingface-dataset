# cenkierpiotr/Przetargi-PL-4B

## Resumen

Przetargi-PL-4B es un modelo de lenguaje especializado de 4.022 millones de parámetros desarrollado por el usuario independiente cenkierpiotr, construido mediante un ajuste fino QLoRA de 4 bits sobre la base unsloth/Qwen3-4B. Su única finalidad es transformar anuncios de contratación pública polaca (BZP y TED) en objetos JSON con un esquema fijo de 13 claves, verificables de forma determinista. Resuelve un problema concreto: la extracción fiable de datos estructurados de documentos largos y no estructurados, donde los modelos generalistas fallan al romper el contrato JSON o al inventar subclaves.

El modelo se entrenó sobre 1928 anuncios rigurosamente depurados, cubriendo sectores como TI, ciberseguridad, construcción, medicina, transporte, energía, educación y telecomunicaciones. Cada etiqueta pasó una verificación determinista de ausencia de alucinaciones numéricas y una normalización de fechas a formato ISO. Su ventana de contexto es de 20.000 tokens, suficiente para procesar anuncios completos sin truncamientos.

Es relevante ahora porque demuestra que un modelo pequeño de 4B, ejecutable en local con 4-6 GB de VRAM en cuantización GGUF Q4_K_M, supera a modelos open-weights mucho mayores en una tarea de extracción estructurada cuando se evalúa con un validador estricto. El autor reporta un 98,8 % de JSON válidos y un 96,5 % de aprobación del validador v2 en un conjunto fuera de distribución de 85 anuncios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B), ajuste QLoRA 4 bits |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 20.000 tokens |
| Tipos de cuantizacion | BF16, LoRA, GGUF (incluye Q4_K_M) |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3-4B, un transformer decoder-only de 4B parámetros, y se ajusta con QLoRA de 4 bits con r=32 y alpha=64. El conjunto de entrenamiento consta de 1928 anuncios de contratación pública polaca, balanceados por sector y sometidos a un proceso de limpieza riguroso: verificación determinista de que no se introducen números alucinados y normalización de todas las fechas al formato ISO. La tarea de entrenamiento es la generación de un objeto JSON con un esquema fijo de 13 claves, lo que convierte el problema en una extracción estructurada con contrato verificable.

La innovación principal no reside en la arquitectura, sino en el enfoque de evaluación y en la disciplina de los datos: el autor emplea un validador determinista v2 que comprueba la conformidad completa del JSON, no solo su validez sintáctica. El modelo está diseñado para citar la fuente de cada hecho extraído dentro del documento, sin emitir opiniones ni decisiones de negocio. El autor menciona el desarrollo paralelo de un modelo de decisión independiente para la cualificación GO / NO-GO.

## Capacidades

- Extracción de datos estructurados: convierte anuncios de contratación pública polaca en JSON con esquema fijo de 13 claves.
- Generación de JSON válido: 98,8 % de JSON sintácticamente válidos en el conjunto OOD-85.
- Cumplimiento de validador determinista: 96,5 % de aprobación completa del validador v2 en OOD-85.
- Extracción de campos críticos de negocio: 100 % en número de referencia (84/84), fecha de publicación (84/84), plazo de presentación de ofertas (84/84) y garantía (24/24) según el autor.
- Procesamiento de documentos largos: contexto de 20.000 tokens para anuncios completos.
- Referencia a fuentes: indica la ubicación de cada dato extraído en el documento.
- Capacidades multilingües: limitadas al polaco.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales: modo de extracción con esquema JSON estricto; sin visión ni audio.

## Casos de uso

- Automatización de departamentos de licitación: el modelo extrae en segundos condiciones clave, plazos, garantías, penalizaciones y banderas rojas de anuncios BZP y TED, sustituyendo la revisión manual de documentos de varias páginas.
- Integración en ERP/CRM para software houses e integradores: actúa como parser fiable en pipelines internos, alimentando bases de datos con campos normalizados y fechas ISO.
- Despliegue on-premise en entornos con requisitos de soberanía del dato: al ejecutarse en local desde 4-6 GB de VRAM en GGUF Q4_K_M o en una RTX 3060 de 12 GB, evita el envío de documentos a APIs en la nube.
- Procesamiento masivo de anuncios: su bajo coste de inferencia frente a modelos en la nube permite procesar volúmenes altos de licitaciones diarias sin costes variables de API.
- Construcción de agentes de licitación: sirve como extractor determinista dentro de un pipeline mayor, donde un modelo de decisión separado evalúe la cualificación GO / NO-GO a partir del JSON extraído.
- Verificación y auditoría de contratos: el JSON con referencias a la fuente permite auditar cada dato extraído y detectar discrepancias en los pliegos.
- Investigación sobre extracción estructurada: caso de estudio de ajuste fino de un modelo pequeño que supera a modelos mayores en una tarea de contrato estricto.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente) en el conjunto fuera de distribución BZP/TED OOD-85 (N=85), prompt zero-shot idéntico:

| Metrica | Przetargi-PL-4B | GLM-5.3 | Qwen 3.8 27B |
|---|---|---|---|
| JSON valido (%) | 98,8 | 55,3 | 29,4 |
| Aprobacion validador v2 (%) | 96,5 | 0,0 | 0,0 |

Campos críticos en OOD-85 según el autor:

| Campo | Acierto |
|---|---|
| meta.numer_referencyjny | 100,0 % (84/84) |
| meta.data_publikacji | 100,0 % (84/84) |
| terminy.skladanie_ofert | 100,0 % (84/84) |
| finanse.wadium | 100,0 % (24/24) |

El autor atribuye el fallo de los modelos mayores a la inclusión de texto extra tras la llave de cierre (`Extra data`) y a la invención de nombres de subclaves y formatos de fuente, lo que los descalifica en pipelines automáticos sin ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia: 4-6 GB en GGUF Q4_K_M; aproximadamente 8-9 GB en BF16.
- GPU recomendadas: RTX 3060 de 12 GB o superior para cuantizaciones GGUF; A100 o H100 para despliegues en BF16 con mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB y modelos superiores con cuantización GGUF Q4_K_M.
- Opciones de despliegue: vLLM, Ollama, llama.cpp y transformers (según los tags del modelo).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JSON valido (OOD-85) | Validador v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Przetargi-PL-4B | 4,02B | 20.000 | 98,8 % | 96,5 % | Apache 2.0 | Hugging Face |
| Qwen 3.8 27B | 27B (aprox.) | no disponible | 29,4 % | 0,0 % | no disponible | open-weights |
| GLM-5.3 | no disponible | no disponible | 55,3 % | 0,0 % | no disponible | open-weights |

La comparación se limita a los datos aportados por el autor; no se dispone de información independiente sobre los modelos alternativos ni de sus especificaciones completas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; el entrenamiento se limita al dominio de contratación pública polaca.
- Riesgo de alucinación: el autor declara verificación determinista contra alucinaciones numéricas en el conjunto de entrenamiento, pero no se han publicado evaluaciones independientes.
- Limitaciones de contexto o idioma: solo polaco y ventana de 20.000 tokens; documentos más largos requieren truncamiento o fragmentación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base unsloth/Qwen3-4B.
- Caveats para producción: los benchmarks son declarados por el autor y no verificados; el modelo extrae hechos pero no toma decisiones de negocio, por lo que requiere un componente de decisión separado; el rendimiento en dominios distintos a la contratación pública polaca no está evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cenkierpiotr/Przetargi-PL-4B
- Versión en inglés de la model card: https://huggingface.co/cenkierpiotr/Przetargi-PL-4B/blob/main/README.en.md
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B
- BZP (Biuletyn Zamówień Publicznych): no disponible enlace directo en la información proporcionada
- TED (Tenders Electronic Daily): no disponible enlace directo en la información proporcionada
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
