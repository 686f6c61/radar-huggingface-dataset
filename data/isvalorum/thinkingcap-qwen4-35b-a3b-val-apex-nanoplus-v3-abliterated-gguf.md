# IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF es una cuantizacion GGUF del modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por IsValorum dentro de su serie APEX. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para razonamiento con modo de pensamiento eficiente en tokens. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

La relevancia de esta ficha concreta radica en que es una variante "abliterated", es decir, con las direcciones de rechazo eliminadas mediante una trasplantacion direccional en BF16 sobre 32 tensores de proyeccion de salida (7 de atencion, 20 de estado SSM y 5 de FFN). Ademas, la cuantizacion NanoPlus reduce el peso en disco a 11,57 GiB, lo que permite ejecutar un MoE de 35B en GPU de consumo con llama.cpp. El modelo hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con componentes de atencion y SSM (según los tensores `attn_*` y `ssm_out` del mapa de cuantizacion) |
| Parametros totales | 35B (aproximado, segun el nombre del modelo) |
| Parametros activos | 3B (aproximado, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla de precisiones: IQ3_XXS, IQ2_S, IQ2_XXS, Q8_0, Q6_K, Q5_K, Q4_K (mapa por tensor auditado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base ThinkingCap-Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parametros totales y 3B activos, combinando capas de atencion con capas de espacio de estado (SSM), segun se deduce del mapa de tensores auditado que incluye `attn_output`, `attn_q`, `attn_k` y `ssm_out`. El nombre "Qwen4" sugiere una base derivada de la familia Qwen, aunque la model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados.

La innovacion tecnica principal de esta variante es la abliteracion: se aplica un delta direccional nativo en BF16 con la formula `W_ThinkingCap + 1.6 * (W_ablit - W_base)` sobre 32 tensores de proyeccion de salida (7 `attn_output`, 20 `ssm_out`, 5 `ffn_down_shexp`). Segun el autor, esto elimina rechazos residuales duros observados en pruebas locales preservando el comportamiento de razonamiento y la precision logica. La cuantizacion es "quirurgica": cada grupo de tensores recibe una precision distinta (Q8_0 para proyecciones de atencion, Q6_K para `output.weight`, Q5_K para `token_embd.weight`, Q4_K para `attn_q`, y IQ2/IQ3 para el resto), con el objetivo de mantener calidad en capas criticas y comprimir agresivamente las demas.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente en tokens ("efficient-thinking", "token-efficient" segun los tags).
- Entrada multimodal image-text-to-text (pipeline declarado), aunque la model card no detalla el alcance de la vision.
- Razonamiento multi-paso y cadenas de pensamiento (el nombre "ThinkingCap" y el tag "thinkingcap" lo indican).
- Capacidad de codigo y matematicas inferida de la categoria de modelos de razonamiento, sin datos de benchmarks que lo confirmen.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento con etiquetas think (segun la naturaleza "ThinkingCap" del modelo base).
- Alineacion reducida: la abliteracion elimina rechazos, lo que cambia el perfil de seguridad respecto al modelo base.

## Casos de uso

- Razonamiento local en GPU de consumo: con 11,57 GiB en cuantizacion NanoPlus, el modelo cabe en tarjetas de 16 GB (RTX 4080, RTX 4060 Ti 16GB, RTX 4090 con margen) y permite razonamiento multi-paso sin depender de la nube, gracias a que solo 3B parametros se activan por token.
- Agentes locales en escritorio: el autor distribuye V-Agent, un agente Windows open source con siete servidores MCP y cuatro motores locales (llama.cpp, Strata, Strata Rust y Project Maya). El modelo se puede cargar directamente desde la interfaz de V-Agent para flujos de ficheros, comandos y busqueda web.
- Asistencia de codigo en entornos con privacidad: al ejecutarse con llama.cpp en local y sin telemetria, es adecuado para equipos que no pueden enviar codigo a APIs externas, siempre que se acepte el perfil de seguridad de la variante abliterated.
- Investigacion sobre abliteracion y seguridad: la variante permite estudiar el efecto de la trasplantacion direccional sobre 32 tensores y comparar el comportamiento con el modelo base no abliterated (enlaces cruzados en la model card a las variantes Base NanoPlus, MiniPlus y MicroPlus).
- Prototipado de pipelines multimodales image-text-to-text: el pipeline declarado permite experimentar con entradas de imagen y texto en local, aunque la documentacion no detalla el soporte real de vision.
- Evaluacion de cuantizaciones IQ2/IQ3 en MoE: el mapa de tensores auditado por capa permite comparar calidad y tamano entre las tiers MiniPlus (14,39 GiB), NanoPlus (11,57 GiB) y MicroPlus (9,94 GiB) para elegir el equilibrio adecuado a cada hardware.
- Despliegue en portatiles con GPU de 12-16 GB: la combinacion de MoE disperso (3B activos) y cuantizacion agresiva reduce el ancho de banda de memoria necesario, lo que mejora la latencia frente a un modelo denso de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,57 GiB para la cuantizacion NanoPlus (tier actual); 14,39 GiB para MiniPlus; 9,94 GiB para MicroPlus. Hay que anadir el espacio de la cache KV segun la longitud de contexto, que no esta especificada.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 4060 Ti 16 GB para NanoPlus; GPUs de 8-12 GB para MicroPlus con contexto reducido. No se especifican requisitos para A100/H100, aunque el modelo cabe holgadamente.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB con la cuantizacion NanoPlus o MicroPlus.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU segun V-Agent), Strata / PolyStrata, Strata Rust / RustingStrata y Project Maya (opcional). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 3B parametros activos, se espera una velocidad de generacion propia de un modelo de ~3B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B VAL-APEX NanoPlus V3 Abliterated (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF (11,57 GiB) | Abliterated, cuantizacion quirurgica |
| ThinkingCap-Qwen4-35B-A3B VAL-APEX NanoPlus V3 (Base) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF (11,57 GiB) | Sin abliterar, mismo tamano |
| ThinkingCap-Qwen4-35B-A3B VAL-APEX MiniPlus V3 Abliterated | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF (14,39 GiB) | Mayor precision, mas VRAM |
| ThinkingCap-Qwen4-35B-A3B VAL-APEX MicroPlus V3 Abliterated | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF (9,94 GiB) | Menor huella, mas compresion |

No se dispone de datos de benchmarks ni de comparativas con modelos de otras familias (por ejemplo, otros MoE de ~35B) en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina rechazos de seguridad: el modelo puede producir contenido que el modelo base rechazaria. No es adecuado para aplicaciones expuestas a usuarios finales sin filtros adicionales.
- Riesgo de alucinacion: no hay benchmarks publicados que cuantifiquen la fidelidad factual tras la cuantizacion IQ2/IQ3 y la abliteracion.
- La cuantizacion agresiva (IQ2_S, IQ2_XXS, IQ3_XXS en parte de los tensores) puede degradar la precision en tareas de razonamiento y codigo frente al modelo en BF16.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar el limite real.
- Idiomas soportados no disponibles: no se garantiza un buen rendimiento en castellano.
- El pipeline declarado es image-text-to-text, pero la model card no documenta el alcance ni la calidad del soporte de vision.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado por una variante abliterated recae en el desplegador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 16 de diciembre de 2026: es un lanzamiento muy reciente sin validacion comunitaria.
- El autor indica que la cuantizacion se calculo con clusters en la nube financiados de su bolsillo; no hay auditoria independiente de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante Base NanoPlus V3: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante MiniPlus V3 (Base): https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MiniPlus V3 Abliterated: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante MicroPlus V3 (Base): https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Variante MicroPlus V3 Abliterated: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Mapa de tensores auditado: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF/blob/main/tensor-map.tsv
- V-Agent (agente Windows open source del autor): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Documentacion de arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
