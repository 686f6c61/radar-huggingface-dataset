# luxfi/zen-agent-4b

## Resumen

zen-agent-4b es un modelo de lenguaje de pesos abiertos orientado a tool calling y flujos agénticos, publicado bajo el paraguas Zen LM y desarrollado conjuntamente por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation. Todo apunta a un modelo derivado de la familia Qwen3 (el tag `qwen3` aparece en los metadatos del Hub), con 4.022.468.096 parámetros según los pesos completos registrados, y una ventana de contexto de 32.000 tokens.

Está pensado para tareas de asistencia conversacional y automatización agéntica: invocación de herramientas, function calling y razonamiento multi-paso. El repo incluye pesos en safetensors y cuantizaciones GGUF con método imatrix, lo que facilita su despliegue en GPUs de consumo. Su relevancia radica en que elogia un formato pequeño (4B) y licencia Apache 2.0 sin restricciones de uso comercial.

No obstante, la model card es muy escueta: no detalla composición del dataset, proceso de post-entrenamiento ni benchmarks, por lo que gran parte de las especificaciones quedan marcadas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3, deno de tags del Hub) |
| Parametros totales | 4.022.468.096 (~4,0B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.000 tokens (nota: no confirmado en la model card) |
| Tipos de cuantizacion | GGUF con método imatrix (disponible en el repo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF; además del repo completo de 22,5 GB |
| Pipeline | text-generation |
| Librería | transformers |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de indicar la librería `transformers` y el tag `qwen3`, que sugiere que los pesos derivan de la arquitectura Qwen3 de 4B (transformer denso con normalización RMSNorm y atención con RoPE, según la arquitectura estándar de la familia). No se especifican el número de capas, de cabezas de atención, ni si se utiliza atención agrupada (GQA) o decodificación especulativa.

Tampoco hay información sobre el proceso de entrenamiento: no se documenta el número de tokens vistos, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otros ajustes. Los tags incluyen `agent`, `function-calling` y `tool-use`, lo que indica que el modelo ha sido ajustado para esas capacidades, pero las metas no se detallan. El repositorio incluye un fichero NOTICE adicional bajo licencia Apache 2.0, habitual cuando las obras derivadas conservan accidentes de terceros.

## Capacidades

- Generación de texto en inglés, orientada a conversación.
- Tool calling y function calling (según tags y descripción).
- Uso dentro de flujos agénticos multi-paso.
- Razonamiento y tareas conversacionales de tipo asistente.
- Capacidades multilingües: limitadas al inglés según la metadata (`language: en`).
- No se documentan capacidades de visión, audio ni modos de razonamiento extendidos.

## Casos de uso

- Asistente de atención al cliente: el modelo gestiona turnos conversacionales y puede invocar APIs de consulta de pedidos o tickets mediante function calling; su tamaño de 4B permite ejecutarlo en servidores modestos, aunque solo en inglés.
- Automatización de agentes de búsqueda en bases de datos: se le pueden pasar esquemas de herramientas y el modelo decide qué consulta lanzar; adecuado por su entrenamiento específico en tool use.
- Enrutamiento de peticiones en un orquestador de agentes: por su pequeño tamaño y baja latencia (cuando se cuantiza a Q4), actúa como router de intenciones delegando en modelos mayores.
- Generación asistida de código con ejecución de funciones: el modelo puede llamar a herramientas de compilación o tests, integrándose en pipelines de CI/CD cuando se expone como endpoint.
- Automatización de tareas internas con RPA: agentes que rellenan formularios o llaman a servicios REST invocando herramientas definidas en JSON Schema.
- Prototipado de sistemas multi-agente en portátiles: al ser un 4B con cuantizaciones GGUF, permite experimentar con frameworks de agentes en una RTX 4090 o incluso en Apple Silicon.
- Indexación y resumen de documentos en inglés: como modelo base para pipelines de extracción asistida con herramientas de búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia (4,0B parámetros):
  - FP16/BF16: en torno a 8-9 GB de VRAM más overhead de KV cache.
  - Cuantización Q8: ~4,5 GB.
  - Cuantización Q4: ~2,5-3 GB.
- GPUs recomendadas: A100, H100 o L40S para despliegue de producción con contexto largo; RTX 4090 o RTX 3090 para uso local cómodo; A10G para endpoints gestionados.
- Cabe en GPU de consumo en cuantizaciones Q4 y Q8 (RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4090). En Q4 puede caber también en tarjetas con 8 GB holgado sin contexto largo.
- Opciones de despliegue: `transformers` (según la model card), llama.cpp/Ollama con los GGUF provistos (tag `imatrix`), vLLM y TGI (el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI).
- Throughput y latencia: no disponibles. Se estima que en Q4 sobre una RTX 4090 se pueden alcanzar decenas de tokens por segundo, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zen-agent-4b | ~4,0B | No confirmado (32k según ficha) | Sí | Apache-2.0 | HF (repo `luxfi/zen-agent-4b`) |
| Qwen3-4B | ~4,0B | 32k (familia Qwen3) | Sí (según documentación oficial) | Apache-2.0 | HF (Qwen) |
| Llama 3.2 3B Instruct | ~3,2B | 128k | Sí | Llama 3.2 Community License | HF (Meta) |
| Gemma 2 2B | ~2,6B | 8k | No nativo | Gemma Terms | HF (Google) |

Nota: los datos de los modelos comparativos provienen de documentación general de sus familias y no están verificados en el material proporcionado; los de zen-agent-4b se basan exclusivamente en la model card y los metadatos del Hub. No hay benchmarks comparativos disponibles que permitan contrastar rendimiento.

## Limitaciones y advertencias

- Solo soporta inglés: el uso en español requerirá evidentemente prompts en inglés o fine-tuning, sin garantías de calidad fuera de ese idioma.
- La model card no menciona sesgos ni datos de evaluación; no hay evidencia de red-teaming ni de mitigaciones documentadas.
- Riesgo de alucinación inherente a un 4B sin documentación de evaluación; no se recomienda confiar en él en dominios sensibles sin verificación.
- El nombre del repo en el Hub es `luxfi/zen-agent-4b` mientras la model card referencia `zenlm/zen-agent-4b`; hay duplicidad de espacios de nombres que conviene aclarar.
- Descargas y likes son 0 en el momento de redacción (creado y actualizado el 2027-01-01); no hay comunidad verificada.
- Aunque la licencia es Apache-2.0, la model card remite a ficheros LICENSE y NOTICE del repo; conviene revisarlos antes de producción para detectar atribuciones de terceros procedentes de la familia Qwen3.
- No hay información sobre el método de cuantización GGUF (¿Q4_K_M? ¿Q5_K_M? ¿IQ4_XS?) más allá del tag `imatrix`.
- Contexto de 32.000 tokens no confirmado en la model card; verificar antes de diseñar aplicaciones con ventanas extensas.

## Enlaces

- Hugging Face: https://huggingface.co/luxfi/zen-agent-4b
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Colección Zen Agent: https://huggingface.co/collections/zenlm/zen-agent-tool-use-at-4b
- CEO en LinkedIn: https://www.linkedin.com/in/antje-worring/
- CTO fundador en LinkedIn: https://www.linkedin.com/in/zeekay/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
