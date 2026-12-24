# 14day/Qwen4-35B-A3B-uncensored-spellbreak-oQ4e-mtp

## Resumen
El repositorio `14day/Qwen4-35B-A3B-uncensored-spellbreak-oQ4e-mtp` es una publicacion de la comunidad subida a Hugging Face el 24 de diciembre de 2026 por el usuario 14day. Por el identificador se deduce que se trata de una variante cuantizada en 4 bits (sufijo `oQ4e`) de un modelo de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos (nomenclatura `A3B`, tipica de arquitecturas Mixture of Experts), con modificaciones orientadas a eliminar restricciones de contenido (`uncensored` y `spellbreak`) y con soporte declarado de multi-token prediction (`mtp`).

La ficha publica no incluye pipeline, licencia, idiomas ni descripcion tecnica, y el repositorio registra 0 descargas y 1 like en el momento de la consulta. La relevancia es limitada: se trata de un artefacto derivado, no oficial, sin documentacion verificable, por lo que cualquier evaluacion debe realizarse con cautela y auditando los pesos antes de su uso.

Se recomienda tratar esta entrada como un ejemplo de fine-tuning y cuantizacion comunitaria de un MoE de ~35B, no como una release reproducible. Todos los datos no confirmados en la informacion proporcionada se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (inferida por la nomenclatura `35B-A3B`; no confirmada en la ficha) |
| Parametros totales | 35.000 millones (inferido del identificador; no confirmado) |
| Parametros activos | 3.000 millones (inferido del identificador `A3B`; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, etiqueta `oQ4e` (formato no especificado en la ficha) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (la etiqueta `oQ4e` sugiere GGUF/quantizado, sin confirmar) |

## Arquitectura y entrenamiento
No se ha publicado informacion sobre la arquitectura en la ficha del repositorio. El identificador `Qwen4-35B-A3B` apunta a un transformer con capas de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, pero se desconoce el numero de expertos, la estrategia de enrutamiento, la atencion (estandar, GQA o lineal) y la longitud de contexto nativa. El sufijo `mtp` sugiere la inclusion de cabezas de multi-token prediction, una tecnica usada para decodificacion especulativa y aceleracion de inferencia, aunque su implementacion concreta no esta documentada.

Tampoco hay datos sobre el dataset de entrenamiento, el numero de tokens, la composicion, ni si se aplico RLHF, DPO o alguna fase de alineacion posterior. El sufijo `uncensored`, junto con `spellbreak`, indica que el autor aplico tecnicas de *abliteration* o edicion de pesos para reducir los mecanismos de rechazo del modelo base; no se especifica el metodo ni el impacto sobre capacidades o alineacion. En consecuencia, no es posible verificar la trazabilidad entre este artefacto y un hipotetico modelo base oficial.

## Capacidades
- Generacion de texto autoregresiva, con la salvedad de que las capacidades reales no estan verificadas ni documentadas.
- Se espera razonamiento, generacion de codigo y matematicas propias de la familia Qwen, sin datos publicados que lo confirmen.
- Soporte de *tool calling* y *function calling*: no confirmado en la ficha.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Multilingue: los idiomas no estan declarados.
- Modo *thinking*: no documentado; solo se infiere una variante sin filtros de contenido por el sufijo `uncensored`.
- `mtp`: posible decodificacion especulativa mediante multi-token prediction, sin detalles tecnicos.
- Vision y audio: no disponibles.

## Casos de uso
- Investigacion sobre *abliteration*: este repositorio sirve para comparar el comportamiento de un MoE de ~35B antes y despues de la eliminacion de mecanismos de rechazo, midiendo el impacto en capacidades de razonamiento y generacion de codigo en un entorno controlado de laboratorio.
- Evaluacion de cuantizacion en 4 bits: permite estudiar la degradacion de calidad de un MoE cuando se cuantiza a `oQ4e`, comparando perplejidad y rendimiento con pesos en alta precision sobre tareas estandar.
- Pruebas de decodificacion especulativa (`mtp`): util para medir el *speedup* de multi-token prediction en infraestructura local, sin depender de un modelo oficial con soporte documentado.
- Prototipado offline en un equipo con una unica GPU consumer: al tratarse de un modelo activo pequeno (3B activos) cuantizado a 4 bits, permite ejecutar inferencias locales para explorar tareas de generacion antes de decidir una solucion en produccion.
- Estudio de riesgos de modelos sin alineacion: util para generar datos que evaluen la seguridad de sistemas frente a contenido no filtrado, siempre que el uso cumpla las politicas aplicables al investigador.
- Referencia tecnica en articulos: como ejemplo de publicacion comunitaria sin documentacion, ilustra la importancia de auditar modelos derivados antes de integrarlos en un flujo de trabajo.

No se recomienda ninguno de estos casos de uso en produccion publica sin una revision legal y de seguridad previa, porque la licencia y la procedencia no estan declaradas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 35B totales en cuantizacion de 4 bits, el peso ronda 17-20 GB; con 3B activos por token, la memoria adicional de KV cache depende de la longitud de contexto, que no esta documentada.
- GPU recomendadas: A100 40GB u H100 para servicion con contexto largo; L40S o RTX 6000 Ada (48GB) como alternativas; en consumer, una RTX 4090 (24GB) o una RTX 5090 son las opciones mas realistas para pesos 4-bit.
- Uso en consumer GPU: si cabe en una RTX 3090/4090 con 24GB en cuantizacion 4 bits, siempre que la KV cache no desborde el margen; con 16GB o menos seria necesario descargar capas a CPU y la latencia se degradaria.
- Despliegue: llama.cpp, Ollama o LM Studio si `oQ4e` resulta ser un formato GGUF; vLLM y TGI podrian servir el modelo si se dispone de pesos en safetensors, aunque el soporte de MoE y de la cuantizacion concreta esta por confirmar.
- Latencia y throughput: no disponibles; en un MoE de 3B activos en 4 bits sobre una RTX 4090 se cabe esperar un throughput del orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este artefacto.

## Comparativa con modelos similares
No disponible. El repositorio no declara modelo base, licencia ni arquitectura, por lo que una comparativa fiable con alternativas MoE como Qwen3-30B-A3B, Mixtral 8x7B o DeepSeek-V2-Lite exigiria datos que no constan. Las alternativas mas proximas en la familia Qwen (Qwen3-30B-A3B oficial) tienen tamano y nomenclatura comparables, pero no se puede confirmar que exista una relacion de linaje entre ambos modelos.

## Limitaciones y advertencias
- Licencia no declarada: sin licencia explicita no hay permiso claro para uso comercial ni redistribucion; debe tratarse como uso incierto.
- Procedencia no verificada: no se indica el modelo base ni el autor del modelo original; el artefacto podria no corresponder exactamente a lo que sugiere su nombre.
- Sin documentacion tecnica: no hay contexto, idiomas, pipeline ni datos de entrenamiento publicados, lo que impide garantizar el comportamiento.
- Riesgo de alucinacion y contenido inadecuado: la variante `uncensored` elimina filtros de seguridad y aumenta la probabilidad de respuestas dañinas o inexactas; requiere moderacion externa.
- Impacto desconocido de `spellbreak`: la modificacion de pesos puede degradar capacidades de razonamiento, codigo y multilingue, sin que existan evaluaciones que lo cuantifiquen.
- Repositorio sin traccion: 0 descargas y 1 like implican ausencia de comunidad y de soporte.
- `mtp` no documentado: si el sufijo implica multi-token prediction, su compatibilidad con motores de inferencia estandar no esta verificada.
- Potencial problema de cuantizacion: `oQ4e` es una etiqueta no estandar, y no se aclara si se trata de un formato propietario o de una variante GGUF conocida.
- Riesgo sonoro: no hay pruebas de la reproducibilidad de los pesos; se recomienda verificar hashes y auditar antes de cualquier despliegue.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/14day/Qwen4-35B-A3B-uncensored-spellbreak-oQ4e-mtp
- No se han encontrado mas enlaces relevantes (papers, blogs, repositorios o demos) en la informacion proporcionada.
