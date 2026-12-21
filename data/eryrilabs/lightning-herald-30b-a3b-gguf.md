# EryriLabs/Lightning-Herald-30B-A3B-GGUF

## Resumen

Lightning-Herald-30B-A3B-GGUF es la distribucion en formato GGUF del modelo Lightning-Herald-30B-A3B, un ajuste fino (fine-tune) de tipo Hermes-Agent realizado por EryriLabs (Dwain Barnes) sobre NVIDIA Nemotron 3.5 Lightning. El modelo base tiene 30B parametros totales con 3B activos, lo que indica una arquitectura Mixture-of-Experts (MoE) de tipo Nemotron-H, disenada para despliegue eficiente en inferencia manteniendo capacidad de razonamiento y uso de herramientas.

El repositorio contiene unicamente los pesos cuantizados para llama.cpp en cinco niveles (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0), con el objetivo de facilitar el despliegue local en GPUs de consumo y servidores modestos. El ajuste esta orientado explicitamente a flujos agenticos y tool calling, con integracion documentada para Hermes Agent y soporte de plantillas Jinja para parseo estructurado de llamadas a herramientas.

Su relevancia actual radica en que combina un modelo de 30B con solo 3B activos por token, lo que reduce drasticamente los requisitos de computo frente a un denso de tamano equivalente, y lo hace viable en una unica GPU de 24 GB con contexto largo usando la cuantizacion IQ4_XS (19 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Nemotron-H, segun etiquetas del autor) |
| Parametros totales | 32.913.266.240 (aproximadamente 32,9B) |
| Parametros activos | 3B (segun denominacion "30B-A3B" y model card) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecucion usa `-c 32768` |
| Tipos de cuantizacion | IQ4_XS (19 GB), Q4_K_M (25 GB), Q5_K_M (27 GB), Q6_K (35 GB), Q8_0 (35 GB) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo base) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Nemotron-H de NVIDIA, una variante Mixture-of-Experts del transformer con 30B parametros totales y 3B activos por token, segun la model card y las etiquetas del repositorio. El ajuste fino fue realizado por EryriLabs sobre NVIDIA Nemotron 3.5 Lightning con un enfoque de tipo Hermes-Agent, orientado a comportamiento agentico y tool calling. La model card indica que los datos de entrenamiento utilizados eran de licencia Apache 2.0, aunque no se especifica el numero de tokens ni la composicion del dataset.

Las cuantizaciones GGUF se generaron con llama.cpp b10413 mediante `convert_hf_to_gguf.py` seguido de `llama-quantize`, partiendo de los pesos BF16 publicados. Se requiere una build de llama.cpp con soporte para Nemotron-H (b10413 o superior). La model card recomienda `--jinja` para que llama.cpp renderice la plantilla de chat con las herramientas del usuario y parsee las llamadas a herramientas en `tool_calls` estructurados, y sugiere los parametros de muestreo `--temp 1.0 --top-p 0.95` como recomendacion de NVIDIA para el modelo base.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Tool calling y function calling con parseo estructurado mediante `--jinja` en llama.cpp.
- Comportamiento agentico y razonamiento multi-paso, segun las etiquetas `agentic` y `hermes-agent`.
- Integracion documentada con Hermes Agent apuntando a un endpoint compatible con la API de OpenAI (`http://127.0.0.1:8080/v1`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente local con tool calling: el modelo puede ejecutarse via `llama-server` con `--jinja` y conectarse a Hermes Agent en un endpoint compatible con OpenAI, gestionando llamadas a herramientas estructuradas en flujos de automatizacion personal o de investigacion.
- Asistente de codigo en estacion de trabajo: con la cuantizacion IQ4_XS (19 GB) cabe en una GPU de 24 GB con contexto de 32K, lo que permite mantener conversaciones largas sobre repositorios y generar parches o scripts en local sin depender de la nube.
- Automatizacion de tareas multi-paso: su perfil agentico y MoE de 3B activos reduce la latencia por token frente a un denso de 30B, adecuado para bucles de planificacion y ejecucion con varias llamadas a herramientas.
- Prototipado de pipelines de agentes en investigacion: al ser un ajuste abierto con licencia OpenMDW-1.1 y datos Apache 2.0, permite experimentar con configuraciones de agentes y evaluar el impacto del ajuste Hermes-Agent frente al Nemotron base.
- Despliegue en servidor modesto con offload: las variantes Q4_K_M (25 GB) y Q5_K_M (27 GB) permiten ejecutar el modelo en dos GPUs o en una de 24 GB con offload parcial a CPU, util para entornos de desarrollo sin hardware de datacenter.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye cinco niveles de cuantizacion, lo que facilita medir el compromiso entre calidad y memoria en un mismo modelo y decidir la variante optima para produccion.
- Chat conversacional de proposito general: la etiqueta `conversational` y el pipeline `text-generation` lo hacen apto para asistentes de chat locales con contexto extendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los benchmarks completos y los detalles de entrenamiento estan en el repositorio del modelo base (`EryriLabs/Lightning-Herald-30B-A3B`), pero no se incluyen cifras en este repositorio GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ4_XS 19 GB, Q4_K_M 25 GB, Q5_K_M 27 GB, Q6_K 35 GB, Q8_0 35 GB (tamanos de archivo; la VRAM real anade overhead de contexto KV).
- GPU recomendadas: una GPU de 24 GB (por ejemplo RTX 4090 o A5000) es el objetivo declarado para IQ4_XS con contexto grande; Q4_K_M y Q5_K_M requieren dos GPUs o offload parcial a CPU en 24 GB; Q6_K y Q8_0 necesitan al menos 40-48 GB de VRAM o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con IQ4_XS y contexto de hasta 32K segun el ejemplo de la model card; en GPUs de 16 GB no cabe en ninguna cuantizacion publicada.
- Opciones de despliegue: llama.cpp (build b10413 o superior con soporte Nemotron-H), `llama-server` con `--jinja`, integracion con Hermes Agent via endpoint compatible con OpenAI. Otras opciones (vLLM, TGI, Ollama) no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el autor menciona un benchmark "before/after" con IQ4_XS pero no publica cifras en esta model card.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Lightning-Herald-30B-A3B-GGUF | 32,9B | 3B | No disponible (ejemplo con 32K) | OpenMDW-1.1 | GGUF |
| NVIDIA Nemotron 3.5 Lightning (base) | 30B | 3B | No disponible | No disponible | No disponible |
| Lightning-Herald-30B-A3B (BF16) | 32,9B | 3B | No disponible | OpenMDW-1.1 | Safetensors (repo base) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El autor declara explicitamente que es un lanzamiento independiente de hobby e investigacion, proporcionado "AS IS" y sin garantia de ningun tipo.
- Riesgo de alucinacion: la model card advierte que los modelos de lenguaje pueden generar salidas inexactas, incompletas o sesgadas, y que nada generado constituye asesoramiento legal, medico, financiero ni de seguridad critica.
- No debe usarse para toma de decisiones de alto riesgo u operativas sin verificacion humana.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue adecuado.
- Restricciones de licencia: OpenMDW-1.1 heredada del modelo base; el uso comercial esta sujeto a los terminos de dicha licencia y a las licencias upstream del modelo base, que deben revisarse antes de produccion.
- Requiere una build de llama.cpp con soporte Nemotron-H (b10413 o superior); versiones anteriores no cargaran el modelo correctamente.
- Sin `--jinja`, el parseo de llamadas a herramientas no se realiza de forma estructurada, lo que degrada el comportamiento agentico.
- El repositorio ocupa 141,4 GB en total por incluir cinco cuantizaciones; descargar solo la variante necesaria.
- No se publican benchmarks en este repositorio, por lo que la calidad real del ajuste frente al modelo base no esta cuantificada aqui.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EryriLabs/Lightning-Herald-30B-A3B-GGUF
- Modelo base (BF16): https://huggingface.co/EryriLabs/Lightning-Herald-30B-A3B
- Perfil del autor: https://huggingface.co/EryriLabs
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
