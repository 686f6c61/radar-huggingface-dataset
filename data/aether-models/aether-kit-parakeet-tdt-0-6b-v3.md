# aether-models/aether-kit-parakeet-tdt-0.6b-v3

## Resumen

Aether-Kit Parakeet TDT 0.6B v3 es un paquete de exportación del modelo de reconocimiento automático del habla nvidia/parakeet-tdt-0.6b-v3, redistribuido por aether-models dentro del ecosistema Aether-Kit (Core AI). No es un modelo entrenado desde cero: es una conversión de los pesos originales de NVIDIA a un formato ejecutable por el runtime de Aether-Kit, con el codificador FastConformer exportado como un grafo Core AI en float16 y el transductor token-and-duration como tablas float32 que ejecuta el driver `tdt-transcriber@1` en CPU.

El modelo resuelve transcripción de voz a texto en 25 idiomas europeos, con puntuación, mayúsculas y marcas de tiempo a nivel de palabra derivadas de los frames del transductor. Su relevancia es de despliegue: permite ejecutar un ASR de calidad en CPU sin GPU y sin dependencias de frameworks de inferencia pesados, algo útil para entornos con restricciones de hardware o de cadena de suministro de software.

El repositorio ocupa 1,3 GB y se publica bajo licencia CC BY 4.0, con aviso de obra modificada respecto al original de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (codificador) + transductor token-and-duration (TDT) |
| Parametros totales | 0,6 B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada no especificada en la información) |
| Tipos de cuantizacion | float16 (grafo del codificador) y float32 (tablas del transductor) |
| Idiomas soportados | 25 idiomas europeos (lista concreta no disponible) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Grafo Core AI + tablas float32; manifiesto `.aether/aether.json` |

## Arquitectura y entrenamiento

La arquitectura combina un codificador FastConformer, una variante de Conformer con downsampling por capas pensada para secuencias de audio largas, y una cabeza de transductor token-and-duration (TDT). La TDT predice conjuntamente el token y su duración, lo que permite emitir varias unidades por frame y reducir el coste de decodificación frente a un CTC o un transductor clásico. Las marcas de tiempo de palabra se obtienen directamente de los frames del transductor, sin un alineador externo.

En esta exportación, el codificador se compila como un único grafo Core AI en float16 y el transductor se almacena como tablas float32 que interpreta el driver `tdt-transcriber@1` sobre CPU. La model card indica que el export se validó ("gated") contra el modelo original de NVIDIA en CPU y en float32, con resultados en `export-report.json`. No se detallan en la información disponible los datos de entrenamiento originales (número de horas de audio, composición del corpus, uso de RLHF o ajuste fino supervisado); esos datos corresponden al modelo base de NVIDIA.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos.
- Generación de puntuación y mayúsculas en la transcripción.
- Marcas de tiempo a nivel de palabra derivadas de los frames del transductor.
- Ejecución en CPU mediante el driver `tdt-transcriber@1` de Aether-Kit, sin GPU.
- Integración en el ecosistema Core AI / Aether-Kit mediante manifiesto `.aether/aether.json`.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes ni visión.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo procesa audio en CPU con marcas de tiempo por palabra, lo que permite indexar y buscar fragmentos sin enviar datos a la nube.
- Subtitulado de vídeo: las marcas de tiempo por palabra y la puntuación generada facilitan la creación de subtítulos SRT/VTT con segmentación razonable.
- Dictado y entrada de texto por voz en aplicaciones de escritorio: al ejecutarse en CPU con un runtime ligero, puede integrarse en clientes sin GPU dedicada.
- Atención al cliente con grabaciones: transcripción por lotes de llamadas en varios idiomas europeos para análisis de calidad y cumplimiento, con coste de infraestructura bajo.
- Archivado y búsqueda de contenido audiovisual: transcripción de catálogos de audio o vídeo para habilitar búsqueda textual sobre el contenido hablado.
- Evaluación de pipelines ASR en investigación: al ser una exportación validada contra el modelo original de NVIDIA en float32, sirve como referencia reproducible para comparar runtimes y formatos de cuantización.
- Procesamiento en entornos aislados: despliegue en sistemas sin acceso a internet ni GPU, donde un formato de pesos autocontenido con manifiesto simplifica la auditoría de dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una validación ("gated") contra el modelo original en CPU y float32 con resultados en `export-report.json`, pero no se incluyen cifras de WER, MMLU ni de ningún otro conjunto en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo documentado, que ejecuta el driver en CPU; el repositorio ocupa 1,3 GB en disco.
- GPU recomendadas: no disponibles; la exportación está pensada para CPU.
- Cabe en GPU de consumo: no disponible (no se documenta ruta GPU para este paquete).
- Opciones de despliegue: runtime de Aether-Kit / Core AI con el driver `tdt-transcriber@1`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aether-Kit Parakeet TDT 0.6B v3 | 0,6 B | no disponible | validado contra el original; sin cifras públicas | CC BY 4.0 | Hugging Face (aether-models) |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | no disponible | referencia original de NVIDIA; cifras no incluidas en la información | no disponible en la información | Hugging Face (NVIDIA) |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base de NVIDIA, del que esta exportación deriva y contra el que se validó en CPU y float32. No se dispone de datos de otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- Es una obra derivada modificada del modelo de NVIDIA; la licencia CC BY 4.0 exige atribución y el repositorio incluye un `NOTICE` que debe conservarse.
- La lista concreta de los 25 idiomas europeos no está disponible en la información; conviene consultar la model card del modelo base antes de asumir cobertura de un idioma concreto.
- No se publican métricas de precisión (WER) de esta exportación; la única garantía es la validación contra el original en CPU y float32.
- El modo documentado es CPU con float16 en el codificador y float32 en el transductor; no hay datos de latencia ni de throughput para dimensionar cargas de producción.
- El paquete depende del runtime Aether-Kit y de su driver `tdt-transcriber@1`; no es un formato estándar (safetensors, GGUF) y su portabilidad a otras herramientas de inferencia no está documentada.
- No se documentan capacidades de diarización, traducción ni detección de idioma automática.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/aether-models/aether-kit-parakeet-tdt-0.6b-v3
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio Aether-Kit: https://github.com/bubstackdev/aether-kit
