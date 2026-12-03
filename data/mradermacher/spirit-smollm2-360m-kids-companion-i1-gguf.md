# mradermacher/Spirit-SmolLM2-360M-Kids-Companion-i1-GGUF

## Resumen

Spirit-SmolLM2-360M-Kids-Companion-i1-GGUF es una recuantización en formato GGUF realizada por mradermacher a partir del modelo Spirit-SmolLM2-360M-Kids-Companion, publicado originalmente por SohaibBazaz. Se trata de un modelo conversacional de pequeno tamano (361.822.080 parametros, aproximadamente 360 millones) construido sobre la arquitectura SmolLM2 de Hugging Face, afinado para funcionar como acompanante infantil. El repositorio incluye unicamente pesos cuantizados, generados con el metodo imatrix (importance matrix) para preservar la calidad en regimenes de baja precision.

La relevancia de esta ficha radica en dos factores. Por un lado, el modelo base SmolLM2-360M es un transformer decoder-only compacto disenado para ejecutarse en hardware modesto, incluidos dispositivos de borde y CPU. Por otro, el caso de uso declarado (companero para ninos) introduce consideraciones eticas y de seguridad que conviene documentar con rigor antes de cualquier despliegue. El repositorio ocupa 5,7 GB en total, lo que refleja la presencia de multiples niveles de cuantizacion (desde IQ1_S hasta Q6_K) en un unico paquete.

No se dispone de informacion sobre licencia, idiomas soportados ni pipeline declarado en los metadatos de Hugging Face. El autor original del afinamiento es SohaibBazaz, mientras que mradermacher se limita a la conversion y cuantizacion. La fecha de creacion indicada en los metadatos es 2026-12-03.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM2-360M) |
| Parametros totales | 361.822.080 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo original se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es SmolLM2-360M, un transformer decoder-only de Hugging Face con atencion causal estandar y 361.822.080 parametros. Sobre esta base, el autor original (SohaibBazaz) realizo un afinamiento conversacional orientado a interaccion con ninos, segun indica el nombre del modelo. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o filtrado de seguridad especifico.

La contribucion de mradermacher consiste en la conversion a formato GGUF y la generacion de cuantizaciones con importance matrix (imatrix), una tecnica que pondera la perdida de precision segun la importancia de cada tensor, mejorando la fidelidad respecto a cuantizaciones uniformes en niveles bajos (IQ1, IQ2, IQ3). El repositorio incluye 24 variantes de cuantizacion, desde IQ1_S (la mas agresiva) hasta Q6_K (practicamente sin perdida apreciable). No se documentan innovaciones arquitectonicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogos sencillos y cercanos propios de un acompanante infantil.
- Razonamiento basico y respuesta a preguntas simples, limitado por el tamano del modelo (360M parametros).
- Capacidad multilingue no confirmada: no se especifican idiomas en los metadatos, aunque SmolLM2 se entrena principalmente en ingles.
- Soporte de tool calling o function calling: no disponible ni documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado; el tamano del modelo hace improbable un rendimiento fiable en tareas agenticas complejas.
- Modo thinking, vision o audio: no disponible.
- Ejecucion en CPU y dispositivos de bajos recursos gracias a las cuantizaciones GGUF de baja precision.

## Casos de uso

- Prototipado de asistentes conversacionales infantiles: el modelo puede emplearse para validar flujos de dialogo y tono en entornos de desarrollo antes de invertir en modelos mayores, dado su bajo coste computacional.
- Despliegue en dispositivos de borde sin GPU: las cuantizaciones IQ2 e IQ3 permiten ejecutar el modelo en Raspberry Pi o moviles mediante llama.cpp, util para demos offline de juguetes conectados.
- Educacion y lectura interactiva: integrado en una aplicacion de escritorio, puede generar respuestas breves y adaptadas a un publico infantil para actividades de cuentacuentos o preguntas guiadas.
- Investigacion sobre seguridad en modelos pequenos: sirve como banco de pruebas para estudiar como responden modelos de 360M afinados para ninos ante prompts adversarios.
- Evaluacion de tecnicas de cuantizacion: al ofrecer 24 variantes del mismo modelo, permite comparar sistematicamente la degradacion de calidad entre IQ1_S y Q6_K en tareas conversacionales.
- Generacion de texto creativo de baja latencia: en entornos con recursos limitados, puede producir respuestas cortas (rimas, adivinanzas, microcuentos) con latencia inferior a la de modelos mayores en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cuantizaciones Q4_K_M (aproximadamente 0,25-0,3 GB de pesos) y en torno a 0,5 GB en Q6_K; el resto hasta 5,7 GB del repo corresponde a todas las variantes juntas, no a una sola.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 3060, RTX 4090) es sobredimensionada; el modelo esta pensado para CPU.
- Cabe holgadamente en GPU consumer y en dispositivos integrados; tambien en CPU con 1-2 GB de RAM libre.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera decenas de tokens por segundo en CPU moderna con Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spirit-SmolLM2-360M-Kids-Companion-i1-GGUF | 361,8 M | no disponible | no disponible | GGUF | Afinado infantil, 24 cuantizaciones |
| SmolLM2-360M (base) | 361,8 M | 8.192 tokens (segun model card oficial) | Apache 2.0 | safetensors, GGUF | Modelo generalista de Hugging Face |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Mayor contexto y soporte multilingue |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Mayor capacidad pero mas recursos |

## Limitaciones y advertencias

- Modelo de 360M parametros: alta propension a alucinaciones, errores factuales y perdida de coherencia en conversaciones largas.
- Caso de uso infantil: no se documentan filtros de seguridad, moderacion ni evaluaciones de contenido apropiado para menores; su uso en produccion con ninos requiere auditoria previa y capas de moderacion externas.
- Licencia no disponible: no puede confirmarse el permiso para uso comercial; debe contactarse con el autor original antes de cualquier despliegue productivo.
- Idiomas no declarados: probable sesgo hacia el ingles; el rendimiento en castellano no esta verificado.
- Contexto no documentado: se desconoce la ventana efectiva tras el afinamiento, lo que limita el diseno de aplicaciones multi-turno.
- Cuantizaciones IQ1 e IQ2: degradacion notable de calidad; no recomendadas para uso final, solo para experimentacion extrema en hardware minimo.
- Repositorio con 0 descargas y 1 like: sin validacion comunitaria; el modelo no ha sido evaluado de forma independiente.
- Riesgo de sesgos heredados del dataset de afinamiento, no documentado por el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Spirit-SmolLM2-360M-Kids-Companion-i1-GGUF
- Modelo original: https://huggingface.co/SohaibBazaz/Spirit-SmolLM2-360M-Kids-Companion
- Modelo base SmolLM2-360M: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Repositorio llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
