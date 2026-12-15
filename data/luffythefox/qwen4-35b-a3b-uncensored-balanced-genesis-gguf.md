# LuffyTheFox/Qwen4-35B-A3B-Uncensored-Balanced-Genesis-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Balanced-Genesis-GGUF es una cuantizacion en formato GGUF del modelo HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced, a su vez derivado de la familia Qwen4 de Alibaba. Se trata de un modelo de lenguaje causal con encoder de vision, de arquitectura Mixture-of-Experts (MoE), con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi la denominacion A3B). El autor de esta publicacion, LuffyTheFox, aplica un procedimiento propio denominado Genesis, descrito como una reconstruccion numerica de bloques de tensores corruptos, ajuste de escalas y estabilizacion del espectro de pesos sin reentrenamiento.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una variante "uncensored" del modelo base (con las restricciones de alineacion reducidas), una intervencion post-hoc sobre los pesos (Genesis) y una distribucion en GGUF orientada a inferencia local en GPU de consumo. El pipeline declarado es image-text-to-text, por lo que admite entradas de imagen y texto. El repositorio ocupa 60,5 GB y los metadatos del Hub indican 56.376.690.560 parametros en los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de vision, Mixture-of-Experts (MoE) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B segun la denominacion del modelo |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles; el repositorio incluye cuantizaciones del modelo base) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (derivado de safetensors/BF16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer causal con encoder de vision y capas MoE, en la linea de la familia Qwen4. La denominacion 35B-A3B indica 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El modelo base fue entrenado por Alibaba (pre-entrenamiento y post-entrenamiento) y posteriormente modificado por HauhauCS para producir la variante "Uncensored-Balanced", que reduce el sesgo de rechazo introducido por el alineamiento.

Sobre esa base, LuffyTheFox aplica el algoritmo Genesis, descrito en la model card como una reconstruccion numerica de bloques de tensores corruptos en formato GGUF y safetensors. El procedimiento ajusta escalas, corrige deriva de medias y estabiliza el espectro de pesos en una base tensorial denominada normalized-sylvester-walsh-hadamard, con un presupuesto declarado de preservacion del conocimiento aprendido dentro del 1 % de la norma de Frobenius. El registro de reparacion incluido en la model card documenta tres tensores corregidos (blk.5, blk.8 y blk.9, capa hc_attn_down_inject) con factores de escala alpha entre 0,67 y 0,74. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con control mediante los parametros reasoning_effort (niveles xhigh, high, low y off) y preserve_thinking.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con encoder de vision integrado.
- Generacion de codigo y matematicas (capacidad esperada en la familia Qwen4; no se documentan resultados especificos en la informacion disponible).
- Soporte multilingue, con enfasis en ingles y chino y cobertura multilingue adicional.
- Modo no-thinking para respuestas rapidas con menor coste de razonamiento.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Ajuste de parametros de muestreo recomendados por el autor: en modo thinking, temperature=1.0, top_p=0.95, top_k=20; en modo no-thinking, temperature=0.7, top_p=0.80, top_k=20, presence_penalty=1.5.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local con vision: el modelo puede recibir imagenes y texto en un mismo turno, lo que permite construir asistentes que describen capturas, diagramas o documentos escaneados sin depender de APIs externas.
- Generacion de codigo en entornos con GPU de consumo: al ser MoE con ~3B parametros activos, el coste por token es bajo y permite ejecutar el modelo en una RTX 3060 de 12 GB con offload de expertos a CPU, segun las recomendaciones del autor.
- Razonamiento con control de esfuerzo: los niveles reasoning_effort permiten usar xhigh para tareas complejas de analisis y off para respuestas rapidas, ajustando latencia y calidad en un mismo despliegue.
- Roleplay y generacion creativa sin filtros: la variante Uncensored reduce los rechazos del alineamiento, lo que la hace adecuada para narrativa interactiva y personajes, con las advertencias de contenido que ello implica.
- Procesamiento de documentos multilingues: la cobertura de ingles, chino y multilingue permite tareas de extraccion y resumen sobre corpus mixtos.
- Experimentacion en investigacion sobre intervenciones de pesos: el procedimiento Genesis y su registro de reparacion permiten estudiar el efecto de la estabilizacion espectral en la fidelidad a las instrucciones del system prompt.
- Despliegue en pipelines de inferencia compatibles con GGUF (llama.cpp, Ollama, servidores GGUF), con cuantizaciones ajustables al presupuesto de VRAM disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 60,5 GB en total, pero cada cuantizacion GGUF individual ocupa una fraccion. Con cuantizaciones de 4 bits, un modelo de ~35B requiere aproximadamente 20-24 GB de VRAM si se carga completo en GPU; con offload de expertos MoE a CPU, el autor indica que funciona en una RTX 3060 de 12 GB.
- GPU recomendadas: RTX 3060 12 GB (configuracion minima documentada por el autor, con offload de expertos a CPU), RTX 4090 24 GB (carga completa en cuantizacion 4 bits), A100 40/80 GB y H100 para despliegues de mayor throughput.
- Configuracion recomendada por el autor para RTX 3060 12 GB: numero maximo de capas con pesos MoE forzados a CPU, offload de GPU al maximo, seed 42 y MoE Expert Cache de 4096.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Balanced-Genesis-GGUF | ~35B totales, ~3B activos | no disponible | apache-2.0 | GGUF | Variante Genesis con reparacion de pesos |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | ~35B totales, ~3B activos | no disponible | no disponible | safetensors | Modelo base del que deriva esta ficha |
| Qwen4-35B-A3B (familia Qwen4) | ~35B totales, ~3B activos | no disponible | no disponible | safetensors | Modelo original de Alibaba |
| LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF | ~35B totales, ~3B activos | no disponible | no disponible | GGUF/BF16 | Variante Genesis sin el ajuste Uncensored |

## Limitaciones y advertencias

- La variante Uncensored reduce las restricciones de alineamiento, por lo que puede generar contenido que el modelo original rechazaria; requiere politicas de moderacion propias en produccion.
- El procedimiento Genesis es una intervencion numerica post-hoc sin reentrenamiento; no anade conocimiento nuevo y su eficacia depende de la calidad de la reconstruccion, con un presupuesto declarado del 1 % de la norma de Frobenius.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad en la informacion disponible.
- La longitud de contexto no esta documentada en la informacion proporcionada.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de la variante Uncensored antes de desplegar en produccion.
- El autor recomienda configuraciones especificas de muestreo y de offload; usarlas fuera de esas recomendaciones puede degradar la calidad de las respuestas.
- La model card incluye enlaces de donacion y contacto personal; no constituyen parte tecnica del modelo.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agenticos sin capas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Uncensored-Balanced-Genesis-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Variante BF16 GGUF del mismo autor: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- Discusion sobre Genesis: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/discussions/3
- Paper de referencia: https://arxiv.org/pdf/2605.29843
- System Prompt Base: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Base.txt
- System Prompt Deep: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Deep.txt
- Discord del proyecto: https://discord.gg/SZ5vacTXYf
