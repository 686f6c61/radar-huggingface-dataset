# mradermacher/Qwen3.8-27B-abliterated-erotic-pt-i1-GGUF

## Resumen

`mradermacher/Qwen3.8-27B-abliterated-erotic-pt-i1-GGUF` es una recopilación de cuantizaciones GGUF (formato i1, generadas con imatrix) de un modelo derivado de la familia Qwen, según apunta su nombre: un modelo de aproximadamente 27.000 millones de parámetros, aparentemente afinado para contenido erótico, con la censura aplicada mediante la técnica de "abliteration". El repositorio lo publica el usuario mradermacher, conocido por convertir y cuantizar modelos de terceros al formato GGUF para su uso con llama.cpp y familia.

El modelo base declarado es `feng-ai-1022/Qwen3.8-27B-abliterated-erotic-pt`, y las cuantizaciones se han producido con la metodología "i1" (imatrix) de mradermacher, que calibra los niveles de cuantización con datos de importancia de pesos. El repositorio etiquetado ocupa 91,8 GB e incluye múltiples niveles de cuantización, desde IQ1/Q2 hasta Q6_K, lo que permite desplegarlo en hardware muy dispar.

La ficha se redacta con la información disponible en el Hub, que es escasa: no se publican benchmarks, número de tokens de entrenamiento, licencia explícita ni idiomas soportados. Su relevancia prática es limitada a nichos concretos (generación creativa sin filtros, investigación sobre ablación de mecanismos de rechazo), y su uso en producción presenta numerosos caveats legales y de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida del linaje Qwen; no confirmada en la ficha) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 25 variantes GGUF: Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix "i1"); el modelo base y el origen parecen ser safetensors en formato HF (`convert_type: hf`) |
| Tamano del repositorio | 91,8 GB |
| Pipeline | no disponible |
| Etiquetado | gguf, endpoints_compatible, imatrix, conversational, not-for-all-audiences |

## Arquitectura y entrenamiento

Según los metadatos de la model card, el modelo es una conversión a GGUF (`convert_type: hf`) de `feng-ai-1022/Qwen3.8-27B-abliterated-erotic-pt`, y las cuantizaciones se han generado con la versión 2 del flujo de cuantización de mradermacher (`quantize_version: 2`), empleando tablas de importancia (imatrix) para afinar los niveles de precisión de los pesos. El nombre indica que se trata de un modelo de la familia Qwen con etiqueta "3.8-27B", pero la ficha no incluye detalles de arquitectura (cabezas de atención, capas, ventana de contexto), ni el número de tokens de entrenamiento, ni si se emplearon técnicas de RLHF/DPO.

En cuanto a las innovaciones del proceso de derivación, la técnica de "abliteration" consiste en identificar y modificar direcciones en el espacio oculto asociadas al rechazo de peticiones, de modo que el modelo pierda parte de sus mecanismos de negativa a responder. El sufijo "-erotic-pt" sugiere un ajuste fino posterior orientado a contenido erótico, con alguna forma de fine-tuning (pre-training o post-training, no especificado). No hay información pública sobre composición del dataset, tamaño del conjunto de ajuste o protocolo de alineación en el Hub.

## Capacidades

- Generación de texto de tipo conversacional y creativo, orientada específicamente a contenido erótico y sin filtros de rechazo (según el nombre y las etiquetas del modelo).
- Conversación multi-turno (etiqueta `conversational`).
- Compatible con endpoints de la API de inferencia (`endpoints_compatible`), es decir, puede servirse mediante la infraestructura de endpoints del Hub.
- Generación de código y razonamiento: no confirmado en la información proporcionada; al proceder de la familia Qwen podría heredar capacidades generales, pero no hay confirmación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingüe: no disponible (no se enumeran idiomas soportados).
- Modo "thinking": no disponible en la ficha del autor.
- Visión o audio: no disponible (solo conversacional y texto).
- Capacidad de cuantización propia: al estar disponible en 25 niveles de GGUF, permite ajustar el equilibrio entre calidad y consumo de memoria en hardware de consumidor.

## Casos de uso

- Generación narrativa de ficción para adultos en entornos controlados: el modelo está afinado para contenido erótico y, al estar "abliterado", no aplica las negativas habituales de los modelos alineados. Se usaría con un frontend de chat (text-generation-webui, llama.cpp server) detrás de un sistema de autenticación y edad verificada.
- Despliegue local en GMK o workstation con llama.cpp: al existir cuantizaciones desde IQ1 hasta Q6_K, se puede ejecutar en una GPU de 24 GB (con Q4_K_M o inferior) o incluso en CPU mediante Q2/IQ2, sacrificando calidad por cobertura.
- Servicio de rol conversacional (chat de "personaje"): la etiqueta `conversational` y el formato de pesos permiten integrar el modelo en pipelines de chat con template de conversación y system prompts largos.
- Investigación sobre mecanismos de rechazo y "abliteration": útil para estudios de seguridad comparando el comportamiento del modelo con su base Qwen alineada (hay que reproducir el modelo base no abliterado para la comparación).
- Evaluación de la calidad de cuantizaciones imatrix en modelos de 27 B: las 25 variantes publicadas permiten medir la degradación de perplejidad y coherencia según el nivel de cuantización, como referencia para elecciones de despliegue.
- Pruebas de reproductibilidad y auditoría de modelos de terceros: el repositorio documenta el origen (`feng-ai-1022/Qwen3.8-27B-abliterated-erotic-pt`) y el proceso de cuantización, lo que facilita auditar cadenas de procedencia en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (inferencia, pesos + KV cache):
  - Q6_K: ~22-24 GB de VRAM; requiere GPU de 24 GB (RTX 4090) o A6000/A100.
  - Q4_K_M: ~16-18 GB; cabe en RTX 4080/4090 (24 GB) con margen para contexto.
  - Q3_K_M / IQ3: ~12-14 GB; cabe en RTX 3090/4090 y en GPUs de 16 GB.
  - IQ2 / Q2_K: ~8-11 GB; puede ejecutarse en RTX 3070/4060 Ti (8-16 GB) o en CPU con llama.cpp.
  - IQ1 / Q1_S: ~4-6 GB; pensadas para hardware muy limitado, con pérdida de calidad notable.
- GPU recomendadas: A100 40/80 GB, H100 (para servirlo en fp16/bf16 o cuantizaciones altas con mucho contexto), A6000 (48 GB), RTX 4090 (24 GB) para Q4-Q6.
- Cabe en GPU de consumidor: sí, en RTX 3090/4090 (24 GB) con Q4_K_M; en GPUs de 12-16 GB con Q3/Q2; en 8 GB con IQ2/IQ1.
- Opciones de despliegue: llama.cpp, llama-server (compatible con endpoint OpenAI), Ollama (importando GGUF), text-generation-webui, vLLM (con soporte GGUF/awq limitado; se recomienda safetensors originales), KoboldCpp (orientado a narrativa).
- Latencia y throughput estimados: no disponibles en la información proporcionada; en RTX 4090 con Q4_K_M es razonable esperar decenas de tokens por segundo, pero no se publica ningún número.
- Tamaño del repositorio: 91,8 GB, por lo que descargar todas las cuantizaciones requiere espacio en disco; conviene descargar solo el archivo GGUF elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.8-27B-abliterated-erotic-pt-i1-GGUF) | ~26,9 B | no disponible | no disponible | GGUF (25 cuantizaciones) en HF | Abliterado + fine-tune erótico |
| Modelo base declarado: `feng-ai-1022/Qwen3.8-27B-abliterated-erotic-pt` | ~26,9 B | no disponible | no disponible | safetensors en HF | Origen de las cuantizaciones |
| Qwen3 27B / 32B (oficial de Qwen) | ~27-32 B | según versión (típico 32k-128k en la familia Qwen) | Apache 2.0 (en familia Qwen) | safetensors, GGUF de terceros | Base alineada con filtros de seguridad |
| mradermacher i1-GGUF de modelos Qwen equivalentes | ~27-32 B | igual que el base | heredada del base | GGUF | Misma metodología i1 |

La comparativa con benchmarks no puede realizarse porque no hay datos publicados para este modelo ni enlaces de evaluación verificables en la información disponible.

## Limitaciones y advertencias

- Contenido no apto para todo público: la etiqueta `not-for-all-adversaries`/`not-for-all-audiences` advierte de contenido sexual explícito. Requiere sistemas de verificación de edad y controles de acceso si se expone a terceros.
- Licencia no especificada: no se declara licencia en el Hub, lo que impide confirmar si el uso comercial está permitido. Es obligatorio consultar la licencia del modelo base (Qwen/Apache 2.0) y del repo de origen antes de cualquier uso comercial.
- Sesgos: un modelo abliterado y afinado en temáticas de género erótico puede presentar sesgos de género y estereotipos reforzados, y su alineación reducida aumenta el riesgo de respuestas ofensivas o problemáticas.
- Riesgo de alucinación elevado: la ablación de mecanismos de rechazo puede degradar la calibración y la disposición a admitir incertidumbre; no se recomienda para tareas de razonamiento crítico o factual.
- Contexto e idiomas no documentados: no se publica longitud de contexto ni lista de idiomas; el rendimiento multilingüe es incierto.
- Cuantizaciones extremas (IQ1/IQ2/Q2): la pérdida de calidad es notable y puede afectar a la coherencia, especialmente en modelos de 27 B. Para producción, usar Q4_K_M o superior.
- Procedencia del modelo base no verificable en la información disponible: `feng-ai-1022` no es el repositorio oficial de Qwen; el modelo no debe considerarse oficial ni auditado por Qwen.
- Despliegue en entornos con políticas de contenido (empresas, plataformas) puede violar sus condiciones; no usar como chatbot público orientado a menores ni sin moderación.
- No se han encontrado benchmarks ni auditorías de seguridad independientes.

## Enlaces

- Hugging Face (repo principal): https://huggingface.co/mradermacher/Qwen3.8-27B-abliterated-erotic-pt-i1-GGUF
- Modelo base declarado: https://huggingface.co/feng-ai-1022/Qwen3.8-27B-abliterated-erotic-pt
- Perfil del publicador (mradermacher): https://huggingface.co/mradermacher
- Repositorio de referencia para metodología imatrix i1 (mradermacher): no disponible en la información proporcionada
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada
