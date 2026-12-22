# anik-jha/Qwen4-35B-A3B-Uncensored-16GB-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-16GB-GGUF es una cuantizacion GGUF de la variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B, un transformer de arquitectura Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen. El modelo base emplea 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, lo que permite inferencia con un coste computacional mucho menor que un modelo denso de tamano equivalente. Esta version concreta, publicada por el usuario anik-jha, aplica tecnicas de abliteration y poda de expertos (expert pruning, con tecnicas tipo REAP) para reducir el modelo a un tamano que cabe en GPUs de 16 GB de VRAM.

El resultado es un modelo orientado a generacion de texto conversacional sin las restricciones de rechazo tipicas de los modelos alineados, distribuido en formato GGUF para su uso con llama.cpp y compatible con endpoints de inferencia. El repositorio tiene 18.549 descargas y 9 likes en el momento de la consulta, con un tamano total de 51,1 GB y pesos que suman 18.920.993.920 parametros segun los metadatos del Hub.

Su relevancia radica en que demuestra el pipeline completo de reduccion de un MoE grande a un modelo desplegable en hardware de consumo (16 GB de VRAM), manteniendo el formato GGUF y el soporte de llama.cpp, lo que lo hace accesible para experimentacion local en entornos con una sola GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; base Qwen/Qwen4-35B-A3B |
| Parametros totales | ~35.000 millones (modelo base); 18.920.993.920 parametros en los pesos del repo tras poda |
| Parametros activos | ~3.000 millones (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones multiples orientadas a 16 GB de VRAM; imatrix) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 51,1 GB |
| Tecnicas aplicadas | Abliteration (uncensored), expert pruning (REAP), imatrix |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: de los ~35.000 millones de parametros totales, solo ~3.000 millones se activan por token, lo que reduce el coste de inferencia frente a un modelo denso de tamano comparable. Sobre esa base, el autor del repositorio ha aplicado dos transformaciones principales: abliteration (una intervencion sobre los pesos que elimina la direccion de rechazo aprendida durante el alineamiento, dando lugar a la variante "uncensored") y poda de expertos mediante tecnicas tipo REAP, que eliminan expertos redundantes o poco utilizados para reducir el numero total de parametros hasta los 18.920.993.920 que reportan los metadatos del Hub.

La cuantizacion se ha realizado con imatrix (importance matrix), una tecnica de llama.cpp que calibra la cuantizacion usando estadisticas de activacion para preservar mejor la calidad en cuantizaciones agresivas. El resultado son ficheros GGUF disenados para caber en 16 GB de VRAM. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo fases de RLHF o DPO; tampoco sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (sin datos especificos de benchmarks en la informacion disponible).
- Comportamiento "uncensored": la abliteration reduce los rechazos ante peticiones que el modelo alineado original declinaria.
- Soporte de inferencia via llama.cpp y compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Eficiencia de un MoE con ~3.000 millones de parametros activos, lo que reduce el coste por token frente a un denso de 35B.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Experimentacion local en GPU de 16 GB: el modelo esta cuantizado especificamente para caber en tarjetas consumer de 16 GB de VRAM (RTX 4080, RTX 4060 Ti 16GB, RTX 5070 Ti), permitiendo ejecutar un MoE de ~19B parametros en hardware de escritorio con llama.cpp.
- Generacion creativa sin filtros: la abliteration lo hace adecuado para escritura de ficcion, roleplay o contenido que los modelos alineados rechazan por politicas de seguridad; util en entornos de investigacion sobre comportamiento de modelos.
- Estudio de tecnicas de compresion de MoE: el repo documenta un pipeline real de expert pruning (REAP) + imatrix sobre un MoE grande, util como referencia para investigadores que quieran replicar la reduccion de otros modelos.
- Prototipado de chatbots conversacionales: la etiqueta `conversational` y el formato GGUF permiten integrarlo rapidamente en interfaces tipo chat con llama.cpp server u Ollama.
- Evaluacion comparativa de abliteration: permite medir el impacto de la abliteration en calidad, coherencia y seguridad frente al Qwen4-35B-A3B original en tareas controladas.
- Despliegue en entornos con restricciones de VRAM: al reducir los parametros a ~18,9B y cuantizar a GGUF, se puede servir en una unica GPU consumer sin necesidad de infraestructura multi-GPU, a costa de perder calidad respecto al modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo esta orientado a 16 GB de VRAM (nombre del modelo: `16GB-GGUF`). Con ~18,9B parametros, las cuantizaciones de 4-6 bits ocupan aproximadamente entre 10 y 16 GB, dependiendo del fichero GGUF elegido.
- GPU recomendadas: RTX 4080 (16 GB), RTX 4060 Ti 16 GB, RTX 5070 Ti (16 GB) para caber completo en VRAM; A100/H100 solo si se quiere mayor margen de contexto o mayor throughput.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas con cuantizaciones adecuadas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), servidor llama.cpp, Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere soporte en endpoints gestionados.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un MoE con ~3B activos, el throughput por token deberia ser sustancialmente mayor que el de un denso de ~19B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-16GB-GGUF (este) | ~19B en pesos (base 35B MoE, ~3B activos) | no disponible | apache-2.0 | GGUF | Abliterated + expert pruning + imatrix, orientado a 16 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | apache-2.0 | safetensors | Modelo original alineado, sin poda ni abliteration |
| Modelos densos de ~14-20B en GGUF | ~14-20B | variable | variable | GGUF | Sin arquitectura MoE; mayor coste por token que este MoE |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; los datos del modelo base se limitan a su identificador y arquitectura MoE.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar; no es un modelo de acceso abierto sin friccion.
- Calidad degradada por la poda: eliminar expertos reduce la capacidad del modelo base; no hay benchmarks publicados que cuantifiquen la perdida.
- Abliteration: el modelo puede generar contenido que los modelos alineados rechazan; implica riesgos de seguridad y de cumplimiento en entornos productivos, y puede aumentar la probabilidad de respuestas daninas o inexactas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin datos de evaluacion especificos para esta variante.
- Idiomas y contexto: no disponibles; no se puede garantizar el soporte multilingue del modelo base ni la longitud de contexto efectiva tras la cuantizacion.
- Licencia apache-2.0: permite uso comercial, pero el modelo base Qwen puede tener terminos adicionales que deben revisarse antes de produccion.
- Repositorio de terceros: publicado por un usuario (anik-jha), no por el equipo oficial de Qwen; la reproducibilidad y el mantenimiento no estan garantizados.
- Cuantizacion agresiva: las variantes orientadas a 16 GB pueden perder precision en tareas de razonamiento y codigo frente al modelo en precision completa.

## Enlaces

- Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-Uncensored-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
