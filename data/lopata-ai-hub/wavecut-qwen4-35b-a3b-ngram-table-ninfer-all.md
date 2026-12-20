# LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all

## Resumen

WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all es un espejo de preservación publicado por LOPATA-AI-Hub de una conversión realizada por WaveCut sobre el modelo Qwen4-35B-A3B. El artefacto principal es una tabla PLE (tabla n-gram) cuantizada en IQ4_NL y empaquetada en el formato propietario NInfer v3, pensada para el modo guionista de la aplicación LOPATA (generación de guiones de vídeo a partir de canciones). El modelo original fue creado por el equipo de Qwen; WaveCut convirtió el GGUF de Unsloth a NInfer v3 y LOPATA-AI-Hub sustituyó la model card el 20 de diciembre de 2026.

El nombre indica una arquitectura Qwen4 de tipo Mixture of Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos (sufijo A3B), aunque la model card no detalla la arquitectura ni el contexto. El repositorio ocupa 74,2 GB y contiene únicamente la tabla IQ4_NL (`Qwen4-35B-A3B-ngram-table-IQ4_NL-ninfer-v3.ninfer`, 11.520.262.144 bytes), su informe de conversión, sumas SHA-256, licencia Apache 2.0 y aviso de atribución.

Su relevancia es acotada: no es un modelo listo para uso general, sino un componente de un pipeline concreto (LOPATA) que depende del runtime NInfer y de los pesos emparejados en IQ4_XS publicados en otro repositorio. Para desarrolladores e investigadores, sirve como referencia de trazabilidad de una conversión y como ejemplo de distribución de artefactos en formato no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere Qwen4 MoE; sin confirmar en la model card) |
| Parametros totales | 35B (según el identificador del modelo; no confirmado en la model card) |
| Parametros activos | ~3B (según el sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL (tabla PLE incluida); pesos emparejados en IQ4_XS en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (`.ninfer`); conversión desde GGUF de Unsloth |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO. El identificador apunta a un transformer Mixture of Experts de la familia Qwen4 con 35B parámetros totales y ~3B activos, pero no hay documentación en el repositorio que lo confirme.

El elemento técnico distintivo es la tabla PLE (n-gram table) cuantizada en IQ4_NL y empaquetada en NInfer v3. Según el aviso de procedencia, WaveCut convirtió el GGUF de Unsloth a NInfer v3 y este espejo conserva el binario, el informe de conversión, la licencia y la atribución sin cambios. El archivo `.ninfer` pesa 11.520.262.144 bytes y tiene SHA-256 `3e80ff27db61a06ada8e8357b68be81318159396b86e38254c9fa235d56c7c24`. La revisión de origen es `f11ba7adcab2d13907ca6d264c7428484bf76ff3` del repositorio WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all.

## Capacidades

- Generación de texto y guiones: el caso de uso declarado es el modo guionista de LOPATA para convertir una canción en un guion de vídeo musical.
- Razonamiento, código, matemáticas y visión: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; la model card está en ruso e inglés, pero no especifica idiomas del modelo.
- Capacidades especiales: tabla PLE (n-gram) cuantizada en IQ4_NL para el runtime NInfer; no se documentan modos de pensamiento, audio ni visión.

## Casos de uso

- Generación de guiones de vídeo musical en LOPATA: el modelo se integra en el modo guionista de la aplicación, que verifica el kit de archivos y descarga las piezas que falten. Es el escenario para el que se publicó este espejo.
- Preservación y trazabilidad de conversiones: el repositorio conserva el binario, el informe de conversión, las sumas SHA-256 y el NOTICE, lo que permite auditar una conversión GGUF a NInfer v3 sin depender del repositorio original.
- Distribución reproducible en entornos Windows: el enlace a NInfer-all para Windows (release 2026-12-19.9) permite desplegar el runtime y cargar el artefacto en máquinas de escritorio.
- Investigación sobre cuantización IQ4_NL de tablas n-gram: el artefacto sirve para estudiar el impacto de la cuantización de tablas PLE en la calidad de generación, comparándolo con los pesos IQ4_XS emparejados.
- Integración en pipelines de conversión propios: el informe de conversión y el SHA-256 permiten validar réplicas de la conversión en otros entornos antes de sustituir el binario.
- Evaluación de runtimes alternativos: al estar en formato NInfer v3, es un caso de prueba para medir latencia y consumo de memoria del runtime NInfer frente a llama.cpp u otros backends con el GGUF original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto `.ninfer` ocupa 11,52 GB en disco, por lo que el consumo en memoria sería del orden de esa cifra más el estado del runtime, pero no hay datos confirmados.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime NInfer (NInfer-all para Windows, release 2026-12-19.9). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all (este) | 35B totales / ~3B activos (según identificador) | No disponible | NInfer v3 (tabla IQ4_NL) | Apache 2.0 | Espejo en LOPATA-AI-Hub |
| WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all | 35B totales / ~3B activos (según identificador) | No disponible | NInfer v3 | Apache 2.0 | Repositorio original |
| WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all | 35B totales / ~3B activos (según identificador) | No disponible | NInfer v3 (pesos IQ4_XS) | No disponible | Pesos emparejados |
| Qwen4-35B-A3B (GGUF de Unsloth) | 35B totales / ~3B activos (según identificador) | No disponible | GGUF | No disponible | Origen de la conversión |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El repositorio contiene solo la tabla IQ4_NL y su informe de conversión; requiere los pesos emparejados en IQ4_XS (repositorio separado) y el runtime NInfer para funcionar.
- El formato NInfer v3 es propietario y no es compatible con backends estándar como llama.cpp, vLLM u Ollama.
- La model card no documenta arquitectura, contexto, idiomas, datos de entrenamiento ni benchmarks, por lo que no es posible evaluar calidad ni sesgos.
- Es un espejo de preservación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción fuera de LOPATA.
- La licencia Apache 2.0 permite uso comercial, pero el NOTICE y las atribuciones de los autores originales deben conservarse.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- La fecha de creación del repositorio (19 de diciembre de 2026) y la del espejo (20 de diciembre de 2026) son posteriores a la mayoría de referencias públicas de Qwen4; conviene verificar la procedencia antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all
- Repositorio original de WaveCut: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all/tree/f11ba7adcab2d13907ca6d264c7428484bf76ff3
- Pesos emparejados IQ4_XS: https://huggingface.co/LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Tabla PLE (descarga directa): https://huggingface.co/LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all/resolve/main/Qwen4-35B-A3B-ngram-table-IQ4_NL-ninfer-v3.ninfer
- NInfer-all para Windows: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-19.9
- Proyecto LOPATA: https://github.com/PiTrolKun/LOPATA
