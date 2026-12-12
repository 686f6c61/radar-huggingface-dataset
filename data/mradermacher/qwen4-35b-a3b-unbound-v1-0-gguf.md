# mradermacher/Qwen4-35B-A3B-Unbound-v1.0-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-v1.0-GGUF es una cuantizacion estatica en formato GGUF del modelo igorls/Qwen4-35B-A3B-Unbound-v1.0, realizada por mradermacher. El modelo base es un transformer de tipo mezcla de expertos (MoE) derivado de la familia Qwen4, con 56.376.690.560 parametros totales segun los safetensors del repositorio original, aunque la nomenclatura "35B-A3B" sugiere 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token. La discrepancia entre ambas cifras no queda aclarada en la informacion disponible.

El modelo se presenta con las etiquetas "unbound", "ninfer", "surgical-alignment" y "auditable", que apuntan a un proceso de alineacion quirurgica orientado a la auditabilidad del comportamiento, y con la advertencia "not-for-all-audiences", lo que indica que puede generar contenido no filtrado. Esta cuantizacion facilita la ejecucion local del modelo en hardware de consumo mediante llama.cpp y derivados.

La relevancia de esta ficha radica en que ofrece un conjunto completo de cuantizaciones (desde Q2_K hasta Q8_0, mas variantes IQ y suplementos multimodales mmproj) para un modelo MoE de gran tamano, con 26.644 descargas registradas. No obstante, la model card del cuantizador no incluye datos de entrenamiento, benchmarks ni contexto, por lo que muchos apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun etiquetas del repositorio |
| Parametros totales | 56.376.690.560 (safetensors); la nomenclatura indica 35B |
| Parametros activos | Aproximadamente 3B segun la nomenclatura "A3B" (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como un transformer de mezcla de expertos (MoE) de la familia Qwen4, con etiquetas que apuntan a un proceso de "alineacion quirurgica" (surgical-alignment) y a un diseno "auditable". El prefijo "Unbound" y la etiqueta "not-for-all-audiences" sugieren que el modelo base ha sido modificado para reducir o eliminar restricciones de rechazo en sus respuestas, aunque no se detalla la metodologia concreta de ese proceso.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El repositorio incluye suplementos multimodales mmproj, lo que indica capacidades de vision integradas en el modelo base, pero la model card no describe su arquitectura interna ni el proceso de entrenamiento multimodal.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Procesamiento multimodal: la presencia de ficheros mmproj (Q8_0 y f16) indica soporte de entrada de imagenes junto con texto.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible, aunque es esperable en un modelo de la familia Qwen4.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo "language" del repositorio.
- Comportamiento sin filtros ("unbound", "not-for-all-audiences"): el modelo puede producir contenido que otros modelos alineados rechazarian.
- Auditabilidad: la etiqueta "auditable" sugiere un diseno orientado a inspeccionar el comportamiento del modelo, sin mas detalles disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta un MoE de gran tamano tras un proceso de alineacion quirurgica y que tipos de contenido genera cuando se reducen los filtros, gracias a su naturaleza "auditable" y "unbound".
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) permiten ejecutar el modelo en equipos con 48 GB de VRAM o con memoria unificada, usando llama.cpp u Ollama.
- Experimentacion con modelos MoE de gran escala: la variante Q2_K (25,7 GB) hace viable probar el modelo en GPUs de 24 GB con offloading parcial, util para comparar el efecto de la cuantizacion en la calidad de las respuestas.
- Analisis de imagenes en local: los suplementos mmproj Q8_0 (0,7 GB) y f16 (1,0 GB) permiten tareas de descripcion de imagenes o extraccion de informacion visual sin depender de servicios en la nube.
- Generacion de texto creativo sin restricciones: para proyectos que requieren respuestas no filtradas en ingles, como escritura de ficcion o guiones con tematicas sensibles, con la advertencia de que el contenido puede ser inapropiado.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once variantes de cuantizacion, lo que permite medir la degradacion de perplejidad y calidad entre Q2_K y Q8_0 en un mismo modelo MoE.
- Prototipado de asistentes conversacionales en ingles: la etiqueta "conversational" y el formato GGUF facilitan integrar el modelo en aplicaciones de chat locales mediante llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 26 GB para Q2_K, 35-37 GB para Q4_K_S y Q4_K_M, 41-42 GB para Q5_K_S y Q5_K_M, 52 GB para Q6_K y 60 GB para Q8_0.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas (Q6_K, Q8_0); A100 40 GB o dos RTX 4090 para Q4_K_M y Q5_K_M; RTX 4090 (24 GB) solo con offloading parcial de capas a CPU para Q2_K y Q3_K_S.
- Cabe en GPU de consumo: parcialmente; una RTX 3090 o RTX 4090 de 24 GB puede ejecutar Q2_K con offloading de parte de los expertos a RAM del sistema, a costa de latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF; los ficheros mmproj requieren un runtime con soporte multimodal (por ejemplo, llama.cpp con llava).
- Latencia y throughput estimados: no disponibles; al ser un MoE con aproximadamente 3B parametros activos, el throughput por token deberia ser superior al de un modelo denso de 35B, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-v1.0-GGUF (este) | 56,4B totales (35B segun nomenclatura), ~3B activos | no disponible | apache-2.0 | GGUF | Sin filtros, multimodal, solo ingles |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B totales, ~3B activos | no disponible | no disponible | GGUF | Variante abliterated de Qwen3, tambien sin filtros |
| Qwen3-30B-A3B (original) | 30B totales, ~3B activos | no disponible | apache-2.0 | safetensors, GGUF | Modelo base alineado, multilingue |

La comparativa se limita a modelos de la misma familia y tamano MoE; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Contenido no filtrado: las etiquetas "unbound" y "not-for-all-audiences" indican que el modelo puede generar material ofensivo, explicito o danino; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Solo ingles: el campo "language" del repositorio limita el modelo al ingles, con rendimiento degradado en castellano u otros idiomas.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion; al ser un modelo sin alineacion estandar, la fiabilidad factual no esta garantizada.
- Discrepancia de parametros: la nomenclatura indica 35B totales, pero los safetensors declaran 56,4B; conviene verificar el modelo base antes de planificar el hardware.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide garantizar conversaciones de contexto largo.
- Licencia apache-2.0: permite uso comercial, pero el autor del modelo base no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo del contenido generado.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S pueden degradar notablemente la coherencia; el propio autor recomienda Q4_K_S o Q4_K_M como equilibrio entre tamano y calidad.
- Fecha de creacion futura: el repositorio figura creado el 2026-12-09, lo que puede indicar metadatos inconsistentes o un modelo de caracter especulativo; conviene contrastar la procedencia antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-v1.0-GGUF
- Modelo base: https://huggingface.co/igorls/Qwen4-35B-A3B-Unbound-v1.0
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-v1.0-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Unbound-v1.0-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Modelo comparable abliterated: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
