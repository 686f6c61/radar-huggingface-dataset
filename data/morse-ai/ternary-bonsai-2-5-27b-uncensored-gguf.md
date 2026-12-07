# Morse-AI/Ternary-Bonsai-2.5-27B-Uncensored-GGUF

## Resumen

Ternary-Bonsai-2.5-27B-Uncensored-GGUF es una cuantizacion ternaria (formato `ptq1_0`, es decir, pesos de 1 bit ternario {-1, 0, +1} con escalas) distribuida en formato GGUF para su uso con llama.cpp. Lo publica el usuario Morse-AI como derivado del modelo base `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`, del que hereda la arquitectura y los pesos. La variante "Uncensored" indica que ha sido sometida a un proceso de abliteration orientado a eliminar los rechazos aprendidos por alineamiento, lo que la hace apta para red-teaming y entornos de investigacion controlados.

El modelo se presenta como un modelo conversacional con capacidades declaradas de razonamiento y tool calling, empaquetado para inferencia local. La nomenclatura sugiere una arquitectura de la familia Qwen (tag `qwen3_5`), aunque no se dispone de la model card completa para confirmar detalles como el numero de parametros activos o la longitud de contexto real.

La relevancia actual radica en la cuantizacion ternaria: reduce drasticamente el peso en disco (el repo GGUF ocupa 6,0 GB frente a los ~54 GB que requeriria un modelo de 27B en FP16) manteniendo el pipeline de llama.cpp, lo que permite desplegar modelos de escala media en hardware de consumo. El acceso esta restringido (gated) y exige aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, tag `qwen3_5`); detalles no disponibles |
| Parametros totales | 27B nominales segun el nombre; el campo safetensors del repo indica 1.419.264 (dato inconsistente, probablemente recuento de tensores o metadato erroneo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ternaria `ptq1_0` (1 bit ternario con escalas) en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de la model card del modelo base en la informacion proporcionada, por lo que no se pueden detallar la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. El tag `qwen3_5` apunta a una arquitectura transformer de la familia Qwen, y el tag `ternary` junto con `ptq1_0` indica una cuantizacion post-entrenamiento (PTQ) a pesos ternarios: cada peso se aproxima a uno de tres valores {-1, 0, +1} multiplicados por una escala por grupo, lo que reduce el almacenamiento a aproximadamente 1,58 bits por peso mas metadatos de escala.

La innovacion tecnica principal es la propia cuantizacion ternaria aplicada a un modelo de 27B, que rebaja el peso del fichero GGUF a 6,0 GB y permite inferencia en CPU y GPU de consumo. El proceso de abliteration aplicado en la variante "Uncensored" consiste en identificar y proyectar fuera las direcciones de activacion asociadas a los rechazos, sin reentrenamiento completo; esto degrada parcialmente la capacidad de rechazo del modelo y puede afectar a la coherencia en dominios sensibles.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento declarado (tag `reasoning`); se desconoce si emplea etiquetas think explicitas.
- Tool calling y function calling (tags `tool-calling`, `function-calling`).
- Flujos agenticos y razonamiento multi-paso (tag `agentic`).
- Modo "uncensored"/abliterated: menor tendencia a rechazar peticiones, orientado a red-teaming.
- Inferencia local via llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles (no se declaran).

## Casos de uso

- Red-teaming y evaluacion de seguridad: el caracter abliterated permite sondear comportamientos del modelo sin que los rechazos enmascaren respuestas, util para auditar robustez de sistemas desplegados.
- Inferencia local en estaciones de trabajo sin GPU dedicada: los 6,0 GB del GGUF ternario caben en RAM convencional y permiten ejecutar un modelo de 27B nominales en CPU con llama.cpp.
- Asistentes conversacionales en entornos aislados (air-gapped): al no requerir llamadas a APIs externas, el modelo puede desplegarse en redes cerradas para atencion interna o documentacion.
- Prototipado de agentes con tool calling: los tags de function calling permiten construir pipelines de agentes que invoquen herramientas locales antes de comprometer recursos en un modelo mayor.
- Investigacion sobre cuantizacion ternaria: sirve como referencia practica para medir la degradacion de calidad de `ptq1_0` frente a GGUF de 4 u 8 bits en tareas de razonamiento y codigo.
- Generacion de contenido creativo sin filtros editoriales en contextos de ficcion o guion, donde los rechazos del alineamiento estandar resultan contraproducentes.
- Educacion e investigacion academica sobre alineamiento: comparar la variante abliterated con el modelo base permite estudiar que capacidades se ven afectadas por la eliminacion de direcciones de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 6,0 GB, por lo que se requieren aproximadamente 7-8 GB de VRAM/RAM considerando el contexto KV cache y overhead de llama.cpp.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en el segmento profesional, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM; tambien en CPU pura con 8-16 GB de RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), llama-cpp-python; vLLM y TGI no soportan de forma estandar el formato ternario `ptq1_0`, por lo que su uso queda limitado a llama.cpp y derivados.
- Latencia y throughput: no disponibles; la cuantizacion ternaria suele implicar kernels especificos y el rendimiento depende fuertemente del backend (CPU AVX2/AVX-512 o GPU con soporte de llama.cpp).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-Uncensored-GGUF | 27B nominales | no disponible | ternaria `ptq1_0` (GGUF) | Apache 2.0 | Gated en HF |
| Modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 27B nominales | no disponible | ternaria (GGUF) | no disponible | HF |
| Qwen2.5-32B-Instruct (referencia de familia) | 32B | 32K-128K | FP16, GGUF 2-8 bits | Apache 2.0 (variantes) | Abierto |
| Llama 3.3 70B (referencia de escala superior) | 70B | 128K | FP16, GGUF | Llama Community License | Abierto con condiciones |

La comparativa con modelos de la misma categoria esta limitada por la ausencia de datos de benchmarks del modelo evaluado. La ventaja diferencial frente a cuantizaciones de 4 bits de modelos equivalentes es el tamano en disco (6,0 GB frente a ~16-18 GB para un 27B en Q4_K_M), a costa de una perdida de calidad previsiblemente mayor.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar.
- La variante "Uncensored" ha sido abliterated: puede producir contenido que otros modelos rechazan, con riesgo de sesgos, toxicidad y respuestas inapropiadas. No apta para produccion orientada al usuario final sin capas adicionales de moderacion.
- La cuantizacion ternaria introduce degradacion de calidad respecto a FP16 y a cuantizaciones de 4-8 bits; se espera perdida notable en matematicas, codigo y razonamiento de varios pasos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion agresiva puede incrementarlo.
- El campo de parametros del repo safetensors (1.419.264) es inconsistente con el nombre del modelo (27B) y no debe tomarse como referencia.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano.
- Licencia Apache 2.0 declarada en los tags, pero el modelo base y sus condiciones de uso no estan verificados en la informacion disponible; conviene revisar la licencia del modelo base antes de uso comercial.
- Soporte limitado de backends: al ser ternario `ptq1_0`, solo llama.cpp y derivados lo ejecutan; no hay soporte estandar en vLLM, TGI ni transformers.
- No se dispone de model card detallada: contexto, datos de entrenamiento y evaluaciones no estan documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Morse-AI/Ternary-Bonsai-2.5-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- llama.cpp (backend de inferencia): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
