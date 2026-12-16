# Austriani/Qwen4-35B-A3B-Unbound-v1.3-PaxOptima-ik_llama.cpp

## Resumen

Austriani/Qwen4-35B-A3B-Unbound-v1.3-PaxOptima-ik_llama.cpp es una cuantizacion GGUF del modelo Qwen4-35B-A3B-Unbound, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. El modelo base fue desarrollado por nokeepai a partir de la familia Qwen4, y Austriani publica esta variante cuantizada optimizada para el runtime ik_llama.cpp, con cuantizacion IQK basada en imatrix y una metodologia de seleccion de cuantizaciones denominada PaxOptima/MaxOptima.

La arquitectura combina atencion lineal hibrida (gated DeltaNet), atencion dispersa (sparse attention), 256 expertos con 8 enrutados mas uno compartido, conexiones residuales con compuertas, embeddings de n-gramas y prediccion multi-token (MTP). Destaca por su ventana de contexto de hasta 1 millon de tokens y por ser una variante "abliterated" (sin censura), lo que la orienta a casos de uso sin restricciones de contenido. Su relevancia actual radica en ofrecer un modelo MoE de gran contexto en formato GGUF ejecutable en hardware de consumo mediante ik_llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: gated DeltaNet (atencion lineal), sparse attention, 256 expertos (8 enrutados + 1 compartido), gated residual, n-gram embedding, MTP |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B segun la denominacion del modelo |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | Hasta 1M tokens (segun tags) |
| Tipos de cuantizacion | GGUF con cuantizacion IQK basada en imatrix (trellis quant); niveles concretos no disponibles |
| Idiomas soportados | Ingles y multilingue (segun la model card); lista detallada no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria ik_llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE hibrida que combina mecanismos de atencion lineal (gated DeltaNet) con atencion dispersa, lo que reduce el coste computacional en contextos largos frente a la atencion completa tradicional. El bloque MoE cuenta con 256 expertos, de los cuales se enrutan 8 mas un experto compartido por token, con conexiones residuales con compuertas (gated residual). Ademas incorpora embeddings de n-gramas y prediccion multi-token (MTP), tecnica habitual para acelerar la decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante "Unbound" indica que el modelo base fue sometido a un proceso de abliteration (eliminacion de direcciones de rechazo en los pesos), lo que elimina las negativas del modelo a ciertos contenidos. La cuantizacion PaxOptima de Austriani se presenta como una seleccion optimizada de cuantizaciones IQK guiada por imatrix y metrica KLD.

## Capacidades

- Generacion de texto conversacional en ingles y multilingue.
- Razonamiento y resolucion de tareas de multiples pasos gracias a la ventana de contexto de hasta 1M tokens.
- Capacidad de prediccion multi-token (MTP) para acelerar la generacion.
- Modelo sin censura (abliterated): responde sin rechazos a contenidos que otros modelos declinan.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con hasta 1M tokens de contexto, el modelo puede procesar libros completos, expedientes legales o bases de codigo enteras en una sola pasada sin fragmentacion.
- Generacion de codigo sin restricciones: la variante abliterated permite generar codigo de seguridad, exploits o scripts que modelos censurados rechazan, util en auditorias y pruebas de penetracion autorizadas.
- Investigacion en seguridad de IA: como modelo sin censura, sirve para estudiar comportamientos de modelos abliterated y comparar con sus versiones originales.
- Asistentes conversacionales sin filtros: despliegue en entornos privados donde se requiere libertad de expresion sin bloqueos de contenido.
- Procesamiento de datos multilingues a gran escala: su soporte multilingue y contexto largo lo hacen adecuado para extraccion y resumen de corpus en varios idiomas.
- Prototipado en hardware de consumo: al estar cuantizado en GGUF para ik_llama.cpp, permite ejecutar un MoE de 35B en GPUs de consumo o configuraciones con memoria unificada.
- Generacion creativa sin restricciones: escritura de ficcion o contenido para adultos en entornos controlados, dado el tag nsfw del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 33,4 GB en cuantizacion GGUF, por lo que se necesita al menos ~34 GB de VRAM o memoria unificada para cargar la cuantizacion publicada. Con cuantizaciones mas agresivas (Q4 o inferiores) el requisito podria reducirse, aunque no se detallan los niveles disponibles.
- GPU recomendadas: A100 40GB/80GB, H100, o configuraciones multi-GPU. En consumer, una RTX 4090 (24 GB) no es suficiente para la cuantizacion publicada de 33,4 GB; seria necesario offload parcial a RAM o cuantizaciones mas bajas.
- Cabe en consumer GPU: solo con cuantizaciones mas agresivas o con offload parcial; no con la cuantizacion publicada de 33,4 GB.
- Opciones de despliegue: ik_llama.cpp (runtime objetivo), llama.cpp compatible, Ollama y otros frontends basados en GGUF. vLLM y TGI no soportan GGUF directamente.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B parametros activos, el throughput por token deberia ser notablemente superior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Austriani/Qwen4-35B-A3B-Unbound-v1.3-PaxOptima-ik_llama.cpp | 35B totales / ~3B activos | 1M | Apache 2.0 | GGUF | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B totales / ~3B activos | 1M | Apache 2.0 | safetensors (presumible) | Hugging Face |
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos | 1M | Apache 2.0 | safetensors | Hugging Face |

La diferencia principal de esta ficha frente al modelo base es el formato GGUF cuantizado para ik_llama.cpp y la seleccion de cuantizacion PaxOptima. No se dispone de datos de rendimiento comparativo entre variantes.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de direcciones de rechazo puede degradar la calidad en tareas que requieren matices eticos o seguridad, y aumenta el riesgo de generar contenido danino si no se aplican salvaguardas externas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo LLM, puede inventar informacion, especialmente en contextos muy largos.
- Contenido para adultos: el tag nsfw y la etiqueta not-for-all-audiences implican que el modelo puede generar contenido inapropiado para entornos publicos o menores.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- Hardware: la cuantizacion publicada de 33,4 GB exige hardware de gama alta o memoria unificada; no es ejecutable en una GPU consumer estandar sin offload.
- Idiomas: la model card solo indica ingles y multilingue sin detallar cobertura; el rendimiento en espanol u otros idiomas no esta verificado.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Fecha de creacion futura (diciembre de 2026) y bajo numero de descargas (892) y likes (2): modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Austriani/Qwen4-35B-A3B-Unbound-v1.3-PaxOptima-ik_llama.cpp
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio ik_llama.cpp: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
