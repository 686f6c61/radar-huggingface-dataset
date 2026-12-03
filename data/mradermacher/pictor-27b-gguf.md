# mradermacher/Pictor-27B-GGUF

## Resumen

Pictor-27B es un modelo de generación de imágenes basado en código, desarrollado originalmente por CodeImageGen y distribuido en formato GGUF por mradermacher. A diferencia de los modelos de difusión convencionales, Pictor genera imágenes produciendo código JavaScript que, al ejecutarse, dibuja la imagen resultante. Esta aproximación híbrida combina las capacidades de un modelo de lenguaje de 27.320.697.856 parámetros con un motor de renderizado basado en canvas o SVG.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas, y está orientado exclusivamente al idioma inglés según los metadatos disponibles. La versión aquí descrita es una cuantización estática realizada por mradermacher, que ofrece múltiples niveles de compresión (desde Q2_K hasta Q8_0) para facilitar el despliegue en hardware con recursos limitados.

La relevancia de esta ficha radica en que Pictor representa una alternativa no convencional dentro del ecosistema text-to-image: en lugar de muestrear latentes en un espacio de difusión, el modelo razona sobre la estructura visual y la traduce a instrucciones de dibujo ejecutables. Esto abre posibilidades interesantes para la generación de gráficos vectoriales, diagramas y contenido visual programático, aunque también introduce limitaciones específicas en cuanto a fidelidad fotográfica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base de Pictor-27B; detalles específicos no disponibles) |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Pictor-27B más allá de su naturaleza transformer y su enfoque de generación de imágenes basada en código. El modelo produce JavaScript como salida, que posteriormente se ejecuta para renderizar la imagen, lo que implica un entrenamiento orientado a la generación de código estructurado con semántica visual. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La versión distribuida por mradermacher es una cuantización estática (quantize_version 2, output_tensor_quantised 1) del modelo original en formato Hugging Face, convertida a GGUF. Adicionalmente, existe una versión con cuantizaciones ponderadas/imatrix en el repositorio Pictor-27B-i1-GGUF, que suele ofrecer mejor calidad por tamaño similar. No se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Generación de imágenes mediante código JavaScript ejecutable (code-based-image-generation).
- Generación de texto conversacional (etiqueta conversational en los metadatos).
- Producción de código JavaScript como formato intermedio para la síntesis visual.
- Capacidad de razonamiento estructurado para traducir descripciones textuales en instrucciones de dibujo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Generación de gráficos vectoriales programáticos: el modelo produce JavaScript que dibuja formas, lo que permite obtener salidas escalables y editables, adecuadas para iconos, logotipos simples y elementos de interfaz.
- Creación de diagramas y visualizaciones técnicas: al generar código, el resultado puede integrarse en pipelines que rendericen diagramas de flujo, esquemas o gráficos de datos de forma reproducible.
- Prototipado rápido de contenido visual para web: el JavaScript generado puede incrustarse directamente en aplicaciones web para renderizar imágenes bajo demanda sin depender de servicios externos de difusión.
- Generación de ilustraciones para documentación técnica: la naturaleza basada en código facilita la creación de figuras consistentes y versionables dentro de repositorios.
- Automatización de assets visuales en CI/CD: el código generado puede almacenarse, revisarse y renderizarse en pipelines automatizados, aportando trazabilidad frente a imágenes binarias opacas.
- Experimentación en investigación sobre modelos generativos no difusivos: Pictor sirve como banco de pruebas para estudiar la generación visual mediada por código y comparar su fidelidad frente a modelos de difusión.
- Despliegue en entornos con recursos limitados: las cuantizaciones GGUF (desde 11,3 GB en Q2_K) permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo, algo inviable con el modelo completo en precisión nativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~11,3 GB; Q3_K_S ~12,4 GB; Q3_K_M ~13,8 GB; Q3_K_L ~15,0 GB; IQ4_XS ~15,8 GB; Q4_K_S ~15,9 GB; Q4_K_M ~17,1 GB; Q5_K_S ~19,1 GB; Q5_K_M ~19,7 GB; Q6_K ~22,5 GB; Q8_0 ~29,1 GB.
- GPU recomendadas: para Q4_K_M o superiores, GPU con 24 GB o más (RTX 3090, RTX 4090, A5000); para Q8_0, A100 40 GB o H100; para cuantizaciones bajas, GPU de 16 GB pueden ser suficientes con offloading parcial.
- ¿Cabe en GPU de consumo? Sí, en cuantizaciones Q2_K a Q4_K_M en GPUs de 16-24 GB; Q5 y Q6 requieren 24 GB; Q8_0 requiere GPU profesional o offloading a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base es compatible con transformers. No se documenta soporte explícito de vLLM o TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pictor-27B (este) | 27,3 B | no disponible | Generación de imágenes vía código JavaScript | Apache 2.0 | GGUF y safetensors |
| Modelos de difusión text-to-image (p. ej. SDXL, FLUX) | variable (1-12 B típicamente) | N/A (no aplica) | Difusión latente | variable | safetensors, GGUF |
| Modelos de lenguaje para generación de código (p. ej. CodeLlama, Qwen-Coder) | 7-34 B | 16k-128k típicamente | Generación de código texto | variable | safetensors, GGUF |

La comparación directa es difícil porque Pictor ocupa una categoría híbrida: no es un modelo de difusión puro ni un generador de código convencional. Frente a modelos de difusión, Pictor ofrece salidas editables y programáticas pero probablemente menor fidelidad fotográfica; frente a generadores de código, añade semántica visual específica. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse presumiblemente con datos en inglés, puede reflejar sesgos culturales y visuales de ese dominio.
- Riesgo de alucinación: como modelo generativo de código, puede producir JavaScript inválido o que no renderice la imagen esperada; requiere validación y ejecución en entorno controlado.
- Limitaciones de contexto o idioma: soporte exclusivo de inglés según los metadatos; no se especifica la longitud de contexto, lo que limita la planificación de prompts largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, debe verificarse la licencia del modelo base original en CodeImageGen/Pictor-27B.
- Caveats para producción: la ejecución de JavaScript generado por un modelo introduce riesgos de seguridad (código arbitrario); es imprescindible sandboxing. La calidad de las cuantizaciones bajas (Q2_K, Q3_K_M marcada como "lower quality") puede degradar notablemente la salida. El tamaño del repo (190,7 GB) implica requisitos de almacenamiento considerables si se descargan todas las variantes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Pictor-27B-GGUF
- Modelo base: https://huggingface.co/CodeImageGen/Pictor-27B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Pictor-27B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Pictor-27B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
