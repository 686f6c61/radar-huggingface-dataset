# Beam091/gemma4-e4b-novel-lora

## Resumen

Beam091/gemma4-e4b-novel-lora es un adaptador LoRA de ajuste fino publicado por el usuario Beam091 sobre el modelo base OBLITERATUS/gemma-4-E4B-it-OBLITERATED, una variante comunitaria de la familia Gemma 4 en su tamano E4B. El nombre del repositorio sugiere un ajuste orientado a generacion de narrativa o novela ("novel"), aunque la model card no documenta el dataset, el objetivo de entrenamiento ni los hiperparametros utilizados. El repositorio pesa 0,2 GB, lo que es coherente con pesos de adaptador LoRA y no con un modelo completo.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: se trata de un artefacto de investigacion personal sin descargas ni interacciones en el momento de la consulta, sin pipeline declarado y sin resultados de evaluacion publicados. Su interes tecnico reside en dos aspectos: por un lado, demuestra el flujo habitual de ajuste fino con Unsloth y TRL sobre un modelo Gemma 4; por otro, el modelo base elegido (una variante "OBLITERATED") apunta a un proceso previo de modificacion de pesos cuyo alcance exacto no se documenta en la informacion disponible.

No se dispone de datos verificados sobre arquitectura interna, numero de parametros, longitud de contexto ni composicion del dataset de entrenamiento mas alla de lo que declara la model card y las etiquetas del repositorio. Todo dato no confirmado se marca explicitamente como "no disponible" a lo largo de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, segun etiquetas del repositorio); detalles internos no disponibles |
| Parametros totales | No disponible (el sufijo E4B del modelo base sugiere un tamano efectivo de 4B, sin confirmacion oficial) |
| Parametros activos | No disponible (no se confirma que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio; al ser un adaptador LoRA, la cuantizacion depende del modelo base y del runtime |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA); compatible con transformers y text-generation-inference segun etiquetas |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo: los pesos publicados (0,2 GB) se aplican sobre el modelo base OBLITERATUS/gemma-4-E4B-it-OBLITERATED. La model card indica que el entrenamiento se realizo con Unsloth, lo que implica un pipeline de ajuste fino supervisado (SFT) con TRL sobre transformers, habitualmente con cuantizacion de 4 bits y optimizaciones de kernels para reducir el uso de memoria. No se especifican rango del LoRA, alpha, tasa de aprendizaje, numero de pasos, tamano de lote ni numero de tokens de entrenamiento.

Tampoco se documenta la composicion del dataset ni si hubo etapas de RLHF o DPO. El nombre "novel" sugiere un corpus de narrativa o ficcion, pero es una inferencia a partir del identificador y no un dato confirmado. Respecto al modelo base, la denominacion "OBLITERATED" indica una modificacion previa de pesos de origen comunitario cuyo metodo (abliteracion de direcciones de rechazo, merging u otra tecnica) no se detalla en la informacion disponible. No se declaran innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Gemma 4 E4B.
- Ajuste orientado a prosa narrativa o ficcion, segun el identificador del repositorio (no verificado con ejemplos).
- Compatibilidad declarada con text-generation-inference y transformers, lo que facilita su despliegue en stacks estandar.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y uso como agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de escritura creativa: el adaptador puede cargarse sobre el modelo base para experimentar con estilos narrativos concretos, dado su presunto ajuste sobre corpus de novela; requiere validacion manual de calidad porque no hay ejemplos publicados.
- Investigacion sobre ajuste fino eficiente: sirve como ejemplo reproducible del flujo Unsloth + TRL + LoRA sobre Gemma 4, util para equipos que quieran replicar la receta con sus propios datos.
- Pruebas de concepto de despliegue con TGI: al estar etiquetado como compatible con text-generation-inference, puede integrarse en un endpoint de inferencia para validar latencia y calidad antes de invertir en un ajuste propio.
- Generacion de borradores y variantes de texto: en un pipeline editorial, el modelo puede producir borradores alternativos de parrafos o escenas que un editor humano revise y seleccione.
- Evaluacion comparativa de variantes "abliterated": permite estudiar como se comporta un adaptador de dominio sobre un modelo base con pesos modificados, comparando respuestas frente al base original.
- Base para un segundo ajuste: al ser un LoRA ligero, puede combinarse o continuarse con otro adaptador para tareas mas especificas sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un adaptador LoRA sobre un modelo de clase 4B suele requerir entre 8 y 12 GB de VRAM en cuantizacion de 4 bits, y en torno a 10-16 GB en fp16, pero estas cifras no estan confirmadas para este artefacto.
- GPU recomendadas: no disponibles. Por tamano del adaptador, una RTX 4090 o una A100 resultarian holgadas para inferencia, pero no hay mediciones publicadas.
- Compatibilidad con GPU de consumo: probable en tarjetas con 12 GB o mas si se cuantiza el modelo base, sin confirmacion del autor.
- Opciones de despliegue: text-generation-inference y transformers (segun etiquetas); llama.cpp u Ollama requeririan convertir el adaptador y el modelo base a GGUF, paso no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Beam091/gemma4-e4b-novel-lora | No disponible (adaptador LoRA) | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Ajuste comunitario sin evaluacion publicada |
| OBLITERATUS/gemma-4-E4B-it-OBLITERATED (modelo base) | No disponible | No disponible | No disponible | Hugging Face | Base del adaptador; pesos modificados |
| Gemma 4 E4B instruct (familia original) | No disponible en esta busqueda | No disponible | No disponible | Hugging Face / Google | Referencia de la familia; datos no verificados aqui |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de evaluacion: cero descargas, cero likes y ningun benchmark publicado; no hay evidencia de calidad mas alla de la existencia del adaptador.
- Documentacion minima: la model card no describe dataset, hiperparametros ni objetivo, lo que impide reproducir el entrenamiento.
- Modelo base opaco: el prefijo "OBLITERATED" indica pesos modificados sin metodologia documentada, con riesgo de comportamientos alterados respecto al Gemma 4 original.
- Idioma: solo se declara ingles; el rendimiento en castellano es desconocido y probablemente degradado.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano y agravado por la falta de evaluacion.
- Sesgos: no documentados, pero el ajuste sobre narrativa sin curacion declarada puede amplificar sesgos del corpus.
- Licencia: Apache 2.0 declarada por el autor del adaptador, pero conviene verificar la licencia del modelo base antes de uso comercial, ya que la cadena de licencias no esta confirmada en la informacion disponible.
- Produccion: no recomendado sin una evaluacion propia previa, dado que no hay garantias de estabilidad, calidad ni soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beam091/gemma4-e4b-novel-lora
- Modelo base: https://huggingface.co/OBLITERATUS/gemma-4-E4B-it-OBLITERATED
- Unsloth (herramienta de entrenamiento citada): https://github.com/unslothai/unsloth
