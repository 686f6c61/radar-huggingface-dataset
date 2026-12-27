# benANONYMOUS/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF.MLX

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF.MLX es una cuantizacion agresiva y "abliterated" del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario benANONYMOUS bajo el paraguas del proyecto heabsy. Parte de una arquitectura MoE de 748.494.643.824 parametros totales y ofrece versiones GGUF y MLX con cuantizacion hibrida IQ1/IQ3 disenadas para inferencia local en sistemas con VRAM limitada apoyados en RAM y NVMe. El modelo base es multimodal (pipeline image-text-to-text), con soporte declarado para ingles, chino y japones, y ha sido modificado para eliminar la mayor parte de los rechazos integrados (abliterated/uncensored).

Su relevancia actual radica en que permite ejecutar un MoE de casi 750.000 millones de parametros en configuraciones de consumo (32 GB de RAM + 8 GB de VRAM en modo SSD-heavy) mediante el runtime Strata, algo inviable con cuantizaciones convencionales. La ficha describe las especificaciones tecnicas, la arquitectura de memoria en tres niveles (VRAM + RAM + NVMe), las proyecciones de rendimiento declaradas por el autor y las limitaciones de licencia y uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts); etiqueta "strata" en el repo |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona KV cache int8 a contexto maximo sin cifra) |
| Tipos de cuantizacion | GGUF IQ1_M (2,10 BPW, ~196,5 GB), IQ3_M (3,19 BPW, ~298,4 GB); filas Q3_K_XL, Q5_K_XL, MLX3 y MLX5 presentes pero aun no subidas |
| Idiomas soportados | en, zh, ja (tags: en, multilingual) |
| Licencia | heabsy-model-license (campo `license: unlicense`, con gating adicional) |
| Formato de pesos | GGUF y MLX (repo de 2.568,3 GB) |
| Proyector de vision | mmproj-deepseek-v4.1-flash-1214-bf16.gguf (1,0 GB) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura MoE con 748.494.643.824 parametros totales. La version publicada por benANONYMOUS es una cuantizacion hibrida "layer-aware": los expertos enrutados se comprimen de forma agresiva, mientras que componentes seleccionados (shared, atencion, indexer, embeddings y output) mantienen mayor precision. Segun la model card, el objetivo es preservar el razonamiento y el comportamiento de uso de herramientas con una huella de almacenamiento mucho menor. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO en la informacion disponible.

La innovacion tecnica destacable es la arquitectura de memoria en tres niveles del runtime Strata: VRAM (expertos "calientes" y tensores de computo), RAM del sistema (expertos en CPU, buffers de staging) y NVMe SSD (pesos mapeados en memoria o en streaming y tablas Engram de gran tamano que no necesitan residir completas). El checkpoint no requiere residir completamente ni en VRAM ni en RAM; el compromiso es el rendimiento, dependiente de la latencia del NVMe, el ancho de banda de PCIe y el scheduling de CPU.

## Capacidades

- Generacion de texto y razonamiento en contexto conversacional (tag `conversational`).
- Procesamiento multimodal image-text-to-text (requiere cargar el proyector mmproj bf16 de 1,0 GB).
- Uso de herramientas (tool calling) y comportamiento orientado a agentes, segun la model card ("preserve the model's reasoning and tool-use behavior").
- Capacidades multilingues con soporte declarado de ingles, chino y japones.
- Razonamiento multi-paso y modo "thinking" inferidos de las etiquetas del modelo base; no se documenta explicitamente en la model card.
- Modo "uncensored/abliterated": la mayor parte de los rechazos integrados han sido eliminados, lo que amplia el rango de respuestas permitidas.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar el efecto de la abliteracion comparando respuestas con y sin las salvaguardas eliminadas, manteniendo la misma arquitectura y cuantizacion.
- Inferencia local en estaciones de trabajo con VRAM limitada: con 64 GB de RAM + 16 GB de VRAM y runtime Strata, el IQ1 permite ejecutar el modelo con 7-12 tok/s segun las proyecciones del autor, util para prototipado sin acceso a cluster.
- Analisis de imagen y texto en entornos aislados o air-gapped: la combinacion del proyector de vision y el empaquetado GGUF permite procesar documentos con imagenes sin depender de APIs externas.
- Evaluacion de compresion extrema: los desarrolladores pueden medir la perdida de calidad de razonamiento y tool use entre IQ1 (2,10 BPW) e IQ3 (3,19 BPW) sobre el mismo modelo, informando decisiones de despliegue.
- Asistente de codigo y automatizacion en pipelines internos: el comportamiento de tool calling preservado por la cuantizacion permite integrar el modelo como agente de edicion o ejecucion de comandos en entornos controlados.
- Aplicaciones en idiomas de Asia oriental: el soporte declarado de chino y japones lo hace adecuado para clasificacion, traduccion o generacion de contenido en esos mercados.
- Docencia y demostraciones de arquitecturas MoE: el modelo ilustra a gran escala la memoria en tres niveles y el uso de cuantizacion por capas, util en laboratorios y cursos de sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente proyecciones modeladas (no mediciones sobre estos archivos):

| Hardware | Runtime | Proyeccion IQ1 (tok/s) | Proyeccion IQ3 (tok/s) |
|---|---|---:|---:|
| 32 GB RAM / 8 GB VRAM | Strata | 4-7 | 3-5 |
| 64 GB RAM / 16 GB VRAM | Strata | 7-12 | 5-9 |
| 128 GB RAM / 24 GB VRAM | Strata | 10-17 | 8-14 |

El autor indica que esas cifras son proyecciones derivadas de mediciones de referencia de DeepSeek Strata como anclas, ajustadas por la huella IQ1/IQ3 y la proporcion servida desde NVMe.

## Requisitos de hardware

- VRAM para carga completa en GGUF: 192 GB para IQ1_M (196,5 GB de pesos, 2,10 BPW) y 384 GB para IQ3_M (298,4 GB, 3,19 BPW). La descarga parcial reduce VRAM y aumenta el uso de RAM del sistema.
- MLX: el requisito declarado es RAM del sistema en Mac (pesos + 6 GiB de sobrecoste OS/engine + KV cache int8 a contexto maximo, redondeado a un tier de Mac); las cuantizaciones MLX3 y MLX5 aun no estan subidas.
- Configuraciones de tier escalonado: 32 GB RAM + 8 GB VRAM (perfil SSD-heavy, no todo en memoria), 64 GB RAM + 16 GB VRAM y 128 GB RAM + 24 GB VRAM.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090); las cifras de VRAM implican hardware de centro de datos para carga completa y un perfil hibrido para RTX 4090 o inferiores mediante descarga parcial a RAM/NVMe.
- Despliegue: runtime Strata (el autor lo vincula al ecosistema Llama.cpp/GGUF) para los archivos GGUF, y motor MLX en macOS para las variantes MLX. No se documentan vLLM, TGI ni Ollama para este repo.
- Rendimiento estimado: las proyecciones de 3-17 tok/s segun tier indicadas arriba; dependen de la calidad del NVMe, la CPU y la velocidad de PCIe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF.MLX (este) | 748,5 B MoE | no disponible | proyecciones 3-17 tok/s | heabsy-model-license (gating) | HF, cuantizaciones parcialmente subidas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 748,5 B MoE | no disponible | no disponible | no disponible (modelo base) | HF (modelo base) |
| heabsy/DeepSeek-V4.1-Flash-1214-Uncensored | 748,5 B MoE | no disponible | no disponible | no disponible | HF |
| Alternativas de otros fabricantes del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: como todo modelo de lenguaje grande, el riesgo aumenta con cuantizaciones extremas; IQ1 (2,10 BPW) puede degradar la coherencia y la precision de razonamiento.
- Sesgos: la abliteracion elimina rechazos, lo que incrementa la probabilidad de contenido inapropiado, ofensivo o peligroso en produccion.
- Restricciones de licencia: la heabsy-model-license prohibe contenido sexual con menores, contenido intimo de personas reales sin consentimiento, actividades ilegales y ataques no autorizados; tambien prohibe ofrecerlo como API alojada de pago o listarlo en routers sin licencia adicional de Heabsy.
- Gating: el acceso requiere aceptar la licencia en la pagina del modelo, lo que condiciona la automatizacion y la distribucion.
- Idioma: los casos de uso deben limitarse a ingles, chino y japones; no hay soporte declarado de castellano.
- Memoria y rendimiento: las configuraciones con poca VRAM dependen de NVMe y pueden ser muy lentas; el autor advierte que los requisitos de VRAM son para carga completa y que los perfiles con 8 GB de GPU son SSD-heavy.
- Formato parcial: varias cuantizaciones anunciadas (Q3_K_XL, Q5_K_XL, MLX3, MLX5) no estan subidas; el repo cita 2.568,3 GB totales, muy superior a los archivos IQ1/IQ3 declarados en la tabla.
- Estado del pipeline: el repo tiene 27.369 descargas y 0 likes, y el campo `inference: false` indica que no esta disponible para inferencia gestionada en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/benANONYMOUS/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fork abliterated base: heabsy/DeepSeek-V4.1-Flash-1214-Uncensored (ruta del repo referenciada en metadatos, URL no verificada en la informacion proporcionada)
- Licencia: LICENSE.md en el repositorio del modelo
- Proyector de vision: mmproj-deepseek-v4.1-flash-1214-bf16.gguf (incluido en el repositorio)
