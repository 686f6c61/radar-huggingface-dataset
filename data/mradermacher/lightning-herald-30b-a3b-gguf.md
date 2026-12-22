# mradermacher/Lightning-Herald-30B-A3B-GGUF

## Resumen

Lightning-Herald-30B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por EryriLabs y distribuido en formato GGUF por mradermacher. La nomenclatura 30B-A3B indica 30.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, lo que permite una inferencia mucho más rápida que un modelo denso de tamaño equivalente. Esta ficha corresponde concretamente a la versión cuantizada en GGUF del modelo base, generada con llama.cpp.

El modelo está orientado a tareas agénticas y tool calling, según las etiquetas de la model card (hermes-agent, agentic, tool-calling). Fue ajustado mediante QLoRA con Axolotl sobre el conjunto de datos DJLougen/hermes-agent-traces-filtered, lo que sugiere un entrenamiento centrado en trazas de agentes y uso de herramientas. La arquitectura base se etiqueta como "nemotron", lo que apunta a una familia MoE de NVIDIA o derivada de ella, aunque la model card no detalla la arquitectura exacta.

Su relevancia práctica radica en que ofrece un modelo MoE de 30B en cuantizaciones desde 18,8 GB (Q2_K) hasta 35,1 GB (Q8_0), lo que permite desplegarlo en GPUs de consumo de gama alta o en servidores modestos con llama.cpp o Ollama, manteniendo capacidades de razonamiento agéntico y llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta "nemotron" en la model card; detalles no disponibles) |
| Parametros totales | 30B (según nomenclatura del nombre; no verificado en la model card) |
| Parametros activos | 3B (según nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y variantes i1/imatrix en repo separado) |
| Idiomas soportados | inglés (en) |
| Licencia | openmdw-1.1 (Open Model Development Workflow 1.1) |
| Formato de pesos | GGUF (cuantizado); el modelo base usa formato transformers/safetensors |
| Tamano del repo | 268,6 GB (incluye todas las cuantizaciones) |
| Modelo base | EryriLabs/Lightning-Herald-30B-A3B |
| Dataset de ajuste | DJLougen/hermes-agent-traces-filtered |
| Metodo de ajuste | QLoRA con Axolotl |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como "nemotron", lo que sugiere una arquitectura MoE de la familia Nemotron de NVIDIA, aunque no se proporcionan detalles sobre número de expertos, dimensión oculta, número de capas ni mecanismo de enrutamiento. El nombre 30B-A3B indica 30.000 millones de parámetros totales con 3.000 millones activos, patrón típico de MoE con enrutamiento disperso. No hay información sobre el número de tokens de entrenamiento del modelo base ni sobre la composición del dataset original.

El ajuste fino se realizó mediante QLoRA con Axolotl sobre el dataset DJLougen/hermes-agent-traces-filtered, un conjunto de trazas de agentes filtradas. Esto indica un entrenamiento de tipo SFT (supervised fine-tuning) orientado a comportamiento agéntico y uso de herramientas. No se menciona RLHF, DPO ni otras técnicas de alineación. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o mecanismos híbridos.

## Capacidades

- Generación de texto en inglés, orientada a conversaciones multi-turno.
- Tool calling y function calling, según las etiquetas "tool-calling" y "hermes-agent".
- Comportamiento agéntico y razonamiento multi-paso, derivado del ajuste sobre trazas de agentes.
- Integración con endpoints compatibles (etiqueta "endpoints_compatible").
- Capacidad de conversación (etiqueta "conversational").
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni modo de razonamiento explícito.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Agentes autónomos con uso de herramientas: el ajuste sobre hermes-agent-traces-filtered lo hace adecuado para pipelines donde el modelo decide qué función invocar, interpreta resultados y continúa el bucle de razonamiento.
- Asistentes de atención al cliente con integración de APIs: puede gestionar conversaciones multi-turno e invocar funciones de consulta de pedidos, estado de tickets o bases de conocimiento mediante tool calling.
- Automatización de flujos de trabajo en CI/CD: como agente que interpreta logs, decide acciones y llama a herramientas de despliegue o consulta de estado.
- Generación asistida de código con ejecución de herramientas: el modelo puede proponer código y llamar a funciones de ejecución o validación dentro de un entorno controlado.
- Orquestación de agentes en entornos de desarrollo: como planificador que descompone tareas y delega en herramientas o subagentes.
- Despliegue en local con llama.cpp u Ollama: gracias a las cuantizaciones GGUF de 18,8 a 35,1 GB, puede ejecutarse en estaciones de trabajo con GPU de consumo alta para prototipado de agentes sin depender de la nube.
- Evaluación de trazas agénticas: como modelo de referencia para comparar comportamiento en tareas de tool calling frente a otros modelos ajustados con el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización GGUF):
  - Q2_K / Q3_K_S: ~18,8 GB de pesos; VRAM práctica ~20-22 GB.
  - IQ4_XS: ~19,1 GB; VRAM práctica ~21-23 GB.
  - Q3_K_M / Q3_K_L: ~20,8-21,7 GB; VRAM práctica ~23-25 GB.
  - Q4_K_S / Q4_K_M: ~22,9-25,5 GB; VRAM práctica ~25-28 GB.
  - Q5_K_S / Q5_K_M: ~24,9-27,1 GB; VRAM práctica ~27-30 GB.
  - Q6_K / Q8_0: ~35,0-35,1 GB; VRAM práctica ~37-40 GB.
- GPU recomendadas:
  - Consumer: RTX 4090 (24 GB) puede ejecutar Q3_K_L o IQ4_XS con contexto moderado; Q4_K_S requiere ajustar el contexto o usar offload parcial a CPU.
  - Profesional: A6000 (48 GB), RTX 6000 Ada (48 GB), A100 40/80 GB, H100 80 GB para cuantizaciones altas y contexto largo.
  - Multi-GPU: dos RTX 4090 o una A6000 permiten Q5/Q6 con margen.
- Cabe en consumer GPU: sí, en RTX 4090 con cuantizaciones Q2_K a IQ4_XS; en GPUs de 16 GB no cabe completo y requeriría offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; para el modelo base en formato transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~3B activos, se espera throughput notablemente superior a un denso de 30B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lightning-Herald-30B-A3B (este) | 30B totales / ~3B activos | no disponible | openmdw-1.1 | GGUF, transformers | Ajuste agéntico con QLoRA |
| Modelos MoE de ~30B de la familia Nemotron | no disponible | no disponible | no disponible | no disponible | No se dispone de datos concretos en la información proporcionada |
| Modelos densos de 30B (referencia genérica) | 30B | variable | variable | safetensors, GGUF | Mayor coste de inferencia por token al activar todos los parámetros |

No se dispone de información suficiente en la documentación proporcionada para establecer comparativas cuantitativas con modelos concretos de la misma categoría. La ventaja estructural del modelo es su naturaleza MoE (~3B activos), que reduce el coste computacional por token frente a densos de 30B, a cambio de una mayor huella de memoria total.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No se documentan benchmarks, por lo que el rendimiento real en tareas agénticas no está verificado públicamente.
- La licencia openmdw-1.1 es una licencia "other"; es necesario revisar los términos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- El ajuste se realizó sobre un dataset específico de trazas de agentes (hermes-agent-traces-filtered); el modelo puede degradarse fuera de ese dominio.
- Riesgo de alucinación inherente a modelos de lenguaje; en tool calling puede invocar funciones inexistentes o con argumentos incorrectos.
- No se especifica la longitud de contexto soportada; el despliegue con contexto largo debe validarse empíricamente.
- El repositorio GGUF ocupa 268,6 GB en total; descargar cuantizaciones individuales es necesario para uso práctico.
- Las cuantizaciones Q2_K y Q3_K_S tienen calidad reducida; se recomienda Q4_K_M o superior para producción.
- El autor de la cuantización (mradermacher) no es el desarrollador del modelo base; los problemas de calidad deben reportarse al modelo base EryriLabs/Lightning-Herald-30B-A3B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lightning-Herald-30B-A3B-GGUF
- Modelo base: https://huggingface.co/EryriLabs/Lightning-Herald-30B-A3B
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/Lightning-Herald-30B-A3B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Lightning-Herald-30B-A3B-GGUF
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Dataset de ajuste: https://huggingface.co/datasets/DJLougen/hermes-agent-traces-filtered
- FAQ del cuantizador: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
