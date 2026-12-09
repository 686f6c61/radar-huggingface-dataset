# CladeTeam/Ouroboros-770M

## Resumen

Ouroboros-770M es un checkpoint bidireccional de la familia Ouroboros, desarrollada por CladeTeam, que unifica el diseno de proteinas de novo y su comprension funcional mediante el puente entre lenguaje natural y secuencias moleculares. El modelo aborda dos tareas complementarias en un unico artefacto: anotacion de funcion proteica (protein to text) y generacion de proteinas condicionada por texto (text to protein), lo que permite tanto describir una secuencia aminoacidica existente como sintetizar secuencias nuevas a partir de una descripcion funcional en ingles.

Tecnicamente se apoya en una arquitectura de tipo T5 con dos stacks encoder-decoder independientes (uno para la modalidad proteica, basado en el tokenizador de ProtT5, y otro para la modalidad textual, basado en el tokenizador de T5-base), conectados por proyecciones cruzadas. El checkpoint contiene 973.248.000 parametros segun los safetensors, aunque el nombre comercial "770M" sigue la nomenclatura del paper y no coincide exactamente con el recuento serializado. El repositorio ocupa 3.9 GB en float32 sin cuantizar.

Su relevancia actual radica en que ofrece una via unificada para tareas de biologia computacional que tradicionalmente requerrian dos modelos separados (un anotador y un generador), con la posibilidad de adaptacion mediante LoRA (por ejemplo, los adaptadores PETase distribuidos aparte). El contexto de entrada por defecto es de 512 tokens y el modelo esta orientado exclusivamente al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 dual encoder-decoder con proyecciones cruzadas (formato `ouroboros-dual-v1`) |
| Parametros totales | 973.248.000 (segun safetensors; el nombre comercial indica 770M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (por defecto en el runtime) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en float32 sin cuantizar) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (float32), mas `ouroboros_config.json`, `release.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura T5 con dos pilas encoder-decoder completas: una para secuencias de proteinas y otra para texto, unidas por proyecciones cross-modales. La proyeccion inversa (texto a proteina) se materializa como la transpuesta de la proyeccion directa, y los alias compartidos se almacenan de forma explicita para proporcionar el esquema completo de inferencia, lo que explica que el numero de tensores serializados y el tamano de archivo superen el recuento de parametros unicos. El checkpoint se denomina "FIX" y sigue las convenciones del paper "Unifying protein de novo design and comprehension by bridging natural and molecular languages".

Los tokenizadores no se incluyen en el repositorio: deben descargarse por separado desde `Rostlab/prot_t5_xl_uniref50` (modalidad proteica) y `google-t5/t5-base` (modalidad textual). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones como decodificacion especulativa o attention lineal. El runtime de inferencia propio (no compatible con `AutoModel.from_pretrained` de Transformers) opera por defecto en float32 con contexto de 512 tokens.

## Capacidades

- Anotacion de funcion proteica (protein to text): genera descripciones en lenguaje natural a partir de una secuencia aminoacidica.
- Generacion de proteinas condicionada por texto (text to protein): sintetiza secuencias a partir de una descripcion funcional en ingles.
- Checkpoint bidireccional completo: ambas direcciones conviven en un unico artefacto con proyecciones cruzadas.
- Adaptacion mediante LoRA: el backbone general admite adaptadores especificos de tarea (los adaptadores PETase se distribuyen por separado).
- Procesamiento por lotes mediante JSON de entrada/salida con campos `id` y `seq` (protein to text) o `id` y `text` (text to protein), y modo `both` que requiere ambos campos.
- Operacion en float32 con contexto de 512 tokens.
- Soporte exclusivo de ingles en la modalidad textual.

## Casos de uso

- Anotacion funcional de proteinas desconocidas: dado un conjunto de secuencias en JSON, el modelo genera descripciones funcionales que pueden servir como primer filtro en pipelines de descubrimiento, aprovechando la direccion protein to text del checkpoint.
- Generacion de candidatos de novo: a partir de una descripcion textual de la funcion deseada (por ejemplo, una enzima con actividad hidrolitica), el modelo produce secuencias candidatas para su posterior cribado computacional o experimental.
- Enriquecimiento de bases de datos proteicas: procesamiento por lotes de entradas sin anotacion para poblar metadatos funcionales, usando el modo `both` cuando se dispone de secuencia y descripcion.
- Diseno guiado por adaptadores LoRA: partiendo del backbone general, entrenar adaptadores para familias enzimaticas concretas (el caso PETase esta documentado como ejemplo) y generar variantes con la funcion objetivo.
- Investigacion en traduccion entre lenguajes naturales y moleculares: uso del checkpoint como modelo de referencia para estudiar la alineacion entre descripciones textuales y secuencias, dado su diseno bidireccional con proyecciones transpuestas.
- Prototipado en laboratorio seco: generacion de hipotesis de secuencias para experimentos de validacion, con la advertencia de que la generacion exitosa no establece funcion biologica real.
- Integracion en pipelines de bioinformatica: el formato JSON de entrada/salida y el runtime CLI (`quickstart.sh`) facilitan el encadenamiento con herramientas de analisis estructural o docking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 3.9 GB solo para pesos, mas overhead de activaciones y del runtime dual; se recomienda al menos 8-12 GB de VRAM para operar con comodidad a 512 tokens.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues por lotes; RTX 4090 o RTX 3090 para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en float32; no se documentan opciones de cuantizacion que reduzcan aun mas el footprint.
- Opciones de despliegue: runtime propio de Ouroboros (`./quickstart.sh` con `--weights`), no compatible con `AutoModel.from_pretrained` de Transformers; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouroboros-770M | 973.248.000 (safetensors) | 512 tokens | Protein to text y text to protein | No disponible | Hugging Face (CladeTeam) |
| Ouroboros-365M | No disponible | No disponible | Mismas tareas (familia) | No disponible | Hugging Face (CladeTeam) |
| Ouroboros-1.2B | No disponible | No disponible | Mismas tareas (familia) | No disponible | Hugging Face (CladeTeam) |
| ProtT5-XL-UniRef50 | No disponible en la informacion | No disponible | Protein to text (tokenizador reutilizado) | No disponible | Hugging Face (Rostlab) |

La comparativa con modelos externos a la familia no puede completarse con los datos disponibles; las alternativas mas directas son los otros tamanos de Ouroboros (92M, 365M y 1.2B), que comparten arquitectura y tareas.

## Limitaciones y advertencias

- El exito en la generacion no establece funcion biologica ni actividad experimental: las secuencias y anotaciones requieren evaluacion especifica de la tarea.
- El repositorio contiene solo el backbone general; los adaptadores PETase LoRA se distribuyen por separado.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Soporte exclusivo de ingles en la modalidad textual, lo que limita su uso en otros idiomas.
- Contexto limitado a 512 tokens de entrada, insuficiente para proteinas de gran longitud o descripciones extensas.
- El recuento real de parametros (973M) difiere del nombre comercial (770M), lo que puede confundir estimaciones de recursos.
- Requiere el runtime propietario de Ouroboros y tokenizadores externos; no es cargable directamente con Transformers.
- Riesgo de alucinacion en anotaciones funcionales: las descripciones generadas pueden no corresponder a la funcion real de la secuencia.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- [Hugging Face: CladeTeam/Ouroboros-770M](https://huggingface.co/CladeTeam/Ouroboros-770M)
- [Ouroboros-92M](https://huggingface.co/CladeTeam/Ouroboros-92M)
- [Ouroboros-365M](https://huggingface.co/CladeTeam/Ouroboros-365M)
- [Ouroboros-1.2B](https://huggingface.co/CladeTeam/Ouroboros-1.2B)
- [Tokenizador proteico: Rostlab/prot_t5_xl_uniref50](https://huggingface.co/Rostlab/prot_t5_xl_uniref50)
- [Tokenizador textual: google-t5/t5-base](https://huggingface.co/google-t5/t5-base)
