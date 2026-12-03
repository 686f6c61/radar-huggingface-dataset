# mradermacher/Eternity-AI-4B-i1-GGUF

## Resumen

Eternity-AI-4B-i1-GGUF es la colección de cuantizaciones GGUF, generadas con matrices de importancia (imatrix), del modelo base Eternity-AI-4B desarrollado por Muthu88. El trabajo de cuantización lo firma mradermacher, un publicador habitual de versiones GGUF de modelos abiertos. El modelo está etiquetado como orientado a uso agéntico, contexto largo y tool calling, con soporte bilingüe inglés-tamil, y deriva de la familia Qwen3.5 según las etiquetas del repositorio.

El interés práctico de este repositorio es que permite ejecutar un modelo de 4.205.751.296 parámetros en hardware de consumo mediante cuantizaciones que van desde 1,6 GB (IQ1_S) hasta 3,6 GB (Q6_K), manteniendo la licencia Apache 2.0 del modelo original. Al tratarse de una cuantización y no de un modelo nuevo, sus capacidades y limitaciones son las del modelo base Muthu88/Eternity-AI-4B.

La ficha se centra en los datos verificables del repositorio (tamaños, tipos de cuantización, licencia, idiomas declarados). Los detalles de arquitectura interna, datos de entrenamiento y benchmarks no están publicados en la información disponible y se indican como tales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3_5 en el repo; sin detalle de capas ni atención) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible (etiqueta long-context, sin cifra) |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (más fichero imatrix) |
| Idiomas soportados | inglés (en), tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo base en la documentación proporcionada. Las etiquetas del repositorio apuntan a la familia Qwen3.5 y a un diseño orientado a flujos agénticos (agentic), contexto largo (long-context) y llamada a herramientas (tool-calling), pero no se detallan número de capas, tipo de atención, mecanismo de decodificación ni si emplea mezcla de expertos.

Tampoco hay datos sobre el corpus de entrenamiento (número de tokens, composición, proporción inglés/tamil), ni sobre si se aplicaron fases de RLHF o DPO. La etiqueta "uncensored" sugiere un ajuste con filtros de rechazo reducidos, pero no se documenta la metodología. El repositorio de cuantización sí documenta su propio proceso: cuantizaciones ponderadas con imatrix generadas a partir de Muthu88/Eternity-AI-4B, con conversión de tipo hf y quantize_version 2.

## Capacidades

- Generación de texto conversacional en inglés y tamil.
- Soporte declarado de tool calling / function calling (etiqueta tool-calling).
- Orientación a uso agéntico y razonamiento multi-paso (etiqueta agentic).
- Manejo de contexto largo (etiqueta long-context; longitud exacta no disponible).
- Comportamiento "uncensored" según etiqueta del autor, con menor tendencia al rechazo.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think en la información disponible.

## Casos de uso

- Asistentes conversacionales bilingües inglés-tamil: el modelo declara soporte para ambos idiomas, lo que permite desplegar un único modelo para atención en inglés y en tamil sin pipeline separado.
- Agentes con llamada a herramientas: la etiqueta tool-calling y el soporte de endpoints permiten integrarlo en orquestadores de agentes que resuelven tareas mediante APIs externas (consultas a bases de datos, envío de correos, cálculos).
- Despliegue en hardware de consumo: con cuantizaciones de 2,7-3,2 GB (Q4_K_S, Q4_K_M, Q5_K_M) cabe en GPUs de 8 GB de VRAM, lo que facilita prototipos locales y entornos de desarrollo sin GPU de datacenter.
- Procesamiento de documentos largos: la orientación a contexto largo permite resumir o extraer información de contratos, informes o transcripciones extensas, siempre que se valide empíricamente la ventana real soportada.
- Flujos multi-paso con memoria: al estar etiquetado como agentic, encaja en pipelines que encadenan varias llamadas al modelo con estado intermedio (planificación, ejecución, verificación).
- Experimentación en investigación: al ser Apache 2.0 y de 4B, sirve como base para fine-tuning y ablaciones a bajo coste, incluida la evaluación de comportamiento sin censura.
- Integración en CI/CD para tareas de código: con tool calling puede conectarse a linters, ejecutores de tests o APIs de repositorio, aunque la calidad en código no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6-2,1 GB en IQ1/IQ2, 2,2-2,6 GB en IQ3, 2,6-3,2 GB en Q4/Q5 y 3,6 GB en Q6_K, más overhead de contexto KV.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para Q4_K_M o Q5_K_M; RTX 3060, RTX 4060, RTX 4070 y superiores son suficientes. Para Q6_K se recomienda 8 GB o más.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs modernas con 6 GB o más, y en CPU con llama.cpp para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF (por ejemplo, llama-cpp-python) y endpoints compatibles según la etiqueta del repositorio. vLLM y TGI no se declaran compatibles con GGUF en esta ficha.
- Latencia y throughput: no disponibles; dependen del hardware, del tamaño de contexto y del tipo de cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Eternity-AI-4B (esta ficha) | 4,2B | no disponible | Apache 2.0 | GGUF | Bilingüe en/ta, agentic, tool calling |
| Qwen2.5-3B / 7B (referencia de familia) | 3B / 7B | 32K (según versión) | Apache 2.0 | safetensors, GGUF | Alternativa generalista de la misma familia; contexto y benchmarks públicos |
| Llama 3.2 3B | 3,2B | 128K | Llama 3.2 Community | safetensors, GGUF | Multilingüe amplio, ecosistema maduro |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms | safetensors, GGUF | Buen rendimiento por tamaño en inglés |

La comparación es orientativa: no hay benchmarks publicados para Eternity-AI-4B que permitan una comparación cuantitativa directa con estas alternativas.

## Limitaciones y advertencias

- No hay benchmarks publicados: la calidad real en razonamiento, código y matemáticas no está verificada de forma independiente.
- La etiqueta "uncensored" implica menor filtrado de contenido; en producción conviene añadir capas de moderación propias.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en tareas de conocimiento factual y en tamil, donde los datos de entrenamiento suelen ser escasos.
- La longitud de contexto declarada como "long-context" no viene acompañada de cifra; hay que validar empíricamente la degradación con contextos largos.
- Solo se declaran inglés y tamil; el rendimiento en castellano no está garantizado.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad (el propio autor las describe como "for the desperate"); para producción se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base; conviene revisar la model card original por si añade restricciones.
- El repositorio tiene 0 likes y fue creado y actualizado el mismo día (29-11-2026), lo que sugiere poca validación comunitaria.

## Enlaces

- Repositorio de cuantización: https://huggingface.co/mradermacher/Eternity-AI-4B-i1-GGUF
- Modelo base: https://huggingface.co/Muthu88/Eternity-AI-4B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Eternity-AI-4B-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Eternity-AI-4B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
