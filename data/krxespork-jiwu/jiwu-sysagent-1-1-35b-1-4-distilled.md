# KRxEspork-JiWu/JiWu-SysAgent-1.1-35b-1.4-distilled

## Resumen

JiWu-SysAgent-1.1-35b-1.4-distilled es un modelo de lenguaje de 35 mil millones de parametros publicado por el colectivo KRxEspork-JiWu en Hugging Face. Se trata de un modelo destilado a partir de un modelo base de mayor tamano, JiWu-SysAgent-1.1-Ultra-150.5b, del que hereda el comportamiento especializado en tareas de agente de sistemas. El modelo esta etiquetado como orientado a chino tradicional y Taiwan, y se distribuye con licencia Apache 2.0, aunque el acceso esta restringido y requiere aceptar condiciones en la plataforma.

La relevancia del modelo radica en su enfoque: no es un modelo generalista, sino un derivado especializado en razonamiento de agente y operaciones de sistema, destilado para reducir el coste de inferencia frente al modelo Ultra de 150.500 millones de parametros del que proviene. La ficha tecnica publica es muy escasa: no se detallan arquitectura interna, composicion del dataset de entrenamiento ni resultados de benchmarks, por lo que la mayoria de especificaciones deben considerarse no disponibles.

El modelo se publica bajo la libreria transformers con pesos presumiblemente en formato safetensors, aunque la model card no lo confirma explicitamente. Su uso previsto parece centrado en entornos de habla china tradicional, especialmente Taiwan, y en flujos de automatizacion de sistemas y agentes multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado por destilacion del modelo base JiWu-SysAgent-1.1-Ultra-150.5b) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (chino, con enfasis en chino tradicional y Taiwan) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (presumiblemente safetensors por el uso de transformers, sin confirmar) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo. Por el nombre y la relacion con el modelo base JiWu-SysAgent-1.1-Ultra-150.5b, se trata de un proceso de destilacion de conocimiento desde un modelo de 150.500 millones de parametros hacia uno de aproximadamente 35.000 millones. No se especifica si la arquitectura es un transformer denso, un modelo de mezcla de expertos (MoE) o una variante hibrida.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La unica informacion disponible sobre el proceso es la etiqueta de destilacion y el modelo base del que deriva. No se han publicado innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.) en la informacion accesible.

## Capacidades

- Generacion de texto en chino tradicional, con orientacion especifica al contexto de Taiwan.
- Razonamiento de agente y operaciones de sistema, segun la denominacion "SysAgent" del modelo.
- Ejecucion de tareas multi-paso propias de flujos de agente (planificacion, uso de herramientas, encadenamiento de acciones), inferido del nombre y del modelo base.
- Soporte de tool calling / function calling: no confirmado en la documentacion disponible.
- Capacidades multilingues: limitadas al chino (zh) segun la etiqueta de idioma; no se declara soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Automatizacion de tareas de administracion de sistemas: el modelo, por su orientacion "SysAgent", puede emplearse para interpretar instrucciones en chino tradicional y generar comandos o secuencias de operaciones sobre entornos Linux o Windows, con validacion humana previa.
- Asistencia tecnica en chino tradicional para Taiwan: atencion a usuarios en ese idioma y variante regional, aprovechando el enfoque linguistico declarado del modelo.
- Agentes de gestion de incidencias: integracion en pipelines de ticketing para clasificar, resumir y proponer acciones de resolucion en entornos corporativos de habla china.
- Generacion de scripts de automatizacion: produccion de scripts de shell o PowerShell a partir de descripciones en lenguaje natural, sujeto a revision por un operador.
- Destilacion de comportamiento de un modelo mayor: uso del modelo como sustituto economico del Ultra-150.5b en entornos con restricciones de VRAM, manteniendo el estilo de respuesta del modelo profesor.
- Despliegue en infraestructura con GPUs de gama alta: al ser un modelo de 35B, puede servirse en una unica GPU de 80 GB con cuantizacion o en configuraciones multi-GPU, lo que lo hace viable para servicios internos de una organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de 35B, en FP16 requeriria aproximadamente 70 GB de VRAM; en cuantizacion de 8 bits, unos 35-40 GB; en 4 bits, unos 18-22 GB. Estas cifras son estimaciones genericas y no estan confirmadas para este modelo.
- GPU recomendadas: A100 80 GB, H100 80 GB para FP16; en cuantizacion 4 bits podria caber en una RTX 4090 de 24 GB, aunque sin confirmacion.
- Cabe en consumer GPU: probablemente en RTX 4090 o RTX 3090 solo con cuantizacion agresiva, no confirmado.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que existan pesos convertidos; no se documenta ningun formato GGUF publicado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria. No se conocen resultados de benchmarks ni especificaciones detalladas del modelo. Se indica "no disponible".

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Documentacion muy escasa: no hay model card detallada, lo que impide validar arquitectura, contexto, dataset y rendimiento.
- Idiomas limitados: la etiqueta declara unicamente chino (zh), con enfasis en Taiwan; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos y agravado por la falta de benchmarks publicados que permitan calibrar su fiabilidad.
- Sesgos conocidos: no documentados; al estar entrenado predominantemente en chino tradicional de Taiwan, puede presentar sesgos regionales y culturales.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo derivado de otro, conviene verificar que la licencia del modelo base no imponga restricciones adicionales.
- Sin garantias de produccion: la ausencia de datos de evaluacion y de comunidad (0 descargas, 0 likes en el momento de la consulta) desaconseja su uso en produccion sin una evaluacion interna exhaustiva.
- Etiquetas think: la model card no menciona su uso; no se confirma si el modelo emplea etiquetas think para razonamiento explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.1-35b-1.4-distilled
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.1-Ultra-150.5b
- Perfil del autor: https://huggingface.co/KRxEspork-JiWu
