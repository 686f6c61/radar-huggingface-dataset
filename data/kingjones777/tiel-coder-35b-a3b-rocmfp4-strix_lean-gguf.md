# kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN-GGUF es una cuantización GGUF de 4 bits del modelo Tiel-Coder-35B-A3B, un fine-tune orientado a programación agéntica cuya base es `ornith-ai/Ornith-1.5-35B-A3B`. La publica el usuario `kingjones777` como requantización del GGUF `peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF`, que a su vez partía de los pesos originales de ornith-ai. El objetivo concreto es conseguir que un modelo MoE de unos 34.660 millones de parámetros totales (A3B: aproximadamente 3.000 millones activos según la nomenclatura) quepa y funcione con velocidad utilizable en GPUs integradas AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151), que comparten memoria del sistema con la CPU.

La pieza diferencial es el formato de pesos ROCmFP4, un cuantizado de 4 bits diseñado para GPUs AMD: 4,25 bits por peso con una escala por cada 32 pesos o 4,5 bits por peso con dos escalas por cada 32 pesos. El empaquetado combina ROCmFP4 en expertos, atención y capas recurrentes, Q6_K en la cabeza de salida y Q5_K en el embedding de entrada, manteniendo routers y capas recurrentes en FP32. El resultado ocupa 17,46 GiB y se ejecuta con Super Roc, un motor de inferencia local para Strix Halo, con 131.072 tokens de contexto.

Es relevante porque demuestra una ruta pragmática para ejecutar modelos MoE de tamaño medio-alto con contexto muy largo sobre hardware integrado sin VRAM dedicada, con métricas publicadas de prompt processing (1.825,7 tok/s) y generación (73,72 tok/s). La contrapartida declarada por el autor es que se trata de una requantización sobre un Q8, no de una cuantización desde penalizaciones de precisión completa, por lo que la pérdida acumulada es mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer con capas recurrentes; tipo GGUF `qwen35moe` y tensores ROCmFP4; `general.file_type` = 106 (`Q4_0_ROCMFP4_STRIX_LEAN`) |
| Parametros totales | 34.660.610.688 (34,66 B) |
| Parametros activos | No disponible explícitamente; la nomenclatura A3B indica del orden de 3 B activos |
| Longitud de contexto | 131.072 tokens (configurado en el comando de ejemplo) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bpw con una escala/32, 4,5 bpw con dos escalas/32) en expertos, atención y capas recurrentes; Q5_K en embedding de entrada; Q6_K en cabeza de salida; F32 en routers, norm y biases; media de 4,32 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ROCmFP4, types `TYPE_100` y `TYPE_101`) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE con 34.660.610.688 parámetros y pesos recurrentes junto a atención en las capas que la usan. En la cuantización STRIX_LEAN, los pesos de los expertos MoE se almacenan como `TYPE_101` (ROCmFP4, 4,251 bits por peso), la atención se reparte a mitades entre `TYPE_100` y `TYPE_101`, el embedding de tokens va en Q5_K (5,5 bpw), la cabeza de salida (`output.weight`) se conserva en Q6_K (6,56 bpw) porque cada token muestreado atraviesa el lm head y su error impacta directamente en el argmax, y las normas y sesgos quedan en F32. Los routers, que eligen expertos, y las capas recurrentes mantienen FP32 (89 MB) para evitar degradar la selección de expertos. El empaquetado total es de 17,46 GiB y el repo pesa 18,7 GB (18,73 GB según la tabla de precisión, con 4,32 bits por peso de media).

Sobre el entrenamiento del modelo base no hay datos en la información disponible: no se indica número de tokens, composición del dataset, ni si se empleó RLHF, DPO u otro método de alineamiento. Lo que sí consta es la cadena de procedencia: `ornith-ai/Ornith-1.5-35B-A3B` como base de ornith-ai; `peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF` como fine-tune de programación y primera conversión a GGUF; y esta versión como requantización de su nivel `UD-Q8_K_XL` (35,81 GiB) mediante `--allow-requantize`, es decir, cuantización aplicada sobre cuantización. El autor la etiqueta explícitamente como más lossy que cuantizar desde BF16/F32. También se menciona el uso de imatrix (etiqueta de Hub) y una capa de atención "Strix attention K/V handling" propia del empaquetado LEAN. El motor Super Roc se apoya en llama.cpp/ggml y en los formatos ROCmFP4 desarrollados por el equipo ROCmFPX.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Programación y codificación agéntica, según la orientación explícita del fine-tune (tags `agentic-coding`, `moe`) y las pruebas publicadas de generación de código (74 tok/s de media en dos prompts de código).
- Llamada a herramientas (tool calling / function calling): el autor reporta 7/8 llamadas correctas tanto en modo obligatorio como automático.
- Conversaciones multi-turno con contexto largo: 131.072 tokens cargados y caché de prompt de 6.962 tokens reutilizados sobre 6.986 de prompt en el segundo turno.
- Modo de razonamiento activable por petición: el motor permite "thinking" desactivado por defecto en el comando y activarlo mediante `chat_template_kwargs.enable_thinking`. La model card menciona etiquetas think.
- Razonamiento multilingüe: no disponible (no se declaran idiomas).
- Visión, audio u otras modalidades: no disponible; no se declaran.

## Casos de uso

- Asistente de programación local en un portátil o mini-PC con Ryzen AI Max+ 395: el modelo ocupa 17,46 GiB en memoria unificada y sostiene 131.072 tokens de contexto, suficiente para cargar un repositorio mediano en el prompt y mantener sesiones de refactorización sin salir del equipo.
- Agente de código con ejecución de herramientas en bucle: las pruebas de tool calling (7/8 en ambos modos) lo sitúan como candidato a automatizaciones que invocan comandos, editan ficheros o consultan APIs desde un entorno local.
- Generación de código en pipelines de asistencia offline: 74 tok/s en prompts de código permiten completar funciones de decenas de líneas en tiempos compatibles con un desarrollador escribiendo, sin depender de servicios en la nube.
- Revisiones y análisis de bases de código largas: la combinación de prompt processing de 1.825,7 tok/s con 131.072 de contexto hace viable pasar ficheros completos y documentos técnicos extensos para búsqueda de errores o explicación de módulos.
- Servidor local de inferencia compatible con OpenAI en red interna: el comando `superroc serve` expone un endpoint en `127.0.0.1:8080` con nombre de modelo servido, integrable en herramientas tipo Lemonade o clientes que hablen el protocolo de endpoints.
- Chat técnico multi-turno con caché de prompt: la reutilización de 6.962 de 6.986 tokens de prompt en el segundo turno reduce el coste de procesado en conversaciones largas sobre documentación técnica.
- Experimentación con cuantización ROCmFP4 en GPUs AMD: el repositorio sirve como referencia de empaquetado híbrido (ROCmFP4 + Q5_K + Q6_K + F32) y de qué tipos de tensor conviene mantener en precisión superior en un MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí constan mediciones de inferencia del autor, tomadas el 2026-11-23 en una Ryzen AI Max+ 395 con 128 GB de memoria, Super Roc 0.20.0, una petición a la vez y sin drafter activo:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 1.825,7 |
| Prompt tok/s (p8k) | 1.898,6 |
| Generación tok/s (p1k) | 73,72 |
| Generación tok/s (p8k) | 67,46 |
| Generación de código tok/s | 74,0 (media de 2 prompts) |
| Llamadas a herramientas (obligatorio / automático) | 7/8 / 7/8 |
| Caché de prompt turno 2 (en caché / tokens de prompt) | 6.962 / 6.986 |
| Contexto cargado | 131.072 tokens |
| Drafter | desactivado |

Estas cifras corresponden a GPU integrada con memoria unificada: el Radeon 8060S accede a la RAM del sistema a través del apertura GTT, con unos 215 GB/s medidos de ancho de banda, compartidos con la CPU. El autor advierte explícitamente de que no son comparables con las de una GPU discreta.

## Requisitos de hardware

- Memoria: 17,46 GiB de pesos (18,73 GB reportados, repo de 18,7 GB); con 131.072 tokens de contexto y KV cache hay que sumar memoria adicional no cuantificada en la ficha.
- Hardware medido: AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) con 128 GB de memoria unificada; GPU integrada Radeon 8060S a ~215 GB/s.
- Otras GPUs AMD soportadas en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante una build de vista previa de Super Roc; sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, algunas capas pueden permanecer en memoria del sistema a menor velocidad.
- GPUs NVIDIA (A100, H100, RTX 4090, etc.): no disponible; los tipos ROCmFP4 no están soportados por los runtimes estándar para esas tarjetas.
- Despliegue: Super Roc (motor principal, con subcomando `serve` y API HTTP local) y Lemonade como cliente con `lemonade pull`/`lemonade chat`; el fork público de ROCmFPX ya incluye el tipo `qwen35moe` y los tensores ROCmFP4. No se indican instrucciones para vLLM, TGI, Ollama o llama.cpp estándar sin ese fork.
- Rendimiento: 73,72 tok/s de generación con 1k de prompt, 67,46 tok/s con 8k, 74 tok/s en código y 1.825,7–1.898,6 tok/s de prompt processing, medido con una petición concurrente y drafter desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN (esta ficha) | 34,66 B totales, ~3 B activos por nomenclatura | 131.072 tokens | GGUF ROCmFP4/Q5_K/Q6_K; Apache 2.0 | Hub (731 descargas, 0 likes) | 73,72 tok/s gen, 1.825,7 tok/s prompt en Strix Halo |
| peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF | 34,66 B totales (mismo modelo base) | No disponible | GGUF cuantizado, incluido `UD-Q8_K_XL` (35,81 GiB); licencia no disponible en esta búsqueda | Hub | No disponible |
| ornith-ai/Ornith-1.5-35B-A3B | 34,66 B totales | No disponible | Pesos originales del modelo base; licencia no disponible en esta búsqueda | Hub | No disponible |

No se dispone de datos de benchmarks de MMLU, HumanEval o similares para ninguno de los tres, ni de comparativas verificadas frente a otros MoE de tamaño parecido.

## Limitaciones y advertencias

- Calidad de cuantización: el archivo se obtiene requantizando el `UD-Q8_K_XL` de terceros, no desde BF16 o F32, por lo que la pérdida acumulada es mayor que en un Q4 ordinario construido desde precisión completa.
- Compatibilidad de formatos: ROCmFP4 no es un tipo de tensor reconocido por Hugging Face, y su etiqueta automática de cuantización del repo puede mostrar un valor distinto del real. Los runtimes estándar pueden no cargar estos ficheros sin el fork de ROCmFPX. El propio autor advierte del riesgo de comprobación laxa del nombre del tensor de la cabeza de salida (subcadena de `attn_output.weight`).
- Dependencia de runtime y hardware: las velocidades publicadas solo aplican a Strix Halo (gfx1151) con Super Roc; en otras GPUs AMD la compatibilidad es de vista previa y sin cifras; en NVIDIA no hay soporte documentado.
- Idiomas: no disponibles; no se declara ningún conjunto de idiomas soportados ni rendimiento multilingüe, lo que impide usarlo con garantías en otros idiomas que el de su entrenamiento.
- Metadatos incompletos: no hay datos de entrenamiento, alineamiento ni benchmarks de calidad, así que no es posible cuantificar la pérdida de capacidades respecto al modelo base.
- Licencia: Apache 2.0, lo que permite uso comercial, pero al tratarse de una requantización de un fine-tune de terceros conviene revisar la licencia de `peculiar-ragdoll/Tiel-Coder-35B-A3B` y de `ornith-ai/Ornith-1.5-35B-A3B`, no acreditadas en esta ficha.
- Alucinación y sesgos: no hay estudios publicados en la información disponible; al ser un modelo de código con modo de razonamiento opcional, no hay evidencia de tasas de error ni de sesgos conocidos.
- Estado de mantenimiento: 731 descargas y 0 likes en el Hub; el proyecto depende de un motor en desarrollo activo (Super Roc 0.20.0) y de su propia lista de modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN-GGUF
- GGUF de origen (fine-tune y primera cuantización): https://huggingface.co/peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa para otras GPUs AMD (RDNA 3, 3.5 y 4): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de Super Roc (reportes de compatibilidad): https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Projecto ROCmFPX (formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
