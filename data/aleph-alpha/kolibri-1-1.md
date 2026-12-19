# Aleph-Alpha/Kolibri-1.1

## Resumen

Bienenelfe 1.1 (publicado en el Hub como Aleph-Alpha/Kolibri-1.1) es la segunda iteración del modelo de razonamiento con arquitectura de mezcla de expertos (MoE) de Aleph Alpha, centrado en alemán e inglés. Cuenta con 75B parámetros totales de los que solo 3,44B se activan por token, lo que permite mantener la capacidad de un modelo grande con un coste de cómputo por token propio de un modelo mucho más pequeño.

La versión 1.1 continúa el entrenamiento desde un checkpoint de Bienenelfe 1 e incorpora atención dispersa (sparse attention) para abaratar los contextos largos, con una ventana nativa de 262.144 tokens ampliable hasta 1.048.576. Incluye modo de razonamiento explícito (etiquetas think) y soporte de tool calling, y se distribuye bajo licencia Apache 2.0 con pesos en safetensors y cuantizaciones GGUF publicadas aparte.

Su relevancia actual reside en la relación rendimiento-coste: según el autor, alcanza un 73,2 % en su puntuación agregada de benchmarks con 0,21 GPU-horas por cada 1.000 tareas de evaluación, frente a las 0,72 GPU-horas de la versión 1.0 para un 66,6 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE: 2 capas densas + 48 capas MoE (384 expertos enrutados, 6 seleccionados por token, 1 experto compartido) con atención de ventana deslizante y atención dispersa en proporción 4:1 |
| Parametros totales | 75B (75.128.393.984) |
| Parametros activos | 3,44B (3.439.874.304) por token |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 tokens (se recomienda ≤262.144 para tareas complejas) |
| Tipos de cuantizacion | FP8 (etiqueta del Hub) y cuantizaciones GGUF publicadas en repo aparte |
| Idiomas soportados | Alemán y inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 77,5 GB; huella en memoria ~77,6 GB), GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos que combina dos capas densas iniciales con 48 capas MoE. Cada token activa 6 de los 384 expertos enrutados más un experto compartido, lo que da los 3,44B de parámetros activos sobre un total de 75B. La atención usa una proporción 4:1 entre ventana deslizante y atención dispersa, un diseño orientado a reducir el coste de los contextos largos. El entrenamiento empleó Muon como optimizador y Exact Quantile Balancing para el equilibrio de carga entre expertos.

Bienenelfe 1.1 continúa desde un checkpoint de mid-training de Bienenelfe 1 (que acumulaba 20T tokens de preentrenamiento y 3,42T de mid-training). Sobre esa base se añadieron 805B tokens de mid-training con atención dispersa y 201B tokens de contexto largo. El post-entrenamiento combinó SFT con datos bilingües filtrados (open source y sintéticos) y RL sobre un conjunto amplio de entornos que cubren razonamiento, uso agéntico y seguimiento de instrucciones. El cómputo declarado para las fases propias de la 1.1 es de 5,52×10²² FLOPs, repartidos entre mid-training disperso (1,66×10²²), contexto largo (4,16×10²¹), generación de datos sintéticos (5,91×10²¹), SFT (2,08×10²²) y RL (7,77×10²¹). El corte de conocimiento es el 18 de junio de 2026 tanto en inglés como en alemán.

## Capacidades

- Generación de texto conversacional en alemán e inglés con modo de razonamiento explícito (etiquetas think).
- Razonamiento multi-paso y descomposición de problemas complejos.
- Programación y generación de código.
- Tool calling y function calling nativos.
- Uso agéntico: planificación y ejecución de flujos con múltiples llamadas a herramientas.
- Procesamiento de documentos largos y RAG gracias a la ventana de 262.144 tokens nativos.
- Extracción estructurada de información.
- Capacidad multilingüe limitada a alemán e inglés (no se declaran otros idiomas).
- Sin capacidades de visión ni audio declaradas.

## Casos de uso

- Asistentes en alemán para atención al cliente: conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite arrastrar historial extenso y documentación de producto sin truncar.
- Agentes de automatización con herramientas: el soporte nativo de tool calling y el entrenamiento en entornos agénticos lo hacen adecuado para orquestar APIs, consultas a bases de datos y acciones encadenadas.
- Generación y revisión de código en pipelines de CI/CD: puede integrarse vía vLLM para revisar parches, generar tests o explicar errores de compilación en repositorios con contexto amplio.
- Procesamiento de documentos legales o administrativos en alemán: extracción estructurada y resumen de expedientes largos aprovechando la ventana nativa de 262.144 tokens.
- RAG sobre corpus técnicos bilingües: combinación de recuperación y razonamiento multi-paso para responder preguntas que requieren sintetizar varios fragmentos.
- Análisis de logs y trazas de sistema: ingestión de ficheros extensos y localización de causas raíz mediante razonamiento explícito.
- Evaluación y moderación de contenido en alemán e inglés: clasificación y explicación de casos límite con justificación paso a paso.

## Benchmarks y rendimiento

El autor publica una puntuación agregada de benchmarks y un gráfico de coste por tarea, pero no se han incluido en la información disponible las tablas desglosadas por benchmark (MMLU, HumanEval, GSM8K u otros).

| Metrica | Bienenelfe 1.1 | Bienenelfe 1.0 |
|---|---|---|
| Puntuación agregada de benchmarks | 73,2 % | 66,6 % |
| GPU-horas por 1.000 tareas de evaluación | 0,21 | 0,72 |

El coste se midió con vLLM 0.33 sobre un nodo de 8×B200 con pesos de 8 bits, midiendo throughput a ocho longitudes de contexto (1k, 2k, 4k, 16k, 32k, 64k, 128k y 256k tokens) e interpolando entre ellas. El autor sitúa a Bienenelfe 1.1 en la frontera de Pareto junto a Qwen3.8 Flash Next, por delante de GLM-5.3 Flash (2,49 GPU-horas) y Qwen3.8 27B (1,97 GPU-horas).

## Requisitos de hardware

- Huella de memoria del modelo: ~77,6 GB, por lo que el modelo completo debe residir en memoria aunque solo se activen 3,44B parámetros por token.
- Mínimo declarado por el autor: 2× H100 SXM5, 2× H200, 1× B200 o 1× B300.
- Configuración recomendada: 4× H100 SXM5, 2× H200, 2× B200 o 1× B300.
- No cabe en GPU de consumo (RTX 4090 o similares) en precisión completa; las cuantizaciones GGUF publicadas aparte pueden reducir el requisito, aunque no se detallan cifras concretas.
- Despliegue: la librería declarada es vLLM; el autor midió configuraciones TP1, TP2, TP4, TP8, DP4+EP4, DP8+EP8, DP4×TP2+EP8, DP2×TP4+EP8 y TP8+EP8, quedándose con la más rápida por modelo. Existen cuantizaciones GGUF para llama.cpp/Ollama.
- Throughput y latencia concretos: no disponibles en la información proporcionada; solo se indica el coste agregado de 0,21 GPU-horas por 1.000 tareas de evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuación agregada | Coste (GPU-h/tarea) | Licencia |
|---|---|---|---|---|---|
| Bienenelfe 1.1 | 75B totales / 3,44B activos | 262.144 nativo, hasta 1.048.576 | 73,2 % | 0,21 | Apache 2.0 |
| Bienenelfe 1.0 | no disponible en la información | no disponible | 66,6 % | 0,72 | no disponible |
| Qwen3.8 Flash Next | no disponible | no disponible | en la frontera de Pareto junto a Bienenelfe 1.1 | no disponible | no disponible |
| GLM-5.3 Flash | no disponible | no disponible | no disponible | 2,49 | no disponible |
| Qwen3.8 27B | 27B | no disponible | no disponible | 1,97 | no disponible |

Los datos de los modelos comparables provienen únicamente del gráfico de coste del autor; no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta alemán e inglés; no se declaran capacidades en otros idiomas.
- La calidad en tareas complejas puede degradarse por encima de los 262.144 tokens nativos, aunque el modelo acepte hasta 1.048.576.
- El corte de conocimiento es el 18 de junio de 2026; la información posterior solo puede obtenerse mediante herramientas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se publican tasas de calibración en la información disponible.
- Sesgos conocidos: no se detallan en la información proporcionada; el autor remite a un documento de uso responsable separado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero Aleph Alpha publica guías de uso responsable que conviene revisar antes de desplegar.
- El requisito de memoria (~77,6 GB) obliga a hardware de centro de datos; el ahorro de cómputo por token no se traduce en ahorro de memoria.
- Aleph Alpha es firmante del Código de Prácticas de la UE para GPAI, lo que implica obligaciones de documentación y transparencia para despliegues en la UE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Cuantizaciones GGUF: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1-GGUF
- Blog post de Bienenelfe 1.1: https://aleph-alpha.com/en/blog/bienenelfe-1-1/
- Tech report de Bienenelfe 1: https://arxiv.org/pdf/2610.31945
- Documento de uso responsable: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1/blob/main/RESPONSIBLE_USE.md
- Código de Prácticas GPAI de la UE: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Referencias arXiv adicionales citadas en el Hub: arxiv:2512.11614, arxiv:2601.17858
