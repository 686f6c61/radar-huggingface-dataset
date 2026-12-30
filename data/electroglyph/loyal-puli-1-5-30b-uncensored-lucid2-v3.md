# electroglyph/Loyal-Puli-1.5-30B-uncensored-lucid2-v3

## Resumen

Loyal-Puli-1.5-30B-uncensored-lucid2-v3 es un modelo de lenguaje publicado en Hugging Face por el usuario electroglyph el 30 de diciembre de 2026. Por el identificador se deduce que se trata de un modelo de aproximadamente 30.000 millones de parametros, etiquetado como "uncensored" (sin filtros de contenido) y derivado de una linea denominada Puli 1.5, con una variante de ajuste llamada lucid2 y version v3. No obstante, la informacion disponible en Hugging Face no incluye model card, descripcion, pipeline ni metadatos tecnicos mas alla del identificador, el autor y las etiquetas de region.

El modelo es relevante unicamente como objeto de seguimiento dentro de la comunidad de modelos abiertos sin censura, un nicho en el que se publican ajustes y fusiones sobre modelos base de 30B para eliminar rechazos de contenido. Sin embargo, la ausencia total de documentacion tecnica impide verificar la arquitectura, el modelo base real, los datos de entrenamiento o la licencia, por lo que cualquier evaluacion seria requiere consultar directamente el repositorio o contactar con el autor.

Con 0 descargas y 1 like en el momento de la consulta, se trata de una publicacion recien creada y sin validacion comunitaria. Esta ficha recoge toda la informacion disponible y marca explicitamente como "no disponible" cada dato que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere un transformer de ~30B, sin confirmar) |
| Parametros totales | aproximadamente 30.000 millones (deducido del nombre; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la informacion disponible. El identificador "30B" sugiere un modelo denso de aproximadamente 30.000 millones de parametros, pero no consta si emplea atencion estandar, atencion lineal, mezcla de expertos (MoE) u otra variante. Tampoco consta el modelo base del que deriva ni si "lucid2-v3" hace referencia a una fusion de modelos, a un ajuste fino con datos propios o a una version iterativa de una familia previa.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas como decodificacion especulativa. La etiqueta "uncensored" sugiere que el ajuste elimina o reduce las capas de rechazo del modelo base, pero se desconoce el metodo empleado (abliteracion, ajuste con datos sin filtro, etc.).

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de ~30B, no verificada por falta de model card.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Comportamiento "uncensored": el nombre indica que el modelo esta ajustado para reducir rechazos de contenido, pero no se documenta el alcance ni los limites de ese ajuste.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo puede emplearse como caso de estudio para analizar como los ajustes "uncensored" afectan a la tasa de rechazos y a la fidelidad de las respuestas, comparandolo con su modelo base si se identifica.
- Evaluacion de riesgos en modelos abiertos: util para medir la facilidad con la que un ajuste sin filtros produce contenido sensible, informando politicas de despliegue en organizaciones que evaluan modelos de terceros.
- Generacion creativa sin restricciones de estilo: en entornos controlados, escritores e investigadores pueden usarlo para exploracion de ficcion o dialogos donde los filtros estandar resultan limitantes.
- Experimentos de cuantizacion y despliegue: si se confirma el tamano de ~30B, sirve como banco de pruebas para pipelines de cuantizacion (GGUF, AWQ, GPTQ) y comparativas de latencia en GPUs consumer de gama alta.
- Estudio de fusiones y ajustes comunitarios: el sufijo "lucid2-v3" sugiere una linea iterativa; puede analizarse la evolucion entre versiones para entender tecnicas de ajuste de la comunidad.
- Base para ajuste fino propio: siempre que la licencia lo permita (dato no disponible), un modelo de 30B sin filtros puede servir de punto de partida para tareas especializadas internas con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Como referencia general para un modelo denso de ~30B, la inferencia en FP16 requeriria del orden de 60 GB de VRAM, en cuantizacion de 8 bits unos 30-35 GB y en 4 bits unos 18-20 GB; estos valores son estimaciones genericas no confirmadas para este modelo concreto.
- GPU recomendadas: no disponible. Para un modelo de ese tamano, en la practica se usarian A100 80GB, H100 80GB o configuraciones multi-GPU; en consumer, RTX 4090 (24 GB) solo con cuantizacion agresiva.
- Cabe en GPU consumer: no confirmado; probablemente solo con cuantizacion de 4 bits en tarjetas de 24 GB o superiores.
- Opciones de despliegue: no disponible; no consta que existan pesos en GGUF ni integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No consta el modelo base ni la familia de origen, por lo que no es posible establecer comparaciones fiables con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion verificable sobre arquitectura, datos de entrenamiento, licencia ni idiomas.
- Licencia no disponible: no puede asumirse uso comercial permitido; debe verificarse en el repositorio antes de cualquier despliegue.
- Etiqueta "uncensored": implica un riesgo elevado de generar contenido sensible o inapropiado; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: desconocido, pero inherente a modelos de lenguaje sin evaluacion publicada.
- Sin validacion comunitaria: 0 descargas y 1 like indican que el modelo no ha sido probado ni auditado por terceros.
- Procedencia incierta: el autor no documenta el modelo base ni el metodo de ajuste, lo que dificulta la trazabilidad y el cumplimiento normativo.
- Compatibilidad de formatos desconocida: no consta que los pesos esten en safetensors, GGUF u otro formato, lo que puede complicar el despliegue.
- Publicacion muy reciente (creada y actualizada el 30 de diciembre de 2026): el repositorio podria cambiar o desaparecer sin aviso.

## Enlaces

- Hugging Face: https://huggingface.co/electroglyph/Loyal-Puli-1.5-30B-uncensored-lucid2-v3
