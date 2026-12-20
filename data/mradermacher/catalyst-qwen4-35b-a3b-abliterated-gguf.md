# mradermacher/Catalyst-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Catalyst-Qwen4-35B-A3B-abliterated-GGUF es la version cuantizada en formato GGUF del modelo Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated, una variante "abliterated" (sin los mecanismos de rechazo tipicos) de un modelo Qwen de cuarta generacion con arquitectura MoE (Mixture of Experts). El modelo base declara 35B de parametros totales con 3B activos por token, y los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos. La cuantizacion ha sido realizada por mradermacher, un autor habitual de cuantizaciones GGUF en el ecosistema open source.

El modelo esta orientado a casos de uso de ciberseguridad y conversacion general, con etiquetas que lo marcan como "uncensored" y "not-for-all-audiences". La licencia declarada es Apache 2.0 y el unico idioma soportado explicitamente es ingles. Su relevancia actual radica en que permite ejecutar un MoE de gran tamano en hardware de consumo gracias a la baja cantidad de parametros activos (3B) y a las multiples cuantizaciones disponibles (desde Q2_K hasta Q8_0, pasando por IQ4_XS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; etiqueta qwen4_moe |
| Parametros totales | 35B (segun nombre); 56.376.690.560 en metadatos del Hub |
| Parametros activos | 3B (segun nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado), safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo Mixture of Experts con 35B de parametros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B pese a almacenar el conocimiento de uno de 35B. La etiqueta `qwen4_moe` sugiere que deriva de la familia Qwen de cuarta generacion, aunque no se dispone de detalles sobre el numero de expertos, la estrategia de enrutamiento ni la dimension del contexto.

La variante "abliterated" implica que se han modificado las direcciones de activacion asociadas al rechazo para eliminar o reducir los comportamientos de negativa del modelo. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones en formato chat.
- Capacidades de codigo y ciberseguridad (segun las etiquetas del modelo).
- Modo "uncensored": el proceso de abliteration reduce los rechazos ante peticiones sensibles.
- Soporte multimodal aparente: el repositorio incluye ficheros `mmproj` (Q8_0 y f16), lo que indica capacidad de procesamiento de imagenes en el modelo base, aunque no se detalla el alcance.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Analisis de seguridad y pentesting asistido: el modelo esta etiquetado como "cybersecurity" y "uncensored", lo que lo hace adecuado para generar explicaciones tecnicas sobre vulnerabilidades, payloads de prueba y analisis de trafico en entornos controlados de investigacion.
- Ejecucion local en hardware de consumo: gracias a los 3B de parametros activos y a las cuantizaciones Q4_K_M o IQ4_XS, puede desplegarse en GPUs de 16-24 GB (RTX 4090, RTX 3090) con llama.cpp u Ollama para tareas de generacion de texto sin depender de la nube.
- Chat conversacional sin filtros: util en entornos de investigacion donde se necesita explorar temas sensibles sin las negativas tipicas de modelos alineados, por ejemplo en estudios de sesgo o red teaming de LLMs.
- Generacion de codigo en pipelines internos: puede integrarse en flujos de desarrollo para autocompletado y explicacion de codigo en ingles, aunque no se documenta soporte de tool calling.
- Procesamiento de imagenes con el fichero mmproj: si se carga el proyector multimodal junto con el GGUF, puede emplearse para tareas de descripcion o analisis de imagenes en local.
- Prototipado de agentes en investigacion: su naturaleza abliterated y su bajo coste de inferencia lo hacen util para experimentar con prompts adversarios y evaluar robustez de sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Un modelo de 35B en Q4_K_M ocupa aproximadamente 20-22 GB; en Q8_0 alrededor de 37 GB; en Q2_K en torno a 13-15 GB. El fichero mmproj anade 0,7-1,0 GB si se usa el modo multimodal.
- GPU recomendadas: A100 40/80 GB o H100 para cuantizaciones altas (Q8_0, f16); RTX 4090 (24 GB) para Q4_K_M o IQ4_XS; RTX 3090 (24 GB) equivalente.
- Cabe en consumer GPU: si, en GPUs de 24 GB con cuantizaciones Q4 o inferiores; en GPUs de 16 GB con Q3_K_M o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base usa transformers y safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Catalyst-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen MoE de la familia base (referencia) | 35B / 3B activos | no disponible | Apache 2.0 (segun Qwen) | safetensors y GGUF |
| Otros MoE abliterated de ~30B | variable | no disponible | variable | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparativo ni de modelos alternativos concretos documentados en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina o reduce los mecanismos de rechazo, lo que puede producir respuestas inapropiadas o daninas; no es apto para produccion sin filtros adicionales.
- Etiquetado como "not-for-all-audiences": requiere revision de contenido antes de exponerlo a usuarios finales.
- Solo soporta ingles; no hay soporte documentado de otros idiomas.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados.
- La longitud de contexto no esta documentada, lo que dificulta planificar tareas de contexto largo.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo abliterated puede incumplir politicas de uso aceptable en plataformas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Catalyst-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated
- Pagina de vista general de cuantizaciones: https://hf.tst.eu/model#Catalyst-Qwen4-35B-A3B-abliterated-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
