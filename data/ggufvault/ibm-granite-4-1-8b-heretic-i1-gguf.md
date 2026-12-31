# ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF

## Resumen

Este repositorio distribuye cuantizaciones GGUF del modelo IBM-granite-4.1-8b-heretic, una variante "abliterated" (sin mecanismos de rechazo) del granite-4.1-8b de IBM. Lo publica el usuario ggufvault, que se encarga exclusivamente de la cuantización; el modelo original modificado es obra de heretic-org y el modelo base subyacente pertenece a la familia Granite 4.1 de IBM. El modelo cuenta con 8.380 millones de parámetros en arquitectura GraniteForCausalLM y una ventana de contexto de 131.072 tokens.

La relevancia de esta ficha radica en que permite ejecutar localmente en hardware de consumo un modelo conversacional de 8B con contexto muy largo y soporte de tool calling, mediante cuantizaciones no lineales IQ4_NL e IQ4_XS generadas con llama.cpp y calibradas con el corpus bartowski_v6 (mezcla de chat, tool calling, código y razonamiento). La variante "heretic" reduce drásticamente las negativas del modelo (5/416 frente a 409/416 del original según la model card), lo que la hace útil para aplicaciones donde los filtros de seguridad del modelo base resultan demasiado restrictivos, pero también introduce riesgos que deben evaluarse antes de usarla en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer decoder-only) |
| Parametros totales | 8.380.551.168 (8,38B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Granite 4.1 de IBM, con 8,38B de parámetros y ventana de contexto de 131.072 tokens. La variante heretic de heretic-org aplica una modificación de tipo "abliterated" sobre el modelo original para eliminar los mecanismos de rechazo; según la model card, la divergencia KL respecto al original es de 0,0285 y las negativas caen de 409/416 a 5/416.

Las cuantizaciones de este repositorio se generaron con llama.cpp usando cuantización no lineal IQ* con protección de tensores de salida y embeddings en Q8_0 (perfil `sota_protect`), calibradas con el corpus bartowski_v6, que combina el dataset de calibración de Bartowski, OpenHermes-2.5, GSM8K y python_code_instructions_18k_alpaca. No se dispone de información sobre el entrenamiento original de Granite 4.1-8b (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla Jinja2 embebida en el GGUF (compatible con `--jinja`).
- Soporte de tool calling / function calling mediante etiquetas XML `<tools>` y `<tool_call>` definidas en la plantilla de chat.
- Soporte de documentos externos en contexto mediante etiquetas `<documents>`, con instrucción de responder alineado con los hechos proporcionados.
- Ventana de contexto de 131.072 tokens, adecuada para tareas de recuperación y razonamiento sobre documentos largos.
- Capacidades de código y matemáticas implícitas en la calibración (GSM8K, instrucciones de código Python), aunque no se detallan evaluaciones específicas.
- Modo conversacional sin filtros de rechazo (variante abliterated), lo que permite respuestas ante consultas que el modelo base rechazaría.
- No se mencionan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistente local de atención al cliente: con 131.072 tokens de contexto puede mantener conversaciones multi-turno extensas y consultar documentación adjunta mediante el bloque `<documents>`, ejecutándose en una GPU de consumo con cuantización IQ4.
- Automatización de agentes con tool calling: la plantilla de chat define el formato `<tool_call>` con JSON, lo que permite integrar el modelo en pipelines que invocan funciones externas (APIs, bases de datos) usando llama.cpp u Ollama.
- Generación de código en local: el modelo se calibró con instrucciones de Python y puede usarse como asistente de programación en entornos sin conexión mediante LM Studio o Ollama, sin enviar código a servicios externos.
- Procesamiento de documentos largos: la ventana de 128K permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de conocimiento completas en una sola pasada.
- Investigación sobre alineación y seguridad: la variante heretic, con solo 5/416 negativas y KL de 0,0285, sirve para estudiar el efecto de la eliminación de rechazos en modelos de 8B y comparar comportamientos frente al Granite original.
- Chat sin restricciones temáticas en entornos privados: para aplicaciones creativas o de análisis donde los filtros del modelo base interfieren, la variante abliterated ofrece respuestas más directas, siempre bajo responsabilidad del operador.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ4_NL e IQ4_XS reducen el peso a aproximadamente 4-5 GB, permitiendo inferencia en CPU con llama.cpp para prototipos y pruebas.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (heretic-org/IBM-granite-4.1-8b-heretic), previos a la cuantización:

| Metrica | Este modelo | Modelo original (ibm-granite/granite-4.1-8b) |
|---|---|---|
| Divergencia KL | 0,0285 | 0 (por definición) |
| Negativas (refusals) | 5/416 | 409/416 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5,5 GB con IQ4_NL o IQ4_XS (modelo de 8,38B más overhead de contexto); el repositorio completo ocupa 9,8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para contexto completo; A100/H100 solo si se necesita alto throughput o contexto de 128K con batching.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más usando IQ4; con contexto muy largo se recomienda 12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye plantilla Jinja2 lista para `--jinja`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF (este) | 8,38B | 131.072 | KL 0,0285; 5/416 negativas | Apache 2.0 | GGUF en HF |
| ibm-granite/granite-4.1-8b | 8B (aprox.) | no disponible | 409/416 negativas (referencia) | Apache 2.0 | HF |
| heretic-org/IBM-granite-4.1-8b-heretic | 8,38B | 131.072 | KL 0,0285; 5/416 negativas | Apache 2.0 | HF (pesos sin cuantizar) |
| ggufvault/IBM-granite-4.1-8b-heretic-GGUF | 8,38B | 131.072 | K-quants estándar (Q8_0 a Q4_K_M) | Apache 2.0 | GGUF en HF |

## Limitaciones y advertencias

- La variante heretic elimina los rechazos del modelo base; puede generar contenido que el Granite original bloquearía, con implicaciones legales y de seguridad según el uso.
- Riesgo de alucinación inherente a modelos de 8B; la plantilla de documentos mitiga parcialmente este riesgo solo cuando se aportan fuentes.
- No se especifican los idiomas soportados en la información disponible; el rendimiento multilingüe no está verificado.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated debe revisarse según la normativa aplicable y las políticas del operador.
- Las cuantizaciones IQ4 introducen pérdida de precisión frente a los pesos originales; para tareas sensibles se recomienda usar Q8_0 o los pesos sin cuantizar.
- El modelo base modificado es de terceros (heretic-org); no hay garantía de mantenimiento ni soporte oficial de IBM sobre esta variante.
- No hay datos de benchmarks estándar publicados para esta cuantización concreta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF
- Modelo base modificado: https://huggingface.co/heretic-org/IBM-granite-4.1-8b-heretic
- Modelo original de IBM: https://huggingface.co/ibm-granite/granite-4.1-8b
- Cuantizaciones K-quants estándar: https://huggingface.co/ggufvault/IBM-granite-4.1-8b-heretic-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
