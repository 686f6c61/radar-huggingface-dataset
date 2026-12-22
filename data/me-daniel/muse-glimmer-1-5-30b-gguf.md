# Me-Daniel/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal de Meta, de 30.000 millones de parámetros nominales (27.854.794.240 pesos según los metadatos del Hub), orientado a programación y tareas de agente. Lee texto, imágenes y vídeo, y genera texto. Este repositorio, publicado por el usuario Me-Daniel, contiene cuantizaciones GGUF para llama.cpp del modelo base `meta-models/Muse-Glimmer-1.5-30B`, con licencia Apache 2.0.

La aportación principal del repositorio es una mezcla de precisiones por capa (denominada DMix) que comprime el modelo a 12,4 GB y 9,8 GB, pensada para Macs de 24 GB y 16 GB y GPUs de 16 GB y 12 GB. El autor reporta que el archivo de 12,4 GB mantiene una divergencia KL media un 14 % inferior a la del archivo comparable de Unsloth (UD-Q2_K_XL) y un 19 % inferior en contexto largo, medido sobre 72 prompts reservados frente a la versión Q8_0.

El modelo destaca por su eficiencia de contexto: solo 13 de sus 52 capas conservan el contexto completo, de modo que cada 1.000 tokens adicionales cuestan unos 13 MB. Incluye un proyector multimodal INT4 de 1,7 GB para imágenes y vídeo, y soporta niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas (13 de ellas con contexto completo); arquitectura exacta no disponible |
| Parametros totales | 27.854.794.240 (modelo base de 30B nominales) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en los comandos de ejemplo; coste de ~13 MB por cada 1.000 tokens adicionales |
| Tipos de cuantizacion | GGUF: DMix-IQ3_M (12,4 GB), DMix-IQ2_M (9,8 GB); mezcla por capa con IQ2_S, IQ3_XXS, IQ3_S, Q4_K y Q5_K; proyector multimodal INT4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector en GGUF INT4 |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 23,9 GB |
| Libreria | llama.cpp (requiere build del 18 de diciembre de 2026 o posterior, con PR 35153) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 capas con atención híbrida: únicamente 13 capas mantienen el contexto completo, lo que reduce de forma notable el coste de memoria y cómputo en ventanas largas (aproximadamente 13 MB por cada 1.000 tokens adicionales). El modelo es multimodal: procesa texto, imágenes y vídeo mediante un proyector separado (el proyector original de Meta, cuantizado a INT4 en un archivo de 1,7 GB) y emite texto. Dispone de niveles de esfuerzo de razonamiento seleccionables (`low`, `medium`, `high`, `xhigh`), con `xhigh` como valor por defecto y `high` recomendado por Meta para programación, agentes y problemas difíciles.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización de este repositorio es una mezcla de tensores ya cuantizados de los archivos GGUF de Unsloth, sin modificar pesos: un procedimiento de medida por capa decide la precisión asignada a cada una (IQ2_S e IQ3_XXS en capas iniciales, IQ3_S en la mayoría, Q4_K en las capas 32-35 y Q5_K en la proyección descendente de las capas 28-31). El autor reporta que, sobre 72 prompts reservados, la divergencia KL media frente a Q8_0 es de 0,025 (0,066 en contexto largo), inferior a la de UD-Q2_K_XL (0,029 y 0,081) y a otras cuantizaciones de tamaño similar.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`).
- Programación y tareas de agente, según la descripción del modelo base.
- Entrada multimodal: texto, imágenes y vídeo (vídeo requiere `ffmpeg` y `ffprobe` en el PATH).
- Uso de herramientas (tool use) evaluado en los benchmarks del autor, con divergencia KL de 0,012 frente a Q8_0.
- Conversación multiturno (etiqueta `conversational` en el Hub).
- Compatible con endpoints (`endpoints_compatible`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de programación en local: el modelo está orientado a código y agentes, y con el archivo de 12,4 GB cabe en una GPU de 16 GB o un Mac de 24 GB, lo que permite integrarlo en flujos de autocompletado y revisión de código sin depender de la nube.
- Agentes con uso de herramientas: el soporte de tool use y los niveles de esfuerzo de razonamiento permiten construir agentes multi-paso que invocan funciones y encadenan llamadas, con `reasoning_effort` ajustable según la dificultad de la tarea.
- Análisis de imágenes y vídeo en local: con el proyector INT4 (1,7 GB) el modelo puede describir o razonar sobre imágenes y fotogramas de vídeo, útil para clasificación de contenido visual o extracción de información de capturas y documentos escaneados.
- Procesamiento de documentos largos: el coste reducido de contexto (13 MB por 1.000 tokens) permite trabajar con ventanas de 32K o más en hardware de consumo, adecuado para resumen y preguntas sobre documentos extensos.
- Despliegue en estaciones de trabajo con Mac: los tamaños de 9,8 GB y 12,4 GB están calibrados para Macs de 16 GB y 24 GB respectivamente, lo que facilita entornos de desarrollo sin GPU dedicada mediante `llama-server`.
- Servicio de chat interno: la compatibilidad con endpoints y la licencia Apache 2.0 permiten desplegar un servidor de conversación en infraestructura propia, con muestreo recomendado por Meta (temperatura 1,0, top-p 0,95, top-k 64, min-p 0).
- Evaluación comparativa de cuantizaciones: el repositorio documenta métricas de divergencia KL frente a Q8_0, útil como referencia para equipos que eligen entre cuantizaciones de distinto tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad de la cuantización (divergencia KL frente a la versión Q8_0, menor es mejor) sobre 72 prompts reservados:

| Archivo | Tamano | Tool use | Code | Chat y matematicas | Todos (72) | Contexto largo |
|---|---:|---:|---:|---:|---:|---:|
| Este archivo (DMix-IQ3_M) | 12,44 GB | 0,012 | 0,036 | 0,027 | 0,025 | 0,066 |
| UD-IQ2_M (Unsloth) | 12,25 GB | 0,015 | 0,045 | 0,032 | 0,030 | 0,084 |
| IQ3_XS (bartowski) | 12,32 GB | 0,035 | 0,092 | 0,067 | 0,065 | 0,157 |
| UD-Q2_K_XL (Unsloth) | 12,44 GB | 0,014 | 0,042 | 0,030 | 0,029 | 0,081 |
| IQ3_S (AtomicChat) | 12,52 GB | 0,032 | 0,071 | 0,052 | 0,051 | 0,134 |
| KLDQ-v4 IQ3_S (Akahsizrr) | 12,52 GB | 0,023 | 0,060 | 0,043 | 0,042 | 0,080 |
| UD-IQ3_XXS (Unsloth) | 13,12 GB | no disponible | no disponible | no disponible | 0,024 | 0,071 |
| Q4_K (Meta INT4) | 15,69 GB | no disponible | no disponible | no disponible | 0,027 | 0,082 |

El autor indica además que tres conjuntos de tareas públicos no mostraron pérdida frente a UD-Q2_K_XL. No hay datos de benchmarks de capacidad del modelo base en la información proporcionada.

## Requisitos de hardware

- VRAM para el archivo de 12,4 GB: 11,6 GiB a contexto de 32K solo texto; 13,4 GiB con el proyector de imágenes (cálculo a partir de los pesos más caché y buffers de llama.cpp).
- VRAM para el archivo de 9,8 GB: 9,3 GiB a 32K solo texto; 11,1 GiB con proyector (medido en un Mac de 48 GB).
- Los embeddings de tokens ocupan otros 0,7 GiB de memoria normal (0,5 GiB en el archivo de 9,8 GB).
- GPU recomendadas: GPUs de 16 GB o más para el archivo de 12,4 GB; GPUs de 12 GB para el de 9,8 GB; Macs de 24 GB y 16 GB respectivamente. En GPU NVIDIA, el driver y la pantalla conectada consumen memoria adicional.
- En Macs, puede ser necesario elevar el límite de memoria cableada de la GPU, por ejemplo `sudo sysctl iogpu.wired_limit_mb=12800` en un Mac de 16 GB.
- Despliegue: llama.cpp (`llama-server`), con la opción `-ngl 99` y `-np 1`; `--no-mmproj-offload` si falta memoria en GPU con pantalla; `--no-mmproj` para solo texto. Requiere build de llama.cpp del 18 de diciembre de 2026 o posterior con el PR 35153.
- Muestreo recomendado: temperatura 1,0, top-p 0,95, top-k 64, min-p 0 (llama.cpp aplica min-p 0,05 por defecto).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La información disponible solo permite comparar cuantizaciones del mismo modelo base, no modelos distintos:

| Cuantizacion | Tamano | KL media (72 prompts) | KL contexto largo | Licencia |
|---|---:|---:|---:|---|
| DMix-IQ3_M (este repo) | 12,44 GB | 0,025 | 0,066 | apache-2.0 |
| UD-Q2_K_XL (Unsloth) | 12,44 GB | 0,029 | 0,081 | apache-2.0 (heredada) |
| UD-IQ2_M (Unsloth) | 12,25 GB | 0,030 | 0,084 | apache-2.0 (heredada) |
| IQ3_XS (bartowski) | 12,32 GB | 0,065 | 0,157 | apache-2.0 (heredada) |
| IQ3_S (AtomicChat) | 12,52 GB | 0,051 | 0,134 | apache-2.0 (heredada) |
| Q4_K (Meta INT4) | 15,69 GB | 0,027 | 0,082 | apache-2.0 (heredada) |

Comparativa con modelos de otros autores de la misma categoría: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como en cualquier modelo generativo, existe riesgo en tareas factuales.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` y de los archivos de origen de Unsloth.
- La cuantización introduce degradación frente a Q8_0: KL media de 0,025 en el archivo de 12,4 GB y mayor en contexto largo (0,066); no se reportan métricas para el archivo de 9,8 GB en esta ficha.
- Requiere una versión muy concreta de llama.cpp (PR 35153); versiones anteriores no cargarán el modelo correctamente.
- El vídeo necesita `ffmpeg` y `ffprobe` instalados y en el PATH.
- En Macs puede ser necesario ajustar `iogpu.wired_limit_mb`; en GPUs con pantalla conectada, la memoria disponible es menor que la nominal.
- El repositorio tiene solo 2 likes y 14.624 descargas en la información disponible; es una cuantización de terceros, no oficial de Meta.
- Los datos de benchmarks de capacidad del modelo base no están publicados en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- PR de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/pull/35153
- Archivos GGUF de Unsloth (origen de los tensores): no disponible (no se proporciona URL concreta)
- Paper, blog o demo: no disponible
