# mradermacher/Hard-Light-26B-A4B-GGUF

## Resumen

Hard-Light-26B-A4B-GGUF es la colección de cuantizaciones en formato GGUF publicada por mradermacher del modelo Hard-Light-26B-A4B, un merge de 25.971.339.550 parámetros (unos 26B) creado con mergekit sobre el modelo base Sorihon/Hard-Light-26B-A4B. No es un modelo entrenado desde cero, sino un modelo resultante de la fusión de pesos, distribuido íntegramente en cuantizaciones estáticas de 11 tipos distintos (desde Q2_K hasta Q8_0) para su uso en motores de inferencia compatibles con GGUF como llama.cpp, Ollama o LM Studio.

El sufijo "A4B" del nombre sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 4B de parámetros activos, aunque la model card no proporciona confirmación explícita ni detalles de la arquitectura subyacente. El repositorio acumula 3.178 descargas desde su creación el 22 de diciembre de 2026 y ocupa 187,7 GB, lo que refleja la suma de todas las variantes cuantizadas.

La relevancia práctica del modelo radica en la posibilidad de desplegar un modelo de 26B en hardware de consumo mediante cuantizaciones de 10,9 a 27,7 GB, manteniendo compatibilidad con el ecosistema GGUF y con la librería transformers (el repo declara `library_name: transformers` y `endpoints_compatible`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica probablemente MoE; el repo declara transformers + mergekit) |
| Parámetros totales | 25.971.339.550 (≈26B) |
| Parámetros activos | no disponible (el nombre "A4B" sugiere ≈4B activos, sin confirmar en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Static GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (solo inglés según el campo `language` de la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); versión imatrix/i-quant en repo separado |

## Arquitectura y entrenamiento

El modelo base Sorihon/Hard-Light-26B-A4B ha sido generado mediante mergekit, una herramienta de fusión de pesos que combina checkpoints existentes sin entrenamiento adicional. La model card de esta cuantización no incluye detalles del proceso de merge (método, modelos origen, hiperparámetros) ni datos sobre el entrenamiento original del modelo base. No hay información sobre número de tokens, composición del dataset, RLHF, DPO ni innovaciones técnicas específicas.

La cuantización realizada por mradermacher es de tipo estático (`output_tensor_quantised: 1`, `quantize_version: 2`), lo que significa que los pesos se cuantizan una vez con scalers estáticos en lugar de usar imatrix. El autor recomienda Q4_K_S y Q4_K_M como opciones rápidas y Q8_0 como mejor calidad; para cuantizaciones con imatrix remite al repositorio `mradermacher/Hard-Light-26B-A4B-i1-GGUF`.

## Capacidades

- Generación de texto en inglés (el campo `language` de la model card declara únicamente `en`).
- Compatible con la librería transformers y con endpoints de inferencia estándar (`endpoints_compatible` en los tags).
- Ejecutable en motores GGUF (llama.cpp, y por tanto Ollama, LM Studio, KoboldCpp, etc.) en los 11 formatos cuantizados disponibles.
- Razonamiento, código, matemáticas, tool calling, agentes o visión: no disponible en la información proporcionada; la model card no documenta ninguna capacidad específica.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de 16-24 GB: usando Q4_K_S (16,0 GB) o Q4_K_M (17,3 GB) el modelo puede cargarse en una RTX 4090, RTX 3090 o similar, permitiendo inferencia privada sin conexión a servicios externos.
- Inferencia en servidores con una sola A100 40GB o H100 80GB: las cuantizaciones Q6_K (23,3 GB) y Q8_0 (27,7 GB) caben en una sola GPU profesional con calidad cercana a la del modelo sin cuantizar, útil para prototipado rápido en entornos de investigación.
- Evaluación comparativa de merges: al estar el modelo completo disponible en 11 niveles de cuantización, permite medir el impacto de la cuantización en perplejidad y calidad de salida sobre un mismo checkpoint base.
- Integración con aplicaciones basadas en GGUF: cualquier herramienta compatible con llama.cpp (Ollama, LM Studio, text-generation-webui) puede cargar directamente los ficheros para generar texto en inglés en prototipos y demos.
- Despliegue con restricciones de memoria: Q2_K (10,9 GB) y Q3_K_S (12,6 GB) permiten ejecutar el modelo en GPU de consumo de gama media (RTX 4070 Ti, RTX 4080) o incluso en máquinas con 16 GB de VRAM y offloading parcial, sacrificando calidad.
- Experimentación con arquitecturas MoE fusionadas: el modelo es un caso de estudio para investigadores interesados en cómo se comportan los merges de arquitecturas con parámetros totales grandes y presumiblemente pocos activos, comparándolo con el modelo base antes de la fusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (según tamaño de cuantización, aproximada al tamaño del fichero más overhead de contexto):
  - Q2_K: ≈11 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ≈12,6-14,2 GB
  - IQ4_XS: ≈14,6 GB
  - Q4_K_S / Q4_K_M: ≈16,0-17,3 GB
  - Q5_K_S / Q5_K_M: ≈18,6-19,7 GB
  - Q6_K: ≈23,3 GB
  - Q8_0: ≈27,7 GB
- GPU recomendadas:
  - RTX 4090 / 3090 (24 GB): Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K.
  - RTX 4070 Ti / 4080 (12-16 GB): Q2_K, Q3_K_S, Q3_K_M; Q4_K_S en el límite.
  - A100 40GB / H100 80GB: todas las cuantizaciones, incluido Q8_0 con margen amplio.
- Cabe en GPU de consumo: sí, desde Q2_K (10,9 GB) hasta Q6_K (23,3 GB) en RTX 3090/4090. Q8_0 (27,7 GB) requiere offloading o GPU profesional.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, text-generation-webui y cualquier runtime compatible con GGUF; el repo también declara compatibilidad con transformers y endpoints HTTP (`endpoints_compatible`).
- Latencia y throughput: no disponibles (no hay datos publicados en la información proporcionada). Si se confirma la arquitectura MoE con ≈4B activos, el throughput por token sería comparable al de un modelo denso de ~4B, pero no hay mediciones.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables concretos de la misma categoría (merges de 26B en inglés, o MoE de ~26B con ≈4B activos). Los únicos datos de referencia son:

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Hard-Light-26B-A4B-GGUF | 25.971.339.550 | no disponible | no disponible | GGUF (11 quants) | HF, 3.178 descargas |
| Sorihon/Hard-Light-26B-A4B | no disponible | no disponible | no disponible | safetensors (modelo base) | HF |
| mradermacher/Hard-Light-26B-A4B-i1-GGUF | no disponible | no disponible | no disponible | GGUF imatrix | HF |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; sin licencia explícita en la cuantización ni en el modelo base, no debe asumirse permiso comercial.
- Modelo derivado por merge: al ser un mergekit de un modelo base cuyos detalles no se documentan, las capacidades reales dependen íntegramente del checkpoint original Sorihon/Hard-Light-26B-A4B; no hay benchmarks ni evaluación de calidad publicados.
- Idioma restringido a inglés: el campo `language` declara solo `en`; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Sin información sobre la longitud de contexto: no se puede dimensionar la ventana efectiva, lo que impide evaluar si es apto para tareas de contexto largo.
- Riesgo de alucinación desconocido: al no haber evaluaciones publicadas, no hay datos sobre fiabilidad en generación factual, código o matemáticas.
- La cuantización estática (frente a imatrix) tiende a degradar más la perplejidad que las i-quants equivalentes; el autor recomienda usar Q4_K_S/M o Q8_0 y remite al repo i1-GGUF para mayor calidad.
- El repo ocupa 187,7 GB en total; descargar solo la cuantización deseada. Los ficheros multi-parte deben concatenarse correctamente (ver instrucciones de TheBloke referenciadas en la model card).
- No hay datos sobre sesgos ni alineación (RLHF/DPO) del modelo base.

## Enlaces

- Cuantización GGUF: https://huggingface.co/mradermacher/Hard-Light-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Hard-Light-26B-A4B
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/Hard-Light-26B-A4B-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Hard-Light-26B-A4B-GGUF
- Guía de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa patrocinadora (nethype GmbH): https://www.nethype.de/
