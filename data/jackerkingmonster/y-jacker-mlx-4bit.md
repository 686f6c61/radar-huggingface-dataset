# JACKERKINGMONSTER/Y-Jacker-MLX-4bit

## Resumen

Y-Jacker-MLX-4bit es una distribución cuantizada en 4 bits del modelo Y-Jacker v3, un modelo de lenguaje de investigación orientado a ciberseguridad y razonamiento técnico desarrollado por YNXWEB4-TEAM (publicado bajo el usuario JACKERKINGMONSTER). No es un modelo preentrenado de forma independiente, sino una derivación directa del checkpoint de referencia BF16 mediante cuantización afín de 4 bits con grupo de tamaño 64, empaquetada en formato MLX Safetensors para su ejecución nativa en Apple Silicon.

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) disperso basado en Qwen3.5, con 34,66 mil millones de parámetros totales según la model card. El modelo está especializado en dominios de seguridad (pentesting, análisis de vulnerabilidades, ingeniería inversa, análisis de malware, forense digital, seguridad de contratos inteligentes) además de generación y revisión de código y razonamiento técnico de largo contexto. Su relevancia radica en ofrecer una alternativa ejecutable localmente en Mac con memoria unificada, manteniendo la licencia permisiva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (familia Qwen3.5) |
| Parametros totales | 34,66 B (según model card; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantizacion | Afín 4-bit, group-size 64 (esta edición); BF16 en el modelo base |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX Safetensors (repo ~19,5 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) dispersa heredada de Qwen3.5, según indican las etiquetas y la model card. La edición MLX 4-bit aplica cuantización afín de 4 bits con tamaño de grupo 64 directamente sobre el checkpoint BF16 de referencia (no sobre la versión GGUF), lo que reduce el peso del repositorio a unos 19,5 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card advierte explícitamente de que preservar la arquitectura no garantiza equivalencia numérica ni conductual entre conversiones y cuantizaciones. Tampoco se documentan innovaciones técnicas específicas más allá de la propia cuantización y el soporte nativo de MLX/Metal para memoria unificada en Apple Silicon.

## Capacidades

- Generación de texto conversacional e instrucciones (etiquetas chat, instruction-following, instruction-tuned).
- Razonamiento técnico y de largo contexto (etiquetas reasoning, long-context).
- Generación, autocompletado, análisis y revisión de código (code-generation, code-completion, code-analysis, code-review).
- Dominio de ciberseguridad: pentesting, análisis de vulnerabilidades, auditoría de seguridad, automatización de seguridad.
- Ingeniería inversa, análisis binario, análisis estático de programas y análisis de exploits.
- Forense digital, análisis de malware, inteligencia de amenazas y respuesta a incidentes.
- Criptografía, análisis de protocolos y codificación segura.
- Seguridad de blockchain y contratos inteligentes; entornos CTF.
- Conocimiento de Linux y sistemas operativos.
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Auditoría de código en local: el modelo puede revisar repositorios y señalar patrones inseguros (inyección, deserialización, gestión de secretos) ejecutándose íntegramente en un Mac con memoria unificada, sin enviar código propietario a servicios externos.
- Análisis de vulnerabilidades en pipelines de seguridad: integrado en flujos de revisión estática para priorizar hallazgos y redactar informes técnicos en inglés o chino.
- Formación y laboratorios CTF: resolución guiada de retos de explotación, criptografía y análisis binario, aprovechando su especialización declarada en entornos de competición.
- Análisis de malware y forense digital: apoyo en la interpretación de artefactos, cadenas de indicadores y resúmenes de incidentes, con la ventaja de que el procesamiento es local y no expone muestras sensibles.
- Revisión de contratos inteligentes: detección de patrones de reentrada, control de acceso deficiente y vectores conocidos en Solidity/EVM.
- Asistente de ingeniería inversa: explicación de pseudocódigo descompilado y correlación de funciones en binarios, útil para analistas que trabajan con material confidencial.
- Generación de código seguro y documentación técnica: producción de fragmentos y guías con foco en prácticas defensivas, aprovechando las etiquetas de secure-coding y software-engineering.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Huella de pesos: ~19,5 GB en disco para esta edición MLX 4-bit.
- VRAM/memoria unificada estimada: al menos ~20-24 GB de memoria unificada para cargar los pesos, más margen para la caché KV; no disponible una cifra oficial.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (Mac con chip M-series de gama alta); el modelo está empaquetado para MLX/Metal y macOS.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con suficiente memoria unificada; no está orientado a GPU NVIDIA de consumo en este formato.
- Opciones de despliegue: MLX / mlx-lm en Apple Silicon; para otras plataformas existen ediciones hermanas GGUF Q4_K_M (CPU/GPU) y MLX BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/Plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Y-Jacker-MLX-4bit | 34,66 B (MoE) | no disponible | MLX Safetensors, Apple Silicon | Apache 2.0 | Cuantización afín 4-bit, foco en ciberseguridad |
| Y-Jacker (BF16) | 34,66 B (MoE) | no disponible | Safetensors, multi-GPU | Apache 2.0 | Checkpoint de referencia, mayor precisión |
| Y-Jacker-Q4_K_M | 34,66 B (MoE) | no disponible | GGUF, CPU/GPU | Apache 2.0 | Edición portable para llama.cpp |
| Y-Jacker-MLX-BF16 | 34,66 B (MoE) | no disponible | MLX Safetensors, Apple Silicon | Apache 2.0 | Precisión completa en Mac |

No se dispone de comparativas con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento en dominios de seguridad puede sesgar las respuestas hacia contenido ofensivo si no se filtra.
- Riesgo de alucinación: no evaluado; la model card no aporta métricas de fiabilidad, y las conversiones cuantizadas pueden degradar el comportamiento respecto al BF16.
- Limitaciones de contexto e idioma: solo inglés y chino; la longitud de contexto no está cuantificada pese a la etiqueta "long-context".
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se declara "research-model" y el autor no ofrece garantías.
- Caveats de producción: el recuento de parámetros no está verificado; la cuantización 4-bit puede introducir divergencias numéricas; el formato MLX limita el despliegue a Apple Silicon; el modelo tiene 0 descargas y 1 like en el momento del registro, sin evidencia pública de validación externa.
- La model card incluye solicitudes de donación en criptomonedas y enlaces de pago; no implican respaldo ni acceso especial, pero conviene tratarlos con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/JACKERKINGMONSTER/Y-Jacker-MLX-4bit
- Modelo base BF16: https://huggingface.co/JACKERKINGMONSTER/Y-Jacker
- Edición GGUF Q4_K_M: https://huggingface.co/JACKERKINGMONSTER/Y-Jacker-Q4_K_M
- Edición MLX BF16: https://huggingface.co/JACKERKINGMONSTER/Y-Jacker-MLX-BF16
- Archivos de esta edición: https://huggingface.co/JACKERKINGMONSTER/Y-Jacker-MLX-4bit/tree/main
