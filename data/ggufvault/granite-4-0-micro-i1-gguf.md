# ggufvault/granite-4.0-micro-i1-GGUF

## Resumen

`ggufvault/granite-4.0-micro-i1-GGUF` es una reedición cuantizada en formato GGUF del modelo `ibm-granite/granite-4.0-micro` de IBM, publicada por el usuario ggufvault. Se trata de una familia de ficheros GGUF con cuantizaciones no lineales `IQ4_NL`, `IQ4_XS` e `IQ3_M`, generadas con llama.cpp y una matriz de importancia (imatrix) calibrada sobre un corpus híbrido de chat, uso de herramientas, código y razonamiento. El objetivo es ofrecer una versión compacta del modelo base lista para ejecutarse en entornos locales mediante Ollama, llama.cpp, LM Studio, Jan o Open WebUI.

El modelo subyacente tiene 3.402.836.480 parámetros (3,40B) y emplea la arquitectura `GraniteMoeHybridForCausalLM`, una arquitectura híbrida con componentes MoE y una ventana de contexto máxima de 131.072 tokens. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio ocupa 5,8 GB en total y acumula 1083 descargas en el momento de la consulta.

La relevancia de esta ficha radica en que permite desplegar un modelo de contexto largo (128K) en hardware de consumo, gracias a cuantizaciones de 3 y 4 bits que reducen drásticamente la huella de memoria respecto a los pesos originales en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybridForCausalLM (híbrida MoE) |
| Parametros totales | 3.402.836.480 (3,40B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (con protección Q8_0 en tensores de salida y embeddings) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base está en safetensors |
| Modelo base | ibm-granite/granite-4.0-micro |
| Librería | transformers |
| Pipeline | text-generation |
| Tamaño del repo | 5,8 GB |
| Token EOS | `<|end_of_text|>` |
| Chat template | Jinja2 embebido en el GGUF, compatible con `--jinja` |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `GraniteMoeHybridForCausalLM`, una variante híbrida de tipo MoE (mixture of experts) sobre un transformer causal. No se dispone en la información proporcionada del número de parámetros activos por token, del número de expertos ni del detalle de las capas híbridas. La ventana de contexto máxima es de 131.072 tokens.

Esta publicación no es un entrenamiento nuevo, sino una cuantización post-entrenamiento del modelo de IBM. El proceso de cuantización utiliza cuantizaciones no lineales `IQ*` con protección `Q8_0` en los tensores de salida y de embeddings (perfil `sota_protect`). La calibración se realizó con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada cubre chat multi-turno, llamadas a herramientas, razonamiento matemático con cadena de pensamiento y fragmentos de código. No se dispone de información sobre RLHF, DPO u otras fases de alineamiento del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional con plantilla de chat Jinja2 embebida.
- Soporte de tool calling / function calling mediante etiquetas XML `<tools>`, `<tool_call>` y objetos JSON con nombre de función y argumentos.
- Soporte de razonamiento sobre documentos: la plantilla admite un bloque `<documents>` para grounding en fuentes proporcionadas.
- Razonamiento multi-paso y cadena de pensamiento, reflejado en la composición del corpus de calibración (OpenHermes, GSM8K).
- Generación de código, con instrucciones de Python incluidas en la calibración.
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistente local en escritorio con LM Studio u Ollama: el modelo cabe en GPU de consumo con cuantización IQ4_XS y ofrece 128K de contexto, lo que permite mantener conversaciones largas y adjuntar documentos extensos sin salir del equipo.
- Atención al cliente automatizada: la plantilla de chat soporta conversaciones multi-turno y tool calling, de modo que el modelo puede consultar APIs internas (estado de pedidos, tickets) mediante funciones declaradas en `<tools>`.
- RAG sobre documentación técnica: el bloque `<documents>` de la plantilla permite inyectar fragmentos recuperados y forzar respuestas alineadas con las fuentes, reduciendo alucinaciones en dominios acotados.
- Generación y revisión de código en pipelines de CI/CD: el modelo puede integrarse vía llama.cpp o vLLM para sugerir parches, explicar errores de compilación o generar tests, con la ventaja de una huella de memoria baja.
- Extracción estructurada de información: el soporte de tool calling con salida JSON permite convertir texto libre en registros estructurados (facturas, currículums, informes) en entornos con requisitos de privacidad.
- Agentes de automatización de escritorio: con 128K de contexto y llamadas a herramientas, el modelo puede encadenar varios pasos (leer fichero, ejecutar comando, resumir resultado) en un flujo local.
- Tutoría y resolución de problemas matemáticos: la calibración con GSM8K y OpenHermes favorece respuestas paso a paso en tareas de razonamiento cuantitativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta el corpus de calibración y el perfil de cuantización, sin métricas de evaluación comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia (3,40B parámetros):
  - IQ3_M: aproximadamente 1,6-1,8 GB de pesos, más overhead de contexto KV.
  - IQ4_XS: aproximadamente 1,9-2,1 GB de pesos.
  - IQ4_NL: aproximadamente 2,0-2,2 GB de pesos.
  - Con contexto de 128K, el KV cache puede añadir varios GB adicionales según el modelo y el backend; se recomienda cuantizar el KV cache (Q8_0 o Q4_0) en llama.cpp.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para contexto corto; 8-12 GB para contexto medio; 24 GB (RTX 3090/4090) para contexto largo con KV cache en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y GPUs integradas con memoria unificada (Apple Silicon M1/M2/M3 con 8 GB o más).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repositorio está etiquetado como compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.0-micro-i1-GGUF (este) | 3,40B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantización iMatrix de IBM Granite 4.0 Micro |
| ibm-granite/granite-4.0-micro | 3,40B | 131.072 | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| ggufvault/granite-4.0-micro-GGUF | 3,40B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizaciones K-quants estándar del mismo autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo base de IBM sin documentación de sesgos en esta ficha, se recomienda evaluar en el dominio de uso.
- Riesgo de alucinación: presente como en cualquier modelo generativo; la plantilla de documentos ayuda a mitigarlo en tareas de RAG, pero no lo elimina.
- Limitaciones de contexto o idioma: la ventana es de 131.072 tokens, pero el rendimiento efectivo en contextos muy largos puede degradarse; los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales conocidas.
- Caveats para producción: las cuantizaciones IQ3_M e IQ4_XS introducen pérdida de precisión respecto al modelo base; para tareas sensibles a exactitud (matemáticas, código crítico) se recomienda validar contra el modelo en safetensors o usar Q8_0/Q6_K del repositorio hermano. La fecha de creación del repositorio (2026-12-21) debe verificarse antes de desplegar en producción.
- El modelo base es de 3,40B parámetros; su capacidad de razonamiento complejo es inferior a la de modelos de mayor tamaño, por lo que conviene acotar expectativas en tareas de alta dificultad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.0-micro-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro
- Repositorio de cuantizaciones K-quants del mismo autor: https://huggingface.co/ggufvault/granite-4.0-micro-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
