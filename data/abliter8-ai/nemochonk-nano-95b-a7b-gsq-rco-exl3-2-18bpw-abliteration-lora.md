# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA es un adaptador LoRA de rango 3 en formato PEFT publicado por abliter8-ai, diseñado para aplicarse sobre el checkpoint cuantizado EXL3 a 2,18 bits por peso de su propio modelo base, `abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw`. El adaptador codifica en 2,22 MiB (2.325.184 bytes) la edición de abliteración proyectiva (eliminación de la dirección de rechazo) extraída de `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`, aplicada sobre 72 matrices de salida de los bloques lógicos 8 a 35.

El problema que resuelve es de coste de almacenamiento y de gestión de versiones: en lugar de mantener dos copias de un modelo MoE de 95B parámetros (una alineada y otra sin censura, de 28 a 39 GiB cada una), basta con cargar un adaptador de 2,3 MB y acoplarlo o desacoplarlo para alternar entre el comportamiento alineado y el abliterado. La reconstrucción de la edición completa se logra con un error absoluto medio de 0,000651 y un error absoluto máximo de 0,001341 sobre las 72 matrices `mul1` decodificadas de EXL3.

Es relevante ahora porque combina tres técnicas poco habituales juntas: cuantización EXL3 a 2,18 bpw (ExLlamaV3), arquitectura MoE con aproximadamente 7B parámetros activos sobre 95B totales, y una abliteración implementada como elusión de LoRA verificada contra los tensores cuantizados reales en lugar de contra los pesos originales en BF16. El repositorio es un adaptador, no un modelo completo: no contiene pesos base y no puede ejecutarse por sí solo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre modelo base NemoChonk-Nano; el adaptador es una LoRA PEFT de rango 3 (alpha 3.0) |
| Parametros totales | 95B (según la denominación del modelo base) |
| Parametros activos | A7B (aproximadamente 7B activos, según la denominación del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,18 bits por peso (checkpoint base); adaptador en BF16 |
| Idiomas soportados | en, fr, de, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | adapter_model.safetensors (PEFT / LoRA, 144 tensores BF16); base en formato EXL3 (.trellis / .suh / .svh) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con aproximadamente 95B parámetros totales y unos 7B activos. El adaptador ataca las salidas de tres tipos de módulo por bloque: `mixer.o_proj`, `ffn.shared_w2` y `ffn.routed_expert_up_proj` (campo `latent_out`), lo que confirma una estructura MoE con una rama `ffn.routed` de expertos enroutados y una rama `ffn.shared` compartida, junto con un bloque de atención o mezclador con proyección de salida. Los bloques objetivo son los lógicos 8 a 35, es decir, 72 matrices de escritura de salida.

La generación del adaptador no es un ajuste tradicional por descenso de gradiente, sino una construcción analítica. Para cada una de las 72 matrices objetivo se decodifica el checkpoint EXL3 a 2,18 bpw con un decodificador `mul1` bit-exacto (a partir de `.trellis`, `.suh` y `.svh`), se calcula la subespacio de dirección de rechazo de rango 3 y se factoriza la actualización proyectiva de salida `dW = -B diag(s) B^T W` en `lora_A = diag(s)(B^T W)` y `lora_B = -B`. El resultado se verifica con un error absoluto medio de 0,000651 y máximo de 0,001341 frente a la edición completa, con 0 módulos omitidos. No se han publicado datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto en inglés, francés, alemán y chino.
- Eliminación selectiva de la dirección de rechazo (abliteration) para reducir negativas a peticiones que el modelo base rechazaría, con la edición equivalente en exactitud a una copia completa sin censura.
- Alternancia entre comportamiento alineado y abliterado por acoplamiento o desacoplamiento del adaptador, sin duplicar el checkpoint.
- Compatibilidad con ExLlamaV3 y TabbyAPI como adaptador de inferencia; también con el ecosistema PEFT.
- Compatibilidad con los sidecars de ejecución de abliter8-ai (`basalt`, `Crucible`), descritos en la model card como opción de alternancia por petición con coste nulo de VRAM y sin derrame en el KV cache.
- Aplicación específica por versión de cuantización: el adaptador está casado con el checkpoint de 2,18 bpw y existe un adaptador equivalente para el de 3,02 bpw.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multimodalidad: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de seguridad y red teaming en laboratorio: el adaptador permite comparar la respuesta alineada y la abliterada sobre el mismo checkpoint cuantizado sin mantener dos copias de 28 a 39 GiB, lo que reduce el coste de almacenamiento de los entornos de evaluación.
- Despliegue con conmutación de perfil por cliente: un servidor ExLlamaV3 o TabbyAPI puede cargar el modelo base cuantizado y acoplar o desacoplar el adaptador de 2,3 MB según el usuario o la tarea, manteniendo un único conjunto de pesos en memoria.
- Investigación sobre direcciones de rechazo en MoE cuantizados: con 72 matrices verificadas y errores medidos, el adaptador sirve como referencia reproducible para estudiar cómo la cuantización EXL3 a 2,18 bpw afecta a las direcciones de rechazo y a su supresión.
- Inferencia con memoria muy restringida: al partir de un checkpoint de 2,18 bpw sobre un MoE de 95B con 7B activos, permite ejecutar generación de texto multilingüe en inglés, francés, alemán y chino en hardware donde un checkpoint BF16 sería inviable, sin añadir el coste de un segundo modelo.
- Validación de pipelines de despliegue de adaptadores LoRA sobre cuantización EXL3: el caso permite comprobar la carga de PEFT con pesos quantizados de ExLlamaV3, un punto habitualmente problemático en los pipelines de producción.
- Generación de contenido no filtrado en entornos controlados: para productos o prototipos donde el filtrado del modelo base bloquea contenido legítimo (por ejemplo, ficción adulta o análisis de seguridad ofensiva autorizado), el adaptador levanta la restricción sin reentrenar el modelo.
- Reproducibilidad de edición de modelo: el adaptador documenta el error de reconstrucción frente a la edición completa, útil como artefacto versionable en un proceso de auditoría de modificaciones de pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos publicados son métricas de reconstrucción del adaptador: error absoluto medio de 0,000651, error absoluto máximo de 0,001341 sobre las 72 matrices `mul1` decodificadas, 144 tensores BF16 y 72 módulos objetivo sin omisiones.

## Requisitos de hardware

- VRAM para inferencia: depende del checkpoint base, no del adaptador. Este último ocupa 2,22 MiB (2.325.184 bytes) en BF16 y es despreciable en memoria.
- El modelo base es un MoE de 95B con 7B activos cuantizado a 2,18 bpw; la VRAM exacta no está disponible en la información proporcionada, pero la cuantización de 2,18 bpw está pensada para reducir de forma agresiva la huella frente a checkpoints BF16 de 28 a 39 GiB.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el autor menciona el runtime `Crucible` orientado a Strix Halo, lo que apunta a ejecución en hardware de memoria unificada de gama alta más que en GPU de consumo discretas.
- Opciones de despliegue: ExLlamaV3, TabbyAPI (PEFT), el runtime `basalt` de abliter8-ai y `Crucible` (strix-halo) de abliter8-ai. No se mencionan vLLM, llama.cpp ni Ollama.
- Alternancia de comportamiento: el adaptador completo (2,22 MiB) o el sidecar de ejecución `--ablate` de 1,03 MB, descrito como alternativa con coste nulo de VRAM.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Comportamiento | Disponibilidad |
|---|---|---|---|---|---|
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA (este) | 95B totales / 7B activos (base) | no disponible | mistral-5-ecosystem-open-weight-license | Base alineado con abliteración conmutable mediante LoRA de 2,22 MiB | Hugging Face, PEFT, ExLlamaV3, TabbyAPI |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw | 95B / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Modelo base alineado, sin adaptador | Hugging Face |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA | 95B / 7B activos (base) | no disponible | mistral-5-ecosystem-open-weight-license | Adaptador equivalente para el checkpoint de 3,02 bpw; no es interoperable con el de 2,18 bpw | Hugging Face, PEFT |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B activos (base) | no disponible | no disponible | Modelo completo sin censura, origen de la dirección de rechazo extraída | Hugging Face |

## Limitaciones y advertencias

- El adaptador no es autónomo: solo funciona con el checkpoint `abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw`. Usarlo con el checkpoint de 3,02 bpw o con cualquier otra cuantización produce resultados incorrectos, porque la actualización se calculó sobre las matrices cuantizadas concretas de ese checkpoint.
- La abliteración reduce el rechazo de forma no selectiva: puede aumentar la probabilidad de salida dañina, inexacta o no deseada en dominios sensibles y altera el perfil de alucinación respecto al modelo base. No se han publicado mediciones al respecto.
- No hay datos de sesgos, contextos máximos, rendimiento multilingüe por idioma ni calidad de código o razonamiento.
- Idiomas limitados a inglés, francés, alemán y chino; no se declara soporte de español.
- La licencia es `mistral-5-ecosystem-open-weight-license`, marcada como `other` y no como Apache o MIT: hay que revisar el archivo `LICENSE.md` antes de cualquier uso comercial, y el nombre de la licencia no corresponde a una licencia estándar conocida, lo que exige verificación legal específica.
- El modelo base y el adaptador están etiquetados como "uncensored": en un despliegue de producción hay que añadir filtros propios y registro de auditoría.
- Los repositorios y runtimes asociados (`basalt`, `Crucible`) son externos y su madurez no está acreditada en la información disponible.
- El repositorio tiene 42 descargas y 0 likes en el momento de la consulta: la validación por la comunidad es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw-Abliteration-LoRA
- Modelo base: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Adaptador para el checkpoint de 3,02 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw-Abliteration-LoRA
- Modelo sin censura de origen: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Perfil del autor en Hugging Face: https://huggingface.co/abliter8-ai
- Runtime basalt: https://github.com/abliter8-ai/basalt
- Runtime Crucible (Strix Halo): https://github.com/abliter8-ai/crucible-strix-halo
