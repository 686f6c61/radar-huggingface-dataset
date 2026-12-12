# LatticeAG/LAT-SWE-1-9B-Preview

## Resumen

LAT-SWE-1-9B-Preview es un modelo de lenguaje especializado en ingeniería de software (SWE, *Software Engineering*) publicado por LatticeAG. Se distribuye en formato GGUF y está pensado para su ejecución en llama.cpp, con compatibilidad declarada con endpoints conversacionales. A pesar del sufijo "9B" en su nombre, los pesos en safetensors suman 36.379.587.712 parámetros totales, lo que sugiere una arquitectura de tipo mezcla de expertos (MoE) en la que solo una fracción de los parámetros estaría activa por token; el dato de parámetros activos no está disponible en la información proporcionada.

El modelo se apoya en la familia Qwen (etiqueta "qwen4") y emplea técnicas de *weight surgery*, es decir, modificación o recomposición de pesos sobre una base preentrenada para orientarla a tareas de código. Su licencia Apache 2.0 facilita el uso comercial, aunque el acceso al repositorio está restringido y requiere aceptar condiciones en Hugging Face. El repositorio ocupa 23,6 GB y acumula un interés muy limitado (21 descargas y 2 likes), lo que es coherente con su carácter de versión preliminar (*Preview*).

Por su enfoque en tareas de ingeniería de software, el modelo resulta relevante para equipos que necesitan un asistente de código ejecutable localmente con llama.cpp y con requisitos de licencia permisivos. No obstante, la escasez de documentación pública sobre arquitectura, datos de entrenamiento y benchmarks obliga a tratar cualquier evaluación como preliminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre base Qwen, según etiquetas; detalles no disponibles |
| Parametros totales | 36.379.587.712 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La información disponible indica que el modelo emplea una arquitectura de mezcla de expertos (MoE) construida sobre la familia Qwen, con la etiqueta "qwen4" como referencia de linaje. El número total de parámetros (36.379.587.712) es sustancialmente mayor que el "9B" que figura en el nombre, lo que refuerza la hipótesis de un diseño MoE con un subconjunto de expertos activos por token; sin embargo, no se especifica cuántos parámetros se activan en cada paso ni cuántos expertos componen la red.

El proceso de entrenamiento se describe mediante la etiqueta "weight surgery", que apunta a una adaptación o reconfiguración de pesos a partir de un modelo base en lugar de un entrenamiento desde cero. No se han publicado datos sobre el volumen de tokens utilizados, la composición del corpus, la presencia de fases de RLHF o DPO, ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto y código orientada a tareas de ingeniería de software, según la especialización declarada en el nombre del modelo.
- Formato conversacional, con compatibilidad con endpoints de tipo chat.
- Ejecución local mediante llama.cpp gracias a la distribución en GGUF.
- Soporte de *tool calling* / *function calling*: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo *thinking*, visión, audio): no disponible.

## Casos de uso

- Asistente de código en local: el modelo puede desplegarse con llama.cpp en estaciones de trabajo de desarrollo para autocompletar y generar funciones, sin dependencia de servicios en la nube, gracias a su formato GGUF.
- Revisión de *pull requests*: integrado en un pipeline de CI, puede analizar diffs y generar comentarios sobre posibles errores o mejoras de estilo en el código modificado.
- Generación de pruebas unitarias: a partir de una función o módulo, el modelo puede producir esqueletos de tests que el equipo complete, reduciendo el trabajo repetitivo en proyectos con alta cobertura exigida.
- Refactorización asistida: puede proponer reescrituras de fragmentos de código para mejorar legibilidad o eliminar duplicación, con el desarrollador como revisor final.
- Documentación técnica automatizada: generación de docstrings y descripciones de API a partir del código fuente, útil en bases de código heredadas con documentación escasa.
- Chat de soporte para desarrolladores internos: al ser conversacional, puede responder preguntas sobre la base de código o sobre el uso de herramientas internas en un entorno controlado.
- Experimentación e investigación: su licencia Apache 2.0 y su formato GGUF permiten usarlo como base para estudios de ajuste fino o de cuantización sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 36.379.587.712 parámetros totales, una cuantización Q4 requeriría del orden de 20-24 GB de VRAM, y Q8 en torno a 36-40 GB; los valores exactos dependen de la proporción de expertos activos y del esquema de cuantización, que no se detalla.
- GPU recomendadas: A100 (40/80 GB) o H100 para ejecución en precisión alta; RTX 4090 (24 GB) podría alojar cuantizaciones Q4 si el modelo MoE mantiene un *footprint* reducido en memoria.
- ¿Cabe en GPU de consumo? Probablemente en RTX 4090 con cuantización Q4; en GPUs de 12-16 GB requeriría cuantizaciones más agresivas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y potencialmente otros runners compatibles con GGUF; vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LAT-SWE-1-9B-Preview | 36.379.587.712 | no disponible | Apache 2.0 | safetensors, GGUF | Gated en Hugging Face |
| Qwen2.5-Coder (familia) | 7B / 14B / 32B | hasta 128K en variantes | Apache 2.0 (mayoría) | safetensors, GGUF | Pública |
| DeepSeek-Coder-V2-Lite | 16B (2,4B activos) | 128K | DeepSeek License | safetensors, GGUF | Pública |

La comparación es orientativa: no se dispone de datos de rendimiento del modelo de LatticeAG que permitan una confrontación cuantitativa con las alternativas. La principal diferencia observable es el acceso restringido del modelo frente a la disponibilidad pública de las alternativas citadas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es *gated* y requiere aceptar condiciones en Hugging Face antes de la descarga, lo que añade fricción a la adopción.
- Documentación mínima: no hay información pública sobre datos de entrenamiento, contexto, idiomas ni parámetros activos, lo que dificulta evaluar su idoneidad en producción.
- Estado preliminar: la etiqueta *Preview* y el bajo número de descargas (21) sugieren que el modelo no ha sido validado de forma amplia por la comunidad.
- Riesgo de alucinación: al no disponer de benchmarks ni de evaluaciones publicadas, no puede descartarse un comportamiento alucinatorio en tareas de código, especialmente en APIs poco comunes.
- Sesgos: no disponible; no se han publicado análisis de sesgo.
- Limitaciones de idioma y contexto: no disponibles; no debe asumirse soporte multilingüe ni una ventana de contexto concreta.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones adicionales impuestas en el acceso restringido del repositorio.
- Herencia de la base Qwen: cualquier limitación de la familia original (sesgos de entrenamiento, restricciones de uso) podría propagarse al modelo derivado.

## Enlaces

- Hugging Face: https://huggingface.co/LatticeAG/LAT-SWE-1-9B-Preview
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
