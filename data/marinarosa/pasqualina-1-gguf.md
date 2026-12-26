# marinarosa/pasqualina-1-GGUF

## Resumen

Pasqualina-1 en formato GGUF es la exportación cuantizada de `marinarosa/pasqualina-1`, un modelo de corrección gramatical y estilística en inglés americano desarrollado por el usuario marinarosa. Se trata de un `LlamaForCausalLM` de 1.080.632.832 parámetros (aproximadamente 1,08B) afinado a partir de `openbmb/MiniCPM5-1B-Base`, especializado en una tarea muy concreta: aplicar ediciones mínimas para convertir texto en inglés americano natural, con especial atención a interferencias de hablantes nativos de portugués de Brasil.

Su rasgo diferencial es la filosofía de "minimal-edit": el modelo copia literalmente el texto que ya suena natural y solo interviene cuando detecta un error real, lo que reduce drásticamente los falsos positivos típicos de los correctores generativos. Esto lo hace adecuado como componente de bajo coste en pipelines de revisión de texto en producción, ejecutable en CPU o GPU doméstica mediante `llama.cpp`.

La relevancia actual radica en su licencia Apache-2.0 (uso comercial permitido), su tamaño reducido que permite inferencia local, y sus cuantizaciones verificadas con paridad frente a la referencia FP16 (94,3 % en Q4_K_M). El repo GGUF ocupa 4,0 GB e incluye tres variantes: Q4_K_M, Q8_0 y F16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (basada en openbmb/MiniCPM5-1B-Base) |
| Parametros totales | 1.080.632.832 (aprox. 1,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la documentación; el ejemplo de uso fija `n_ctx=512` |
| Tipos de cuantizacion | Q4_K_M (688,06 MB), Q8_0 (1.153,52 MB), F16 (2.166,54 MB) |
| Idiomas soportados | inglés (tag `en`); el modelo está especializado en interferencia de portugués de Brasil |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido con `convert_hf_to_gguf.py` y `llama-quantize`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal estándar de tipo Llama (`LlamaForCausalLM`), con 1,08B de parámetros, derivado de `openbmb/MiniCPM5-1B-Base`. El modelo no es de mezcla de expertos: todos sus parámetros están activos en cada paso. No se documenta en la información disponible el número de capas, dimensión de cabezas ni detalles internos de atención.

El ajuste se realizó exclusivamente sobre conjuntos de datos permisivos: CoEdit (Apache-2.0), `juancavallotti/multilingual-gec` (Apache-2.0), `martinsr/gec-targeted-corrections-esl` (MIT), FineWeb-Edu (ODC-By) y un corpus y reglas propietarios de portugués de Brasil del propio autor. No se menciona uso de RLHF ni DPO explícitos; la evaluación se hace con decodificación determinista (`temperature=0.0`, `repeat_penalty=1.0`) y una batería de regresión de 35 casos llamada Battery 35.

## Capacidades

- Edición de inglés americano con criterio de mínima intervención ("minimal-edit"): reescribe solo lo imprescindible y devuelve el texto tal cual si ya es correcto.
- Corrección gramatical de errores (GEC) en hablantes no nativos, con especial foco en calcos del portugués de Brasil, según la evaluación sobre 218 casos de "calques" en 18 categorías.
- Generación conversacional en formato `system:` / `user:` con etiquetas de fin de turno (`</s>`, `|im_end|`).
- Compatible con `llama.cpp` y `llama-cpp-python`; también con endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, visión, audio, matemáticas avanzadas ni modo razonamiento.

## Casos de uso

- Revisión de textos técnicos escritos por ingenieros brasileños: el modelo detecta calcos como "make a question" → "ask a question", ideal para documentación y mensajes en inglés dentro de equipos mixtos.
- Preprocesado en pipelines de LLM y búsqueda: aplicar corrección mínima antes de embedding, clasificación o generación para evitar errores de gramática sin alterar el estilo.
- Atención al cliente en inglés: normalización automática de tickets y correos escritos por clientes no nativos antes de pasarlos a un agente o a un clasificador.
- Corrección de descripciones de producto en comercio electrónico: al devolver el texto verbatim cuando ya es correcto, evita "re-escrituras" alucinadas típicas de modelos generativos.
- Revisión de CV y comunicaciones profesionales de candidatos lusófonos: bajo coste y ejecutable en local con `llama.cpp`.
- Análisis lingüístico comparativo en investigación sobre calcos PT-EN: el autor publica protocolo de evaluación en Battery 35 y en los conjuntos PT-EN Calques.
- Componente de aseguramiento de calidad en pipelines CI para documentación en inglés: se puede integrar como paso de linting de texto con `p1_guards` (normalización de mayúsculas, enmascarado de URLs y emails, preservación de secuencias de dígitos).

## Benchmarks y rendimiento

Resultados de la model card (referencia FP16, Battery 35 y evaluaciones de regresión):

| Prueba | Resultado |
|---|---|
| CoEdit GEC val (485, cleaned) | 50,27 F0.5 (P 60,24 / R 30,26) |
| Held-out PT-EN Calques (218, 18 categorías) | 83,91 F0.5 (P 85,84 / R 76,98) |
| Clean AmE FPR (500) | 5,0 % |
| Hard-Negative Clean FPR (35, guarded) | 8,57 % (3/35) |
| Battery 35 Exact — F16 | 25/35 |
| Battery 35 Exact — Q8_0 | 23/35 (6/7 Keep Probes), 91,4 % paridad FP16 |
| Battery 35 Exact — Q4_K_M | 24/35 (7/7 Keep Probes), 94,3 % paridad FP16 |

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~688 MB de pesos (holgadamente < 1 GB en ejecución con contexto corto); Q8_0 ~1,15 GB; F16 ~2,17 GB.
- GPU recomendadas: cualquier GPU con >= 1 GB de VRAM puede ejecutar Q4_K_M; RTX 3060/4060, RTX 4090, A100 o H100 sin problema con variantes superiores.
- Cabe en GPU de consumo: sí, cualquier GPU de consumo reciente, y también en CPU pura gracias a `llama.cpp`.
- Opciones de despliegue: `llama.cpp`, `llama-cpp-python`, servidor OpenAI-compatible de `llama.cpp` (endpoints), y cualquier runtime que soporte GGUF.
- Latencia y throughput: no disponibles explícitamente en la información; con 1,08B de parámetros y contexto de 512 tokens se espera alta velocidad en CPU/GPU humildes, aunque el autor no publica cifras.
- Ajuste recomendado obligatorio en producción: `temperature=0.0` y `repeat_penalty=1.0`; y `n_ctx=512` en el ejemplo de uso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| pasqualina-1 (GGUF) | ~1,08B | no disponible | Apache-2.0 | Especializado en minimal-edit AmE, ejecución local en GGUF |
| pasqualina-b2-230m | ~230M | no disponible | no disponible | Baseline anterior del mismo autor; F0.5 inferior (37,54 en CoEdit) |
| openbmb/MiniCPM5-1B-Base | ~1B | no disponible | Apache-2.0 | Modelo base sin ajuste de edición |
| CoEdit-tuned modelos (p. ej. CoEdIT) | 770M–11B | no disponible | varía | Correctores GEC genéricos; Pasqualina optimiza el modo minimal-edit |

## Limitaciones y advertencias

- Sensibilidad crítica a `repeat_penalty`: con el valor por defecto (1,1) el modelo sobre-edita texto correcto; es obligatorio usar `repeat_penalty=1.0` y `temperature=0.0`.
- Riesgo de falsos positivos en texto ya correcto: la tasa de falsos positivos en texto limpio es del 5,0 %, y del 8,57 % en "hard negatives"; en entornos de producción se recomienda envolver el modelo con `p1_guards`.
- Solo inglés americano como salida; la asunción de que el texto es inglés no nativo puede no cumplirse en otros contextos.
- No es un modelo de propósito general: descripción, resumen o Q&A probablemente fallen porque la tarea objetivo es la corrección mínima.
- Evaluación principal con decodificación determinista; no se ha caracterizado el comportamiento con muestreo.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda citar el modelo base (`openbmb/MiniCPM5-1B-Base`) y los datasets permisivos usados.
- No hay benchmarks públicos independientes ni comparación con otros correctores populares (p. ej. LanguageTool o GEC de Hugging Face) en la información disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/marinarosa/pasqualina-1-GGUF
- Modelo base (FP16/entrenamiento): https://huggingface.co/marinarosa/pasqualina-1
- Modelo del que deriva la arquitectura: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- Dataset CoEdit: https://huggingface.co/datasets/grammarly/coedit
- Dataset `juancavallotti/multilingual-gec`: https://huggingface.co/datasets/juancavallotti/multilingual-gec
- Dataset `martinsr/gec-targeted-corrections-esl`: https://huggingface.co/datasets/martinsr/gec-targeted-corrections-esl
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- `llama.cpp` (runtime): https://github.com/ggml-org/llama.cpp
- `llama-cpp-python`: https://github.com/abetlen/llama-cpp-python
