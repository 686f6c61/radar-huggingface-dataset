# 26B-Suite/Literotica-Writer-26B-A4B-SOMPOA

## Resumen

Literotica-Writer-26B-A4B-SOMPOA es un modelo de generacion de texto obtenido por fusion (merge) de dos modelos derivados de la familia Gemma 4: por un lado, la variante de escritura creativa y roleplay erotico de TinyErotica (Literotica-Writer-26B-A4B) y, por otro, la version "abliterated" y sin censura de MuXodious (gemma-4-26B-A4B-it-SOMPOA-heresy). El resultado es un modelo afinado para narrativa adulta, roleplay conversacional y ficcion sin restricciones de contenido, con arquitectura MoE multimodal (image-text-to-text) segun los tags del repositorio.

El modelo conserva la estructura de Gemma 4 26B-A4B, es decir, una mezcla de expertos con 26 mil millones de parametros totales y aproximadamente 4 mil millones de parametros activos por token, lo que lo hace relativamente eficiente en inferencia frente a un denso equivalente. El repositorio ocupa 4,8 GB, lo que sugiere pesos en cuantizacion o un subconjunto de los mismos, no los pesos completos en precision original.

Su relevancia es acotada: se trata de un modelo de nicho para escritura creativa sin censura, publicado bajo licencia Apache 2.0 y sin descargas ni interacciones registradas en el momento de la ficha. No dispone de model card detallada, benchmarks ni documentacion tecnica mas alla de los metadatos y los tags.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), familia Gemma 4 |
| Parametros totales | 26B (segun nomenclatura del nombre del modelo) |
| Parametros activos | ~4B (sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo de 4,8 GB, sugiere pesos cuantizados o parciales) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un merge de dos checkpoints: TinyErotica/Literotica-Writer-26B-A4B, orientado a escritura creativa y roleplay adulto, y MuXodious/gemma-4-26B-A4B-it-SOMPOA-heresy, una variante "abliterated" (sin mecanismos de rechazo) y "heretic" del Gemma 4 26B-A4B instruct. La base subyacente es un transformer con mezcla de expertos de 26B parametros totales y ~4B activos, con capacidad multimodal de entrada imagen-texto segun los tags.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en las variantes de origen. El termino SOMPOA aparece en el nombre y en los tags, pero no se documenta su significado ni el procedimiento tecnico asociado. Tampoco se detalla la metodologia exacta del merge (por ejemplo, SLERP, TIES o DARE).

## Capacidades

- Generacion de texto narrativo y ficcion creativa, con enfasis en contenido adulto y erotico.
- Roleplay conversacional multi-turno y mantenimiento de personajes.
- Generacion de texto sin censura (abliterated), con rechazo reducido ante peticiones sensibles.
- Capacidad multimodal de entrada imagen-texto heredada de la base Gemma 4 (segun tags).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Escritura de ficcion adulta: el modelo esta afinado especificamente para narrativa erotica y relatos largos, por lo que resulta adecuado para autores que necesitan generar borradores de escenas y dialogos con coherencia de personajes.
- Roleplay conversacional: puede sostener interacciones multi-turno con personajes consistentes, util en plataformas de entretenimiento conversacional para adultos con las debidas verificaciones de edad.
- Generacion de guiones y dialogos para contenido de ficcion serializada: su entrenamiento en escritura creativa permite producir episodios encadenados manteniendo tono y estilo.
- Asistencia a guionistas en generacion de variantes: permite explorar multiples versiones de una misma escena para seleccion posterior por un editor humano.
- Prototipado de chatbots de personaje sin restricciones: util en entornos de investigacion sobre comportamiento de modelos sin alineacion, siempre en entornos controlados.
- Experimentacion en investigacion sobre merges de modelos: sirve como caso de estudio de fusion entre un modelo de dominio especifico y una variante abliterated, para analizar como se combinan capacidades y sesgos.
- Generacion de descripciones de imagen a texto en contextos narrativos: gracias a la entrada multimodal heredada, puede describir imagenes e integrarlas en una narracion (siempre que la capacidad se conserve tras el merge, lo cual no esta verificado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El repositorio de 4,8 GB sugiere pesos cuantizados (probablemente en torno a 4 bits para un subconjunto del modelo), pero no se confirma la configuracion exacta.
- Para un MoE de 26B totales y ~4B activos, la inferencia en precision completa requeriria del orden de 52 GB de VRAM (2 bytes por parametro), sin contar overhead de KV cache.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, un modelo de este tipo encajaria en A100 80GB o H100; en consumer, solo con cuantizacion agresiva y posible offload.
- Cabe en GPU consumer: probablemente solo con cuantizacion de 4 bits y reparto parcial en CPU, dado el tamano total; no confirmado.
- Opciones de despliegue: transformers (libreria declarada). Compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Literotica-Writer-26B-A4B-SOMPOA | 26B totales / ~4B activos | no disponible | Apache 2.0 | Ficcion adulta sin censura, merge |
| TinyErotica/Literotica-Writer-26B-A4B (modelo base) | 26B totales / ~4B activos | no disponible | no disponible | Escritura creativa erotica |
| MuXodious/gemma-4-26B-A4B-it-SOMPOA-heresy (modelo base) | 26B totales / ~4B activos | no disponible | no disponible | Gemma 4 abliterated, sin censura |
| Gemma 4 26B-A4B (base original) | 26B totales / ~4B activos | no disponible | Gemma license (no confirmada) | Modelo generalista multimodal |

Los datos de rendimiento comparativo no estan disponibles.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta disenado para generar material sexual explicito; su uso requiere verificacion de edad y cumplimiento normativo en la jurisdiccion correspondiente.
- Modelo abliterated: la eliminacion de mecanismos de rechazo reduce las salvaguardas frente a contenido danino, lo que incrementa el riesgo en despliegues abiertos.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de ficcion, la verificacion factual no es su objetivo, pero puede producir afirmaciones erroneas si se usa fuera de su dominio.
- Sesgos: no documentados. Los merges de modelos abliterated pueden amplificar sesgos presentes en las bases.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Contexto: no documentado; no se debe asumir una ventana larga sin verificacion.
- Licencia Apache 2.0 declarada, pero los modelos base (Gemma 4) pueden tener terminos adicionales que condicionen el uso comercial; conviene revisar las licencias de los checkpoints de origen.
- Sin model card tecnica, sin benchmarks y sin descargas: madurez y calidad no verificadas.
- El merge puede haber degradado capacidades de la base (multimodalidad, tool calling) sin que exista documentacion al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/26B-Suite/Literotica-Writer-26B-A4B-SOMPOA
- Modelo base 1: https://huggingface.co/TinyErotica/Literotica-Writer-26B-A4B
- Modelo base 2: https://huggingface.co/MuXodious/gemma-4-26B-A4B-it-SOMPOA-heresy
