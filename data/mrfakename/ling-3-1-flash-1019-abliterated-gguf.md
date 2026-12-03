# mrfakename/Ling-3.1-flash-1019-abliterated-GGUF

## Resumen

Ling-3.1-flash-1019-abliterated-GGUF es una distribucion en formato GGUF del modelo Ling-3.1-flash-1019 de inclusionAI, publicada por el desarrollador independiente mrfakename. Se trata de una version "abliterated": se ha proyectado fuera de las capas 16 a 71 un subespacio de rechazo de rango 4, de modo que el modelo deja de negarse a responder a peticiones que el modelo original rechazaria. El resultado es un modelo sin censura (uncensored) que mantiene la arquitectura y los pesos base, pero con el comportamiento de rechazo suprimido de forma selectiva.

El modelo base es un MoE de gran escala: 560.000 millones de parametros totales con 25.000 millones activos por token. Esta ficha cubre la distribucion GGUF, que incluye cuatro cuantizaciones K-quant divididas en 15 shards cada una, ademas de un adaptador LoRA que reproduce la misma edicion sobre cuantizaciones del modelo original. La licencia declarada es MIT.

La relevancia de esta publicacion es doble: por un lado, permite ejecutar un modelo de 560B en infraestructura con llama.cpp mediante cuantizacion agresiva; por otro, documenta con detalle el proceso de abliteracion, incluidos los tres puntos donde el modelo conserva rechazos residuales y las "reframes" alineadas de estado que un clasificador de rechazo puntua como cumplimiento. El autor advierte explicitamente de que el modelo cumplira peticiones daninas y que la responsabilidad de uso recae en el usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tipo `bailingmoe3` en llama.cpp |
| Parametros totales | 560.000 millones (560B) |
| Parametros activos | 25.000 millones (25B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8,50 bits/peso), Q6_K (6,57), Q4_K_M (4,83), Q3_K_M (3,80); todas en 15 shards |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Notas sobre la tabla: el dato de "parametros totales" del repositorio en Hugging Face indica 3.849.216, cifra que no coincide con los 560B declarados en la model card; se ha priorizado el dato de la model card por ser el explicito y coherente con el tamano de los shards (608 GB en Q8_0). El tamano del repo reportado es de 1695,8 GB, consistente con la suma de las cuatro cuantizaciones.

## Arquitectura y entrenamiento

El modelo base Ling-3.1-flash-1019 emplea una arquitectura de mezcla de expertos (MoE) con 560B parametros totales y 25B activos. En llama.cpp se implementa mediante el tipo de atencion y bloque `bailingmoe3`, que incluye un bloque MTP (multi-token prediction). No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica de esta distribucion es el proceso de abliteracion: se calculo un subespacio de rechazo de rango 4 y se proyecto fuera de las capas 16 a 71, editando los pesos del modelo original. Segun la model card, el modelo conserva rechazos en tres lugares distintos y presenta "reframes" alineadas de estado que un clasificador de rechazo puntua como cumplimiento, lo que sugiere que la supresion no es completa. Ademas de los GGUF cuantizados, se publica `abliteration-lora.gguf`, un adaptador LoRA de rango 4 que reproduce la misma edicion sobre cuantizaciones del modelo original. El adaptador es exacto para los tensores que toca (calculado como `-s·Q(QᵀW)` a partir de los pesos originales), aunque aplicarlo sobre un tensor ya cuantizado no es bit-identico a editar y luego cuantizar. Las K-quants se recuantizaron desde el Q8_0, no desde BF16, porque un GGUF BF16 de 560B ocupa 1,1 TB.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Ling-3.1-flash-1019.
- Comportamiento "uncensored": el modelo cumplira peticiones que el modelo original rechazaria, incluida la generacion de contenido danino.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Compatibilidad con LoRA: el adaptador de abliteracion puede aplicarse a cuantizaciones del modelo original mediante `llama-server --lora`, previo parche de llama.cpp.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se distribuyen los rechazos en un MoE de gran escala y hasta que punto una proyeccion de rango 4 los elimina, comparando el modelo abliterated con el original.
- Evaluacion de clasificadores de rechazo: las "reframes" alineadas de estado documentadas en la model card sirven para probar la robustez de clasificadores que puntuan cumplimiento, ya que el modelo produce respuestas que el clasificador marca como conformes sin serlo.
- Despliegue en local con llama.cpp: con la cuantizacion Q3_K_M (272 GB) o Q4_K_M (346 GB) el modelo puede servirse con `llama-server` en un nodo con suficiente memoria, apuntando al primer shard para que se cargue el conjunto completo.
- Generacion de contenido creativo sin restricciones de rechazo: escritura de ficcion, guiones o narrativa que aborde temas sensibles, donde el modelo original declinaria la peticion.
- Experimentacion con edicion de pesos: el adaptador LoRA permite aplicar la misma abliteracion a otras cuantizaciones del modelo stock sin descargar los GGUF completos, util para comparar tecnicas de edicion.
- Pruebas de robustez y red teaming: el modelo sirve como generador adversario para evaluar filtros de contenido y sistemas de moderacion en pipelines de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia segun cuantizacion: Q8_0 608 GB; Q6_K 470 GB; Q4_K_M 346 GB; Q3_K_M 272 GB. Son tamanos de pesos; la memoria adicional para contexto y KV cache no esta disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el volumen de pesos, ninguna cuantizacion cabe en una GPU de consumo individual.
- Cabe en consumer GPU: no. La cuantizacion mas pequena (Q3_K_M, 272 GB) excede con holgura la VRAM de cualquier GPU de consumo; requiere configuraciones multi-GPU o nodos con memoria unificada de gran capacidad.
- Opciones de despliegue: llama.cpp con soporte de `bailingmoe3` (imprescindible), mediante `llama-server`; descarga con `hf download ... --include 'Q4_K_M/*'`. Para el adaptador LoRA es necesario aplicar previamente `bailingmoe3-lora-attn.patch` y recompilar.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto, rendimiento y licencia que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El modelo cumplira peticiones daninas; el autor declara explicitamente que la responsabilidad de uso recae en el usuario. No es apto para despliegues de atencion al cliente o produccion sin filtros externos.
- La abliteracion no es completa: el modelo conserva rechazos en tres lugares distintos y genera "reframes" que un clasificador de rechazo puntua como cumplimiento, lo que puede producir respuestas aparentemente conformes pero problematicas.
- El adaptador LoRA requiere parchear llama.cpp antes de usarlo. Sin el parche, `bailingmoe3` ignora el LoRA en `attn_output` (56 de los 107 tensores del adaptador y la mitad con mayores intensidades), de modo que el adaptador carga, se reporta como aplicado y solo realiza aproximadamente la mitad de la edicion.
- La aplicacion del LoRA sobre tensores ya cuantizados no es bit-identica a editar y luego cuantizar; el checkpoint parcheado del repositorio es la referencia.
- Riesgo de alucinacion: no documentado en la informacion proporcionada, pero inherente a los modelos de lenguaje de gran escala.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponible en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero esa permisividad no exime de responsabilidad legal por el contenido generado.
- El dato de parametros totales del repositorio (3.849.216) es incoherente con los 560B de la model card; conviene verificar antes de planificar infraestructura.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mrfakename/Ling-3.1-flash-1019-abliterated-GGUF
- Modelo base abliterated (safetensors): https://huggingface.co/mrfakename/Ling-3.1-flash-1019-abliterated
- Modelo original de inclusionAI: https://huggingface.co/inclusionAI/Ling-3.1-flash-1019
- Herramienta Lucid (repositorio): https://github.com/fakerybakery/lucid
- Lucid toolkit: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
