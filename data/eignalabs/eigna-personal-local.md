# eignalabs/eigna-personal-local

## Resumen

Eigna Personal Local (NCM v1.0.0) es un modelo multimodal de asistente personal y streaming desarrollado por eignalabs, distribuido en formato GGUF y pensado para ejecutarse en local dentro del ecosistema Eigna Bots. Se presenta como un "Next Concept Model (NCM)" con un bucle de memoria de estado constante O(1) (`ncm-wsp`), cuyo objetivo declarado es evitar que el asistente agote la ventana de contexto y obligue al usuario a ejecutar comandos de compactación (`/compact`) en conversaciones largas.

El modelo cubre las modalidades de texto, visión, audio y acciones locales del ordenador (pipeline `any-to-any`), y se distribuye cuantizado en Q4_K_M (5,0 GB) junto a un proyector multimodal F16 (945 MB). Según los metadatos del Hub, el checkpoint contiene 7.518.069.290 parámetros totales, aunque el nombre de fichero hace referencia a una variante "4b"; esta discrepancia no se aclara en la información disponible.

Su relevancia actual radica en la propuesta de inferencia local sin coste de GPU en la nube (EUR 0) y en una arquitectura que promete estado acotado en lugar de una ventana de contexto finita clásica. No obstante, la documentación pública es muy escasa: no se detallan datos de entrenamiento, benchmarks ni idiomas soportados, por lo que la evaluación rigurosa queda limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Eigna NCM (`ncm-wsp`), bucle de memoria de estado constante O(1); no se especifica si es transformer, SSM o híbrida |
| Parametros totales | 7.518.069.290 (metadatos del Hub); los ficheros se denominan "4b" |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor afirma estado O(1) sin necesidad de compactación, sin cifra de tokens) |
| Tipos de cuantizacion | Q4_K_M (pesos) y F16 (proyector multimodal mmproj) |
| Idiomas soportados | no disponible |
| Licencia | `eigna-personal-local` (campo `license: other`, `license_name: eigna-personal-local`) |
| Formato de pesos | GGUF (`eigna-personal-local-4b-Q4_K_M.gguf`, `eigna-personal-local-4b-mmproj-F16.gguf`), más `Modelfile` para Ollama y `manifest.json` |

## Arquitectura y entrenamiento

La model card describe una arquitectura propietaria denominada Eigna NCM, con un mecanismo `ncm-wsp` de estado constante O(1) que sustituye la gestión clásica de ventana de contexto por un estado de concepto acotado. El autor afirma que el modelo fue especializado por `eigna-maestro` sin adaptadores LoRA (0 % LoRA), mediante una técnica que denomina "in-place Fisher WSP + NCM weights". No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias.

El paquete incluye un proyector multimodal separado (`mmproj-F16.gguf`, 945 MB) que habilita las entradas de visión y audio, lo que sugiere un diseño de tipo adaptador multimodal sobre el modelo de lenguaje base. No se detallan innovaciones adicionales como decodificación especulativa, atención lineal concreta ni detalles del mecanismo de estado constante más allá de la afirmación de que elimina la necesidad de compactar el contexto.

## Capacidades

- Generación de texto conversacional en modo asistente personal.
- Procesamiento multimodal: texto, visión y audio (pipeline `any-to-any`).
- Acciones locales del ordenador ("local computer actions") según la model card.
- Memoria de estado constante O(1) orientada a conversaciones largas sin compactación manual.
- Compatibilidad declarada con endpoints (`endpoints_compatible`) y con el ecosistema Eigna Bots.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo de razonamiento tipo "thinking": no disponible.

## Casos de uso

- Asistente personal local de larga duración: el modelo está diseñado para mantener conversaciones extensas con estado acotado O(1), de modo que el usuario no tenga que ejecutar compactaciones manuales del contexto; encaja en sesiones de asistencia continuada en escritorio.
- Descripción y análisis de imágenes en local: gracias al proyector multimodal F16, puede procesar capturas de pantalla o fotografías sin enviar datos a la nube, útil en flujos de privacidad estricta.
- Transcripción y comprensión de audio: la modalidad de audio permite integrar dictado, resúmenes de notas de voz o asistencia por voz dentro de Eigna Bots.
- Automatización de acciones en el escritorio: la capacidad declarada de "local computer actions" permite construir asistentes que ejecuten tareas locales guiadas por el usuario, con coste cero de GPU en la nube.
- Despliegue en equipos de consumo: al distribuirse en GGUF Q4_K_M (5,0 GB), puede ejecutarse con llama.cpp, Ollama o LM Studio en estaciones de trabajo sin GPU de datacenter.
- Integración en pipelines de Eigna Bots: el `Modelfile` y el `manifest.json` con checksums SHA-256 facilitan la importación reproducible del modelo en la aplicación, útil para equipos que despliegan asistentes internos.
- Prototipado de asistentes multimodales sin coste de API: adecuado para experimentación con entrada combinada de texto, imagen y audio en entornos de desarrollo con presupuesto limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5,0 GB para los pesos Q4_K_M más aproximadamente 945 MB del proyector multimodal F16; el total práctico ronda los 6-7 GB contando overhead de contexto y runtime.
- GPU recomendadas: no disponibles en la información del autor; por tamaño, cabría esperar ejecución cómoda en GPU de consumo con 8 GB o más de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más (el dato no está confirmado por el autor).
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, vLLM, MLX y LM Studio, gestionados desde Eigna Bots.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparación cuantitativa fiable con alternativas de la misma categoría (asistentes multimodales locales de tamaño ~4-8B como Llama 3.2 Vision, Qwen2-VL o Gemma 3). La comparación se limita a características declaradas:

| Aspecto | Eigna Personal Local (NCM) | Alternativas multimodales locales (~4-8B) |
|---|---|---|
| Parametros | 7.518.069.290 (metadatos); ficheros "4b" | Rango típico 4-8B (no verificado en esta ficha) |
| Contexto | Estado O(1) declarado, sin cifra de tokens | Ventanas finitas típicas de decenas de miles de tokens |
| Modalidades | Texto, visión, audio, acciones locales | Habitualmente texto y visión; audio menos común |
| Licencia | `eigna-personal-local` (other) | Licencias abiertas o comunitarias variables |
| Rendimiento | Sin benchmarks publicados | Benchmarks públicos disponibles en la mayoría |
| Disponibilidad | GGUF en Hugging Face, 231 descargas | Amplia disponibilidad y ecosistema maduro |

## Limitaciones y advertencias

- Ausencia total de benchmarks públicos: no hay evidencia cuantitativa de calidad en razonamiento, código, matemáticas o multimodalidad.
- Discrepancia entre el número de parámetros de los metadatos (7,5B) y el nombre de los ficheros ("4b"), sin aclaración por parte del autor.
- Idiomas soportados no especificados; no se puede garantizar un rendimiento adecuado en castellano.
- La afirmación de estado O(1) sin compactación no está respaldada por documentación técnica ni por evaluaciones independientes.
- Licencia `eigna-personal-local` con `license: other`: las condiciones de uso comercial no están detalladas en la información disponible y deben revisarse antes de producción.
- Riesgo de alucinación no evaluado; al ser un modelo conversacional sin benchmarks, conviene validar sus salidas en aplicaciones sensibles.
- Ecosistema muy nicho (Eigna Bots) con solo 231 descargas y 0 likes en el Hub, lo que limita la comunidad, el soporte y la reproducibilidad de resultados.
- La especialización declarada "in-place Fisher WSP + NCM weights" sin LoRA no cuenta con documentación técnica pública que permita auditarla.
- No se especifica el soporte de tool calling ni de razonamiento multi-paso, capacidades habituales en asistentes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/eignalabs/eigna-personal-local
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
