# mavis-ai/Inkling2-Small-Q2.5T

## Resumen

Inkling2-Small-Q2.5T es una compilación cuantizada de Inkling 2 Small (`thinkingmachines/Inkling-2-Small`), un modelo mixto de expertos (MoE) desarrollado por Thinking Machines Lab. La cuantización la realiza el usuario mavis-ai mediante un proceso sin datos (data-free), partiendo de los pesos oficiales en NVFP4/MXFP8/BF16 y aplicando codificación trellis emparejada de 2,5 bits por peso en los 384 expertos enrutados de cada una de las 48 capas, y códigos trellis de 6 bits en la cabeza de salida y tres proyecciones de atención.

El modelo base tiene 48 capas, tamaño oculto de 4.608, 384 expertos enrutados con 8 activos por token, tamaño intermedio de experto de 2.304 y un vocabulario de 201.024 tokens. Admite texto e imágenes como entrada, con una ventana de contexto de 262.144 tokens estándar (ampliable a 1.048.576 según la configuración del modelo). Incluye además un borrador DSpark de 5 capas y tamaño de bloque 8 para decodificación especulativa.

La relevancia de esta compilación radica en su reducción de tamaño: el paquete completo ocupa 192,22 GB en disco (frente a los pesos originales), y el peso residente en texto es de 189,67 GB. Sin embargo, su uso está restringido a un entorno muy concreto: requiere el motor de inferencia R.E.V.I.S. (v1.3.7 o superior) sobre un Mac con M5 Ultra y al menos 256 GB de memoria unificada; cualquier otro Mac rechaza la carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con torre de visión y borrador DSpark |
| Parametros totales | no disponible (peso residente en texto: 189,67 GB; paquete en disco: 192,22 GB) |
| Parametros activos | 8 de 384 expertos enrutados por token; número de parámetros activos no disponible |
| Longitud de contexto | 262.144 tokens estándar; 1.048.576 con la opción 1M según la configuración del modelo |
| Tipos de cuantizacion | Trellis emparejada de 2,5 bits/peso (expertos enrutados, 384 por capa × 48 capas); trellis de 6 bits/peso con rotación Hadamard (cabeza de salida y proyecciones `wq_du`, `gate_attn`, `wo_ud`); afín de 8 bits con grupo 64 (embeddings, `wk_dv`, `wv_dv`, `wr_du`, `attn_sink_proj`, `k_sconv`, `v_sconv`, `weight_proj`); routers, normas y pesos de convolución corta tal cual; torre de visión en BF16 |
| Idiomas soportados | no disponibles (la evaluación de fidelidad cubre inglés, japonés, coreano, 8 idiomas europeos, código y llamadas a herramientas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (modelo principal); borrador en `drafts/Inkling2-Small-DSpark-Q8` (safetensors, afín 8 bits grupo 64 en sus 36 lineales, BF16 en el resto) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Small es un transformer MoE de 48 capas con tamaño oculto de 4.608 y 384 expertos enrutados por capa, de los cuales se activan 8 por token. El tamaño intermedio de cada experto es de 2.304 y el vocabulario alcanza los 201.024 tokens. Incluye una torre de visión para entrada de imágenes (0,66 GB en BF16, tal cual la versión oficial) y una cabeza de salida junto con proyecciones de atención cuantizadas a 6 bits con rotación Hadamard (K6). Los pesos oficiales se publicaron en NVFP4 para los expertos enrutados de las capas 0-39, MXFP8 en las capas 40-47 y BF16 para el resto; según la model card, no existe una versión a precisión completa porque el modelo se entrenó en NVFP4.

La cuantización de esta compilación es data-free: no se aplicó ningún entrenamiento ni ajuste fino, solo una conversión de los valores exactos publicados. Los expertos enrutados se almacenan como códigos trellis emparejados a 2,5 bits por peso (código emparejado n 40), y la cabeza de salida y tres proyecciones de atención usan trellis de 6 bits con rotación Hadamard. Los embeddings y proyecciones restantes usan afinidad de 8 bits con grupo de tamaño 64, con escala y sesgo reajustados por mínimos cuadrados. Los routers, normas, pesos de convolución corta, escalas de recorte y proyecciones auxiliares se mantienen tal cual. El borrador DSpark incluido (5 capas, tamaño de bloque 8, cabeza de Markov de rango 256) se cuantiza en sus 36 lineales a 8 bits con grupo 64, permaneciendo 48 tensores en BF16.

## Capacidades

- Generación de texto conversacional y no conversacional.
- Entrada multimodal de texto e imágenes (pipeline `image-text-to-text`).
- Razonamiento de múltiples pasos y soporte para agentes (la evaluación de fidelidad incluye llamadas a herramientas).
- Énfasis multilingüe: la evaluación cubre inglés, japonés, coreano y ocho idiomas europeos adicionales.
- Generación de código (evaluada en la tabla de fidelidad con 4,703 tokens del borrador por ronda, el valor más alto tras las llamadas a herramientas).
- Decodificación especulativa integrada mediante el borrador DSpark, con tamaño de bloque 8 y cabeza de Markov de rango 256.
- Modo de pensamiento mediante etiquetas think (mencionado en los tags del modelo base como relación de cuantización; los detalles operativos no están disponibles).
- Soporte de llamadas a herramientas y funciones (evaluado en la tabla de fidelidad con 6,322 tokens del borrador por ronda).

## Casos de uso

- Atención al cliente automatizada en Mac de gama alta: con una ventana de 262.144 tokens (ampliable a 1.048.576), el modelo puede mantener conversaciones multi-turno con historiales extensos y documentos de referencia, siempre que se ejecute sobre M5 Ultra con 256 GB o más.
- Generación de código asistida: la evaluación de código muestra 4,703 tokens del borrador por ronda (frente a 4,682 de la versión original), lo que indica que la cuantización apenas degrada el rendimiento en tareas de programación; adecuado para autocompletado y revisión en estaciones de trabajo Apple de gama alta.
- Agentes con llamadas a herramientas: la tabla de fidelidad reporta 6,322 tokens del borrador por ronda en llamadas a herramientas (frente a 6,267 del original), el mejor resultado de la evaluación, lo que respalda flujos de agente con múltiples pasos.
- Análisis de documentos con imágenes: la torre de visión en BF16 (0,66 GB) permite procesar capturas, diagramas o páginas escaneadas junto con texto, con la ventana de contexto larga para documentos extensos.
- Traducción y procesamiento multilingüe: la evaluación cubre japonés, coreano y ocho idiomas europeos, con degradación controlada (KLD de +0,0190 en japonés y +0,0189 en coreano frente a la versión original).
- Prototipado de investigación en cuantización: la compilación incluye 768 registros de manifiestos de codificación (`encode-manifests/Q2.5T/`) con fuente, código y error de cada experto, útil para estudiar el impacto de la cuantización trellis a 2,5 bits.
- Evaluación de decodificación especulativa: el borrador DSpark integrado permite medir tokens por ronda en distintos dominios (texto, código, herramientas) sin necesidad de infraestructura adicional.

## Benchmarks y rendimiento

Los datos disponibles corresponden a métricas de fidelidad de la cuantización medidas contra la versión oficial de Inkling 2 Small, no a benchmarks académicos estándar (MMLU, HumanEval, GSM8K). Se indican a continuación:

| Texto | KLD sobre el suelo (suelo) | Top-1 (puntos) | Tokens del borrador por ronda, greedy / sampled (versión original) |
|---|---:|---:|---|
| Inglés | +0,0284 (0,0135) | -2,92 | 2,307 / 1,769 (2,251 / 1,777) |
| Japonés | +0,0190 (0,0088) | -2,26 | 2,966 / 2,317 (2,909 / 2,306) |
| Coreano | +0,0189 (0,0075) | -2,11 | 2,717 / 2,222 (2,644 / 2,208) |
| Idiomas europeos (8) | +0,0357 (0,0156) | -2,75 | 1,987 / 1,738 (1,949 / 1,728) |
| Código | +0,0190 (0,0095) | -1,42 | 4,703 / 4,273 (4,682 / 4,295) |
| Llamadas a herramientas | +0,0083 (0,0053) | -0,86 | 6,322 / 5,213 (6,267 / 5,224) |

Según la model card, los tokens del borrador por ronda se mantienen dentro de 0,08 (greedy) y 0,03 (sampled) de la versión original en todas las filas. La ventana de evaluación es de 1.024 tokens de texto.

## Requisitos de hardware

- Memoria: el paquete ocupa 192,22 GB en disco; los pesos de texto residentes en la carga son 189,67 GB (medido en M5 Ultra). El borrador añade 2,02 GB y la torre de visión 0,66 GB cuando se activan imágenes.
- Hardware obligatorio: Mac con M5 Ultra y 256 GB de memoria unificada o más. Cualquier otro Mac rechaza la carga según la model card.
- Contexto máximo: en M5 Ultra con 256 GB y el mayor presupuesto de memoria, el motor admite los 262.144 tokens completos, o 1.048.576 con la opción 1M.
- Motor de inferencia: R.E.V.I.S. v1.3.7 o superior; Q.E.L.V.A.R.I. gestiona la carga frente al presupuesto de memoria e informa del contexto que cabe. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- GPU consumer: no aplicable; el formato trellis emparejado y la codificación de la cabeza y proyecciones de atención requieren el motor específico y el hardware indicado.
- Latencia y throughput: no disponibles (solo se reportan tokens del borrador por ronda en la evaluación de fidelidad).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling2-Small-Q2.5T | MoE, 384 expertos/capa, 8 activos; 189,67 GB residentes | 262.144 (1.048.576 opcional) | Apache 2.0 | macOS, M5 Ultra 256 GB, R.E.V.I.S. ≥1.3.7 | Cuantización data-free a 2,5 bits trellis |
| Inkling 2 Small (original) | MoE, 384 expertos/capa, 8 activos; 48 capas, oculto 4.608 | 262.144 (1.048.576 opcional) | Apache 2.0 | Hugging Face (`thinkingmachines/Inkling-2-Small`) | Pesos en NVFP4/MXFP8/BF16; sin versión a precisión completa |
| Otros modelos MoE comparables | no disponible | no disponible | no disponible | no disponible | No se han encontrado alternativas de la misma categoría en la información proporcionada |

## Limitaciones y advertencias

- Compatibilidad muy restringida: solo funciona en Mac con M5 Ultra y 256 GB o más mediante R.E.V.I.S. v1.3.7+; cualquier otro Mac rechaza la carga. No es desplegable en Linux, GPU NVIDIA/AMD ni otros entornos.
- El formato trellis emparejado y la codificación de la cabeza y proyecciones de atención impiden el uso con motores estándar (vLLM, llama.cpp, Ollama, TGI).
- La cuantización introduce pérdida medible frente a la versión original: KLD de +0,0284 en inglés sobre un suelo de 0,0135 y -2,92 puntos de top-1; en idiomas europeos el KLD es de +0,0357 sobre un suelo de 0,0156.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación; como modelo generativo, sigue expuesto a este riesgo.
- Sesgos conocidos: no disponibles.
- Idiomas: la ficha del modelo no declara la lista oficial de idiomas soportados; la evaluación de fidelidad cubre inglés, japonés, coreano y ocho idiomas europeos, pero el rendimiento fuera de esos idiomas no está verificado.
- Restricciones de licencia: Apache 2.0 según la declaración del autor de la cuantización, que remite a la licencia de la versión original de Thinking Machines Lab; el autor de la cuantización no reclama propiedad sobre el modelo.
- No es un ajuste fino: no se aplicó entrenamiento de ningún tipo; es una conversión de los pesos publicados.
- La versión original se entrenó en NVFP4 y no existe una versión a precisión completa, por lo que la referencia de fidelidad es la versión publicada, no una versión de precisión total.
- En producción, el uso de la opción de 1M de contexto depende del presupuesto de memoria; en M5 Ultra con 256 GB debe validarse la carga concreta con el motor.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Inkling2-Small-Q2.5T
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Repositorio de licencia: `LICENSE` en el repositorio de Hugging Face
- Modelo base, revisión fuente: `885d78bfca61a7e9a498e33cfa7ad35850533b8c`
- Manifiestos de codificación: `encode-manifests/Q2.5T/` (768 registros)
- Borrador DSpark: `drafts/Inkling2-Small-DSpark-Q8/`
