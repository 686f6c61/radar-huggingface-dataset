# EvaryxTechnologies/Evaryx-Cyber-X-GGUF

## Resumen
Evaryx-Cyber-X-GGUF es la version cuantizada en formato GGUF del modelo Evaryx-Cyber-X, un modelo de lenguaje conversacional orientado a ciberseguridad y desarrollado por EvaryxTechnologies. Se distribuye como un fichero unico Q4_K_M listo para su uso con llama.cpp, lo que permite ejecutar inferencia local en hardware de consumo sin necesidad de infraestructura de servidor dedicada.

El modelo deriva de la familia Qwen2 (etiqueta `qwen2` en el Hub) y cuenta con 7.615.616.512 parametros en pesos completos, lo que lo situa en la categoria de modelos densos de ~7.6B. Con un repo de 4.7 GB y una unica cuantizacion publicada (Q4_K_M), esta pensado para despliegues locales de analisis y asistencia en tareas de seguridad.

Su relevancia actual radica en la combinacion de especializacion en ciberseguridad con un formato de despliegue ligero y ampliamente soportado (llama.cpp, endpoints compatibles). No obstante, la informacion publica disponible es muy limitada: no se documentan idiomas soportados, contexto, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen2 (etiqueta `qwen2`; detalles adicionales no disponibles) |
| Parametros totales | 7.615.616.512 (pesos completos, metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada: `Evaryx-Cyber-X.Q4_K_M.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | evaryx-community-license-1.0 (campo `license: other`) |
| Formato de pesos | GGUF (repo de 4.7 GB) |

## Arquitectura y entrenamiento
El modelo base se identifica como Qwen2 segun las etiquetas del Hub, tratandose por tanto de una arquitectura transformer densa de aproximadamente 7.6B de parametros. La model card indica que el modelo fue afinado y convertido a GGUF utilizando Unsloth, herramienta que el autor empleo para acelerar el proceso de conversion y entrenamiento (se cita "2x faster with Unsloth").

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas del modelo base Evaryx-Cyber-X. La unica cuantizacion disponible es Q4_K_M, lo que sugiere un enfoque de despliegue local con compromiso entre tamano y fidelidad numerica.

## Capacidades
- Generacion de texto conversacional (tag `conversational`).
- Especializacion declarada en ciberseguridad (tag `cybersecurity`), aunque no se detallan las tareas concretas cubiertas.
- Compatibilidad con llama.cpp y herramientas derivadas (`llama-cli -hf ... --jinja`).
- Soporte declarado de plantillas de chat mediante `--jinja`, lo que habilita el uso de tool calling segun la plantilla del modelo.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingues: no disponible.
- Capacidades de vision: no disponibles (la model card menciona `llama-mtmd-cli` como ejemplo generico para modelos multimodales, pero no confirma vision en este modelo).

## Casos de uso
- Asistencia en analisis de vulnerabilidades: el modelo puede revisar fragmentos de codigo o logs y proponer explicaciones orientadas a seguridad, aprovechando su especializacion declarada en ciberseguridad.
- Triaje y resumen de alertas: util para condensar informes de escaneo o hallazgos de herramientas como SIEM en resumenes legibles, ejecutandose localmente para no exponer datos sensibles.
- Generacion de reglas y configuraciones: redaccion asistida de reglas de deteccion, politicas o configuraciones de hardening con validacion por parte del analista.
- Formacion y laboratorios: soporte en entornos de practica de ciberseguridad como asistente local para explicar tecnicas, comandos y conceptos sin enviar datos a la nube.
- Automatizacion de respuestas en chatbots internos de seguridad: desplegable con llama.cpp o servidores compatibles OpenAI para integrarlo en flujos de mesa de ayuda.
- Integracion en pipelines de revision de codigo: el soporte de plantilla con `--jinja` permite usar tool calling en scripts automatizados que analicen repositorios en busca de malas practicas de seguridad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el fichero Q4_K_M ocupa aproximadamente 4.7 GB en disco (tamano del repo), por lo que la inferencia completa en GPU requiere entorno a 5-6 GB de VRAM, incluyendo margen para KV cache.
- GPU recomendadas: GPUs consumer con 8 GB o mas de VRAM (RTX 3060 8GB, RTX 4060 Ti 16GB, RTX 4090) son suficientes; para mayor throughput puede usarse A100/H100, aunque el modelo es pequeno para estas.
- Cabe en consumer GPU: si, en tarjetas con al menos 8 GB de VRAM; tambien ejecutable en CPU.
- Despliegue: llama.cpp (`llama-cli`), servidores compatibles con la API de llama.cpp y potencialmente Ollama o vLLM si se adapta el formato.
- Latencia y throughput: no disponibles; con Q4_K_M y ~7.6B parametros es viable esperar velocidades interactivas en GPU consumer, pero no se publican cifras.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye datos sobre modelos comparables ni sus especificaciones, contexto o rendimiento.

## Limitaciones y advertencias
- Informacion publica muy limitada: no hay documentacion de contexto, idiomas, datasets ni benchmarks, lo que dificulta evaluar su calidad tecnica frente a modelos de referencia.
- Sesgos y alucinaciones: al no existir evaluaciones publicadas, no es posible cuantificar sesgos ni tasa de alucinacion.
- Licencia propia (evaryx-community-license-1.0, campo `other`): es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial, ya que puede contener restricciones adicionales.
- Restricciones de contexto: no disponibles; no asumir capacidades de contexto largo.
- Uso en produccion: la ausencia de benchmarks y de documentacion de entrenamiento obliga a realizar evaluaciones propias antes de desplegarlo en entornos criticos.
- Solo se publica la cuantizacion Q4_K_M; la precision reducida puede afectar a tareas sensibles.

## Enlaces
- Hugging Face: https://huggingface.co/EvaryxTechnologies/Evaryx-Cyber-X-GGUF
- Modelo base: https://huggingface.co/EvaryxTechnologies/Evaryx-Cyber-X
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Licencia (fichero en el repo): https://huggingface.co/EvaryxTechnologies/Evaryx-Cyber-X-GGUF/blob/main/LICENSE.md
