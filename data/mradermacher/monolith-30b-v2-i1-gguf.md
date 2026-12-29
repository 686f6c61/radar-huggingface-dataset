# mradermacher/Monolith-30B-v2-i1-GGUF

## Resumen

Monolith-30B-v2-i1-GGUF es la recopilación de cuantizaciones GGUF con calibración imatrix que mradermacher publica del modelo Monolith-30B-v2 de albertogp. El modelo base es un modelo de 30.000 millones de parámetros orientado a código, ingeniería de software, uso agéntico y tool calling, con licencia Apache 2.0 y entrenado únicamente en inglés según los metadatos de la model card. Esta versión GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y sus derivados, algo inviable con los pesos completos en precisión original.

Está disponible desde el 26 de diciembre de 2026 y acumula unas 7.000 descargas. El repositorio ocupa 303,4 GB porque agrupa todas las variantes de cuantización (desde i1-IQ1_S de 6,6 GB hasta i1-Q6_K de 23,0 GB), no porque una sola de ellas tenga ese tamaño. La model card indica que el modelo base es multimodal (visión), y que los ficheros mmproj, si existen, se publican en el repositorio hermano de cuantizaciones estáticas `mradermacher/Monolith-30B-v2-GGUF`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (deducido del tag `transformers` y del pipeline conversacional; detalles de arquitectura no disponibles) |
| Parámetros totales | 30B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | no disponible (sin indicios de MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; además se ofrece el fichero imatrix y cuantizaciones estáticas en repositorio aparte |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas y ponderadas imatrix); repo base en formato de transformers |
| Pipeline | no disponible (tags `conversational` y `endpoints_compatible`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, atención, sistemas de normalización ni contexto máximo). Los tags de la model card apuntan a un transformer de 30B afinado para código, con señales de entrenamiento por QLoRA (tag `unsloth`, `qlora`) seguido de una fase de DPO (tag `dpo`), lo que indica un ajuste supervisado y posterior alineación por preferencias, no un entrenamiento desde cero documentado. Los tags `muse-glimmer`, `frontiercode` y `monolith` parecen referirse a los conjuntos de datos o pipelines de entrenamiento empleados, aunque no se describe su composición.

En cuanto a esta publicación concreta, mradermacher aplica cuantización ponderada con fichero imatrix (versión de cuantización 2, tensores de salida cuantizados, conversión desde HF), la técnica estándar de llama.cpp para asignar precisión desigual por tensor y reducir la degradación en modelos de tamaño medio. La model card también señala que el modelo base es de visión y que los ficheros mmproj, si existen, no están en este repositorio imatrix sino en `mradermacher/Monolith-30B-v2-GGUF`. No hay datos sobre decodificación especulativa, atención lineal ni otras innovaciones.

## Capacidades

- Generación de texto conversacional en inglés.
- Programación y tareas de ingeniería de software (tags `code`, `software-engineering`).
- Uso agéntico y razonamiento multi-paso (tag `agentic`).
- Llamada a herramientas y funciones (tag `tool-calling`), con `endpoints_compatible` para servidores compatibles con API.
- Capacidad multimodal de visión en el modelo base, condicionada a que se use el mmproj publicado en el repositorio estático.
- Ajuste por preferencias (DPO) para respuestas alineadas.
- Sin datos disponibles sobre modo de razonamiento explícito, audio, matemáticas especializadas ni capacidades multilingües más allá del inglés.

## Casos de uso

- Asistente de programación local: cargando la variante Q4_K_M (17,0 GB) en llama.cpp o LM Studio, el modelo genera parches y explica código sin salir de la máquina del desarrollador, gracias a su afinado específico en código y a que toda la pila GGUF funciona sin GPU de datacenter.
- Agente de CI/CD con tool calling: por su entrenamiento en llamada a herramientas, puede integrarse en un servidor compatible con endpoints (por ejemplo llama.cpp server o vLLM con GGUF) para revisar PRs, consultar API internas y ejecutar tareas encadenadas de varios pasos.
- Evaluación de arquitectura en portátil con 16 GB de RAM: la variante IQ4_XS (15,3 GB) o Q4_K_S (16,2 GB) permite ejecutar un 30B en CPU/GPU híbrida, una opción útil para equipos sin GPU dedicada.
- Servidor de desarrollo en una RTX 4090 (24 GB): la variante Q5_K_M (19,9 GB) o Q6_K (23,0 GB) deja margen para el contexto y ofrece calidad casi equivalente al modelo completo, adecuado para entornos de pruebas internos.
- Automatización de tareas de ingeniería con presupuesto de memoria mínimo: con i1-IQ2_XS (8,8 GB) o i1-IQ3_XXS (11,2 GB) el modelo cabe en GPUs de 12 GB, sacrificando calidad a cambio de coste bajo en entornos de staging.
- Extracción y resumen de análisis de imagen en pipelines de documentación técnica, si se combina el GGUF con el mmproj del repositorio estático y un runtime que soporte visión GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM de inferencia según cuantización (el tamaño del fichero es una aproximación al consumo de memoria de pesos; hay que sumar el KV cache y el overhead):
  - i1-IQ1_S: 6,6 GB; i1-IQ2_XS: 8,8 GB; i1-IQ3_XXS: 11,2 GB.
  - i1-IQ4_XS: 15,3 GB; i1-Q4_K_M: 17,0 GB; i1-Q5_K_M: 19,9 GB; i1-Q6_K: 23,0 GB.
- GPU recomendadas: el modelo base completo precisaría GPUs de 80 GB o múltiples GPUs; esta publicación GGUF está pensada para GPUs de consumo y semiprofesionales.
  - RTX 4090 (24 GB): Q5_K_M o Q6_K con contexto corto.
  - RTX 4080 / 4070 Ti (16 GB): Q4_K_S de 16,2 GB queda muy justo; IQ4_XS (15,3 GB) es más realista.
  - RTX 4060 Ti 16 GB, RTX 3060 12 GB y equipos de 16-32 GB de RAM: IQ3_XXS a IQ4_XS con descarga parcial a RAM.
- Cabe en GPU de consumo: sí, desde ~8 GB (IQ2_XS) hasta 24 GB (Q6_K).
- Opciones de despliegue: llama.cpp y servidores compatibles (llama.cpp server, LM Studio, Ollama con importación manual del GGUF, KoboldCpp). Por los tags `endpoints_compatible` y `conversational`, el modelo está pensado para endpoints de chat; no hay soporte documentado de vLLM para GGUF en esta ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de 30B orientados a código. Como referencia de escalón de hardware solo puede indicarse que las variantes Q4_K_S y Q4_K_M (16-17 GB) ocupan un rango de memoria equivalente a cuantizaciones Q4 de modelos de 30B estándar, sin datos de rendimiento comparativo.

## Limitaciones y advertencias

- Idioma: solo inglés declarado; el uso en castellano puede degradar la calidad y no está garantizado.
- Contexto: longitud máxima no documentada; no debe asumirse un contexto largo.
- Alucinaciones: sin benchmarks publicados no hay evaluación de fiabilidad; el uso agéntico en producción requiere supervisión y validación de llamadas a herramientas.
- Calidad de las cuantizaciones muy bajas: IQ1_S, IQ1_M y Q2_K_S están etiquetadas por el propio cuantizador como "for the desperate" o "very low quality"; no son aptas para producción.
- Visión: la capacidad multimodal requiere el mmproj del repositorio estático; sin él, los ficheros de este repositorio solo cubren texto.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base albertogp/Monolith-30B-v2 y de los datasets con los que fue afinado.
- Recuento de parámetros no verificado: el nombre indica 30B, pero no hay confirmación independiente.
- Wrapper de cuantización: este repositorio es una derivación de terceros (mradermacher), no el modelo oficial; para reproducibilidad debe referenciarse el base `albertogp/Monolith-30B-v2`.

## Enlaces

- Repositorio GGUF imatrix: https://huggingface.co/mradermacher/Monolith-30B-v2-i1-GGUF
- Repositorio de cuantizaciones estáticas y mmproj: https://huggingface.co/mradermacher/Monolith-30B-v2-GGUF
- Modelo base: https://huggingface.co/albertogp/Monolith-30B-v2
- Página de descargas del cuantizador: https://hf.tst.eu/model#Monolith-30B-v2-i1-GGUF
- Guía de GGUF citada en la model card: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
