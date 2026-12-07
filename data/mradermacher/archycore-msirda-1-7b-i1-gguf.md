# mradermacher/ArchyCore-Msirda-1.7B-i1-GGUF

## Resumen

ArchyCore-Msirda-1.7B-i1-GGUF es una distribucion de cuantizaciones GGUF del modelo base medismera/ArchyCore-Msirda-1.7B, publicada por el usuario mradermacher, especializado en generar versiones cuantizadas de modelos abiertos. El modelo base se presenta en su model card como un modelo compacto orientado a tareas de agente autonomo, tool calling, codigo, ciberseguridad ofensiva (red team) y razonamiento, con soporte para ingles y arabe. La familia de la que forma parte se etiqueta como "msirda-series" y "sovereign-ai", y el modelo se describe como "uncensored", "abliterated" y "zero-refusal".

El paquete que nos ocupa no contiene pesos completos: el repositorio incluye unicamente un fichero imatrix (0,1 GB) destinado a generar cuantizaciones propias, mientras que las cuantizaciones estaticas se distribuyen en un repositorio hermano (mradermacher/ArchyCore-Msirda-1.7B-GGUF). Los datos tecnicos disponibles son escasos: el campo de parametros reportado en safetensors (899.013) no concuerda con el "1.7B" del nombre, y no se publican detalles de arquitectura, entrenamiento ni benchmarks.

La relevancia de esta ficha es, por tanto, acotada y descriptiva: documenta un artefacto de cuantizacion para un modelo pequeno de nicho, con informacion verificable limitada al propio repositorio. Cualquier evaluacion de calidad, seguridad o idoneidad para produccion debe hacerse sobre el modelo base, no sobre este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona "lfm3" y "liquid-ai" como tags, sin detalle tecnico) |
| Parametros totales | 899.013 segun safetensors; el nombre del modelo indica 1.7B (dato contradictorio, no confirmado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix (fichero .imatrix.gguf); las cuantizaciones estaticas (Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S) se alojan en el repo hermano -GGUF |
| Idiomas soportados | en, ar |
| Licencia | no disponible |
| Formato de pesos | GGUF (imatrix); el modelo base usa safetensors y bfloat16 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. Las etiquetas de la model card incluyen "lfm3" y "liquid-ai", lo que sugiere una posible vinculacion con la familia Liquid Foundation Models, pero no se aporta ningun detalle sobre capas, atencion, mecanismo de estado o configuracion de contexto. Tampoco se documenta el proceso de entrenamiento: no hay datos sobre numero de tokens, composicion del corpus, uso de RLHF, DPO u otras tecnicas de alineacion.

La unica innovacion tecnica documentada en este repositorio es el proceso de cuantizacion: mradermacher emplea cuantizaciones ponderadas con imatrix (matriz de importancia) para reducir la perdida de calidad respecto a cuantizaciones estaticas. El fichero imatrix incluido permite al usuario generar sus propias cuantizaciones con llama.cpp. Los tags "abliterated" y "zero-refusal" indican que el modelo base ha sido modificado para eliminar el comportamiento de rechazo, pero no se detalla la metodologia aplicada.

## Capacidades

- Generacion de texto y razonamiento, segun los tags del repositorio.
- Tool calling y function calling, orientado a flujos de agente.
- Agentes autonomos y razonamiento multi-paso (tag "autonomous-agent").
- Generacion de codigo (tag "coding").
- Ciberseguridad y red team (tags "cybersecurity", "red-team").
- Multilingue limitado a ingles y arabe.
- Modo sin rechazo ("zero-refusal", "abliterated"): el modelo no aplica negativas de seguridad por defecto.
- Inferencia en edge y despliegue compacto (tags "edge-ai", "compact-llm", "fast-inference").

No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Automatizacion de agentes con tool calling: el modelo puede integrarse en bucles de agente que invocan funciones externas, aprovechando su orientacion declarada a function calling y razonamiento multi-paso.
- Asistencia de codigo en local: al ser un modelo pequeno cuantizado en GGUF, puede ejecutarse en portatiles o equipos sin GPU dedicada para autocompletado y generacion de fragmentos de codigo.
- Pruebas de seguridad ofensiva controladas: su etiqueta de red team lo hace apto para entornos de laboratorio donde se evalua la robustez de sistemas propios, siempre con autorizacion explicita.
- Procesamiento bilingue ingles-arabe: util para aplicaciones de atencion al cliente o traduccion asistida en ese par de idiomas, aunque no se documenta calidad por idioma.
- Prototipado rapido en edge: su tamano reducido permite desplegarlo en dispositivos con recursos limitados mediante llama.cpp u Ollama para demos y pruebas de concepto.
- Generacion de cuantizaciones propias: el fichero imatrix del repositorio permite a desarrolladores producir variantes GGUF ajustadas a sus restricciones de memoria.
- Investigacion sobre alineacion y rechazo: al ser un modelo "abliterated", sirve como objeto de estudio para analizar como se comporta un modelo sin capa de rechazo en tareas sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Para un modelo de ~1,7B en GGUF, las cuantizaciones Q4_K_M suelen ocupar en torno a 1-1,2 GB, pero este dato no se confirma en el repositorio.
- El repositorio actual solo contiene el fichero imatrix (0,1 GB); los pesos cuantizados deben descargarse del repositorio hermano -GGUF.
- GPU recomendadas: no disponibles. Por tamano, un modelo de esta escala podria ejecutarse en GPU consumer (RTX 3060, RTX 4060, etc.), pero no se aporta confirmacion.
- Despliegue: llama.cpp y Ollama (soportados por el formato GGUF); los tags mencionan vLLM y SGLang para el modelo base en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificables suficientes para establecer una comparativa rigurosa con alternativas de la misma categoria. La informacion publicada no permite afirmar equivalencias de calidad, contexto o licencia frente a otros modelos pequenos de proposito general o de agente.

## Limitaciones y advertencias

- La licencia no esta disponible, lo que impide determinar si el uso comercial esta permitido. Es un bloqueo critico para produccion.
- El modelo base se declara "uncensored", "abliterated" y "zero-refusal": no aplica negativas de seguridad, lo que aumenta el riesgo de generar contenido danino, ilegal o inseguro.
- Riesgo elevado de alucinacion: al ser un modelo pequeno y sin benchmarks publicados, no hay evidencia de fiabilidad factual.
- Los datos de parametros son contradictorios (899.013 en safetensors frente a 1.7B en el nombre); no debe asumirse ningun tamano concreto sin verificacion.
- Cobertura linguistica limitada a ingles y arabe; no se documenta calidad en castellano.
- Longitud de contexto desconocida, lo que impide planificar cargas de contexto largo.
- Este repositorio no contiene pesos completos, solo un fichero imatrix; quien busque un modelo listo para usar debe acudir al repositorio de cuantizaciones estaticas.
- Sin resultados de benchmarks ni evaluaciones independientes, no es recomendable para decisiones de produccion sin validacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ArchyCore-Msirda-1.7B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/ArchyCore-Msirda-1.7B-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-1.7B
- Pagina de descargas del autor: https://hf.tst.eu/model#ArchyCore-Msirda-1.7B-i1-GGUF
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
