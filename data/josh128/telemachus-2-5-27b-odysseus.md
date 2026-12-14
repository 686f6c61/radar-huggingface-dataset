# Josh128/Telemachus-2.5-27B-Odysseus

## Resumen

Telemachus-2.5-27B-Odysseus es un adaptador LoRA de tipo PEFT (rank 8, FP16) publicado por Josh128 sobre el modelo ternario congelado prism-ml/Ternary-Bonsai-2.5-27B-GGUF. No es un modelo completo, sino un side-car de 79,7 MB que se aplica en inferencia con escala 0.50 sobre la base ternaria `PTQ1_0` (5,93 GB), pensado para ejecutarse en una GPU de consumo de 8 GB. Su objetivo es corregir fallos concretos del modelo base dentro del arnés de agentes Odysseus (v0.20.19): bucles de timeout tras llamadas a herramientas, llamadas repetitivas y deriva en los argumentos exactos de las herramientas.

El modelo base es un razonador de 27B cuantizado de forma ternaria, con una ventana de contexto que el autor explota hasta 65.536 tokens mediante caché KV cuantizada en `q4_0`. El adaptador se entrena sobre las proyecciones lineales del transformer sin tocar los pesos ternarios, de modo que el coste de despliegue se limita a cargar el GGUF base más el LoRA. La relevancia actual reside en que demuestra que un ajuste fino ligero y reproducible puede eliminar modos de fallo de agente en un modelo ternario de gran tamano sin sacrificar VRAM ni velocidad de decodificación.

El autor reporta mejoras medibles en evaluaciones greedy sobre una RTX 3070 de 8 GB: eliminación total de los bucles de timeout de 150 segundos y de las llamadas repetitivas, y subida de la precisión en argumentos exactos del 54,2 % al 65,2 % en tareas CRUD. El proyecto incluye código, scripts y documentación en un repositorio de GitHub, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer ternario congelado (Ternary-Bonsai-2.5-27B, cuantizacion PTQ1_0) |
| Parametros totales | No disponible (el adaptador LoRA es rank 8; el modelo base declara 27B en su nombre, dato no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens en la configuracion de referencia (`-c 65536`) |
| Tipos de cuantizacion | Base: PTQ1_0 (ternaria, ~5,93 GB); adaptador: F16 GGUF y safetensors PEFT; cache KV: `q4_0` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA F16, `telemachus-27b-v2-r8-ep1-s1337-f16.gguf`) y safetensors PEFT (`adapter_model.safetensors`, `adapter_config.json`) |

Otros parametros del adaptador: rank 8, alpha 16, dropout 0,05, aplicado a las 7 proyecciones lineales, escala de inferencia recomendada 0,50.

## Arquitectura y entrenamiento

El adaptador se entrena sobre el modelo base ternario congelado, cargado en 4 bits NF4 en una Colab L4 (23 GB de VRAM). La receta es: `r=8`, `alpha=16`, `dropout=0.05`, las 7 proyecciones lineales, `lr=1e-5`, 1,0 época, `max_seq_len=5632`, `grad_accum=4`, `seed=1337` y pérdida de entropía cruzada por chunks solo sobre tokens del asistente. Los datos consisten en 457 episodios autogenerados y verificados de forma determinista, distribuidos entre 14 familias de herramientas de Odysseus (361 de entrenamiento según el fragmento disponible).

El hallazgo técnico principal es el fenómeno de "ternary over-steering": entre cinco candidatos (`c1` a `c5`), el de menor pérdida de validación (`c3_v2_r16_ep2`, 0,6634) regresó en las evaluaciones de agente (ajax de 10/10 a 9/10 y argumentos exactos de 15/23 a 13/23). Un adaptador más ligero (1 época, `r=8`, escala 0,50 en inferencia) generalizó mejor sobre pesos ternarios congelados. El autor detuvo el entrenamiento antes de un GRPO off-policy tras una puerta de paridad de logprobs entre GGUF y NF4: en tokens de razonamiento, el 15,85 % ya cae fuera de la banda de recorte `[0.8, 1.2]` de GRPO en el paso 0, y el ruido de cuantización (0,0920) supera el desplazamiento propio del adaptador (0,00014). No se aplicaron RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), con `--reasoning-format deepseek` y `--reasoning-effort medium` en la configuración de referencia.
- Uso de herramientas (tool calling / function calling) con esquema nativo y validación de esquema.
- Ejecución de agentes multi-turno y razonamiento multi-paso dentro del arnés Odysseus.
- Operaciones CRUD sobre herramientas de notas y contactos (`notes_list`, `contacts_list`, entre otras familias).
- Formato de pesos compatible con llama.cpp y llama-server mediante el fork de PrismML.
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Agentes de atención al cliente con herramientas: el modelo puede encadenar llamadas a funciones de consulta y actualización de datos con una ventana de 65.536 tokens, manteniendo el contexto de conversaciones multi-turno largas y evitando rellamadas redundantes.
- Automatización de flujos CRUD: gestión de notas y contactos mediante llamadas a herramientas con argumentos exactos, donde el adaptador eleva la tasa de acierto en argumentos del 54,2 % al 65,2 %.
- Despliegue en estaciones de trabajo con GPU de consumo: cabe en una RTX 3070 de 8 GB con 1.001 MiB de VRAM libre a contexto completo, lo que permite ejecutar un agente local sin infraestructura en la nube.
- Orquestación de agentes con límite de tiempo: al eliminar los bucles de timeout de 150 segundos, es adecuado para pipelines donde cada turno debe cerrarse dentro de un presupuesto temporal estricto.
- Evaluación y depuración de arneses de agentes: sirve como referencia reproducible para medir regresiones de tool calling frente al modelo base en las mismas evaluaciones (`eval_ajax_basic_tools`, `eval_odysseus_tool_use`, `eval_odysseus_crud`).
- Prototipado de asistentes con razonamiento visible controlado: el modo de pensamiento configurable y la ausencia de fugas de etiquetas think o tokens de control lo hacen apto para interfaces que muestran el razonamiento al usuario.
- Experimentación académica con cuantización ternaria: permite estudiar el efecto de adaptadores LoRA ligeros sobre pesos ternarios congelados sin reentrenar el modelo base.

## Benchmarks y rendimiento

Evaluación greedy sobre RTX 3070 de 8 GB, comparando el modelo base (P0) con el adaptador `c5_v2_r8_ep1_s1337` a escala 0,50:

| Metrica | Base (P0) | Adaptador @ 0,50 | Delta |
|---|---:|---:|---:|
| `eval_ajax_basic_tools` (esquema / nativo) | 10/10 / 10/10 | 10/10 / 10/10 | 0 regresiones |
| `eval_odysseus_tool_use` calidad de respuesta | 12/20 | 14/20 | +2 |
| `eval_odysseus_tool_use` llamadas repetitivas | 2 | 0 | -2 (eliminadas) |
| `eval_odysseus_crud` éxito de ejecución | 20/24 (83,3 %) | 21/23 (91,3 %) | +8,0 pp |
| `eval_odysseus_crud` argumentos exactos | 13/24 (54,2 %) | 15/23 (65,2 %) | +11,0 pp |
| `eval_odysseus_crud` bucles de timeout de 150 s | 8 | 0 | -8 (eliminados) |
| Fugas visibles de etiquetas think o tokens de control | 0 | 0 | 0 |
| VRAM libre en RTX 3070 de 8 GB (`-c 65536`) | 1.059 MiB | 1.001 MiB | -58 MiB |

Rendimiento de decodificación reportado: aproximadamente 38 tok/s en la RTX 3070 Laptop GPU con contexto de 65.536 y caché KV `q4_0`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el modelo base ternario ocupa 5,93 GB; con el LoRA y caché KV `q4_0` a 65.536 tokens deja 1.001 MiB libres en una GPU de 8 GB.
- GPU recomendadas: RTX 3070 Laptop (8 GB) validada por el autor; cualquier GPU con al menos 8 GB de VRAM debería ser suficiente. Para entrenamiento del adaptador se usó una Colab L4 (23 GB) con carga NF4.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más.
- Despliegue: `llama-server` del fork de PrismML con `--lora-scaled`, `-ngl 99`, `-fa on`, `-ub 64`, `-ctk q4_0 -ctv q4_0` y `--kv-mean-center models/kv-mean-center-rot.gguf`. Compatible con llama.cpp; no se documenta soporte para vLLM, TGI u Ollama.
- Throughput: aproximadamente 38 tok/s en RTX 3070 Laptop a contexto completo. Latencia por turno no disponible.
- Advertencia de configuración: no usar `--reasoning-effort low` con Bonsai 2.5; no está soportado y revierte silenciosamente a `xhigh` (más de 6.000 tokens de pensamiento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Telemachus-2.5-27B-Odysseus | LoRA r8 sobre base de 27B | 65.536 | Ajuste de agente sobre base ternaria | Apache 2.0 | Hugging Face y GitHub |
| Ternary-Bonsai-2.5-27B (base) | 27B (no verificado) | 65.536 en la config del autor | Modelo ternario generalista | No disponible en la informacion | Hugging Face (prism-ml) |
| Alternativas de agente de 27B en FP16/BF16 | 27B | Variable | Modelos completos sin cuantizacion ternaria | Variable | No disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría fuera del par base/adaptador reportado por el autor.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Es un adaptador, no un modelo autónomo: requiere el GGUF base `Ternary-Bonsai-2.5-27B-PTQ1_0` y, para el rendimiento reportado, el fork de PrismML de llama.cpp y el fichero `kv-mean-center-rot.gguf`.
- El ajuste está especializado en el arnés Odysseus v0.20.19 y en 14 familias de herramientas concretas; el rendimiento fuera de ese entorno no está validado.
- Riesgo de alucinación inherente al modelo base; el adaptador no lo mitiga y los benchmarks reportados no miden factualidad.
- La evaluación se realizó con decodificación greedy en una única GPU de consumo y con conjuntos pequeños (20-24 turnos por prueba), por lo que la significación estadística es limitada.
- El autor descartó el entrenamiento con GRPO por ruido de cuantización; no hay garantías de alineación adicional más allá del SFT.
- La licencia Apache 2.0 del adaptador no exime de verificar la licencia del modelo base, cuyo dato no está disponible en la información proporcionada.
- El recuento de parámetros del modelo base figura en el nombre pero no está verificado; no debe inferirse tamano de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Josh128/Telemachus-2.5-27B-Odysseus
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Repositorio GitHub (código, scripts y documentación): https://github.com/JoshuaTutuianu/Telemachus-2.5-27B-Odysseus
- Arnés Odysseus: https://github.com/odysseus-dev/odysseus
