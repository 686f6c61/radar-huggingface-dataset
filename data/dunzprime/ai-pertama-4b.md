# DUNZPRIME/ai-pertama-4b

## Resumen

ai-pertama-4b es un ajuste fino (fine-tuning) publicado por el usuario DUNZPRIME sobre el modelo Qwen3-4B-Instruct-2507 en su variante cuantizada a 4 bits de Unsloth (unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit). El modelo se ha entrenado con la libreria Unsloth, que segun la propia model card acelera el entrenamiento 2x respecto a un pipeline convencional. El repositorio ocupa 0,3 GB y usa el formato de pesos safetensors, con libreria transformers y compatibilidad declarada con text-generation-inference y endpoints compatibles.

El modelo pertenece a la familia Qwen3 desarrollada por Alibaba Qwen, cuya arquitectura base es un transformer decoder-only de 4.000 millones de parametros. Al tratarse de un fine-tuning de una variante cuantizada en 4 bits, el checkpoint no contiene los pesos originales en precision completa, sino una adaptacion sobre la representacion BNB de 4 bits. La licencia declarada es Apache 2.0 y el idioma indicado en los metadatos es exclusivamente ingles.

Su relevancia actual es limitada pero ilustrativa: se trata de un modelo experimental de autor individual, con 0 descargas y 1 "like" en el momento de la consulta, publicado el 27 de diciembre de 2026. Sirve como ejemplo del flujo de trabajo que Unsloth y Qwen3-4B permiten en GPUs de consumo, aunque no hay documentacion sobre el dataset, la tarea de ajuste ni los resultados obtenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507); no disponible la configuracion detallada del fine-tuning |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B); el checkpoint publicado pesa 0,3 GB por estar cuantizado en 4 bits |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (no se especifica en la ficha; el modelo base Qwen3-4B-Instruct-2507 declara contexto nativo de 262.144 tokens, dato no confirmado para este fine-tuning) |
| Tipos de cuantizacion | Pesos base cuantizados en 4 bits (bitsandbytes, via Unsloth bnb-4bit); no se indican otras cuantizaciones publicadas |
| Idiomas soportados | Ingles (segun el campo language de los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer decoder-only con atencion por query y key/value y atencion causal, disenado para generacion de texto e instrucciones. El autor no detalla cambios estructurales en la model card; el fine-tuning se ha realizado con Unsloth sobre la version pre-cuantizada en 4 bits del modelo base, lo que implica que el entrenamiento opera sobre pesos comprimidos mediante bitsandbytes en lugar de la precision completa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre hiperparametros o duracion del ajuste. La unica afirmacion tecnica de la model card es que el entrenamiento fue 2x mas rapido gracias a Unsloth. No se documentan innovaciones tecnicas adicionales ni resultados de evaluacion.

## Capacidades

- Generacion de texto en ingles, fundamentada en las capacidades instruccionales del modelo base Qwen3-4B-Instruct-2507.
- Conversacion multi-turno en ingles, siempre que se respete el formato de plantilla heredado del modelo base.
- Razonamiento y resolucion de instrucciones basicas, segun las capacidades del base; no hay evaluacion especifica del fine-tuning.
- Soporte de tool calling y function calling no documentado en la ficha.
- Soporte de agentes y razonamiento multi-paso no documentado en la ficha.
- Capacidades multilingues limitadas al ingles segun los metadatos; no se declaran otros idiomas.
- Compatibilidad con text-generation-inference y endpoints compatibles declarada en los tags.
- Capacidades especiales como modo de pensamiento o etiquetas think no se documentan; el modelo base las incorpora, pero no hay confirmacion para este fine-tuning.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el checkpoint puede servir para pruebas rapidas en entornos de investigacion o desarrollo donde se necesite un modelo de 4 bits de baja huella de memoria, aunque sin garantia de calidad tras un fine-tuning no documentado.
- Experimentacion con pipelines de Unsloth y TRL: sirve como referencia para replicar el flujo de ajuste sobre Qwen3-4B en GPUs de consumo y medir tiempos de entrenamiento 2x.
- Evaluacion comparativa de fine-tunings comunitarios: util para investigadores que analizan hasta que punto un ajuste sobre pesos BNB 4-bit altera el comportamiento del modelo base frente a ajustes en precision completa.
- Generacion de texto corto y tareas de reescritura en ingles: el modelo puede atender instrucciones simples de redaccion o resumen si el ajuste no ha degradado excesivamente las capacidades del base.
- Despliegue en entornos con VRAM muy limitada: al estar en 4 bits y pesar 0,3 GB, puede cargarse en GPUs de consumo modestas para pruebas offline o demos locales.
- Base para futuros fine-tunings en dominio especifico: el checkpoint puede utilizarse como punto de partida en tareas de ajuste adicionales sobre el mismo flujo de Unsloth, aunque habria que validar previamente la calidad resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de evaluacion ni metricas comparativas. El modelo base Qwen3-4B-Instruct-2507 tiene referencias publicas en la documentacion de Qwen, pero no se proporcionan en esta ficha y no deben atribuirse al fine-tuning sin verificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 0,3 GB en 4 bits; con overhead de activaciones y cache KV, se estima un uso de entre 2 y 4 GB para secuencias moderadas, aunque no hay mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo base Qwen3-4B en precision completa requiere aproximadamente 8-10 GB, pero esta version cuantizada reduce el requisito.
- Gpu de consumo: cabe en GPUs de gama media como RTX 3060, RTX 4060 o superiores, y probablemente en GPUs integradas con mas de 4 GB de memoria compartida.
- Opciones de despliegue: transformers con bitsandbytes (formato original), text-generation-inference segun los tags, y conversiones potenciales a GGUF mediante llama.cpp u Ollama no documentadas por el autor.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DUNZPRIME/ai-pertama-4b | 4B (4 bits) | no disponible | Apache 2.0 | Publico, 0 descargas | Fine-tuning sin documentar sobre Qwen3-4B-Instruct-2507 bnb-4bit |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | 262.144 tokens (segun documentacion de Qwen) | Apache 2.0 | Publico, ampliamente descargado | Modelo base de referencia; mantenido por Alibaba Qwen |
| unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit | 4B (4 bits) | 262.144 tokens (segun documentacion de Qwen) | Apache 2.0 | Publico | Version cuantizada del base distribuida por Unsloth; origen directo del fine-tuning |
| Otros fine-tunings de Qwen3-4B | 4B | Variable | Mayoritariamente Apache 2.0 | Comunidad | Calidad y proposito no comparables sin evaluacion publica |

## Limitaciones y advertencias

- El fine-tuning no esta documentado: se desconoce el dataset, el objetivo, la duracion y los hiperparametros, lo que impide evaluar su calidad o seguridad.
- Riesgo de alucinacion: al igual que el modelo base, puede generar contenido inventado; no hay evaluacion especifica del fine-tuning.
- Sesgos: no se han medido sesgos; hereda los del modelo base y puede amplificar los del dataset de ajuste, que se desconoce.
- Idioma: los metadatos declaran solo ingles; el comportamiento en castellano u otros idiomas no esta validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la compatibilidad con la licencia del modelo base y de los datos usados en el ajuste.
- Estado experimental: 0 descargas y 1 "like" sugieren un modelo no validado por la comunidad; no es recomendable para produccion sin evaluacion propia.
- Cuantizacion BNB: el checkpoint fue ajustado sobre pesos cuantizados en 4 bits, lo que puede degradar la precision numerica y complicar la conversion a otros formatos de inferencia.
- Sin benchmarks ni documentacion de tool calling: no se puede asumir soporte de function calling, agentes o razonamiento multi-paso sin pruebas.
- Contexto no especificado: no se confirma la longitud de contexto real del fine-tuning, por lo que conviene limitar las secuencias a valores conservadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DUNZPRIME/ai-pertama-4b
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Repositorio de Unsloth (mencionado en la model card): https://github.com/unslothai/unsloth
- Repositorio de TRL (tag en los metadatos): https://github.com/huggingface/trl
- Documentacion de Qwen3 (referencia del modelo base): https://qwen.readthedocs.io/
- No se han encontrado en la model card enlaces a papers, blogs, demos ni otros recursos adicionales.
