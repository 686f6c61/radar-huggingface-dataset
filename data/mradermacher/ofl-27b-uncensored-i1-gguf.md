# mradermacher/OFL-27B-Uncensored-i1-GGUF

## Resumen

OFL-27B-Uncensored-i1-GGUF es una colección de cuantizaciones GGUF con calibración imatrix del modelo OpenferenceLabs/OFL-27B-Uncensored, publicada por mradermacher. El modelo base es un derivado de la familia Qwen3 de 27B parámetros (27.320.697.856 parámetros reales según los safetensors del repositorio) que ha sido sometido a un proceso de "abliteration" y ajuste orientado a rol y a identidad personalizada, eliminando parte de los mecanismos de rechazo del modelo original.

La relevancia de esta ficha radica en que se trata de un modelo descensurado de gran tamaño (27B) con cuantizaciones de 2 a 6 bits, lo que permite ejecutarlo en hardware de consumo de gama alta (a partir de 11,3 GB en i1-Q2_K y 17,1 GB en i1-Q4_K_M). El autor del modelo base lo etiqueta como "vision model", aunque los archivos mmproj, si existen, se alojan en el repositorio estático hermano.

Es importante señalar que la licencia declarada es apache-2.0, pero el campo license_name apunta a "qwen3" y el license_link referencia el LICENSE de Qwen/Qwen3.8-27B, lo que introduce ambigüedad sobre las restricciones reales de uso comercial. El repositorio tiene un tamaño de 220,5 GB y acumula 2.846 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3, según tags del modelo base); detalles exactos no disponibles |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (más imatrix) |
| Idiomas soportados | en (inglés) según la model card |
| Licencia | apache-2.0 declarada; license_name "qwen3" con enlace a Qwen3.8-27B |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); safetensors en el modelo base |
| Tamano del repo | 220,5 GB |
| Modelo base | OpenferenceLabs/OFL-27B-Uncensored |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Los tags indican que deriva de Qwen3 (tag "qwen3") y que el modelo base es OpenferenceLabs/OFL-27B-Uncensored, con etiquetas "uncensored", "abliterated", "roleplay" y "custom-identity". Esto sugiere que el modelo base partió de un Qwen3 de 27B y fue modificado mediante técnicas de abliteration (eliminación de direcciones de activación asociadas al rechazo) y ajuste fino orientado a rol e identidad personalizada. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La contribución de esta ficha concreta es la cuantización: mradermacher ha generado cuantizaciones GGUF de tipo i1 (con pesos de importancia derivados de una matriz imatrix) a partir del modelo base en formato Hugging Face. El proceso incluye un archivo imatrix de 0,1 GB que permite al usuario generar sus propias cuantizaciones. Las cuantizaciones i1 suelen ofrecer mejor calidad que las estáticas de tamaño comparable, especialmente en los rangos bajos (IQ3, IQ4). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional y de rol (roleplay), según los tags del modelo.
- Comportamiento "uncensored" y "abliterated": menor tendencia a rechazar peticiones que el modelo original.
- Identidad personalizada ("custom-identity"): el modelo puede haber sido ajustado para adoptar una persona o nombre concreto.
- Capacidad de visión potencial: el autor de la cuantización indica que es un "vision model" y que los archivos mmproj, si existen, están en el repositorio estático; no se confirma en esta ficha.
- Soporte multilingüe: limitado a inglés según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está etiquetado explícitamente como "roleplay" y "custom-identity", por lo que es adecuado para mantener personajes consistentes en conversaciones largas, con la ventaja de que las cuantizaciones i1-Q4_K_M (17,1 GB) caben en GPUs de consumo de 24 GB.
- Generación creativa sin filtros: al ser un modelo abliterated, permite explorar ficción con temáticas sensibles (violencia, contenido adulto) que modelos alineados rechazarían; útil en entornos controlados de escritura creativa.
- Investigación sobre alineación y seguridad: permite estudiar cómo la abliteration afecta a la distribución de respuestas y comparar con el Qwen3 original en tareas de evaluación de rechazo.
- Despliegue local en estaciones de trabajo: con cuantizaciones de 11-17 GB puede ejecutarse en llama.cpp u Ollama en una RTX 4090 o similar, sin depender de APIs externas ni de conectividad.
- Prototipado de asistentes conversacionales con contexto largo: si el modelo base conserva la ventana de contexto de Qwen3, podría emplearse para conversaciones multi-turno extensas; conviene verificar la longitud real antes de producción.
- Fine-tuning ligero sobre GGUF: aunque el formato GGUF no es ideal para entrenamiento, el archivo imatrix permite generar cuantizaciones propias adaptadas a un dominio concreto (por ejemplo, jerga técnica) sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos. Tampoco se documentan latencias ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - i1-Q2_K: ~11,3 GB
  - i1-IQ3_S: ~12,9 GB
  - i1-Q4_K_S: ~15,9 GB
  - i1-Q4_K_M: ~17,1 GB (recomendado por el autor)
  - i1-Q5_K_M: ~19,7 GB
  - i1-Q6_K: ~22,5 GB
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones hasta Q6_K; A100 40/80 GB o H100 para FP16 o cuantizaciones altas con contexto largo; RTX 3090 (24 GB) como alternativa de consumo.
- ¿Cabe en GPU de consumo? Sí: las cuantizaciones de 2 a 4 bits caben en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080), y las de 5-6 bits en GPUs de 24 GB (RTX 3090/4090).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones; para producción con vLLM conviene usar el modelo base en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OFL-27B-Uncensored-i1-GGUF (este) | 27,3B | no disponible | apache-2.0 / qwen3 (ambiguo) | GGUF i1 | Cuantizado por mradermacher, orientado a rol |
| OpenferenceLabs/OFL-27B-Uncensored | 27,3B | no disponible | apache-2.0 / qwen3 | safetensors | Modelo base sin cuantizar |
| mradermacher/OFL-27B-Uncensored-GGUF | 27,3B | no disponible | apache-2.0 / qwen3 | GGUF estático | Cuantizaciones estáticas del mismo base |
| Qwen3 27B (familia original) | ~27B | no disponible | qwen3 | safetensors | Modelo alineado del que deriva la arquitectura |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, ofensivo o ilegal; no es apto para aplicaciones de cara al público sin moderación adicional.
- Riesgo elevado de alucinación: no se han publicado evaluaciones de fidelidad ni de calibración para este derivado.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano no está verificado y podría degradarse respecto al Qwen3 original.
- Licencia ambigua: apache-2.0 declarada, pero license_name "qwen3" y enlace al LICENSE de Qwen3.8-27B. Antes de uso comercial, conviene revisar la licencia real del modelo base y del Qwen3 subyacente, que puede imponer restricciones adicionales.
- Longitud de contexto no documentada: no se debe asumir la ventana de Qwen3 sin verificarla empíricamente.
- La capacidad de visión no está confirmada en este repositorio; los archivos mmproj, si existen, están en el repositorio estático hermano.
- El repositorio ocupa 220,5 GB; descargar todas las cuantizaciones no es necesario, pero requiere planificar el espacio en disco.
- Sin datos de benchmarks ni de evaluación de seguridad; no se recomienda su uso en producción sin una batería de pruebas propia.
- El modelo tiene 0 likes y 2.846 descargas, lo que indica una validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/OFL-27B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/OpenferenceLabs/OFL-27B-Uncensored
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/OFL-27B-Uncensored-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#OFL-27B-Uncensored-i1-GGUF
- Licencia referenciada: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
