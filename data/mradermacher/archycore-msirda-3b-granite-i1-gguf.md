# mradermacher/ArchyCore-Msirda-3B-Granite-i1-GGUF

## Resumen

ArchyCore-Msirda-3B-Granite-i1-GGUF es una cuantizacion en formato GGUF del modelo medismera/ArchyCore-Msirda-3B-Granite, publicada por mradermacher. El modelo base se presenta como un derivado de la familia IBM Granite, orientado a tareas de agente autonomo, tool calling, programacion y ciberseguridad ofensiva (red team), con un enfoque declarado "sin restricciones" (abliterated, zero-refusal) y soporte bilingue ingles-arabe.

La ficha del repositorio corresponde a un artefacto de cuantizacion: el autor solo publica el fichero imatrix en este repositorio, mientras que las cuantizaciones estaticas estan en un repositorio hermano (ArchyCore-Msirda-3B-Granite-GGUF). El dato de parametros totales en safetensors (1.887.800) no es coherente con la denominacion "3B" del modelo, por lo que debe tratarse con cautela.

La relevancia de esta publicacion es limitada: cero descargas, cero likes, sin licencia declarada y con una model card que no aporta informacion tecnica verificable sobre entrenamiento, datos o evaluacion. Se recomienda precaucion antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se asocia a la familia IBM Granite) |
| Parametros totales | 1.887.800 segun safetensors del repo (incoherente con la denominacion "3B"; no disponible el dato fiable) |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M (segun metadatos de la model card) |
| Idiomas soportados | en, ar |
| Licencia | no disponible |
| Formato de pesos | GGUF (imatrix en este repo; safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion tecnica verificable sobre la arquitectura del modelo base. La model card del repositorio de cuantizacion no describe el transformer subyacente, el numero de capas, la dimension oculta ni el mecanismo de atencion. El tag "granite" y "ibm-granite" sugiere una base derivada de la familia Granite de IBM, pero no se confirma en la documentacion proporcionada.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO) ni las tecnicas de "abliteration" aplicadas para eliminar los rechazos. Los tags "uncensored", "abliterated" y "zero-refusal" indican que se ha modificado el comportamiento de rechazo del modelo original, pero sin detallar el metodo. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento general, segun los tags del repositorio.
- Tool calling y function calling, declarados en los tags.
- Uso como agente autonomo y razonamiento multi-paso (tags "ai-agent", "autonomous-agent").
- Generacion de codigo (tag "coding").
- Ciberseguridad ofensiva y red team (tags "cybersecurity", "red-team").
- Multilingue limitado a ingles y arabe.
- Comportamiento "sin rechazos" (zero-refusal) por abliteration declarada.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistencia en tareas de red team: el modelo se presenta como herramienta para analisis de seguridad ofensiva, aunque sin evaluacion publica que respalde su eficacia.
- Automatizacion de agentes con tool calling: podria integrarse en pipelines de agentes que requieran llamadas a funciones, siempre que se valide su fiabilidad en produccion.
- Generacion de codigo en entornos controlados: util para prototipado interno, no recomendado para produccion sin auditoria.
- Procesamiento bilingue ingles-arabe: traduccion o generacion de contenido en ambos idiomas, con cobertura limitada a esos dos idiomas.
- Experimentacion con modelos "sin restricciones": investigacion sobre alineacion y comportamiento de modelos abliterated en entornos aislados.
- Despliegue local con llama.cpp u Ollama: al estar en GGUF, permite inferencia en hardware modesto para pruebas.
- Educacion e investigacion sobre cuantizacion: el repositorio sirve como ejemplo de cuantizaciones imatrix de baja precision (IQ1, IQ2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; para un modelo de ~3B en Q4_K_M se situaria en torno a 2-3 GB, y en Q8 en torno a 4 GB, pero son estimaciones genericas no confirmadas por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable en tarjetas con 4-8 GB de VRAM para cuantizaciones bajas, sin confirmacion oficial.
- Opciones de despliegue: llama.cpp, Ollama, y presumiblemente vLLM/SGLang para el modelo base en safetensors (tags del repo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de datos de rendimiento del modelo ni de alternativas comparables documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Incoherencia en el numero de parametros: el safetensors declara 1.887.800, incompatible con la denominacion "3B"; verificar antes de usar.
- Licencia no declarada: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Modelo "abliterated" y "zero-refusal": ausencia de filtros de seguridad, con riesgo elevado de generar contenido danino, ilegal o inseguro.
- Sin benchmarks ni evaluacion publica: no hay evidencia de calidad, fiabilidad ni robustez.
- Riesgo de alucinacion no cuantificado.
- Cobertura idiomatica limitada a ingles y arabe; sin soporte declarado de castellano.
- Repositorio con cero descargas y cero likes: sin validacion por parte de la comunidad.
- El repositorio solo contiene el fichero imatrix; las cuantizaciones estaticas estan en otro repositorio.
- Uso en ciberseguridad ofensiva: requiere supervision y cumplimiento legal estricto.
- No apto para produccion sin auditoria previa de seguridad, licencia y calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ArchyCore-Msirda-3B-Granite-i1-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-3B-Granite
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/ArchyCore-Msirda-3B-Granite-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#ArchyCore-Msirda-3B-Granite-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
