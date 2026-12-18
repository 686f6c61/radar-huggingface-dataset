# glassbox/gpt-alpha-bg-restorer

## Resumen

`gpt-alpha-bg-restorer` es un modelo de lenguaje de tipo GPT entrenado desde cero por el autor glassbox para una tarea muy concreta: convertir *shlyokavitsa* (búlgaro escrito con teclado latino) de vuelta a cirílico. El problema no es trivial porque el mapeo es muchos-a-uno: la letra `a` puede corresponder a **а** o a **ъ**, `sh` suele ser **ш** pero a veces es **с**+**х** entre morfemas, y `sht` colapsa en **щ**. Un diccionario de búsqueda no puede deshacer esa pérdida de información; el modelo la reconstruye letra a letra usando el contexto.

El repositorio contiene dos checkpoints de la misma familia: uno de 3,16 M de parámetros (4 capas, contexto de bloque 348, entrenado hasta unas 6 palabras) y otro de 4,73 M (6 capas, contexto de bloque 688, entrenado hasta frases de 20 palabras). Ambos usan un vocabulario de 60 caracteres, una pila estilo Llama (RoPE, RMSNorm, SwiGLU, weight tying) y se distribuyen además como WebAssembly, de modo que la inferencia puede ejecutarse por completo en CPU y sin salir del dispositivo.

Su relevancia práctica es acotada pero clara: es un modelo minúsculo, offline y con licencia MIT que resuelve un caso real de usuarios búlgaros que escriben en latín, y que además sirve como banco de pruebas de interpretabilidad (el checkpoint pequeño expone atención y probabilidades por carácter).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (estilo Llama: RoPE, RMSNorm, SwiGLU, weight tying) |
| Parametros totales | 4.734.208 (checkpoint `restore_big.pt`); 3,16 M en `restore_ckpt.pt` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Bloque de 688 tokens en el modelo grande; 348 en el pequeño |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors y `.pt`; el build WebAssembly embebe los pesos) |
| Idiomas soportados | Búlgaro (entrada en transliteración latina, salida en cirílico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` y `small/`), PyTorch state dict (`.pt`) y WebAssembly (`.wasm`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de escala muy reducida, con dimensión de modelo de 256, 8 cabezas de atención y 6 capas en el checkpoint grande (4 capas en el pequeño). Emplea las componentes habituales de la pila Llama: rotary position embeddings (RoPE), RMSNorm, activación SwiGLU y weight tying entre la cabeza de salida y la matriz de embeddings (la cabeza se almacena una sola vez, bajo el nombre del embedding). El vocabulario tiene 60 caracteres: entrada latina, salida cirílica, el separador `=` y un terminador de nueva línea.

El entrenamiento es from scratch, sin inicialización desde un modelo preentrenado, y el objetivo es generación carácter a carácter condicionada por la cadena latina. El checkpoint grande se entrenó hasta una frontera de longitud de unas 20 palabras (frases completas), mientras que el pequeño se queda en torno a 6 palabras. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El dataset de evaluación, `glassbox/shlyokavitsa-pairs`, se construyó a partir de Wikipedia en búlgaro y el modelo no lo vio durante el entrenamiento.

Una innovación operativa destacable es la decodificación restringida (constrained decoding), que es el modo por defecto: el modelo decide cada letra cirílica restringiendo el espacio de salida a caracteres válidos, lo que reduce el error de carácter sin coste apreciable. Además, el build pequeño expone `restoreTrace(text)`, que devuelve la restauración junto con los pesos de atención por paso y las cinco probabilidades de carácter más altas en JSON.

## Capacidades

- Restauración de texto búlgaro escrito en teclado latino (*shlyokavitsa*) a cirílico, carácter a carácter, con decisión dependiente del contexto.
- Manejo de mapeos muchos-a-uno y no alineados uno a uno: `a` → **а**/**ъ**, `sh` → **ш** o **с**+**х**, `sht` → **щ**, `ch` → **ч**, `ya` → **я**.
- Generación de frases completas de hasta 20 palabras con alta tasa de acierto exacto (ver benchmarks).
- Decodificación restringida por defecto y decodificación voraz (greedy) documentada.
- Ejecución offline en CPU mediante builds WebAssembly autocontenidos, invocables desde navegador o Node con `wasm_exec.js`.
- Exposición de atención y probabilidades por carácter en el checkpoint pequeño (`restoreTrace`) para laboratorios de interpretabilidad.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; es un modelo de una sola tarea.

## Casos de uso

- Restauración en el navegador sin salida de datos: el build `.wasm` embebe los pesos y expone una función (`restore` / `restoreBig`), de modo que un usuario puede pegar texto en shlyokavitsa y obtener cirílico sin que el contenido abandone el dispositivo. Adecuado por su tamaño (0,2 GB de repo) y su ejecución en CPU.
- Normalización de entrada en formularios y chats: integrar el modelo en un campo de texto búlgaro para convertir automáticamente lo que el usuario teclea en latín a cirílico antes de almacenarlo o enviarlo, aprovechando que el contexto de 688 tokens cubre frases completas.
- Limpieza de corpus y datasets: procesar textos búlgaros históricos o informales escritos en transliteración latina para homogeneizarlos a cirílico antes de indexarlos o entrenar otros modelos, con la tasa de error de carácter documentada (0,0031 en frases de 20 palabras con decodificación restringida).
- Búsqueda y recuperación de información: normalizar consultas de usuarios escritas en shlyokavitsa para que coincidan con índices en cirílico, reduciendo falsos negativos en motores de búsqueda internos.
- Análisis de interpretabilidad: usar el checkpoint de 3,16 M y `restoreTrace` para estudiar cómo un transformer pequeño resuelve ambigüedades de mapeo carácter a carácter, con atención y top-5 de probabilidades por paso expuestos en el laboratorio público.
- Evaluación y referencia en investigación: servir como caso de estudio reproducible de entrenamiento from scratch con vocabulario de 60 caracteres y decodificación restringida, con código de evaluación disponible en `bg-eval`.
- Aplicaciones de accesibilidad o corrección en dispositivos de bajos recursos: al ejecutarse en CPU y en WebAssembly, puede incrustarse en extensiones de navegador o herramientas de escritorio sin GPU ni conexión.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Exact match a 20 palabras (constrained) | glassbox/shlyokavitsa-pairs (test, 20-word phrases) | 0,72 |
| Character error rate a 20 palabras (constrained) | glassbox/shlyokavitsa-pairs (test, 20-word phrases) | 0,0031 |

La model card amplía estos datos para el modelo de 4,73 M con n = 200 frases por longitud y decodificación voraz:

| Longitud (palabras) | 3 | 5 | 10 | 15 | 20 | 25 |
|---|---|---|---|---|---|---|
| Exact match, decodificación simple | 0,955 | 0,915 | 0,810 | 0,765 | 0,670 | 0,215 |
| Exact match, restringida | 0,965 | 0,920 | 0,820 | 0,790 | 0,720 | 0,370 |
| CER, decodificación simple | 0,0052 | 0,0032 | 0,0047 | 0,0034 | 0,0106 | 0,1113 |
| CER, restringida | 0,0021 | 0,0026 | 0,0036 | 0,0026 | 0,0031 | 0,0131 |

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula en GPU; con 4,73 M de parámetros en precisión completa los pesos ocupan del orden de decenas de MB (el repositorio completo pesa 0,2 GB).
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en CPU de gama baja; el camino previsto es WebAssembly en navegador o Node.
- Opciones de despliegue: builds `.wasm` con `wasm_exec.js` (navegador o Node 18+), checkpoints `.pt` cargados con PyTorch, safetensors con `safetensors.torch.load_file`, y el script `restore_eval.py` del repositorio `bg-eval`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia interna de la misma familia, el repositorio incluye dos checkpoints:

| Modelo | Parametros | Capas | Contexto (bloque) | Frontera de entrenamiento | Uso previsto |
|---|---|---|---|---|---|
| `restore_ckpt.pt` | 3,16 M | 4 | 348 | ~6 palabras | Frases cortas e interpretabilidad (read-out de autoencoder disperso) |
| `restore_big.pt` | 4,73 M | 6 | 688 | 20 palabras (frases completas) | Restauración real |

Existe además un modelo posterior del mismo autor, `glassbox/gpt-alpha-bg-restorer-multistyle`, que maneja varias grafías del mundo real (dígitos por letras, `q`, `j`) y conserva números y palabras en latín; el modelo descrito aquí sigue disponible.

## Limitaciones y advertencias

- Tarea única: solo restaura shlyokavitsa a cirílico; no es un modelo de propósito general y no debe usarse para generación libre, razonamiento ni código.
- Riesgo de alucinación en el sentido de sustituciones incorrectas de caracteres, especialmente en frases largas: el exact match cae a 0,370 en frases de 25 palabras incluso con decodificación restringida, y el CER sube a 0,0131.
- La información destruida por el teclado (por ejemplo, `a` para **а** o **ъ**) se reconstruye por contexto; en casos ambiguos la salida puede ser incorrecta.
- El checkpoint pequeño está entrenado solo hasta unas 6 palabras; no debe emplearse para frases largas.
- Sesgos conocidos: no disponibles en la información proporcionada; el entrenamiento se basa en pares construidos a partir de Wikipedia en búlgaro, lo que puede sesgar hacia ese registro.
- Cobertura lingüística limitada al búlgaro; no se documenta soporte de otros idiomas.
- Licencia MIT: permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- La model card no detalla el volumen ni la composición exacta del dataset de entrenamiento, ni si hubo etapas de alineación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glassbox/gpt-alpha-bg-restorer
- Dataset de evaluación: https://huggingface.co/datasets/glassbox/shlyokavitsa-pairs
- Space de demostración (modelo de 3,16 M con decodificación restringida): https://huggingface.co/spaces/glassbox/shlyokavitsa-restorer
- Laboratorio de interpretabilidad: https://restorer-interp-lab.iksnerd.workers.dev
- Demo del modelo de 4,73 M: https://restorer-interp-lab.iksnerd.workers.dev/restorer-scaling
- Post-mortem de un entrenamiento fallido: https://restorer-interp-lab.iksnerd.workers.dev/trace/restorer-fail
- Modelo multistyle: https://huggingface.co/glassbox/gpt-alpha-bg-restorer-multistyle
- Repositorio de evaluación `bg-eval`: https://github.com/iksnerd/bg-eval
