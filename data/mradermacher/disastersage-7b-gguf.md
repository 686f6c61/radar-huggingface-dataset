# mradermacher/DisasterSAGE-7B-GGUF

## Resumen

DisasterSAGE-7B-GGUF es la version cuantizada en formato GGUF del modelo Ireliya/DisasterSAGE-7B, un modelo de vision-lenguaje de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) especializado en teledeteccion (remote sensing) y respuesta ante desastres. Lo desarrolla el autor Ireliya, y las cuantizaciones estaticas las mantiene mradermacher, un conocido publicador de versiones GGUF en Hugging Face. El modelo esta disenado para tareas de "evidence-to-action": interpretar imagenes de satelite o aereas y traducir la evidencia visual en acciones concretas de respuesta ante catastrofes.

La relevancia de este lanzamiento radica en que empaqueta un modelo multimodal especializado de 7B en cuantizaciones que van desde Q2_K (3,1 GB) hasta f16 (15,3 GB), lo que permite desplegarlo en hardware de consumo y en entornos con recursos limitados, algo critico en escenarios de emergencia donde la infraestructura puede estar degradada. Incluye ademas ficheros mmproj (multi-modal supplement) necesarios para procesar imagenes en llama.cpp.

La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en sistemas de gestion de emergencias. La informacion publica disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada: la model card del cuantizador solo documenta el proceso de cuantizacion, no las caracteristicas tecnicas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vision-lenguaje; arquitectura interna no documentada en la informacion proporcionada) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ademas mmproj-f16 y mmproj-Q8_0 para la parte multimodal |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Los tags del repositorio indican que se trata de un modelo vision-lenguaje (vision-language) orientado a teledeteccion (remote-sensing) y respuesta ante desastres (disaster-response), con un pipeline declarado de reinforcement-learning y una orientacion explicita a "evidence-to-action". Esto sugiere un entrenamiento con tecnicas de aprendizaje por refuerzo para alinear la interpretacion de evidencia visual con acciones de respuesta, aunque no se especifican los detalles del dataset, el numero de tokens de entrenamiento ni la composicion de los datos.

El repositorio cuantizado incluye ficheros mmproj en f16 y Q8_0, lo que confirma que el modelo incorpora un proyector multimodal para procesar imagenes junto con texto. No se documentan innovaciones tecnicas concretas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido. Tampoco se detalla si hubo RLHF, DPO u otras fases de alineamiento mas alla del tag de reinforcement-learning.

## Capacidades

- Procesamiento de imagenes de teledeteccion: el modelo incorpora un proyector multimodal (mmproj) que le permite analizar imagenes de satelite o aereas junto con instrucciones en lenguaje natural.
- Razonamiento evidence-to-action: orientado a traducir evidencia visual en recomendaciones o acciones concretas de respuesta ante desastres.
- Generacion de texto conversacional: el tag "conversational" indica soporte para dialogos multi-turno.
- Analisis de escenarios de catastrofe: la combinacion de teledeteccion y respuesta ante desastres sugiere capacidades para evaluar danos, identificar zonas afectadas y proponer actuaciones.
- Capacidades multilingues: limitadas al ingles segun la model card (language: en).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el enfoque evidence-to-action podria implicarlo, pero no se confirma.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de danos tras un terremoto: el modelo recibe imagenes de satelite de la zona afectada y genera un informe textual identificando edificios colapsados, vias bloqueadas y areas prioritarias de intervencion, gracias a su entrenamiento especifico en teledeteccion y respuesta ante desastres.
- Monitorizacion de inundaciones en tiempo real: integrado en un pipeline que alimenta imagenes de satelite periodicamente, el modelo puede describir la evolucion de la extension de la inundacion y sugerir rutas de evacuacion o puntos de despliegue de recursos.
- Apoyo a centros de coordinacion de emergencias: como asistente conversacional en ingles, permite a los operadores consultar el estado de una zona a partir de imagenes recientes y obtener recomendaciones de accion estructuradas.
- Analisis de incendios forestales: a partir de imagenes aereas, el modelo puede estimar la direccion de propagacion, identificar nucleos urbanos en riesgo y priorizar recursos de extincion.
- Despliegue en entornos con conectividad limitada: las cuantizaciones Q4_K_M (4,8 GB) permiten ejecutar el modelo en estaciones de trabajo locales o portatiles con GPU de consumo, algo util en campamentos de respuesta humanitaria sin acceso a la nube.
- Formacion y simulacros: el modelo puede generar escenarios de catastrofe simulados a partir de imagenes historicas, sirviendo como herramienta de entrenamiento para equipos de proteccion civil.
- Investigacion en vision por satelite: como modelo base de 7B con licencia Apache 2.0, puede servir para experimentos academicos de evaluacion de modelos multimodales en tareas de teledeteccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo de lenguaje): Q2_K ~3,1 GB; Q3_K_S ~3,6 GB; Q3_K_M ~3,9 GB; Q3_K_L ~4,2 GB; IQ4_XS ~4,4 GB; Q4_K_S ~4,6 GB; Q4_K_M ~4,8 GB; Q5_K_S ~5,4 GB; Q5_K_M ~5,5 GB; Q6_K ~6,4 GB; Q8_0 ~8,2 GB; f16 ~15,3 GB.
- VRAM adicional para la parte multimodal: mmproj-Q8_0 ~1,0 GB; mmproj-f16 ~1,5 GB. Hay que sumarla a la cuantizacion del modelo de lenguaje.
- GPU recomendadas: para Q4_K_M con mmproj Q8_0 se necesitan aproximadamente 6 GB de VRAM, lo que cabe en una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090. Para Q8_0 con mmproj f16 se requieren unos 10 GB, asequibles en RTX 3080 de 10 GB (ajustado) o RTX 4090. Para f16 se necesitan unos 17 GB, lo que requiere una RTX 4090 de 24 GB o GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones desde Q2_K hasta Q6_K caben en GPUs de consumo de 8 GB o mas (sumando el mmproj). Q8_0 requiere al menos 10 GB y f16 al menos 17 GB.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, llama-cpp-python) son los entornos naturales para estos ficheros GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo TGI o similares, aunque no se detalla. vLLM no soporta GGUF de forma nativa generalizada, por lo que para vLLM habria que usar el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (vision-lenguaje especializados en teledeteccion y respuesta ante desastres) en la documentacion proporcionada. Como referencia generica de modelos multimodales de tamano similar no se aportan datos de rendimiento que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DisasterSAGE-7B-GGUF | ~7,6B | no disponible | apache-2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de ingles, lo que limita su uso directo en castellano u otros idiomas sin traduccion previa.
- Documentacion tecnica escasa: la model card del cuantizador no describe arquitectura, datos de entrenamiento ni contexto, lo que dificulta evaluar su calidad y sus sesgos.
- Riesgo de alucinacion: como todo modelo generativo, puede producir descripciones de imagenes o recomendaciones de accion inexactas; en un contexto de respuesta ante desastres, un error puede tener consecuencias graves, por lo que se requiere supervision humana.
- Sesgos conocidos: no documentados, pero al estar entrenado probablemente con datos de regiones y tipos de desastre especificos, puede generalizar mal a escenarios no representados.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento frente a alternativas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Ireliya/DisasterSAGE-7B por si hubiera restricciones adicionales no reflejadas en el repositorio cuantizado.
- Los ficheros mmproj son imprescindibles para el procesamiento de imagenes; sin ellos el modelo solo funciona como modelo de texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/DisasterSAGE-7B-GGUF
- Modelo base: https://huggingface.co/Ireliya/DisasterSAGE-7B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#DisasterSAGE-7B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub del cuantizador: https://github.com/mradermacher
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
