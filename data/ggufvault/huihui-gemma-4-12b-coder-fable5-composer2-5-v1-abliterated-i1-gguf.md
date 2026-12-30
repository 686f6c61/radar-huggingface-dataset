# ggufvault/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-i1-GGUF

## Resumen

`ggufvault/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-i1-GGUF` es una recopilación de pesos cuantizados en formato GGUF de un modelo de lenguaje de 11,96 mil millones de parámetros orientado a generación de código, razonamiento y tareas multimodales texto-imagen. La publicación la firma el usuario `ggufvault`, que actúa como cuantizador; el modelo original procede de `huihui-ai`, una variante "abliterated" (sin mecanismos de rechazo) del modelo de código `yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1`, de la familia Gemma 4.

La relevancia de esta publicación reside en que ofrece cuantizaciones IQ4_XS generadas con matriz de importancia (imatrix), lo que permite ejecutar un modelo de casi 12.000 millones de parámetros en equipos de consumo, integrado en entornos como llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio ocupa 6,9 GB y se publicó el 27 de diciembre de 2026, con una actualización el 29 de diciembre del mismo año.

Se trata de un modelo derivado con marcado sesgo de uso no restringido: la variante "abliterated" ha eliminado parcialmente los mecanismos de rechazo, por lo que su comportamiento en producción exige revisión cuidadosa independientemente de que la licencia declarada sea `apache-2.0`.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`) |
| Parámetros totales | 11.907.350.576 (11,96 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS (imatrix); versiones estáticas K-quants Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

Otras especificaciones relevantes: el repositorio incluye la plantilla de chat "Gemma 4 Turn Format" (heredada del modelo base), un `imatrix.dat` de calibración con corpus `bartowski_v6` y valores por defecto de muestreo `temperature=1.0`, `top_p=0.95` y `top_k=64`. Los tokens de parada son `<turn|>` y `<eos>`.

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4UnifiedForConditionalGeneration`, identificada también como `gemma4_unified`. El pipeline de la model card la etiqueta tanto como `text-generation` como `image-text-to-text`, lo que indica que el modelo incorpora capacidad multimodal (texto e imagen). Se trata de un transformer de 11,96 mil millones de parámetros; no constan en la información disponible detalles sobre capas, dimensiones de atención, mecanismos de atención lineal, decodificación especulativa ni composición exacta del dataset original.

Respecto del proceso de cuantización, sí hay información: los GGUF IQ4_XS se han generado con llama.cpp aplicando una matriz de importancia (imatrix). El corpus de calibración es un corpus híbrido denominado "GGUFVault v6 Hybrid" que combina chat, uso de herramientas, código y cadena de pensamiento, formado por `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla multi-dominio busca preservar capacidades de conversación, llamada a funciones, razonamiento matemático y generación de código tras la cuantización. No consta información sobre RLHF, DPO u otros métodos de ajuste posteriores al entrenamiento.

## Capacidades

- Generación de texto y código, con etiquetas `coding` y `code` en la model card, y razonamiento con modo de pensamiento según la etiqueta `thinking`.
- Procesamiento multimodal texto-imagen, dado el tag `image-text-to-text` y la clase `Gemma4UnifiedForConditionalGeneration`.
- Plantilla de chat estructurada tipo turnos (Gemma 4 Turn Format) orientada a conversaciones multi-turno.
- Soporte de uso de herramientas y llamada a funciones, reflejado en la composición del corpus de calibración (tool calling) y en una plantilla Jinja que gestiona definiciones de parámetros (`properties`, `required`, `enum`, `items`).
- Comportamiento "uncensored" derivado de la variante abliterated.
- Idiomas: no disponible.

## Casos de uso

- Asistente de programación local: el modelo puede integrado en editores o plugins vía llama.cpp u Ollama para autocompletar y explicar código, aprovechando la cuantización IQ4_XS para ejecutarse en una GPU de consumo.
- Generación de código en pipelines internos: su soporte de llamada a funciones permite conectar el modelo con APIs de repositorios y herramientas de CI para revisión o generación automatizada de parches, siempre con validación posterior.
- Razonamiento paso a paso en tareas cuantitativas: las etiquetas `reasoning` y `thinking`, y la calibración con `gsm8k`, indican uso en resolución de problemas matemáticos y lógicos, integrado en interfaces conversacionales.
- Automatización de conversaciones con herramientas: la plantilla Gerard 4 Turn Format y el soporte de parámetros de esquema hacen viable construir agentes que invocan APIs con argumentos tipados.
- Procesamiento de capturas o diagramas con texto: al declarar `image-text-to-text`, puede usar en flujos de extracción de información de imágenes técnicas o de interfaz de usuario, combinado con el texto.
- Experimento de evaluación de modelos sin rechazo: la variante abliterated es útil para investigadores interesados en medir el impacto de eliminar mecanismos de rechazo en modelos de código de este tamaño.
- Despliegue embebido en aplicaciones de escritorio con LM Studio o Jan, para asistentes offline que no requieren conexión a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona el corpus de calibración y sus fuentes, pero no incluye tablas de MMLU, HumanEval, GSM8K ni resultados equivalentes de evaluación. Tampoco se describen métricas de latencia o throughput.

## Requisitos de hardware

- Tamaño del repositorio: 6,9 GB, lo que da una orientación directa sobre el espacio en disco necesario para la cuantización IQ4_XS.
- VRAM estimada para inferencia con IQ4_XS: del orden de 6 a 8 GB, más la memoria adicional para el contexto KV; no disponible el dato exacto.
- GPU recomendadas: no disponibles en la información del repositorio; por el tamaño en cuantización de 4 bits, caben en GPUs de consumo con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB o superiores), aunque no hay verificación oficial en la model card.
- Opciones de despliegue declaradas: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto del modelo presente, por lo que no es posible una comparación cuantitativa fiable. A título estructural, se mencionan alternativas de la misma categoría con la reserva de que los datos de rendimiento no están disponibles:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated (i1-GGUF) | 11,96 B | no disponible | apache-2.0 | GGUF (IQ4_XS) | Cuantización IQ4_XS con imatrix; variante abliterated|
| Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-GGUF (K-quants) | 11,96 B | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo base, cuantizaciones estáticas |
| yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1 | no disponible | no disponible | no disponible | safetensors presumiblemente | Modelo original sin abliterar |

No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- Modelo abliterated ("uncensored"): la eliminación de mecanismos de rechazo puede producir respuestas inapropiadas o dañinas sin filtro; el despliegue en producción exige moderación adicional.
- Riesgo de alucinación: no hay evaluación publicada de fidelidad; al tratarse de un modelo derivado y cuantizado, conviene verificar las salidas, especialmente en código y matemáticas.
- Cuantización IQ4_XS: introduce pérdida de precisión respecto a los pesos originales; para tareas sensibles puede ser preferible Q6_K o Q8_0 (disponibles en el repositorio hermano).
- Longitud de contexto: no disponible; no es posible garantizar ventanas largas para atención al cliente o análisis de documentos extensos.
- Idiomas soportados: no disponibles; el modelo no declara oficialmente qué idiomas cubre, pese a la herencia de Gemma 4.
- Licencia: aunque se declara `apache-2.0`, el modelo original procede de la familia Gemma y ha pasado por una modificación abliterated; conviene verificar la compatibilidad de la licencia del modelo base antes de uso comercial.
- Multimodalidad: el tag `image-text-to-text` y la clase declarada apuntan a entrada de imagen, pero no hay documentación en el repositorio sobre resolución, formatos aceptados ni calidad, por lo que la capacidad multimodal debe validarse empíricamente.
- Repositorio de terceros: `ggufvault` no es el autor original; conviene comprobar hashes y reproducibilidad de la cuantización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-i1-GGUF
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated
- Modelo original (yuxinlu1): https://huggingface.co/yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1
- Repositorio de cuantizaciones K-quants: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero de calibración imatrix: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-i1-GGUF/resolve/main/imatrix.dat
