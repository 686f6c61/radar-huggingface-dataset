# mradermacher/Gemma-4-E2B-Kurdish-Sorani-i1-GGUF

## Resumen

Gemma-4-E2B-Kurdish-Sorani-i1-GGUF es una cuantizacion en formato GGUF del modelo SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani, publicada por el usuario mradermacher. Se trata de un derivado de la familia Gemma 4 de Google, en su variante E2B (presumiblemente una version eficiente de aproximadamente 2.000 millones de parametros), ajustada para el idioma kurdo sorani. El repositorio contiene unicamente los pesos cuantizados en multiples variantes (Q2_K, IQ3_M, Q4_K_M, Q5_K_M, Q6_K, entre otras), generados con tecnicas de cuantizacion ponderada con imatrix.

El modelo base parte de la arquitectura Gemma de Google, aunque la model card disponible no detalla la arquitectura concreta, el numero de tokens de entrenamiento ni la composicion del dataset de ajuste. La relevancia de esta publicacion radica en que facilita el despliegue local del modelo en hardware de consumo mediante cuantizaciones de baja precision, algo especialmente util para un modelo de nicho linguistico como el kurdo sorani, que cuenta con pocos recursos en el ecosistema de IA abierta.

No obstante, la informacion publicada es extremadamente limitada: el repositorio no incluye pipeline declarado, licencia explicita, idiomas soportados ni resultados de evaluacion. El dato de parametros totales reportado en safetensors (1.391.607) resulta inconsistente con la nomenclatura E2B del nombre, por lo que debe interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B); detalles no disponibles |
| Parametros totales | 1.391.607 segun safetensors (dato inconsistente con la nomenclatura E2B; no disponible con fiabilidad) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, small-IQ4_NL, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible (el ajuste apunta a kurdo sorani) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google, en su variante E2B, aunque la model card no especifica la arquitectura interna (atencion, capas, dimensiones ocultas) ni el esquema de entrenamiento. El ajuste realizado por SoftMaxRD esta orientado al kurdo sorani, pero no se documenta el volumen de datos de ajuste, la composicion del corpus ni si se emplearon tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada en el repositorio es el proceso de cuantizacion: mradermacher emplea cuantizaciones ponderadas con matrices de importancia (imatrix) y un pipeline de conversion marcado como `convert_type: hf` y `quantize_version: 2`. Esta tecnica busca preservar mejor la calidad del modelo original en precisiones bajas, especialmente en las variantes IQ (IQ1, IQ2, IQ3, IQ4), que permiten reducir el peso del modelo por debajo de los 2 bits por parametro en algunos casos.

## Capacidades

- Generacion de texto en kurdo sorani (objetivo declarado del ajuste), aunque sin evaluacion publicada que lo confirme.
- Capacidades heredadas del modelo base Gemma 4 E2B: generacion de texto general, razonamiento y probablemente codigo y matematicas, si bien no se documentan explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el ajuste se centra en kurdo sorani.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Despliegue local de un modelo en kurdo sorani: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en equipos de consumo con RAM/VRAM moderada, util para prototipos de traduccion o generacion de texto en este idioma.
- Traduccion asistida castellano-kurdo sorani: con un modelo ajustado a sorani y una ventana de contexto no confirmada, podria emplearse en pipelines de traduccion por segmentos, aunque requiere validacion previa de calidad.
- Generacion de contenido educativo en kurdo sorani: redaccion de materiales didacticos o resumenes para comunidades kurdoparlantes, aprovechando el ajuste linguistico del modelo base.
- Chatbots de atencion ciudadana en sorani: integracion en asistentes conversacionales para administraciones o ONG que atienden a poblacion kurda, con la salvedad de que no hay datos de calidad publicados.
- Investigacion linguistica asistida: generacion de corpus sinteticos o ejemplos para estudios de procesamiento del lenguaje natural en kurdo sorani, usando cuantizaciones altas (Q6_K) para maximizar fidelidad.
- Experimentacion con cuantizaciones extremas (IQ1, IQ2): el repositorio ofrece variantes de muy baja precision utiles para estudiar el impacto de la cuantizacion en idiomas de bajos recursos, comparando salidas entre Q2_K e IQ1_S.
- Prototipado rapido en entornos sin GPU: las variantes Q4_0 y Q4_1 pueden ejecutarse en CPU mediante llama.cpp u Ollama, facilitando pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; para un modelo de ~2.000 millones de parametros, las cuantizaciones Q4_K_M rondarian los 1,5-2 GB y las Q6_K los 2,5-3 GB, aunque el dato exacto no figura en la model card.
- GPU recomendadas: no disponible; por tamano, cabria esperar ejecucion en GPUs de consumo como RTX 3060, RTX 4060 o superiores, pero sin confirmacion oficial.
- Cabe en GPU de consumo: probablemente si, en funcion de la cuantizacion y de la longitud de contexto efectiva, aunque no se documenta.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF (por ejemplo, LM Studio o text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-E2B-Kurdish-Sorani-i1-GGUF (este) | no disponible con fiabilidad | no disponible | no disponible | GGUF | Cuantizacion imatrix de un ajuste en sorani |
| SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani | no disponible | no disponible | no disponible | safetensors (presumiblemente) | Modelo base del que deriva esta cuantizacion |
| Otras cuantizaciones GGUF de mradermacher | variable | variable | variable | GGUF | Mismo pipeline de cuantizacion, distintos modelos base |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide confirmar si el uso comercial esta permitido; debe verificarse en el repositorio del modelo base (SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani) y en la licencia de Gemma de Google.
- El dato de parametros totales (1.391.607) es inconsistente con la nomenclatura E2B y con el tamano esperado de un modelo Gemma; no debe tomarse como referencia fiable.
- No hay evaluacion publicada de calidad en kurdo sorani, por lo que el rendimiento real del ajuste es desconocido.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en este caso.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) pueden degradar notablemente la calidad, especialmente en un idioma de bajos recursos como el sorani.
- El repositorio no declara pipeline ni idiomas soportados, lo que dificulta la integracion automatica en frameworks que dependen de esos metadatos.
- Sin datos sobre sesgos conocidos; al derivar de Gemma, podria heredar sesgos del modelo base, pero no se documenta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-E2B-Kurdish-Sorani-i1-GGUF
- Modelo base: https://huggingface.co/SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Perfil del autor en GitHub: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Ejemplo de otra cuantizacion del autor: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
