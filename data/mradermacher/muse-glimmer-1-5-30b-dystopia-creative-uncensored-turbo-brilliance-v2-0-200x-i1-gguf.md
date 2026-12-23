# mradermacher/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-i1-GGUF es el repositorio de cuantizaciones GGUF, generadas con método i1 (imatrix), del modelo base DavidAU/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x. El trabajo de cuantización lo firma mradermacher, un publicador conocido de cuantizaciones GGUF para llama.cpp. El modelo base es un ajuste fino (finetune) de 27.854.794.240 parámetros con etiquetas que lo describen como dense, uncensored y abliterated, con soporte declarado para modos de instrucción, razonamiento y agentes.

La relevancia de este repositorio es práctica: ofrece el modelo en formato GGUF con cuantizaciones de distintos tamaños (desde IQ1/IQ2 hasta Q6_K), lo que permite ejecutarlo en GPUs de consumo y en CPU mediante llama.cpp, Ollama o LM Studio. El modelo está orientado a generación creativa, escritura de ficción, roleplay y casos de uso generales, con un enfoque explícitamente sin censura. El repositorio incluye además un archivo imatrix para quien quiera generar sus propias cuantizaciones.

Conviene señalar que la información disponible es escasa: la model card del repositorio de cuantización no documenta arquitectura interna, datos de entrenamiento, benchmarks ni longitud de contexto, y las etiquetas del Hub mezclan términos contradictorios ("dense" y "Mixture of Experts"), por lo que los datos no verificables se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetas contradictorias: "dense" y "Mixture of Experts") |
| Parámetros totales | 27.854.794.240 (metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1/imatrix: Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base usa bfloat16 según etiquetas |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base. Las etiquetas del Hub incluyen simultáneamente "dense" y "Mixture of Experts" / "MOE", lo que impide determinar con rigor si se trata de un transformer denso o de una arquitectura MoE; el número de parámetros totales (27,85 mil millones) es el único dato cuantitativo disponible. El modelo base procede de DavidAU y se describe como un finetune con ajuste "abliterated" (eliminación de direcciones de rechazo en los pesos) y "uncensored".

Tampoco hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Las etiquetas mencionan "Turbo-Brilliance V 2.0", 54 modos de instrucción, 54 modos de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento Xhigh, además de constructos de IA (15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs), pero no se documenta cómo se implementan ni qué significan técnicamente. El repositorio de cuantización en sí no aporta innovaciones de arquitectura: su única contribución técnica es la generación de cuantizaciones GGUF con imatrix mediante el método i1, que emplea una matriz de importancia calculada sobre un corpus de calibración para reducir la pérdida de perplejidad en cuantizaciones de baja precisión.

## Capacidades

- Generación de texto en inglés, orientada a escritura creativa, ficción, relatos y roleplay (etiquetas: creative writing, story, fiction, roleplaying, all genres).
- Modos de instrucción y razonamiento declarados en las etiquetas (instruct, low/high/Xhigh reasoning, thinking), si bien no se documenta su funcionamiento.
- Soporte declarado de herramientas y agentes (tags: tools, agents, harness), sin documentación de la interfaz.
- Capacidad de visión: la model card indica "This is a vision model", con archivos mmproj en el repositorio estático, aunque el repositorio i1 no los incluye.
- Modo "coder" mencionado en etiquetas; sin datos de rendimiento en programación.
- Comportamiento sin censura y "abliterated": el modelo está ajustado para reducir rechazos.
- Multilingüe: no disponible; solo se declara inglés.

## Casos de uso

- Escritura creativa y ficción: el modelo está explícitamente ajustado para narrativa de todos los géneros, con modos de instrucción y razonamiento que permiten controlar el estilo de generación en tareas de redacción larga.
- Roleplay y personajes conversacionales: las etiquetas de roleplaying y los constructos de IA sugieren un ajuste orientado a mantener personajes y conversaciones multi-turno, útil en prototipos de asistentes con personalidad.
- Generación de guiones y brainstorming: los constructos "Brainstorm AI Construct" y "Brainstorm Business AI Construct" apuntan a sesiones de ideación, donde el modelo puede proponer múltiples variantes de una idea en una sola pasada.
- Asistencia a agentes y tool calling: el etiquetado de tools, agents y harness permite integrarlo en pipelines de agentes que requieran llamadas a funciones, siempre que se valide el formato de tool calling en pruebas propias.
- Experimentación con modelos sin censura: útil para investigación sobre alineación, comportamiento de modelos abliterated y evaluación de sesgos, comparando respuestas frente a versiones alineadas.
- Despliegue local en hardware de consumo: al estar en GGUF con cuantizaciones desde IQ1 hasta Q6_K, permite ejecutar el modelo en equipos con 16-24 GB de VRAM o incluso en CPU, para pruebas offline y prototipado sin coste de API.
- Generación de código en entornos creativos: el modo coder declarado permite usarlo como asistente de programación en proyectos personales, aunque sin benchmarks que respalden su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización. Con Q4_K_M (aproximadamente 16-17 GB para un modelo de ~28B) se requieren unos 18-20 GB de VRAM; con Q6_K, alrededor de 23-25 GB; con cuantizaciones IQ2/IQ3, entre 10 y 13 GB.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB, suficiente para Q4_K_M y Q5_K_M), RTX 3090 (24 GB), RTX 4080 (16 GB, para Q3/Q4 de menor tamaño).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB con Q3_K_M o IQ3; en GPUs de 12 GB solo con IQ2/IQ1, con pérdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y cualquier runtime compatible con GGUF; el repositorio está marcado como "endpoints_compatible". Para el modelo base en bfloat16 se requiere transformers y hardware de mayor capacidad (más de 56 GB de VRAM).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-i1-GGUF | 27,85B | No disponible | Apache 2.0 | GGUF (i1) | Cuantización de un finetune uncensored/abliterated |
| Modelo base DavidAU/Muse-Glimmer-1.5-30B-...-200x | 27,85B | No disponible | Apache 2.0 | bfloat16 | Versión original sin cuantizar |
| Repositorio estático mradermacher/...-GGUF | 27,85B | No disponible | Apache 2.0 | GGUF (estático) | Cuantizaciones estáticas, incluye mmproj de visión |
| Alternativas de ~30B en GGUF (p. ej. familia Qwen/Llama) | No disponible | No disponible | Variable | GGUF | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; un modelo "uncensored" y "abliterated" tiende a producir contenido que otros modelos rechazarían, con riesgo de sesgos y contenido inapropiado.
- Riesgo de alucinación: no evaluado; sin benchmarks ni documentación de entrenamiento no puede estimarse su fiabilidad factual.
- Limitaciones de contexto o idioma: solo se declara inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es un finetune de autoría de DavidAU cuyas condiciones adicionales no se detallan en esta ficha.
- Caveats para producción: las etiquetas del Hub mezclan términos contradictorios (dense vs. MoE) y promesas no verificadas (54 modos, constructos AGI); no hay benchmarks, ni ficha de datos de entrenamiento, ni documentación de tool calling. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria. No se recomienda su uso en producción sin evaluación propia.
- El repositorio i1 no incluye los archivos mmproj de visión; para capacidades de imagen hay que acudir al repositorio estático.

## Enlaces

- Repositorio Hugging Face (i1 GGUF): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-i1-GGUF
- Repositorio estático GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF
- Modelo base: https://huggingface.co/DavidAU/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x
- Lista de descargas del modelo: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-i1-GGUF
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
