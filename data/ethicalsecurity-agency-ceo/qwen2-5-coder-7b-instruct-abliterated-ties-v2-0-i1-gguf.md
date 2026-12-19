# EthicalSecurity-Agency-ceo/Qwen2.5-Coder-7B-Instruct-abliterated-TIES-v2.0-i1-GGUF

## Resumen

`EthicalSecurity-Agency-ceo/Qwen2.5-Coder-7B-Instruct-abliterated-TIES-v2.0-i1-GGUF` es una redistribución en formato GGUF de un modelo derivado de Qwen2.5-Coder-7B-Instruct. El modelo base intermedio es `BenevolenceMessiah/Qwen2.5-Coder-7B-Instruct-abliterated-TIES-v2.0`, que a su vez procede de una fusión (merge) mediante mergekit de variantes "abliterated" del Qwen2.5-Coder-7B-Instruct original de Alibaba. La cuantización en GGUF con método imatrix la ha realizado `mradermacher`, y el repositorio lo publica bajo el identificador de la cuenta `EthicalSecurity-Agency-ceo`.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-Coder-7B, con 7.612.756.480 parámetros totales según los metadatos del Hub. Su interés práctico es doble: por un lado, ofrece una versión sin las capas de rechazo habituales del modelo instructivo original (abliterated), lo que permite explorar casos de uso de seguridad ofensiva, análisis de vulnerabilidades y pruebas de robustez sin filtros de contenido restrictivos; por otro, al estar cuantizado en GGUF con imatrix, puede ejecutarse en hardware de consumo mediante llama.cpp, Ollama o LM Studio.

Es relevante ahora porque las técnicas de abliteration y las fusiones TIES sobre modelos de código están ganando tracción en la comunidad de seguridad, y este repositorio ejemplifica el flujo completo: modelo base instructivo, abliteration, fusión TIES, y cuantización GGUF con imatrix. No obstante, la información pública disponible sobre este repositorio concreto es muy escasa (0 descargas, 0 likes, sin licencia declarada), por lo que debe tratarse como un artefacto experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5-Coder) |
| Parámetros totales | 7.612.756.480 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el Qwen2.5-Coder-7B original soporta hasta 131.072 tokens) |
| Tipos de cuantización | GGUF con imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_0_4_4, Q4_0_4_8, Q4_0_8_8, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M y superiores |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); también existen cuantizaciones estáticas en el repo de mradermacher |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atención causal estándar, normalización RMSNorm y activación SwiGLU. El modelo original fue entrenado por Alibaba sobre un corpus masivo de código y texto, con fases de preentrenamiento, ajuste supervisado y optimización por preferencias. Sobre esa base, el autor `BenevolenceMessiah` aplicó dos transformaciones: primero una "abliteration" (eliminación o supresión de las direcciones de activación asociadas al rechazo de contenido) y después una fusión TIES mediante mergekit, que combina los pesos de varios modelos derivados resolviendo conflictos de signo y podando parámetros redundantes.

El resultado es un modelo que mantiene la capacidad de generación de código y texto del Qwen2.5-Coder-7B-Instruct pero con una reducción significativa de las negativas a peticiones sensibles. La cuantización posterior con imatrix (importancia por matriz) busca preservar mejor la calidad en cuantizaciones agresivas (IQ1, IQ2, IQ3) mediante una matriz de importancia calculada sobre un corpus de calibración. No se han publicado detalles sobre el dataset de calibración, el número de tokens de entrenamiento adicional ni los hiperparámetros de la fusión TIES en la información disponible.

## Capacidades

- Generación de texto y código en inglés, heredada de Qwen2.5-Coder-7B-Instruct.
- Razonamiento de código, depuración, refactorización y generación de pruebas unitarias.
- Capacidad de seguir instrucciones conversacionales (etiqueta `conversational` en el Hub).
- Comportamiento "abliterated": menor probabilidad de rechazar peticiones relacionadas con seguridad ofensiva, análisis de vulnerabilidades o contenido sensible.
- Compatible con endpoints de inferencia estándar (`endpoints_compatible`).
- Soporte multilingüe limitado: el Hub declara únicamente inglés (`en`), aunque el modelo base Qwen2.5-Coder tiene capacidades multilingües que podrían persistir parcialmente.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Auditoría de seguridad de código: el modelo puede analizar fragmentos de código en busca de vulnerabilidades (inyección SQL, XSS, desbordamientos) sin las restricciones de rechazo del modelo instructivo original, lo que facilita la generación de pruebas de concepto y explicaciones detalladas de exploits en entornos controlados.
- Generación de código en pipelines de CI/CD: al ser un GGUF ejecutable localmente, puede integrarse en flujos de revisión automática de pull requests para sugerir parches o detectar patrones inseguros sin enviar código a servicios externos.
- Asistente de desarrollo en entornos air-gapped: su naturaleza GGUF y su tamaño de 7B permiten desplegarlo en máquinas sin conexión a Internet, útil en entornos con requisitos estrictos de confidencialidad.
- Investigación en alineación y robustez: el modelo sirve como caso de estudio para evaluar cómo la abliteration y las fusiones TIES afectan a la calidad del código y a la tasa de rechazo, comparándolo con el Qwen2.5-Coder-7B-Instruct original.
- Educación en ciberseguridad: puede usarse en laboratorios de formación para explicar técnicas de ataque y defensa con menos fricción que un modelo filtrado, siempre bajo supervisión.
- Prototipado rápido en hardware de consumo: con cuantizaciones Q4_K_M (4,8 GB) o Q5_K_M (5,5 GB) puede ejecutarse en una RTX 3060 de 12 GB o incluso en un portátil con 8 GB de RAM usando llama.cpp, lo que lo hace adecuado para experimentación local.
- Generación de documentación técnica y comentarios de código: el modelo conserva la capacidad instructiva del Qwen2.5-Coder para tareas de documentación, aunque con menor fiabilidad en cuantizaciones muy agresivas (IQ1, IQ2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - IQ1_S (2,0 GB): ~2,5 GB de VRAM.
  - IQ2_M (2,9 GB): ~3,5 GB de VRAM.
  - Q3_K_M (3,9 GB): ~4,5 GB de VRAM.
  - Q4_K_M (4,8 GB): ~5,5 GB de VRAM (recomendada).
  - Q5_K_M (5,5 GB): ~6,5 GB de VRAM.
  - Q8_0 (no listado, ~8 GB): ~9 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100. Para cuantizaciones Q4_K_M o superiores, una GPU con 8 GB o más es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más usando Q4_K_M o inferior; en GPUs de 4 GB solo con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental), TGI (con conversión previa). El repositorio también es compatible con `transformers` según el Hub, aunque los pesos GGUF requieren llama.cpp o similar.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia orientativa para un 7B en Q4_K_M, en una RTX 4090 se suelen observar del orden de 80-120 tokens/s, y en una RTX 3060 del orden de 30-50 tokens/s, pero estos valores no están confirmados para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-Coder-7B-Instruct-abliterated-TIES-v2.0-i1-GGUF) | 7,6B | no disponible | no disponible | GGUF, Hub | Abliterated + fusión TIES + imatrix GGUF |
| Qwen2.5-Coder-7B-Instruct (original) | 7,6B | 131.072 | Apache 2.0 (según el modelo base de Alibaba) | Safetensors, GGUF | Modelo instructivo oficial, con filtros de contenido |
| DeepSeek-Coder-6.7B-Instruct | 6,7B | 16.384 | Licencia propia de DeepSeek | Safetensors, GGUF | Alternativa de código con contexto más corto |
| CodeLlama-7B-Instruct | 7B | 16.384 | Licencia Llama 2 | Safetensors, GGUF | Modelo de código de Meta, contexto limitado |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.768 | Apache 2.0 | Safetensors, GGUF | Modelo generalista, no específico de código |

La comparativa se basa en características conocidas de los modelos citados; no hay datos de rendimiento específicos de este modelo abliterated para comparar directamente. La licencia del modelo base de Alibaba (Apache 2.0 para Qwen2.5-Coder) podría aplicar, pero la licencia de este repositorio concreto no está declarada, lo que introduce incertidumbre legal.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una fusión TIES de modelos abliterated, puede presentar sesgos no documentados y comportamientos impredecibles en dominios sensibles. La abliteration puede degradar la coherencia en tareas generales.
- Riesgo de alucinación: como todo modelo de 7B, especialmente en cuantizaciones agresivas (IQ1, IQ2), el riesgo de alucinación es elevado. En IQ1_S e IQ1_M la calidad se degrada notablemente (el propio autor las etiqueta como "for the desperate" y "mostly desperate").
- Limitaciones de contexto o idioma: el Hub declara solo inglés; el soporte multilingüe del modelo base puede verse reducido. La longitud de contexto no está confirmada para esta variante.
- Restricciones de licencia: la licencia no está declarada en el repositorio. Aunque el modelo base Qwen2.5-Coder es Apache 2.0, la fusión TIES y la abliteration podrían introducir restricciones adicionales no documentadas. No se recomienda uso comercial sin verificar la licencia con el autor.
- Caveat importante para producción: el repositorio tiene 0 descargas y 0 likes, sin pipeline declarado y sin documentación de calidad. Es un artefacto experimental no validado. La abliteration elimina salvaguardas de seguridad, lo que puede generar contenido dañino o inapropiado; su uso en producción requiere filtros adicionales y supervisión.
- El tamaño del repositorio (90,1 GB) incluye todas las cuantizaciones; descargar solo el archivo GGUF deseado.
- La fusión TIES puede introducir artefactos en los pesos que afecten a la estabilidad numérica en algunas cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/Qwen2.5-Coder-7B-Instruct-abliterated-TIES-v2.0-i1-GGUF
- Modelo base intermedio: https://huggingface.co/BenevolenceMessiah/Qwen2.5-Coder-7B-Instruct-abliterated-TIES-v2.0
- Cuantizaciones estáticas de mradermacher: https://huggingface.co/mradermacher/Qwen2.5-Coder-7B-Instruct-abliterated-TIES-v2.0-GGUF
- Cuantizaciones imatrix de mradermacher: https://huggingface.co/mradermacher/Qwen2.5-Coder-7B-Instruct-abliterated-TIES-v2.0-i1-GGUF
- Modelo original Qwen2.5-Coder-7B-Instruct (referencia): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Guía de uso de GGUF de TheBloke (referenciada en la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- mergekit (herramienta de fusión): https://github.com/arcee-ai/mergekit
- llama.cpp: https://github.com/ggerganov/llama.cpp
