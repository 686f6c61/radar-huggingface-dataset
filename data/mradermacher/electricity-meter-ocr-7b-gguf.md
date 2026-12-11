# mradermacher/Electricity-Meter-OCR-7B-GGUF

## Resumen

Electricity-Meter-OCR-7B-GGUF es la version cuantizada en formato GGUF del modelo Word2Li/Electricity-Meter-OCR-7B, un modelo multimodal especializado en el reconocimiento optico de caracteres (OCR) aplicado especificamente a contadores electricos. Lo publica mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad de inferencia local, y deriva del modelo original de Word2Li, que fue entrenado presumiblemente mediante llama-factory.

El modelo resuelve un problema muy concreto: extraer de forma automatica las lecturas numericas de contadores electricos a partir de imagenes, una tarea tipica en digitalizacion de utilities, mantenimiento industrial y lectura remota de contadores. Con 7.615.616.512 parametros (aproximadamente 7,6 mil millones), se situa en la categoria de modelos de 7-8B, lo que lo hace desplegable en hardware de consumo cuando se cuantiza adecuadamente.

La relevancia de esta ficha radica en que se trata de un modelo de nicho (OCR especializado en un dominio muy concreto) distribuido con licencia MIT y con un conjunto amplio de cuantizaciones estaticas (desde Q2_K hasta f16, ademas de los suplementos multimodales mmproj), lo que facilita su uso en entornos con recursos limitados. No obstante, la informacion publica sobre arquitectura, datos de entrenamiento y benchmarks es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal con suplemento de vision mmproj; probablemente transformer basado en un LLM de ~7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; suplementos mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors para el modelo base original) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. El modelo base (Word2Li/Electricity-Meter-OCR-7B) se etiqueta con llama-factory y full, lo que sugiere que fue entrenado mediante ajuste completo (full fine-tuning) utilizando el framework LLaMA-Factory sobre un modelo de lenguaje de aproximadamente 7,6 mil millones de parametros. La presencia de ficheros mmproj (multi-modal supplement) confirma que se trata de un modelo multimodal con capacidad de procesar imagenes, es decir, un modelo vision-lenguaje adaptado a la tarea de OCR de contadores.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion la realiza mradermacher con cuantizaciones estaticas; segun la model card, las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes, orientado especificamente a la lectura de contadores electricos.
- Procesamiento multimodal: acepta imagenes junto con texto gracias a los ficheros mmproj (Q8_0 y f16).
- Generacion de texto conversacional (etiqueta conversational en Hugging Face).
- Extraccion de lecturas numericas de displays de contadores.
- Capacidad de inferencia local mediante llama.cpp y derivados al estar en formato GGUF.
- Soporte limitado al idioma ingles segun la model card.

No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Digitalizacion de lecturas de contadores electricos: el modelo procesa fotografias de contadores y extrae la lectura numerica, lo que permite automatizar la facturacion y el seguimiento de consumo en empresas de utilities.
- Lectura remota en campo: integrado en aplicaciones moviles, un operario fotografia el contador y el modelo devuelve la lectura, reduciendo errores de transcripcion manual.
- Mantenimiento industrial: monitorizacion automatizada de contadores en plantas e instalaciones donde se requiere registrar consumos periodicamente sin intervencion humana.
- Procesamiento por lotes de imagenes historicas: con las cuantizaciones Q4_K_M o Q5_K_M se puede ejecutar en servidores modestos para procesar grandes volumenes de fotografias de contadores archivadas.
- Despliegue en dispositivos de borde: las cuantizaciones Q2_K (3,1 GB) y Q3_K_S (3,6 GB) permiten ejecutar el modelo en equipos con poca VRAM o incluso en CPU, util para dispositivos de campo.
- Verificacion y auditoria de facturas: extraer la lectura del contador a partir de la imagen aportada por el cliente para contrastar con la lectura facturada.
- Prototipado rapido en investigacion: al estar disponible en GGUF con licencia MIT, sirve como base para experimentos de OCR especializado sin necesidad de infraestructura de GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo, sin contar el suplemento mmproj):
  - Q2_K: ~3,1 GB
  - Q3_K_S: ~3,6 GB
  - Q4_K_S / Q4_K_M: ~4,6-4,8 GB
  - Q5_K_M: ~5,5 GB
  - Q6_K: ~6,4 GB
  - Q8_0: ~8,2 GB
  - f16: ~15,3 GB
- Suplemento multimodal mmproj: ~1,0 GB (Q8_0) o ~1,5 GB (f16), que se suma a los pesos del modelo.
- GPU recomendadas: para cuantizaciones Q4-Q5 basta una GPU consumer con 8 GB de VRAM (RTX 3060 Ti, RTX 4060, RTX 3070). Para Q8_0 se recomienda 12 GB o mas (RTX 4070 Ti, RTX 4080). Para f16 se necesita una GPU de 24 GB (RTX 3090, RTX 4090) o superior (A100, H100).
- Cabe en GPU consumer: si, en la mayoria de cuantizaciones (Q2_K a Q6_K) cabe en GPUs de 6-8 GB; Q8_0 requiere 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF y mmproj para modelos multimodales. El modelo base original usa transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Electricity-Meter-OCR-7B (este) | ~7,6B | No disponible | OCR multimodal especializado | MIT | GGUF en HF |
| Qwen2.5-VL-7B | ~7B | No disponible en esta ficha | Vision-lenguaje generalista | Apache 2.0 (segun modelo original) | HF |
| MiniCPM-V 2.6 | ~8B | No disponible en esta ficha | Vision-lenguaje generalista | No disponible en esta ficha | HF |
| LLaVA-1.6 (7B) | ~7B | No disponible en esta ficha | Vision-lenguaje generalista | No disponible en esta ficha | HF |

Nota: los datos de los modelos comparables no provienen de la informacion proporcionada y deben verificarse en sus fichas oficiales. La comparativa se ofrece solo como referencia de categoria; no se dispone de datos de rendimiento comparativo para este modelo.

## Limitaciones y advertencias

- El modelo esta especializado en OCR de contadores electricos; su rendimiento fuera de ese dominio (documentos generales, otras tipografias, otros idiomas) es previsiblemente limitado.
- Solo se declara soporte de ingles; no se garantiza un buen funcionamiento con textos en castellano u otros idiomas.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su precision en la tarea.
- Riesgo de alucinacion: como todo modelo generativo, puede producir lecturas numericas plausibles pero incorrectas, especialmente con imagenes borrosas o mal iluminadas; se recomienda validacion posterior en produccion.
- La model card no documenta sesgos conocidos, pero al ser un modelo de nicho entrenado con datos probablemente limitados, puede presentar sesgos hacia los tipos de contador y condiciones de imagen presentes en el dataset de entrenamiento.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar la precision del OCR; para produccion se recomienda Q4_K_M o superior.
- La licencia MIT permite uso comercial, pero se recomienda revisar la licencia del modelo base original (Word2Li/Electricity-Meter-OCR-7B) para confirmar compatibilidad.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de casos de uso con entradas largas.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/Electricity-Meter-OCR-7B-GGUF
- Modelo base original: https://huggingface.co/Word2Li/Electricity-Meter-OCR-7B
- Pagina de descargas del autor: https://hf.tst.eu/model#Electricity-Meter-OCR-7B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
