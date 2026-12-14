# LuffyTheFox/Qwen3.5-35B-A3B-Uncensored-Genesis-BF16-GGUF

## Resumen

Qwen3.5-35B-A3B-Uncensored-Genesis-BF16-GGUF es una publicacion de pesos en formato GGUF alojada por el usuario LuffyTheFox en Hugging Face. Por el nombre se deduce que deriva de un modelo Qwen3.5 de la familia Qwen (Alibaba), con una arquitectura de mezcla de expertos (MoE) de aproximadamente 35 mil millones de parametros totales y unos 3 mil millones de parametros activos por token (el sufijo "A3B" indica esa configuracion). El sufijo "Uncensored" sugiere un ajuste fino orientado a eliminar restricciones de rechazo, y "Genesis" seria la denominacion interna del autor para su version.

La model card publicada es practicamente vacia: solo contiene la declaracion de licencia apache-2.0, sin descripcion, sin datos de entrenamiento, sin idiomas y sin benchmarks. El repositorio ocupa 70,3 GB y los metadatos del Hub registran 34.660.610.688 parametros de pesos, lo que es coherente con un modelo MoE de ~35B en precision BF16/FP16 empaquetado en GGUF.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: se trata de una publicacion sin documentacion tecnica, con cero descargas y cero likes en el momento de la consulta, creada y actualizada el mismo dia (14 de diciembre de 2026). No hay evidencia publica de evaluaciones, de composicion del dataset de ajuste fino ni de la calidad del proceso de cuantizacion. Cualquier uso en produccion deberia ir precedido de una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, inferida del nombre "A3B"; no confirmada en la model card |
| Parametros totales | 34.660.610.688 (~34,66 B) segun metadatos del Hub |
| Parametros activos | ~3 B (inferido del sufijo "A3B"; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo se etiqueta como BF16-GGUF; no se detallan niveles Q4/Q5/Q8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien referenciado como BF16 en el nombre del repo) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna mas alla de lo que sugiere el nombre del repositorio. El sufijo "A3B" es la convencion habitual en la familia Qwen MoE para indicar parametros activos (~3 B) sobre un total de ~35 B, lo que implicaria un transformer con capas de mezcla de expertos y enrutamiento por token. No obstante, la model card no confirma ni el numero de expertos, ni la dimension oculta, ni el mecanismo de atencion.

Tampoco se documenta el proceso de entrenamiento: no se indica el numero de tokens, la composicion del corpus, si hubo RLHF, DPO o ajuste supervisado, ni que tecnica se uso para el "uncensoring". El nombre "Genesis" no aparece explicado. La unica informacion verificable es la licencia Apache 2.0 y el tamano del repositorio (70,3 GB), compatible con pesos BF16 empaquetados en GGUF. Cualquier afirmacion sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, modo thinking) seria especulativa y no se incluye.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del Hub indica que el modelo esta orientado a dialogos multi-turno.
- Razonamiento y codigo: presumiblemente heredadas del modelo base Qwen3.5, pero no verificadas ni documentadas por el autor.
- Tool calling / function calling: no disponible; no se menciona en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el Hub no declara idiomas.
- Modo thinking o etiquetas think: no disponible.
- Vision o audio: no disponible; no se declara ninguna modalidad adicional.
- Ajuste "uncensored": el autor indica en el nombre que se han relajado los rechazos, pero no se especifica el metodo ni el alcance.

## Casos de uso

- Prototipado de chat local: al estar en GGUF, puede cargarse con llama.cpp u Ollama en una maquina de sobremesa con suficiente RAM/VRAM para experimentar con un MoE de ~35 B, aunque el rendimiento real depende de la cuantizacion efectiva incluida en el repo.
- Investigacion sobre alineacion y rechazos: util para estudiar como cambia el comportamiento de un modelo Qwen3.5 tras un ajuste fino "uncensored", comparando respuestas frente al modelo base en dominios sensibles.
- Generacion de texto creativo sin filtros: el ajuste orientado a reducir rechazos puede interesar a escritores que necesiten ficcion con tematicas adultas, siempre que se respete la legalidad aplicable.
- Evaluacion comparativa de cuantizaciones: el repo se publica como BF16-GGUF, lo que permite generar variantes Q4/Q5/Q8 y medir la degradacion de calidad en tareas de razonamiento y codigo.
- Experimentos de eficiencia MoE: con ~3 B de parametros activos, es un candidato para medir throughput en GPU de consumo frente a modelos densos de tamano similar.
- Base para ajuste fino propio: la licencia Apache 2.0 permite derivados y uso comercial, de modo que un equipo podria reentrenar o alinear el modelo segun sus necesidades, asumiendo la ausencia de garantias del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y el repositorio no cuenta con descargas ni evaluaciones de la comunidad en el momento de la consulta.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 70 GB solo para pesos, mas overhead de contexto y cache KV; requiere GPUs de 80 GB (A100, H100) o multi-GPU.
- VRAM estimada en cuantizaciones de 4 bits (si se generan a partir del BF16): aproximadamente 20-25 GB, viable en una RTX 4090 (24 GB) con contexto corto o en dos GPUs de 24 GB.
- Cuantizaciones de 5-6 bits: ~28-35 GB, requiere RTX 4090 + offload a RAM o GPUs profesionales (A6000, L40S).
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16 sin cuantizar; RTX 4090 o RTX 5090 para Q4; configuraciones multi-GPU para contextos largos.
- Cabe en GPU de consumo: si, en cuantizaciones de 4 bits y con contexto moderado, siempre que se confirme la disponibilidad de dichos ficheros (el repo solo declara BF16-GGUF).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI solo si se dispone de pesos en safetensors, que no se declaran en este repositorio.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-35B-A3B-Uncensored-Genesis (este) | ~34,66 B totales / ~3 B activos | no disponible | Apache 2.0 | GGUF, repo de 70,3 GB, 0 descargas |
| Qwen3-30B-A3B (modelo base de referencia de la familia) | ~30 B totales / ~3 B activos | 32k-128k segun variante | Apache 2.0 | Ampliamente disponible en safetensors y GGUF |
| Mixtral 8x7B | ~46,7 B totales / ~12,9 B activos | 32k | Apache 2.0 | safetensors y GGUF, comunidad amplia |
| DeepSeek-V2-Lite | ~15,7 B totales / ~2,4 B activos | 32k | DeepSeek License | safetensors y GGUF |

La comparacion es orientativa: no hay datos de rendimiento del modelo de LuffyTheFox, por lo que no puede contrastarse su calidad frente a las alternativas. La principal diferencia practica es la ausencia de documentacion y de comunidad en torno a esta publicacion.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, idiomas, contexto ni evaluaciones; cualquier uso en produccion exige una validacion propia.
- Riesgo elevado de alucinacion y de comportamiento impredecible al no existir benchmarks ni pruebas de la comunidad.
- El ajuste "uncensored" puede aumentar la probabilidad de generar contenido sensible, ofensivo o legalmente restringido; el despliegue debe incorporar filtros y moderacion propios.
- Sesgos desconocidos: al no declararse la composicion del dataset, no puede evaluarse el sesgo de genero, raza, idioma o ideologia.
- Idiomas no declarados: no hay garantia de calidad fuera del ingles o el chino, idiomas habituales en la familia Qwen.
- Licencia Apache 2.0: permite uso comercial y derivados, pero el autor no ofrece garantias ni soporte; la responsabilidad legal del contenido generado recae en el desplegador.
- Repositorio sin descargas ni likes: no hay senales de validacion por parte de la comunidad, lo que incrementa el riesgo de ficheros corruptos o mal cuantizados.
- El nombre del repo menciona BF16-GGUF, una combinacion poco habitual; conviene verificar la precision real de los tensores antes de asumir calidad de cuantizacion.
- Fecha de creacion en 2026 y actualizacion el mismo dia: publicacion reciente y sin historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/LuffyTheFox/Qwen3.5-35B-A3B-Uncensored-Genesis-BF16-GGUF
- No se han encontrado papers, blogs, repositorios de codigo ni demos asociados en la informacion disponible.
