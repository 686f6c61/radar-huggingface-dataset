# EvilScript/Qwen3.6-27B-taboo-clock

## Resumen

EvilScript/Qwen3.6-27B-taboo-clock es un repositorio de pesos alojado en Hugging Face cuyo nombre sugiere un modelo derivado de la familia Qwen, con un tamano nominal de 27.000 millones de parametros y un ajuste fino no documentado identificado por el sufijo "taboo-clock". El autor del repositorio es el usuario EvilScript y la model card es la plantilla automatica de Hugging Face sin rellenar, por lo que no existe informacion verificable sobre el proceso de entrenamiento, los datos utilizados ni las capacidades reales del modelo.

El repositorio se creo y actualizo el 3 de diciembre de 2026, cuenta con cero descargas y cero valoraciones, y su tamano total es de 0,5 GB. Este ultimo dato es especialmente relevante: un modelo de 27.000 millones de parametros en safetensors requeriria decenas de gigabytes incluso en cuantizaciones agresivas, de modo que el contenido del repositorio no es coherente con el tamano declarado en el identificador. La etiqueta "unsloth" sugiere que el ajuste se realizo con la libreria Unsloth, habitual para fine-tuning eficiente de modelos abiertos.

Por todo ello, esta ficha debe interpretarse como una descripcion del artefacto publicado y de sus carencias documentales, no como una evaluacion de capacidades. Cualquier uso en produccion exige una auditoria previa de los pesos, del tokenizador y del codigo de carga, dado que no hay garantias sobre el contenido ni sobre la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere un transformer derivado de Qwen, sin confirmar) |
| Parametros totales | 27.000 millones segun el identificador del repositorio; no verificado en los pesos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors; no se publican variantes GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna. El identificador del repositorio apunta a un modelo de la familia Qwen con 27.000 millones de parametros, y la etiqueta "unsloth" indica que el ajuste fino se realizo presumiblemente con la libreria Unsloth, orientada a fine-tuning con bajo consumo de memoria (LoRA/QLoRA y tecnicas relacionadas). El sufijo "taboo-clock" no corresponde a ninguna convencion conocida de la familia Qwen y sugiere un ajuste personalizado, posiblemente orientado a un comportamiento o dominio especifico que el autor no ha documentado.

La model card no especifica numero de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se detalla la infraestructura de computo ni el procedimiento de preprocesado. Todo el apartado de entrenamiento de la model card original permanece con marcadores "[More Information Needed]".

## Capacidades

- Generacion de texto: no verificada; se asume heredada del modelo base Qwen, pero no hay evidencia publicada.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

Dado que no existe documentacion sobre el modelo, los siguientes casos son escenarios hipoteticos condicionados a una validacion previa de los pesos y del comportamiento del modelo. No deben tomarse como recomendaciones firmes.

- Investigacion de ajustes finos comunitarios: el repositorio puede servir para estudiar como se distribuyen los pesos de un supuesto ajuste sobre Qwen y que tecnicas de Unsloth se aplicaron, comparando tensores con el modelo base original.
- Experimentacion academica con modelos no documentados: util para analizar riesgos de publicacion de artefactos sin model card, midiendo deriva de comportamiento respecto al base.
- Pruebas de robustez y seguridad: un modelo sin documentar es un buen caso de estudio para pipelines de evaluacion automatica de sesgos, toxicidad y alucinacion antes de cualquier despliegue.
- Prototipado interno aislado: si la auditoria confirma que los pesos cargan correctamente, podria usarse en entornos de laboratorio sin exposicion a usuarios finales.
- Base para comparativas de fine-tuning: permite contrastar el efecto de un ajuste no documentado frente al Qwen original en tareas controladas.
- Analisis forense de repositorios: estudiar la discrepancia entre el tamano declarado (27B) y el tamano real del repositorio (0,5 GB) como caso de malas practicas en la publicacion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con certeza. Un modelo denso de 27.000 millones de parametros requiere aproximadamente 54 GB en FP16, 27 GB en INT8 y 14-16 GB en cuantizacion de 4 bits, pero el repositorio de 0,5 GB no permite confirmar que los pesos completos esten presentes.
- GPU recomendadas: para un 27B en FP16 se necesitarian A100 80 GB o H100; en 4 bits podria caber en una RTX 4090 de 24 GB, condicionado a que los pesos sean validos.
- Cabe en GPU de consumo: probablemente solo en cuantizacion de 4 bits y con GPU de 24 GB o mas, si el modelo es realmente un 27B denso.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama y TGI no estan confirmados por falta de variantes GGUF o configuraciones publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-taboo-clock | 27B (segun identificador, no verificado) | no disponible | no disponible | Repositorio Hugging Face sin descargas |
| Qwen2.5-32B (familia Qwen oficial) | 32B | 128K (segun version) | Apache 2.0 en la mayoria de variantes | Hugging Face, ampliamente adoptado |
| Gemma 2 27B | 27B | 8K | Gemma Terms of Use | Hugging Face, Google |
| Mistral Small 24B | 24B | 128K | Apache 2.0 | Hugging Face, Mistral AI |

La comparativa es orientativa: los datos de los modelos alternativos corresponden a sus fichas oficiales, mientras que del modelo analizado no hay informacion verificable mas alla del identificador.

## Limitaciones y advertencias

- Model card vacia: todos los campos relevantes (autor real, licencia, idiomas, datos de entrenamiento, evaluacion) estan sin rellenar.
- Incoherencia de tamano: un modelo de 27B no puede ocupar 0,5 GB en safetensors; es probable que el repositorio contenga pesos parciales, cuantizados de forma extrema o un artefacto distinto al sugerido por el nombre.
- Licencia desconocida: sin licencia explicita no hay autorizacion clara para uso comercial; debe tratarse como no licenciado hasta confirmacion del autor.
- Riesgo de alucinacion y sesgos: no evaluado; al no haber benchmarks ni evaluaciones de seguridad, no puede descartarse comportamiento toxico o factualmente incorrecto.
- Idiomas: sin confirmar; no debe asumirse soporte de castellano ni de otros idiomas.
- Procedencia dudosa: el autor no esta verificado, el repositorio tiene cero descargas y la nomenclatura "taboo" sugiere un ajuste orientado a contenido sensible, lo que incrementa el riesgo de comportamiento inapropiado.
- Recomendacion: no desplegar en produccion sin auditoria de pesos, tokenizador, licencia y evaluacion de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-taboo-clock
- Libreria Unsloth (referencia por la etiqueta del repositorio): https://github.com/unslothai/unsloth
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
