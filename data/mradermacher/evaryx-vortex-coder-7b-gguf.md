# mradermacher/Evaryx-Vortex-Coder-7B-GGUF

## Resumen
Evaryx-Vortex-Coder-7B-GGUF es la distribucion en cuantizacion GGUF del modelo de codigo Evaryx-Vortex-Coder-7B, un modelo de 7.6 mil millones de parametros orientado a ingenieria de software, function calling, uso de herramientas y agentes de IA. Lo publica el usuario mradermacher, que compila y pone a disposicion cuantizaciones de modelos abiertos ya existentes; el modelo original es de EvaryxTechnologies. El modelo base esta etiquetado en ingles y en el ecosistema de agentes de codigo (cline, ollama, full-stack). Su principal utilidad es permitir ejecutar un modelo codificador de 7B en hardware consumer y en despliegues locales con llama.cpp, Ollama o vLLM, con un abanico de cuantizaciones desde 3.1 GB hasta 15.3 GB.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante en la informacion disponible) |
| Parametros totales | 7.615.616.512 (7.6B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes i1/imatrix en el repo hermano) |
| Idiomas soportados | ingles (en) |
| Licencia | evaryx-community-license-1.0 (other) |
| Formato de pesos | GGUF; el repositorio original esta en formato safetensors/transformers |

## Arquitectura y entrenamiento
La model card proporcionada es la del repositorio de cuantizaciones de mradermacher y no incluye detalles sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento. Los metadatos del Hub indican un total de 7.615.616.512 parametros y que la transformacion a GGUF es de tipo conversor HF con cuantizacion estatica (quantize_version 2, output_tensor_quantised 1). No se dispone de informacion sobre corpus de entrenamiento, numero de tokens, uso de RLHF o DPO, ni de innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de codigo y asistencia en tareas de ingenieria de software, segun las etiquetas de la model card (coding, software-engineering).
- Soporte de function calling y tool use (etiquetas function-calling, tool-use).
- Integracion en agentes y flujos multi-paso orientados a tareas de codigo y desarrollo full-stack.
- Uso en herramientas de agentes de codigo tipo cline y en despliegue con Ollama.
- Conversacion multi-turno (tag conversational).
- Capacidad multilingue limitada al ingles segun el campo language del modelo.

## Casos de uso
- Autocompletado y generacion de codigo asistida en editores: el modelo puede integrarse como backend local detras de extensiones y herramientas de agentes como cline, usando llama.cpp u Ollama por su formato GGUF.
- Agendamiento de tareas con function calling: el modelo etiqueta function-calling y tool-use, por lo que resulta adecuado para dar apoyo a flujos donde el LLM invoca funciones y APIs de forma estructurada.
- Desarrollo full-stack asistido: las etiquetas full-stack y software-engineering indican que puede emplearse para generar fragmentos de frontend, backend, scripts y configuraciones en entornos de desarrollo.
- Pipelines de CI/CD con revision automatica de codigo: al ser un 7B cuantizable a 4 bits (Q4_K_M, 4.8 GB), puede desplegarse en infraestructura modesta para sugerencias o comprobaciones de codigo.
- Prototipado local en portatiles y equipos de desarrollo: las cuantizaciones pequenas (Q2_K ~3.1 GB, Q3_K_S ~3.6 GB) permiten ejecutar el modelo en GPUs consumer con VRAM reducida o incluso en CPU.
- Asistente de soporte sobre documentacion tecnica: con un modelo conversacional en ingles puede usarse para responder preguntas sobre APIs y bases de codigo privadas, siempre que la longitud de contexto del modelo base lo permita (no disponible en la informacion).
- Despliegue con Ollama en entornos de desarrollo: la etiqueta ollama sugiere compatibilidad directa con elgestor de modelos local de Ollama para pruebas rapidas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia segun cuantizacion: aproximadamente el tamano del fichero GGUF mas la memoria para el contexto y el runtime. Orientativo: Q2_K 3.1 GB, Q3_K_S 3.6 GB, Q4_K_M 4.8 GB, Q5_K_M 5.5 GB, Q6_K 6.4 GB, Q8_0 8.2 GB, f16 15.3 GB.
- GPUs recomendadas: no disponible de forma especifica en la informacion; por tamano, cuantizaciones Q4_K_M y superiores encajan en GPUs consumer de 8-12 GB y en GPUs de servidor tipo A100/H100 para mayor contexto y throughput.
- Cabe en GPU consumer: si, en tarjetas de 6-8 GB con cuantizaciones Q2_K a Q4_K_S, y en tarjetas de 12-16 GB con Q6_K y superiores.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta explicita), vLLM y cualquier runtime compatible con GGUF; el modelo original usa transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Evaryx-Vortex-Coder-7B-GGUF | 7.6B | no disponible | evaryx-community-license-1.0 | GGUF | Cuantizaciones de 3.1 a 15.3 GB, enfocado a codigo y agentes |
| Evaryx-Vortex-Coder-7B (base) | 7.6B | no disponible | evaryx-community-license-1.0 | transformers/safetensors | Repository original del modelo |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se especifican otros modelos equivalentes en la informacion |

## Limitaciones y advertencias
- Licencia propietaria "evaryx-community-license-1.0": debe revisarse el LICENSE.md antes de cualquier uso comercial o redistribucion; no es una licencia open source estandar.
- Idioma: el modelo declara soporte solo en ingles (en), por lo que su rendimiento en castellano y otros idiomas no esta garantizado.
- Riesgo de alucinacion en generacion de codigo: como cualquier modelo 7B sin benchmarking publicado, puede producir APIs, funciones o fragmentos inexistentes; es necesario validar la salida en produccion.
- Cuantizaciones agresivas: Q2_K y Q3_K_S/.M/.L reducen el tamano pero tambien la calidad; la propia model card marca Q3_K_M como "lower quality". Para trabajo serio se recomienda Q4_K_M o superior.
- El repositorio es una cuantizacion de terceros (mradermacher), no el modelo original; conviene verificar la integridad y reproducibilidad frente al repo base.
- No se dispone de datos de contexto maximo, benchmarks ni limites conocidos de sesgo, lo que dificulta estimar su aptitud para tareas largas o de alto riesgo.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Evaryx-Vortex-Coder-7B-GGUF
- Modelo base: https://huggingface.co/EvaryxTechnologies/Evaryx-Vortex-Coder-7B
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Evaryx-Vortex-Coder-7B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Evaryx-Vortex-Coder-7B-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
