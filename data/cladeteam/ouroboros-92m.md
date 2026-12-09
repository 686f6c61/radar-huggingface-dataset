# CladeTeam/Ouroboros-92M

## Resumen

Ouroboros-92M es un modelo de lenguaje especializado en biologia computacional desarrollado por CladeTeam, disenado para unificar el diseno de proteinas de novo con su comprension funcional mediante el puente entre lenguaje natural y lenguaje molecular. El modelo resuelve dos tareas complementarias en una sola arquitectura: anotacion de funcion proteica (protein-to-text) y generacion de proteinas condicionada por texto (text-to-protein), lo que permite tanto describir la funcion de una secuencia aminoacidica como disenar nuevas secuencias a partir de una descripcion funcional.

Tecnicamente se construye sobre una arquitectura T5 encoder-decoder dual, con dos stacks independientes (uno para proteinas y otro para texto) y proyecciones cruzadas entre modalidades. Aunque el nombre comercial es "92M", el checkpoint contiene 154.698.752 parametros reales en safetensors, con pesos en float32 sin cuantizar. Forma parte de una familia escalonada que incluye variantes de 365M, 770M y 1.2B parametros.

El modelo es relevante porque aborda el problema de la brecha entre representaciones de proteinas (secuencias) y descripciones funcionales en lenguaje natural, un area donde la mayoria de modelos existentes estan especializados en una sola direccion. Su formato de checkpoint dual y su soporte para adaptadores LoRA lo hacen extensible a tareas especificas como la ingenieria de enzimas (el ejemplo citado son adaptadores PETase).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder dual (dos stacks: proteina y texto) con proyecciones cruzadas |
| Parametros totales | 154.698.752 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (por defecto en el runtime) |
| Tipos de cuantizacion | float32 (sin cuantizacion; el checkpoint retiene valores originales) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato `ouroboros-dual-v1`) |

## Arquitectura y entrenamiento

Ouroboros-92M emplea una arquitectura T5 encoder-decoder doble: un stack codificador-decodificador para proteinas (basado en el tokenizador de Rostlab/prot_t5_xl_uniref50) y otro para texto (basado en el tokenizador de google-t5/t5-base), conectados mediante proyecciones cruzadas que permiten la traduccion bidireccional entre modalidades. El checkpoint incluye ambos stacks y ambas proyecciones cruzadas en un unico fichero. La proyeccion inversa (texto a proteina) se materializa como la transpuesta de la proyeccion directa, y los alias compartidos se almacenan explicitamente para proporcionar el esquema de inferencia completo, lo que explica que el recuento serializado de tensores y el tamano del fichero puedan exceder el numero unico de parametros.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo soporta adaptacion mediante LoRA, y los adaptadores especificos (por ejemplo, PETase) se distribuyen por separado. La inferencia se realiza por defecto en float32 con un contexto de entrada de 512 tokens, y requiere el runtime propio de Ouroboros en lugar de `AutoModel.from_pretrained` de Transformers.

## Capacidades

- Anotacion de funcion proteica (protein-to-text): dada una secuencia de aminoacidos, genera una descripcion en lenguaje natural de su funcion.
- Generacion de proteinas condicionada por texto (text-to-protein): dada una descripcion funcional, genera secuencias aminoacidicas candidatas.
- Modo bidireccional combinado ("both"): procesa registros con ambos campos (`seq` y `text`) de forma conjunta.
- Adaptacion mediante LoRA para tareas especificas (por ejemplo, ingenieria de enzimas PETase).
- Procesamiento por lotes mediante ficheros JSON de entrada y salida.
- Soporte de tokenizadores externos configurables (`--protein-tokenizer` y `--text-tokenizer`).
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Anotacion funcional de proteinas en pipelines de genomica: dado un conjunto de secuencias desconocidas, el modelo genera descripciones funcionales que pueden priorizar candidatos para validacion experimental, aprovechando el modo protein-to-text.
- Diseno de novo de proteinas con funcion especificada: un investigador describe la actividad deseada en texto y el modelo genera secuencias candidatas que sirven como punto de partida para cribado in silico.
- Ingenieria de enzimas mediante LoRA: adaptar el backbone con adaptadores especificos (como los PETase distribuidos por separado) para optimizar propiedades concretas de una familia enzimatica.
- Curacion de bases de datos de proteinas: generar anotaciones automaticas en ingles para secuencias sin metadatos, reduciendo el trabajo manual de revision.
- Busqueda semantica entre modalidades: usar las representaciones cruzadas para recuperar proteinas a partir de descripciones textuales o viceversa en sistemas de recomendacion biologica.
- Generacion de hipotesis en biologia sintetica: producir variantes de secuencias condicionadas por texto para explorar el espacio de diseno antes de sintesis experimental.
- Educacion y divulgacion: traducir secuencias a descripciones comprensibles para estudiantes o investigadores no especialistas en bioinformatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,6 GB solo para pesos (154,7M parametros x 4 bytes), mas overhead de activaciones y contexto; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: runtime propio de Ouroboros (obligatorio; no compatible con `AutoModel.from_pretrained` de Transformers). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouroboros-92M | 154,7M | 512 tokens | Protein-to-text y text-to-protein bidireccional | no disponible | Hugging Face (runtime propio) |
| Ouroboros-365M | no disponible | no disponible | Bidireccional | no disponible | Hugging Face |
| Ouroboros-770M | no disponible | no disponible | Bidireccional | no disponible | Hugging Face |
| Ouroboros-1.2B | no disponible | no disponible | Bidireccional | no disponible | Hugging Face |

No se dispone de informacion sobre modelos de terceros comparables (por ejemplo, ProtT5, ESM o ProteinMPNN) en la documentacion proporcionada, por lo que la comparativa se limita a la propia familia Ouroboros.

## Limitaciones y advertencias

- La generacion exitosa de una secuencia no establece su funcion biologica ni su actividad experimental; se requiere evaluacion especifica por tarea.
- El modelo solo soporta ingles como idioma.
- Contexto de entrada limitado a 512 tokens por defecto.
- Requiere el runtime propietario de Ouroboros; no es directamente compatible con el ecosistema estandar de Transformers.
- La licencia no esta especificada, lo que impide confirmar si el uso comercial esta permitido.
- Riesgo de alucinacion en anotaciones funcionales: las descripciones generadas pueden ser plausibles pero incorrectas.
- Los adaptadores LoRA especificos (como PETase) se distribuyen por separado y no estan incluidos en este repositorio.
- El checkpoint almacena alias compartidos de forma explicita, por lo que el tamano del fichero y el recuento de tensores no coinciden con el numero unico de parametros.
- Posibles sesgos derivados de los datos de entrenamiento (no documentados) hacia familias proteicas sobrerrepresentadas en las bases de datos publicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CladeTeam/Ouroboros-92M
- Ouroboros-365M: https://huggingface.co/CladeTeam/Ouroboros-365M
- Ouroboros-770M: https://huggingface.co/CladeTeam/Ouroboros-770M
- Ouroboros-1.2B: https://huggingface.co/CladeTeam/Ouroboros-1.2B
- Tokenizador de proteinas (ProtT5): https://huggingface.co/Rostlab/prot_t5_xl_uniref50
- Tokenizador de texto (T5-base): https://huggingface.co/google-t5/t5-base
