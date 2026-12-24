# bartowski/armstrong64_Voidspark-26B-A4B-GGUF

## Resumen

Voidspark-26B-A4B es un modelo de fusión (merge) de tipo Mixture-of-Experts construido por armstrong64 a partir de cinco fine-tunes de Gemma 4 26B-A4B, con una cabeza de salida independiente (untied output head) injertada del modelo Irrlicht. La versión que aquí se documenta es la cuantización en GGUF realizada por bartowski mediante llama.cpp (release b13560) con matriz de importancia (imatrix), pensada para ejecución local y para despliegue compatible con endpoints.

El modelo está orientado a escritura creativa y roleplay conversacional: ficción guiada por personajes y charlas multi-turno con prompts de sistema. Adicionalmente declara soporte de entrada multimodelo (texto, imagen y audio) mediante un fichero mmproj, así como formato de prompt con declaración de herramientas (tool calling).

Su relevancia estriba en que ofrece un checkpoint de arquitectura MoE de 26B-A4B con activación dispersa (unos 4B activos) en cuantizaciones que van desde 15 GB hasta 52 GB, lo que permite desplegarlo en GPUs de consumo en los formatos de 4 bits. El repositorio tiene 443,3 GB y contabiliza 0 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer, derivada de Gemma 4 26B-A4B; fusión de cinco fine-tunes con cabeza de salida independiente (untied head) procedente de Irrlicht |
| Parámetros totales | 25.971.339.550 (metadatos del Hub); 27B según la model card del checkpoint fuente |
| Parámetros activos | A4B (aproximadamente 4B activos por token, según la nomenclatura del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, IQ4_NL, Q4_1, Q4_0, IQ4_XS, Q3_K_L e IQ3_M (imatrix) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (generados con llama.cpp b13560); fichero mmproj adicional para multimodalidad |
| Pipeline declarado | any-to-any |
| Decodificación especulativa | No |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma 4 26B-A4B, un transformer con mezcla de expertos en el que solo una fracción reducida de parámetros (del orden de 4B) se activa por token. Sobre esa base, armstrong64 realizó una fusión de cinco fine-tunes de Gemma 4 mediante mergekit y sustituyó la cabeza de salida por una cabeza independiente (untied) tomada del modelo Irrlicht, un cambio que afecta al vocabulario de salida y que puede influir en el estilo de generación.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre si hubo etapas de RLHF o DPO. Las cuantizaciones de bartowski emplean imatrix calculada con llama.cpp b13560, lo que preserva mejor la calidad en los formatos de baja precisión, aunque no hay datos publicados de evaluación que cuantifiquen la pérdida.

## Capacidades

- Generación de texto orientada a ficción y roleplay conversacional con prompts de sistema y turnos usuario/modelo.
- Formato de prompt propio de Gemma 4 con canales (incluido canal de pensamiento) y soporte de declaración de herramientas (tool calling) en el prompt de sistema.
- Multimodalidad declarada: entrada de texto, imagen y audio si se acompaña del fichero mmproj.
- Conversación multi-turno con roles diferenciados.
- Escritura creativa en estilos y voces de personaje (objetivo declarado del merge).
- No se ha documentado soporte específico de agentes multi-paso ni modo thinking más allá del canal de pensamiento del formato de prompt.

## Casos de uso

- Roleplay conversacional local: el modelo está entrenado para mantener personajes coherentes a lo largo de turnos usando el formato de prompt con roles system/user/model, ejecutable en un portátil con GPU de 16-24 GB en Q4_K_M (18,42 GB).
- Escritura de ficción asistida: generación y continuación de relatos con estilo consistente, aprovechando el ajuste de los cinco fine-tunes de escritura creativa fusionados.
- Prototipado de chatbots con herramientas: el formato de declaración de herramientas permite definir funciones (por ejemplo consulta de precios bursátiles) y probar flujos de tool calling en local sin depender de APIs.
- Evaluación de fusiones de modelos: útil para investigadores que comparan el efecto de injertar cabezas untied y fusionar fine-tunes sobre una base MoE, con cuantizaciones reproducibles vía llama.cpp.
- Asistente multimodal experimental: con el fichero mmproj se pueden pasar imágenes o audio junto al texto en entornos de prueba de pipeline any-to-any.
- Despliegue con compatibilidad de endpoints: al declarar endpoints_compatible y estar en GGUF, puede servirse detrás de servidores compatibles con llama.cpp en infraestructura propia para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada de inferencia según cuantización: BF16 51,98 GB; Q8_0 27,64 GB; Q6_K 24,57 GB; Q5_K_M 20,59 GB; Q4_K_M 18,42 GB; Q4_K_S 16,84 GB; IQ4_XS 15,06 GB; Q3_K_L 15,01 GB. Sumar espacio para contexto KV y, si se usa multimodalidad, el mmproj.
- GPUs recomendadas: A100 80 GB o H100 para BF16/Q8_0; RTX 4090 (24 GB) para Q6_K, Q5_K_M o Q4_K_M con contexto moderado; GPUs de 16 GB (por ejemplo RTX 4080, 4060 Ti 16 GB) para IQ4_XS o Q4_K_S con contexto reducido.
- Cabe en GPU de consumo en cuantizaciones de 4 bits o inferiores (Q4_K_M, IQ4_XS), siempre que el contexto no consuma en exceso la memoria.
- Opciones de despliegue: llama.cpp (versión b13560 o superior recomendada por el cuantizador), Ollama, LM Studio, y servidores compatibles con endpoints GGUF. Con fichero mmproj para multimodalidad.
- Latencia y throughput: no disponibles en la información proporcionada; al tener ~4B parámetros activos, se espera una velocidad superior a la de un denso de 26B equivalente, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| armstrong64/Voidspark-26B-A4B (GGUF de bartowski) | ~26B totales, ~4B activos (MoE) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, GGUF |
| armstrong64/Voidspark-26B-A4B (checkpoint original) | ~26B totales, ~4B activos (MoE) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, safetensors |
| Gemma 4 26B-A4B (base) | ~26B totales, ~4B activos (MoE) | No disponible | No disponible en la información | No disponible | Hugging Face |
| Irrlicht (origen de la cabeza untied) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la información disponible; al derivar de Gemma y de cinco fine-tunes de escritura creativa, cabe esperar sesgos heredados de esos datos, pero no hay evidencia publicada aquí.
- Riesgo de alucinación: sin benchmarks ni evaluaciones, no hay estimación cuantitativa; en tareas factuales conviene usarlo con supervisión.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están indicados en la información disponible, lo que impide garantizar calidad multilingüe.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones; debe verificarse en el repositorio del modelo base antes de cualquier despliegue en producción.
- Fusión sin validación pública: al ser un merge de cinco fine-tunes con 0 descargas y 0 likes, no existen evaluaciones de la comunidad que respalden el rendimiento ni la estabilidad de la cabeza untied.
- Cabeza de salida sustituida: el injerto de una cabeza untied de otro modelo puede introducir comportamientos atípicos en la distribución de salida; conviene probar el formato de prompt y los canales antes de integrarlo.
- Modelo orientado a ficción y roleplay: no está optimizado para razonamiento matemático, código o tareas de precisión; su uso en esos dominios debe considerarse experimental.
- Multimodalidad condicionada: requiere descargar y servir el fichero mmproj; sin él, las capacidades de imagen y audio no están disponibles.
- Tamaño del repositorio: 443,3 GB en total; conviene descargar solo la cuantización necesaria.
