# mradermacher/Qwen4-35B-A3B-Rebel-i1-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-i1-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen4-35B-A3B-Rebel, un derivado "abliterated" (decensored) del modelo base Qwen4-35B-A3B de Alibaba. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de cuantizaciones GGUF con imatrix, que ofrece este modelo en un amplio abanico de niveles de compresion (desde i1-Q2_K de 25,7 GB hasta i1-Q6_K de 51,8 GB).

El modelo subyacente es un Mixture of Experts (MoE) de la familia Qwen4, con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). El repositorio declara 56.376.690.560 parametros reales en safetensors, lo que sugiere que la cifra "35B" del nombre comercial no coincide exactamente con el conteo efectivo de pesos. La etiqueta "Rebel" y los tags heretic/uncensored/abliterated indican que se ha aplicado una tecnica de eliminacion de rechazos (abliteration) para reducir el comportamiento de censura del modelo original.

Es relevante para desarrolladores e investigadores que necesitan ejecutar localmente un MoE de gran tamano con requisitos de VRAM moderados (gracias a los pocos parametros activos) y sin las restricciones de alineamiento del modelo original. La licencia Apache 2.0 facilita su uso comercial, aunque el caracter "uncensored" exige controles de seguridad adicionales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), familia Qwen4 |
| Parametros totales | 56.376.690.560 (segun safetensors); nombre comercial 35B |
| Parametros activos | aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE), heredada del Qwen4-35B-A3B original de Alibaba. El modelo activa aproximadamente 3.000 millones de parametros por token sobre un total de 56.376 millones, lo que permite un coste computacional por token similar al de un modelo denso de 3B pese a almacenar un numero mucho mayor de pesos. Esta configuracion es la que hace viable ejecutar el modelo en hardware de consumo si se dispone de suficiente memoria para los pesos cuantizados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. El derivado "Rebel" ha sido sometido a abliteration, una tecnica que modifica los pesos para eliminar la direccion de rechazo aprendida durante el alineamiento, reduciendo la tendencia a declinar peticiones. Las cuantizaciones i1 de mradermacher emplean ficheros imatrix (importance matrix) para preservar mejor la calidad en niveles de compresion bajos, y el autor indica que los quants IQ suelen superar a los no-IQ de tamano similar. El modelo se distribuye como modelo de vision segun la model card, con ficheros mmproj (si existen) alojados en el repositorio estatico.

## Capacidades

- Generacion de texto conversacional en ingles, con tags heretic/uncensored/decensored/abliterated que eliminan los rechazos del modelo alineado original.
- Razonamiento multi-paso y conversacion multi-turno (tag "conversational").
- Capacidad de vision: la model card indica explicitamente que es un modelo de vision, con ficheros mmproj en el repositorio estatico.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue en infraestructuras de inferencia estandar.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidad de "thinking mode": no confirmada en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el caracter abliterated permite estudiar como se comporta un MoE sin las capas de rechazo, comparando respuestas con el modelo original para analizar sesgos y mecanismos de negativa.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo donde el modelo alineado rechazaria ciertos temas, usando el quant i1-Q4_K_M (36,7 GB) como equilibrio entre calidad y velocidad.
- Despliegue local en estaciones de trabajo con GPU de gran VRAM: los quants i1-Q3_S o i1-IQ4_XS (28-31 GB) caben en GPUs de 32-48 GB, permitiendo inferencia privada sin conexion a la nube.
- Procesamiento de documentos e imagenes: al ser un modelo de vision, puede extraer y describir contenido de capturas o PDFs renderizados, integrandose en pipelines de digitalizacion.
- Asistentes conversacionales autoalojados: la naturaleza MoE con 3B activos reduce el coste por token, lo que lo hace adecuado para atender conversaciones multi-turno en entornos con recursos limitados.
- Fine-tuning y destilacion de datos: util como generador de datos sinteticos en ingles para entrenar modelos mas pequenos, gracias a su licencia Apache 2.0 y a la ausencia de restricciones de uso comercial.
- Evaluacion comparativa de cuantizaciones: el amplio rango de quants (de 25,7 a 51,8 GB) permite medir el impacto de la compresion imatrix en tareas concretas antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: i1-Q2_K 25,7 GB; i1-IQ3_S 28,0 GB; i1-Q4_K_S 35,3 GB; i1-Q4_K_M 36,7 GB; i1-Q5_K_M 41,6 GB; i1-Q6_K 51,8 GB (cifras de tamano de fichero; la VRAM necesaria anade overhead de contexto KV).
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada 48 GB para los quants de mayor calidad; A6000 48 GB o RTX 4090 24 GB (solo quants bajos con offload parcial) para los intermedios.
- Cabe en consumer GPU: parcialmente; los quants i1-Q2_K e i1-IQ3_S (25,7-28,0 GB) requieren GPUs de 32 GB o superiores, por lo que una RTX 4090 de 24 GB no basta sin offload a RAM. Una RTX 5090 de 32 GB (si esta disponible) podria alojar los quants bajos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere integracion con APIs de inferencia. vLLM y TGI no soportan GGUF de forma nativa para este modelo segun la informacion disponible.
- Latencia y throughput: no disponibles; al ser MoE con 3B activos se espera un throughput por token superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rebel-i1-GGUF (este) | 56,4B | ~3B | no disponible | apache-2.0 | GGUF |
| Qwen4-35B-A3B (original) | 35B (nominal) | ~3B | no disponible | apache-2.0 | safetensors |
| richardyoung/Qwen4-35B-A3B-Rebel (base sin cuantizar) | 56,4B | ~3B | no disponible | apache-2.0 | safetensors |
| mradermacher/Qwen4-35B-A3B-Rebel-GGUF (quants estaticos) | 56,4B | ~3B | no disponible | apache-2.0 | GGUF |

La diferencia principal frente al modelo original es la eliminacion del alineamiento (abliteration) y la disponibilidad en GGUF cuantizado; frente a los quants estaticos del mismo autor, esta version emplea imatrix para mejorar la calidad en compresiones agresivas.

## Limitaciones y advertencias

- El caracter uncensored/abliterated elimina las negativas de seguridad del modelo original: puede generar contenido danino, ilegal o sesgado sin filtros. Requiere moderacion externa en cualquier despliegue publico.
- Riesgo elevado de alucinacion, acentuado por la cuantizacion en niveles bajos (i1-Q2_K, i1-Q3_K_S) y por la perdida de alineamiento.
- Soporte limitado al ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada en la informacion disponible; conviene verificarla en el modelo base antes de disenar aplicaciones con ventanas largas.
- La discrepancia entre el nombre comercial (35B) y el conteo real de parametros (56,4B) puede inducir a error al planificar requisitos de memoria.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede acarrear riesgos reputacionales y legales segun la jurisdiccion y el contenido generado.
- No hay benchmarks publicados para este derivado, por lo que el impacto de la abliteration y de la cuantizacion en tareas concretas no esta cuantificado.
- El repositorio ocupa 475,9 GB; la descarga de todos los quants no es practica y conviene seleccionar uno solo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-i1-GGUF
- Modelo base sin cuantizar: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Quants estaticos del mismo autor: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Rebel-i1-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
