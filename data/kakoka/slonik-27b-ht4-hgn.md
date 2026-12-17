# kakoka/Slonik-27B-HT4-HGN

## Resumen

Slonik 27B es un modelo de lenguaje especializado en código desarrollado por Postgres Professional, entrenado sobre tareas relacionadas con el árbol de fuentes, compilaciones y pruebas de PostgreSQL. La ficha que nos ocupa, `kakoka/Slonik-27B-HT4-HGN`, es una conversión independiente y experimental del modelo base `dglhf/Slonik` (snapshot BF16 de 27B) al formato HGN propietario del servidor Halogen Flash Server, pensada para ejecutarse en GPUs integradas AMD Strix Halo (gfx1151) con memoria unificada.

El artefacto resultante ocupa 13.786.218.048 bytes (12,84 GiB) e incluye únicamente la torre de texto: la torre de visión del modelo original queda omitida. Se distribuye bajo licencia Apache 2.0 y su propósito es permitir la inferencia local del modelo en hardware AMD de consumo o estaciones compactas mediante el runtime Halogen, sin requerir GPUs NVIDIA de datacenter.

La relevancia de esta conversión es práctica: demuestra que un modelo de 27B orientado a código puede servirse a velocidades de decodificación de entre 47 y 60 tokens por segundo en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, lo que abre la puerta a flujos de asistencia de código en local con hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta; el tag `qwen3_5` sugiere base Qwen 3.5, no confirmado en la model card) |
| Parametros totales | 27B (según nombre del modelo y snapshot de origen) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens configurados en el ejemplo de ejecución (`HALOGEN_CTX=32768`); el pool KV soporta 65.536 posiciones con 2 slots |
| Tipos de cuantizacion | HT4 (formato propietario de Halogen, 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | HGN (formato propietario de Halogen Flash Server); el modelo base se distribuye en safetensors BF16 |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo original; se limita a indicar que todos los parámetros provienen del snapshot BF16 de Slonik 27B y que el conversor leyó los 18 shards de origen verificando sus digests SHA-256. El tag `qwen3_5` apunta a una familia Qwen 3.5 como base, aunque no se confirma explícitamente en el texto.

El entrenamiento original de Slonik 27B, según la model card, se centró en tareas sobre el código fuente de PostgreSQL, sus builds y sus tests; el informe técnico está disponible como PDF en el repositorio del modelo base. No se proporcionan en esta ficha datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La conversión a HT4/HGN es puramente de formato y cuantización: no modifica los pesos semánticos, solo su representación para el runtime Halogen. El servidor emplea un drafter MTP (multi-token prediction) por defecto y caché KV en BF16, lo que explica las velocidades de decodificación observadas.

## Capacidades

- Generación de código en múltiples lenguajes, con especial énfasis en PostgreSQL (migraciones, consultas, esquemas, transacciones) y también en Go y TypeScript según los benchmarks publicados.
- Razonamiento técnico sobre bases de datos relacionales: diseño de tablas, claves foráneas compuestas, índices y transacciones.
- Generación de tests unitarios y código de cliente HTTP con validación en tiempo de ejecución.
- Soporte de modo thinking desactivable mediante la variable `HALOGEN_ENABLE_THINKING=0` o el parámetro `chat_template_kwargs.enable_thinking=false`; la model card menciona etiquetas think en el formato de chat.
- Soporte de tool calling: el modelo puede emitir marcas de herramientas, aunque la model card advierte que en prompts sin mensaje de sistema puede emitir markup de shell aunque no se hayan declarado herramientas.
- Capacidades multilingües: no disponibles.
- Visión: no disponible (la torre de visión se omite en esta conversión).

## Casos de uso

- Asistencia de código PostgreSQL en local: el modelo genera migraciones, consultas y explicaciones de restricciones directamente en la máquina del desarrollador, sin enviar el esquema a la nube, gracias a sus 32K tokens de contexto y a su entrenamiento específico sobre el árbol de PostgreSQL.
- Generación de handlers y clientes HTTP: los benchmarks muestran respuestas completas de 512 tokens en Go y TypeScript en menos de 11 segundos, adecuado para autocompletado y generación de boilerplate en editores.
- Revisión de código y tests: el modelo puede producir tests unitarios (por ejemplo, para tamaños de página inválidos) y validar contratos de API con validación en tiempo de ejecución.
- Integración en pipelines de CI/CD: el servidor expone una API compatible con OpenAI (`/v1/chat/completions`) en loopback, lo que permite invocarlo desde scripts de build para generar documentación o comprobar consultas SQL.
- Prototipado de esquemas multi-tenant: el modelo maneja claves foráneas compuestas y restricciones de aislamiento entre tenants, útil para diseñar bases de datos de trazabilidad de incidencias.
- Despliegue en estaciones de trabajo AMD: al ejecutarse sobre Strix Halo con memoria unificada, encaja en equipos sin GPU dedicada, con latencias de 47-60 tokens/s en prompts cortos.
- Evaluación de modelos de código en hardware de consumo: sirve como banco de pruebas para comparar cuantizaciones HT4 frente a BF16 en tareas de programación reales.

## Benchmarks y rendimiento

La model card publica mediciones de inferencia (no de calidad) sobre un Ryzen AI Max+ 395 con gráficos Radeon 8060S (gfx1151), 128 GB de memoria unificada, kernel Debian 7.3.4 y Podman 5.4.2. Cada celda es la mediana de tres ejecuciones con `temperature=0`, `max_tokens=512` y thinking desactivado.

| Prompt | Tokens de entrada | Decodificación (tokens/s) | Tiempo total (s) | Extremo a extremo (tokens/s) |
|---|---:|---:|---:|---:|
| PostgreSQL | 107 | 49,88 | 10,291 | 49,75 |
| Go | 101 | 47,24 | 10,862 | 47,14 |
| TypeScript | 102 | 60,10 | 8,553 | 59,86 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que estos resultados con prompts cortos dependen de la aceptación del drafter MTP y no predicen el throughput a escala de repositorio.

## Requisitos de hardware

- VRAM/memoria unificada: el archivo HGN ocupa 12,84 GiB; hay que reservar memoria adicional para la caché KV y los buffers de trabajo (el pool configurado en el ejemplo es de 65.536 posiciones con caché BF16).
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada, según la configuración probada por el autor.
- Compatibilidad con GPU de consumo: no está pensado para GPUs NVIDIA; el runtime Halogen requiere dispositivos KFD y render de AMD en Linux nativo.
- Requisitos de host: Linux nativo con KFD y dispositivos render funcionales; el ejemplo usa Podman rootless y expone solo la API HTTP en loopback.
- Opciones de despliegue: Halogen Flash Server 0.23.5 (imagen `ghcr.io/peonist-ai/halogen-flash-server:0.23.5`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato HGN.
- Latencia y throughput: 47-60 tokens/s de decodificación en prompts de ~100 tokens; tiempo total de 8,5-10,9 s para respuestas de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slonik 27B HT4 HGN (este) | 27B | 32K configurado | HGN (HT4) | Apache 2.0 | Hugging Face, runtime Halogen |
| Slonik 27B BF16 (dglhf/Slonik) | 27B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Halogen Qwen3.8 27B HT4 (peonist-ai) | 27B | no disponible | HGN (HT4) | no disponible | Hugging Face |

La comparativa se limita a los artefactos referenciados en la propia model card, ya que no se dispone de datos de rendimiento de calidad para ninguno de ellos. La diferencia clave entre el modelo BF16 y esta conversión es el formato y el runtime: el BF16 requiere infraestructura estándar (safetensors), mientras que el HGN está atado a Halogen Flash Server y a hardware AMD Strix Halo.

## Limitaciones y advertencias

- Conversión experimental e independiente: no está respaldada por Postgres Professional ni por el autor del modelo original; el autor la califica explícitamente como experimental.
- Torre de visión omitida: cualquier tarea multimodal queda fuera de alcance.
- Tool calling inestable en prompts sin mensaje de sistema: el autor documenta que el modelo emitió markup de shell en prompts de PostgreSQL y Go cuando no se declararon herramientas; para chat directo recomienda pedir código en bloque explícitamente y, en modo agente, declarar solo las herramientas realmente soportadas.
- Dependencia de hardware y runtime: requiere AMD Strix Halo (gfx1151) con KFD funcional y Halogen Flash Server 0.23.5; no es portable a otras plataformas sin reconversión.
- Rendimiento no extrapolable: las cifras de tokens/s se obtuvieron con prompts cortos y dependen de la aceptación del drafter MTP; no hay datos para contextos largos o repositorios completos.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni tasas de alucinación; el entrenamiento específico en PostgreSQL puede sesgar las respuestas hacia ese dominio.
- Idiomas soportados no disponibles: no se confirma el soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el formato HGN y el runtime Halogen pueden tener condiciones propias no detalladas en esta ficha.
- Sin benchmarks de calidad: no hay datos comparativos con otros modelos de código de tamaño similar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kakoka/Slonik-27B-HT4-HGN
- Modelo base Slonik: https://huggingface.co/dglhf/Slonik
- Informe técnico de Slonik (PDF): https://huggingface.co/dglhf/Slonik/blob/main/Slonik.pdf
- Snapshot BF16 27B: https://huggingface.co/dglhf/Slonik/tree/dd2ecf1a5f368451700951318bfc9c7de9d05fce/27B
- Guía de ejecución en el fork comunitario: https://github.com/pmkonotopov/halogen-flash-server/blob/main/docs/slonik-27b.md
- Instrucciones de Halogen 27B: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/qwen3.8-27b.md
- Requisitos de host de Halogen: https://github.com/peonist-ai/halogen-flash-server#readme
- Referencia HT4 27B: https://huggingface.co/peonist-ai/halogen-qwen3.8-27b-ht4/tree/19c0abc8752b615e4ab733765bb74eaa79346e5a
- Mediciones individuales: https://huggingface.co/kakoka/Slonik-27B-HT4-HGN/blob/main/benchmarks.json
