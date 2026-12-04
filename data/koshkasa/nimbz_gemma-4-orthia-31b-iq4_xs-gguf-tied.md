# Koshkasa/Nimbz_Gemma-4-Orthia-31B-IQ4_XS-GGUF-tied

## Resumen

Nimbz_Gemma-4-Orthia-31B-IQ4_XS-GGUF-tied es una cuantizacion GGUF en formato IQ4_XS del modelo Nimbz/Gemma-4-Orthia-31B, un merge de la familia Gemma 4 con 30.697.345.596 parametros (aproximadamente 30,7 mil millones). El modelo original lo desarrollo Nimbz, la cuantizacion con imatrix la genero mkzz127 y este repositorio es una edicion de Koshkasa que vuelve a atar (tie) la cabeza de salida a la matriz de embeddings.

La particularidad tecnica de esta variante es que elimina la modificacion del modelo original, que desataba la cabeza de salida y escalaba por 0,60 las 25 filas correspondientes al caracter em-dash. Segun el autor, esa correccion ocupaba 1,16 GB de datos casi duplicados en el archivo IQ4_XS para representar una diferencia de solo 10,74 KB, por lo que atar de nuevo la cabeza reduce el peso del archivo y el consumo de VRAM a costa de anular ese ajuste concreto sobre los em-dashes.

El resultado es un GGUF de 16,7 GB, compatible con endpoints, con licencia Apache 2.0 y pensado para despliegue conversacional en llama.cpp y derivados. Es relevante para quienes quieran ejecutar un modelo de 31B en cuantizacion de 4 bits con el resto del merge intacto, pero sin el coste de memoria que supone mantener dos tensores de embeddings practicamente identicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun el modelo base) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (con imatrix); embeddings y cabeza en Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna ni el proceso de entrenamiento; solo indica que se trata de una cuantizacion del modelo base Nimbz/Gemma-4-Orthia-31B, que a su vez pertenece a la familia Gemma 4. Por la nomenclatura y el tamano (30,7B parametros) se trata de un transformer denso, no de un modelo de mezcla de expertos, aunque esta afirmacion no se confirma de forma explicita en la informacion disponible.

La innovacion concreta de esta ficha es la manipulacion de los tensores de embeddings. En el modelo original, la cabeza de salida estaba desatada y era igual a la matriz de embeddings salvo 25 filas (las del em-dash) escaladas por 0,60. El autor de esta variante verifico mediante un script de `gguf` y `numpy` que ambos tensores diferian en solo 11.005 bytes, y volvio a atar la cabeza (`token_embd.weight` y `output.weight` comparten datos), eliminando el ajuste del em-dash. No hay informacion sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Razonamiento y codigo: no confirmado de forma explicita en la informacion disponible, aunque es esperable en un modelo de la familia Gemma 4.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue conversacional local: el GGUF IQ4_XS de 16,7 GB permite ejecutar un modelo de 31B en una GPU de consumo de 24 GB (por ejemplo, RTX 4090) o en configuracion parcial con offload a CPU, gracias a la reduccion de memoria que supone atar la cabeza de salida.
- Servicio de chat en produccion con llama.cpp: al ser compatible con endpoints, puede exponerse mediante el servidor de llama.cpp para integrarse en aplicaciones de atencion al cliente o asistentes internos.
- Experimentacion con merges de la familia Gemma: util para investigadores que quieran comparar el efecto de la correccion del em-dash frente al merge original, ya que el resto de la fusion se mantiene intacta.
- Evaluacion de cuantizaciones con imatrix: sirve como referencia para medir la perdida de calidad de IQ4_XS frente a otros niveles de cuantizacion del mismo modelo base.
- Prototipado de pipelines RAG: un modelo de 31B en 4 bits es adecuado para tareas de generacion aumentada con recuperacion en entornos con VRAM limitada.
- Fine-tuning ligero o evaluacion de adaptadores: el formato GGUF no es el ideal para entrenamiento, pero puede usarse para validar respuestas antes de invertir en el modelo completo en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 16,7 GB; se recomienda al menos 18-20 GB de VRAM para cargar el modelo completo en GPU con margen para el contexto.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100; en GPUs de 16 GB seria necesario offload parcial a CPU.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090 o la RTX 3090.
- Opciones de despliegue: llama.cpp (incluido el servidor compatible con endpoints), Ollama y otros runners que acepten GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nimbz_Gemma-4-Orthia-31B-IQ4_XS-GGUF-tied (este) | 30,7B | no disponible | GGUF IQ4_XS | Apache 2.0 | Cabeza atada, sin ajuste em-dash |
| mkzz127/Gemma-4-Orthia-31B-IQ4_XS-GGUF | 30,7B | no disponible | GGUF IQ4_XS | Apache 2.0 | Cabeza desatada, conserva ajuste em-dash, ~1,16 GB mas |
| Nimbz/Gemma-4-Orthia-31B | 30,7B | no disponible | safetensors | Apache 2.0 | Modelo base original en precision completa |

## Limitaciones y advertencias

- La correccion del em-dash del modelo original queda anulada; si esa correccion era relevante para el caso de uso, esta variante no la incluye.
- El autor reconoce que se trata de una cuestion de preferencia y que el ajuste original respondia a un comportamiento peculiar de Gemma 4.
- Riesgo de alucinacion: no documentado, pero inherente a los modelos generativos de este tamano.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- Al ser una cuantizacion IQ4_XS, puede haber una perdida de calidad respecto al modelo en precision completa, no cuantificada en la informacion disponible.
- El repositorio no incluye pipeline declarado ni idiomas soportados, lo que limita la evaluacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Koshkasa/Nimbz_Gemma-4-Orthia-31B-IQ4_XS-GGUF-tied
- Modelo base: https://huggingface.co/Nimbz/Gemma-4-Orthia-31B
- Cuantizacion original de mkzz127: https://huggingface.co/mkzz127/Gemma-4-Orthia-31B-IQ4_XS-GGUF
