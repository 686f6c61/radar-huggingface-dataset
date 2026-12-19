# AKIE-LAB/akie-350m

## Resumen

AKIE 350M es un modelo de lenguaje de 350 millones de parámetros entrenado desde cero por AKIE-LAB (proyecto vinculado a Fluqxo) con arquitectura, tokenizador y embeddings propios. Se trata de un experimento de preentrenamiento en portugués de Brasil con un corpus de aproximadamente 6.000 millones de tokens repartidos en cuatro ejes temáticos (código, razonamiento, instrucciones y diálogo más conocimiento factual). El modelo sigue una arquitectura tipo Llama con RMSNorm, SwiGLU, RoPE, 26 capas, dimensión oculta de 1024 y 16 cabezas de atención, con embeddings compartidas entre entrada y salida.

El checkpoint publicado corresponde al paso `step_63989` tras una época completa de preentrenamiento, sin ajuste supervisado (SFT). El autor lo enmarca dentro de la categoría que denomina ePLM (Evolutionary Personal LLM), una filosofía de modelos pequeños entrenados de forma incremental por un único desarrollador. Es relevante como ejemplo de entrenamiento desde cero en un idioma distinto del inglés con recursos limitados, y como base para futuros experimentos de SFT sobre un checkpoint abierto.

La pérdida de validación final reportada es de 1,6064 sobre un conjunto held-out fijo. El modelo no está pensado para competir en escala con grandes laboratorios, sino como alternativa accesible para desarrolladores sin presupuesto para entrenar modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (RMSNorm, SwiGLU, RoPE) |
| Parametros totales | 366.795.776 (aproximadamente 350M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Portugues de Brasil (pt), con codigo como parte del corpus |
| Licencia | Desconocida (license: unknown) |
| Formato de pesos | safetensors |

Otros datos tecnicos: 26 capas, hidden size 1024, 16 cabezas de atencion, embeddings compartidas, tamano del repositorio 2,9 GB, 63.989 pasos de entrenamiento, 1 epoca completa, val_loss final 1,6064.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de estilo Llama, con normalizacion RMSNorm, activacion SwiGLU y codificacion posicional rotatoria (RoPE). Cuenta con 26 capas, una dimension oculta de 1024 y 16 cabezas de atencion, con pesos de embedding compartidos entre la capa de entrada y la proyeccion de salida (tied embeddings), lo que reduce el numero de parametros efectivos. El tokenizador es propio del proyecto, no heredado de otro modelo.

El preentrenamiento se realizo sobre un corpus de aproximadamente 6.000 millones de tokens en portugues de Brasil y codigo, estructurado en cuatro ejes: codigo, razonamiento, instrucciones y dialogo mas conocimiento factual. Se completo una unica epoca con 63.989 pasos y una perdida de validacion final de 1,6064 sobre un conjunto held-out fijo nunca visto durante el entrenamiento. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales. Tampoco se reportan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

El autor indica que existen pilotos exploratorios de SFT sobre este checkpoint que muestran senal de mejora en seguimiento de instrucciones, razonamiento previo a la respuesta (etiquetas think), cambio de idioma y uso de resultados de herramientas, pero esos experimentos no estan incluidos en este repositorio.

## Capacidades

- Generacion de texto y continuacion de secuencias en portugues de Brasil.
- Capacidad de continuar codigo, dado que el corpus incluye un eje de codigo.
- El checkpoint base no sigue instrucciones de forma fiable ni mantiene comportamiento de dialogo pulido, segun el propio autor.
- No se documenta soporte de tool calling ni function calling en este checkpoint.
- No se documenta soporte de agentes ni razonamiento multi-paso en este checkpoint.
- No se documenta modo thinking operativo en este checkpoint (las etiquetas think aparecen solo como objetivo de pilotos de SFT no publicados).
- No se documentan capacidades de vision, audio ni multimodalidad.
- Capacidad multilingue limitada al portugues de Brasil y codigo; no se reporta soporte de otros idiomas naturales.

## Casos de uso

- Experimentacion academica en preentrenamiento desde cero: el checkpoint permite estudiar el comportamiento de un modelo de 350M entrenado con tokenizador y corpus propios en un idioma distinto del ingles, sirviendo como referencia reproducible para investigacion sobre eficiencia de datos.
- Base para SFT propio: al ser un checkpoint base sin ajuste de instruccion, es adecuado como punto de partida para que un desarrollador aplique su propio SFT ligero y compare resultados con los pilotos mencionados por el autor.
- Generacion de texto en portugues de Brasil para tareas de continuacion: el modelo puede completar parrafos o documentos en portugues dentro de su ventana de 4096 tokens, util en prototipos de generacion de texto de bajo coste.
- Completado de codigo en contextos acotados: dado que el corpus incluye codigo, puede usarse como autocompletador experimental en entornos de desarrollo locales con GPU de consumo.
- Investigacion sobre tokenizadores propios: el tokenizador propio permite analizar el impacto de decisiones de tokenizacion en modelos pequenos entrenados en portugues.
- Evaluacion de tecnicas de entrenamiento incremental: el enfoque ePLM del autor (entrenar en etapas, cada una como evolucion del modelo) hace de este checkpoint un caso de estudio para metodologias de entrenamiento continuo.
- Prototipado de asistentes en portugues con presupuesto minimo: aunque el checkpoint no sigue instrucciones de forma fiable, puede integrarse en pipelines donde se combine con plantillas y postprocesado para tareas muy acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion final de 1,6064 sobre un conjunto held-out fijo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,8 GB solo para pesos (366,8M parametros), mas overhead de activaciones y cache KV para contexto de 4096 tokens; en la practica, alrededor de 1,5-2 GB en FP16.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,4 GB para pesos, con overhead adicional; cabe holgadamente en cualquier GPU de consumo.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 0,2 GB para pesos; cabe en GPUs integradas y en CPU con llama.cpp.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en GPUs de datacenter (A100, H100) aunque no las aprovecha.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 2 GB de VRAM en FP16 y en CPU con cuantizacion.
- Opciones de despliegue: al estar en formato safetensors con arquitectura tipo Llama, es compatible con vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion) y transformers de Hugging Face.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AKIE 350M | 366,8M | 4096 | Portugues de Brasil + codigo | Desconocida | Hugging Face (AKIE-LAB/akie-350m) |
| TinyLlama 1.1B | 1.100M | 2048 | Ingles principalmente | Apache 2.0 | Hugging Face |
| SmolLM-360M | 360M | 2048 | Ingles | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 500M | 32768 | Multilingue | Apache 2.0 | Hugging Face |

La comparativa se limita a parametros, contexto, idiomas, licencia y disponibilidad, ya que no hay datos de benchmarks publicados para AKIE 350M. Frente a SmolLM-360M, de tamano similar, AKIE 350M ofrece el doble de contexto (4096 frente a 2048) y esta especializado en portugues de Brasil, pero carece de licencia definida y de resultados de evaluacion publicados. Frente a TinyLlama 1.1B y Qwen2.5-0.5B, AKIE 350M es mas pequeno y con menor cobertura idiomatica, aunque su enfoque en portugues y su tokenizador propio lo diferencian para ese nicho.

## Limitaciones y advertencias

- El checkpoint es de preentrenamiento puro sin SFT: no sigue instrucciones de forma fiable, no mantiene dialogo polido y no debe usarse como asistente listo para produccion.
- La licencia es desconocida, lo que impide determinar si el uso comercial esta permitido; es un riesgo legal relevante para cualquier despliegue en produccion.
- El corpus es de aproximadamente 6.000 millones de tokens en portugues de Brasil y codigo; no hay datos sobre composicion detallada, fuentes ni filtrado, por lo que los sesgos del corpus no estan documentados.
- Riesgo de alucinacion: al ser un modelo base pequeno, la generacion de hechos puede ser imprecisa; el propio autor reconoce que la verificacion de hechos es un objetivo futuro, no una capacidad actual.
- Cobertura idiomatica limitada al portugues de Brasil y codigo; no se reporta rendimiento en otros idiomas.
- Ventana de contexto de 4096 tokens, inferior a la de modelos contemporaneos de tamano similar.
- El modelo tiene 6 descargas y 0 likes en el Hub, sin comunidad ni evaluaciones externas publicadas; la evidencia de calidad es minima.
- No se documentan cuantizaciones oficiales ni mediciones de latencia o throughput, lo que dificulta estimar costes de despliegue.
- El repositorio ocupa 2,9 GB para un modelo de 366,8M parametros, lo que sugiere la presencia de checkpoints o ficheros adicionales no documentados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/AKIE-LAB/akie-350m
- Pagina de investigacion de Fluqxo sobre AKIE: https://fluqxo.com.br/research#akie
