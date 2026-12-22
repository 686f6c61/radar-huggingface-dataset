# Dodosoomro9/LFM2.5-350M-Researcher-GGUF

## Resumen

LFM2.5-350M-Researcher-GGUF es la version cuantizada a 4 bits (Q4_K_M) del modelo Dodosoomro9/LFM2.5-350M-Researcher, un ajuste fino de LiquidAI/LFM2.5-350M orientado a tareas de investigacion profunda y busqueda web con uso de herramientas. El modelo base pertenece a la familia LFM2 de LiquidAI, disenada para inferencia eficiente en CPU y dispositivos de borde, y este ajuste anade capacidades de razonamiento multi-turno mediante SFT y GRPO con recompensas verificables.

Con 354.483.968 parametros totales y un repositorio de 0,2 GB, el modelo esta pensado para ejecutarse localmente en hardware modesto con llama.cpp u Ollama, manteniendo un perfil de consumo muy bajo. Su relevancia actual radica en la combinacion de un tamano reducido con soporte de tool calling y flujos de investigacion web, lo que permite desplegar agentes de busqueda y sintesis en entornos sin GPU dedicada.

La cuantizacion Q4_K_M reduce el peso a aproximadamente 4 bits por parametro, priorizando velocidad de inferencia en CPU sobre precision numerica. El modelo esta etiquetado solo para ingles y se distribuye bajo la licencia lfm1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia LFM2 (LiquidAI) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4-bit) |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 0,2 GB |
| Modelo base | Dodosoomro9/LFM2.5-350M-Researcher |
| Modelo original | LiquidAI/LFM2.5-350M |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M, un transformer compacto de la familia LFM2 disenada por LiquidAI para inferencia eficiente en CPU y edge. Sobre esa base, el autor aplico un post-entrenamiento que combina SFT (supervised fine-tuning) con GRPO multi-turno con recompensas verificables, orientado especificamente a tareas de investigacion profunda y busqueda web.

La model card del repositorio GGUF remite a la model card del modelo de precision completa para los detalles completos de entrenamiento, cribado de contaminacion y tablas de benchmarks emparejados, datos que no estan disponibles en la informacion proporcionada. La cuantizacion Q4_K_M se realizo con llama.cpp y se acompana de un checksum SHA256 y un Modelfile listo para importar en Ollama. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-turno orientado a investigacion profunda y busqueda web.
- Uso de herramientas (tool calling / function calling) para integracion con APIs de busqueda y recuperacion.
- Flujos de agente con razonamiento multi-paso para tareas de research.
- Capacidad de ejecucion local en CPU y dispositivos de borde gracias a la cuantizacion 4-bit.
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Agente de investigacion web local: el modelo puede orquestar llamadas a herramientas de busqueda y sintetizar resultados en un bucle multi-turno, ejecutandose en CPU sin GPU dedicada gracias a su tamano de 354M parametros en Q4_K_M.
- Asistente de documentacion tecnica offline: integrado via Ollama, puede responder consultas sobre documentacion local combinando tool calling con recuperacion de fragmentos, con un consumo de memoria inferior a 1 GB.
- Prototipado rapido de pipelines de research: util para validar disenos de agentes de busqueda y sintesis antes de escalar a modelos mayores, reduciendo coste de iteracion.
- Automatizacion de resumenes de fuentes web: el modelo puede encadenar llamadas a un buscador y generar resumenes estructurados de los resultados obtenidos.
- Educacion y experimentacion con GRPO: sirve como caso de estudio de un ajuste fino con recompensas verificables sobre un modelo base pequeno, replicable en entornos academicos.
- Despliegue en dispositivos de borde: su huella de 0,2 GB en GGUF permite ejecutarlo en Raspberry Pi o portatiles modestos para tareas de asistencia con acceso a herramientas.
- Evaluacion de cuantizacion: util como referencia para medir el impacto de Q4_K_M frente al modelo de precision completa en tareas de tool use.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del modelo de precision completa para tablas de benchmarks emparejados, pero dichos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25-0,5 GB en Q4_K_M (pesos de ~0,2 GB mas overhead de contexto y KV cache).
- GPU recomendadas: no requiere GPU; cualquier GPU consumer con al menos 1 GB de VRAM es suficiente (GTX 1050, RTX 3050, integradas modernas).
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama (incluye Modelfile), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Parametros de muestreo recomendados por el autor: temperature=0.1, top_k=50, repeat_penalty=1.05, stop token `<|im_end|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-350M-Researcher-GGUF (este) | 354M | no disponible | lfm1.0 | GGUF Q4_K_M | Ajuste para research y tool use |
| LiquidAI/LFM2.5-350M | 350M (aprox.) | no disponible | lfm1.0 | safetensors | Modelo base original de LiquidAI |
| Dodosoomro9/LFM2.5-350M-Researcher | 354M | no disponible | lfm1.0 | safetensors | Version de precision completa del ajuste |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K (segun documentacion del modelo) | Apache 2.0 | safetensors / GGUF | Alternativa generalista de tamano similar |

La comparativa con modelos de terceros se basa en datos publicos generales; no se dispone de benchmarks comparativos en la informacion proporcionada para este modelo concreto.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo base pequeno en ingles, es esperable un sesgo hacia contenido en ingles.
- Riesgo de alucinacion: elevado en un modelo de 354M parametros, especialmente en tareas de sintesis de informacion web; conviene validar las salidas en produccion.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: licencia lfm1.0 (categoria "other"); es necesario revisar los terminos de la licencia LFM 1.0 de LiquidAI antes de uso comercial.
- Caveat de produccion: el ajuste es un trabajo de terceros (Dodosoomro9), no oficial de LiquidAI; el numero de descargas (110) y likes (0) indica un modelo poco validado por la comunidad.
- La cuantizacion Q4_K_M introduce perdida de precision frente al modelo de precision completa; el impacto en tareas de tool use no esta documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Dodosoomro9/LFM2.5-350M-Researcher-GGUF
- Modelo de precision completa: https://huggingface.co/Dodosoomro9/LFM2.5-350M-Researcher
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-350M
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
