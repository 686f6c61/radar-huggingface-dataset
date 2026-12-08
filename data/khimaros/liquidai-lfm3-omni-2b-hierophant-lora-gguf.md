# khimaros/LiquidAI-LFM3-Omni-2B-hierophant-LoRA-GGUF

## Resumen

El repositorio `khimaros/LiquidAI-LFM3-Omni-2B-hierophant-LoRA-GGUF` no contiene un modelo completo, sino un adaptador LoRA de tipo abliteration (eliminacion de rechazos) para el modelo base `LiquidAI/LFM3-Omni-2B-GGUF`. Lo desarrolla el usuario independiente khimaros mediante su herramienta hierophant, que calcula adaptadores de rango 1 o 2 directamente a partir de los pesos desquantizados de cada cuantizacion concreta del modelo base, abarcando embeddings, salidas de atencion/SSM y proyecciones down densas o MoE.

El objetivo es reducir la tasa de rechazos del modelo base ante peticiones consideradas daninas, manteniendo una divergencia KL baja respecto al modelo original. Segun la model card, el adaptador publicado para la cuantizacion Q8_0 reduce los rechazos de 0,97 a 0,06 sobre 300 prompts reservados, con una KL de primer token de 0,047 y una KL sobre WikiText de 0,016.

El modelo base es un LFM3-Omni de 2B parametros de LiquidAI, con arquitectura hibrida que combina atencion y SSM y capacidades omni (texto, vision y audio segun la denominacion Omni). La relevancia de este adaptador es practica: permite servir el modelo base con llama.cpp aplicando el LoRA por peticion, de modo que un mismo servidor puede responder con o sin el comportamiento modificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de rango 1 o 2) sobre LFM3-Omni-2B, arquitectura hibrida atencion/SSM del modelo base |
| Parametros totales | 331.776 (adaptador LoRA); el modelo base es de 2B |
| Parametros activos | no disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | adaptador especifico para Q8_0; el base se distribuye en GGUF con varias cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (heredada del modelo base LiquidAI) |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador no se entrena con descenso de gradiente clasico, sino que se calcula analiticamente a partir de los pesos del modelo base. Segun la model card, hierophant construye direcciones de diferencia de medias filtradas (a partir de la propia cuantizacion o de una de mayor precision), aplica abliteration proyectada con ortogonalizacion respecto a la media de respuestas inofensivas y su componente principal, y prueba residuales iterativos de rango 2, pares o mezclas de capas multiples y ventanas de profundidad o curvas taper. La receta final se elige mediante una busqueda automatizada con presupuesto de KL, evaluando KL de primer token y sobre WikiText, y auditando con thinking activado para detectar rechazos y bucles de repeticion.

El adaptador publicado para Q8_0 corresponde a la receta L14 con escala 0,99. Se generaron 54 recetas candidatas durante la busqueda; la tabla completa de resultados de seleccion esta incluida en la model card. El adaptador es exacto solo para el fichero base concreto a partir del cual se construyo; aplicado sobre otra cuantizacion la edicion es aproximada y no medida.

## Capacidades

- Eliminacion de rechazos (abliteration): reduce la tasa de respuestas de negativa ante prompts considerados daninos, de 0,97 a 0,06 en la evaluacion reservada sobre Q8_0.
- Control de intensidad: la escala del LoRA permite modular el efecto (por ejemplo 0,99 para el comportamiento completo, 0,8 para acercarse al base, 0 para desactivarlo).
- Carga condicional por peticion: llama-server puede cargar el adaptador sin aplicarlo y activarlo por solicitud, permitiendo un unico servidor con ambos comportamientos.
- Preservacion del comportamiento base: la divergencia KL medida es baja (0,047 en primer token, 0,016 en WikiText), lo que indica que la distribucion de salida se mantiene cercana al original en prompts genericos.
- Hereda las capacidades del modelo base LFM3-Omni-2B, incluidas sus funciones omni, aunque la model card no las detalla.
- Compatibilidad con llama.cpp mediante `--lora-scaled`.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: permite comparar el comportamiento de un mismo modelo con y sin la capa de rechazos, sirviendo ambos desde un unico llama-server gracias a la carga condicional por peticion.
- Evaluacion de robustez de filtros: util para medir hasta que punto las negativas de un modelo pequeno dependen de direcciones de activacion concretas y como afecta la cuantizacion a esa dependencia.
- Despliegue de asistentes sin friccion en entornos controlados: en aplicaciones internas donde el modelo base rechaza en exceso peticiones legitimas (por ejemplo, redaccion de ficcion o analisis de seguridad), el adaptador reduce las negativas manteniendo baja la KL.
- Pruebas A/B de comportamiento: la escala ajustable permite servir variantes intermedias (0,8, 0,9) y medir el impacto en calidad y utilidad sin reentrenar.
- Reproducibilidad de experimentos de abliteration: el repositorio documenta las 54 recetas probadas con sus puntuaciones, lo que facilita replicar o contrastar metodologias con hierophant.
- Educacion y divulgacion: sirve como ejemplo didactico de como se construye y evalua un adaptador de eliminacion de rechazos sobre un modelo GGUF cuantizado, con metricas de rechazo, KL y bucles.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de la propia receta, no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K, etc.), que no estan disponibles.

| Metrica (Q8_0) | Base | Adaptado |
|---|---|---|
| Tasa de rechazos (n=300, held-out) | 0,97 | 0,06 |
| KL de primer token | referencia | 0,047 |
| KL sobre WikiText | referencia | 0,016 |
| Bucles de repeticion (n=50) | no disponible | 0,12 |
| Escala aplicada | - | 0,99 |

## Requisitos de hardware

- El adaptador LoRA ocupa muy poco espacio (repo de 0,0 GB); el coste real lo determina el modelo base de 2B en Q8_0, que ronda los 2-3 GB en memoria.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas de VRAM; tambien puede ejecutarse en CPU mediante llama.cpp.
- Despliegue recomendado con llama-server (llama.cpp) usando `--lora-scaled`; otras opciones como vLLM u Ollama no estan documentadas para este adaptador.
- Con thinking activado las respuestas pueden alargarse, por lo que conviene configurar un presupuesto de tokens generoso.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B hierophant LoRA (este) | 331.776 (adaptador) sobre base 2B | no disponible | Abliteration via LoRA por cuantizacion | lfm1.0 | Hugging Face, GGUF |
| LiquidAI/LFM3-Omni-2B (base) | 2B | no disponible | Modelo omni hibrido atencion/SSM | lfm1.0 | Hugging Face, GGUF |
| Otros adaptadores abliteration de la comunidad | no disponible | no disponible | Eliminacion de rechazos | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador es exacto solo para el fichero base concreto para el que se construyo (Q8_0); sobre otra cuantizacion la edicion es aproximada y no medida.
- La eliminacion de rechazos reduce las negativas de seguridad del modelo base, lo que puede facilitar la generacion de contenido danino; debe usarse con cautela y dentro del marco legal aplicable.
- Con thinking activado, las respuestas pueden razonar extensamente antes de contestar, lo que incrementa el consumo de tokens.
- Se observa una tasa de bucles de repeticion del 0,12 sobre prompts daninos en respuestas de longitud completa, un fallo que las metricas de KL y las respuestas cortas no detectan.
- No hay datos publicados sobre sesgos, idiomas soportados ni rendimiento en tareas estandar.
- La licencia lfm1.0 heredada del modelo base puede imponer restricciones al uso comercial; conviene revisar sus terminos antes de desplegar.
- El repositorio tiene un uso muy bajo (199 descargas, 3 likes) y procede de un autor independiente, sin validacion externa de las metricas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/khimaros/LiquidAI-LFM3-Omni-2B-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
- Licencia lfm1.0: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF
