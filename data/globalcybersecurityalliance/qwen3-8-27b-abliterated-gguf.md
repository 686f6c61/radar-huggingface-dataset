# GlobalCybersecurityAlliance/Qwen3.8-27B-Abliterated-GGUF

## Resumen

Qwen3.8-27B-Abliterated-GGUF es un derivado comunitario, publicado por GlobalCybersecurityAlliance (GCSA-AiLab), del modelo oficial Qwen/Qwen3.8-27B de Alibaba. Se trata de un modelo denso de 27 000 millones de parametros (26 895 998 464 en los metadatos del Hub) con arquitectura multimodal que procesa texto, imagenes y video, y genera texto, codigo o llamadas a herramientas. La variante "Abliterated" aplica una modificacion experimental del comportamiento de rechazo (abliteration), lo que reduce de forma significativa los filtros de seguridad del modelo original.

El repositorio se distribuye como archivo publico de cuantizaciones GGUF para llama.cpp, con cuatro niveles (Q4_K_M, Q4_K_S, Q6_K y Q8_0) y un fichero opcional de multi-token prediction (MTP) para decodificacion especulativa. La ventana de contexto nativa es de 262 144 tokens, ampliable hasta 1 000 000 con YaRN, lo que lo situa en la gama alta de contexto para un modelo denso de este tamano. El repo ocupa 91,0 GB en total y acumula 3 358 descargas y 1 me gusta desde su creacion el 19 de agosto de 2026.

Es relevante ahora porque combina tres tendencias simultaneas: modelos multimodales densos de ~27B ejecutables en hardware de consumo mediante cuantizacion de 4 bits, contexto de cientos de miles de tokens y decodificacion especulativa mediante MTP. Ahora bien, la eliminacion de los mecanismos de rechazo lo convierte en una herramienta de investigacion, no en un componente apto para produccion sin controles adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (hibrido Gated DeltaNet + atencion con puerta), 64 capas |
| Parametros totales | 26 895 998 464 (~27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262 144 tokens nativos; hasta 1 000 000 con YaRN |
| Tipos de cuantizacion | GGUF: Q4_K_S (14,985 GiB), Q4_K_M (15,897 GiB), Q6_K (21,142 GiB), Q8_0 (27,218 GiB); MTP opcional en BF16 |
| Idiomas soportados | Multilingue (lista de idiomas no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero `mmproj` para vision; MTP en BF16 |
| Modelo base | Qwen/Qwen3.8-27B |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 91,0 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Qwen3.8-27B, que parte de la linea Qwen3.5 y anade comprension nativa de imagen y video. Consta de 64 capas organizadas en grupos donde cada grupo combina tres capas Gated DeltaNet con una capa de atencion con puerta, un diseno hibrido que mezcla mecanismos de estado lineal con atencion clasica para reducir el coste de contexto largo. Soporta multi-token prediction (MTP), lo que permite decodificacion especulativa: predecir varios tokens por paso y validarlos, acelerando la generacion.

La parte de vision se distribuye aparte: para entrada de imagen es necesario cargar el fichero `mmproj` correspondiente del mismo repositorio GGUF, con un runtime que soporte esta arquitectura. El modelo base dispone de control ajustable del esfuerzo de razonamiento por peticion. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La modificacion "abliterated" es un ajuste comunitario del comportamiento de rechazo; su metodo exacto (direccion de abliteracion, capas intervenidas, datos usados) no esta documentado en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 262 144 tokens nativos (1 000 000 con YaRN).
- Comprension de imagenes y video: lectura de diagramas tecnicos, documentos y preguntas sobre contenido de video.
- Generacion de codigo a partir de descripciones o de contenido visual.
- Llamadas a herramientas (tool calling) y emision de peticiones de funcion estructuradas.
- Razonamiento multi-paso con planificacion y revision de pasos a partir de los resultados de herramientas.
- Esfuerzo de razonamiento configurable por peticion.
- Decodificacion especulativa mediante MTP opcional.
- Capacidad multilingue declarada en la model card (sin enumerar idiomas concretos).
- Modo de filtrado de seguridad reducido de forma experimental (abliteration), que altera el comportamiento de rechazo.

## Casos de uso

- Analisis de documentacion tecnica y diagramas: el modelo admite entrada de imagen mediante el `mmproj` correspondiente y puede extraer informacion de planos, esquemas y tablas, util en ingenieria y auditoria de documentacion.
- Revision de codigo asistida por capturas o video: combinando vision y generacion de codigo, sirve para convertir capturas de errores o grabaciones de pantalla en parches o explicaciones.
- Agentes con herramientas y contexto largo: los 262 144 tokens nativos permiten mantener historicos extensos de conversacion y resultados de herramientas dentro de un mismo contexto, con planificacion multi-paso.
- Investigacion en seguridad de modelos: es el uso mas coherente con su origen, ya que permite estudiar el efecto de la abliteration sobre el comportamiento de rechazo, la calibracion de seguridad y los modos de fallo.
- Evaluacion de decodificacion especulativa: el fichero MTP en BF16 permite medir ganancias de throughput en llama.cpp sobre un modelo denso de 27B con cuantizaciones de distintos niveles.
- Procesamiento de video en local: la combinacion de vision nativa de video con cuantizacion Q4_K_S (14,985 GiB) hace viable la inferencia en una estacion de trabajo con GPU de 24 GB, para tareas de resumen o extraccion de informacion.
- Prototipado rapido de asistentes multimodales en entornos aislados: con llama.cpp y una cuantizacion Q6_K o Q8_0 se puede desplegar un asistente local sin dependencias de API externas.
- Generacion de codigo multilingue en pipelines de CI/CD: soporta tool calling y puede integrarse como generador de parches en automatizaciones, siempre con revision humana obligatoria dado el filtrado reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada solo para pesos: Q4_K_S ~15,0 GiB, Q4_K_M ~15,9 GiB, Q6_K ~21,1 GiB, Q8_0 ~27,2 GiB. Hay que sumar el contexto KV cache y, si se usa imagen o video, el fichero `mmproj`.
- GPU consumer: las cuantizaciones Q4 encajan en GPUs de 24 GB (RTX 3090, RTX 4090, RTX 5090) con contexto moderado; Q6_K queda muy justa en 24 GB; Q8_0 requiere 32 GB o mas y no cabe en consumer de 24 GB con contexto amplio.
- GPU de datacenter: A100 40/80 GB, H100 80 GB o L40S 48 GB son adecuadas para Q8_0 y contextos largos.
- Despliegue: llama.cpp es el runtime principal (formatos GGUF y fichero `mmproj`); el repo incluye la etiqueta `endpoints_compatible`. No hay informacion sobre vLLM, Ollama o TGI para esta variante.
- Latencia y throughput: no disponibles. El fichero MTP opcional (BF16) permite decodificacion especulativa y previsiblemente reduce la latencia por token, pero no se publican cifras.
- Almacenamiento: el repo completo ocupa 91,0 GB; la model card recomienda descargar solo una carpeta de cuantizacion para evitar bajar el archivo entero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlobalCybersecurityAlliance/Qwen3.8-27B-Abliterated-GGUF | 26,9B denso | 262 144 nativos, 1M con YaRN | Texto, imagen, video | Apache-2.0 | GGUF en el Hub (repo de 91 GB) |
| Qwen/Qwen3.8-27B (upstream) | 27B denso | 262 144 nativos, 1M con YaRN | Texto, imagen, video | Apache-2.0 | Hub oficial, pesos sin cuantizar |
| Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M (repo hermano) | 27B denso | Igual | Texto, imagen, video | Apache-2.0 | Hub, 15,897 GiB por cuantizacion |
| Modelos abliterated de la comunidad de ~27B (Qwen3, Llama, Gemma) | Variable | Variable | Principalmente texto | Variable segun base | Hub y GGUF en llama.cpp |

## Limitaciones y advertencias

- Filtrado de seguridad reducido de forma experimental: la propia model card advierte de riesgo significativo de generar contenido sensible, controvertido o inapropiado. No es apto para usuarios menores ni para aplicaciones con requisitos de seguridad altos.
- La model card desaconseja el uso directo en produccion o en aplicaciones comerciales orientadas al publico y recomienda entornos de investigacion, pruebas o controlados.
- Los cambios sobre el comportamiento de rechazo pueden alterar las salvaguardas del modelo base; se debe validar cualquier medida de seguridad antes de usar el modelo.
- La responsabilidad legal y etica es del usuario; el contenido generado puede tener implicaciones legales.
- El modelo es un derivado comunitario no oficial; no hay garantias de soporte, mantenimiento ni paridad con el upstream.
- El repo completo pesa 91,0 GB; descargarlo entero sin filtrar carpetas es innecesariamente costoso.
- La cuantizacion introduce degradacion de calidad frente a los pesos originales, especialmente visible en Q4_K_S.
- La model card no publica idiomas concretos ni datos de sesgo o alucinacion; estos aspectos no pueden evaluarse con la informacion disponible.
- La entrada de imagen exige el fichero `mmproj` correcto y un runtime compatible; no todos los frontends de llama.cpp lo soportan igual.
- Recomendacion expresa de la model card: monitorizacion en tiempo real de las salidas y revision manual cuando sea necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlobalCybersecurityAlliance/Qwen3.8-27B-Abliterated-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Guia en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/en.md
- Guia en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/zh-CN.md
- Guia en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/zh-TW.md
- Guia en japones: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/ja.md
- Guia en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/ko.md
- Guia en frances: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/fr.md
- Guia en portugues: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/pt.md
- Detalles tecnicos (ingles): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/technical-en.md
- Detalles tecnicos (chino simplificado): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/technical-zh-CN.md
- Repositorio hermano Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M
- Repositorio hermano Q4_K_S: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S
- Repositorio hermano Q6_K: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q6_K
- Repositorio hermano Q8_0: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0
- Fichero MTP opcional en BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16
- Carpeta Q4_K_M del archivo: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/tree/main/Q4_K_M
- Carpeta Q4_K_S del archivo: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/tree/main/Q4_K_S
- Carpeta Q6_K del archivo: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/tree/main/Q6_K
- Carpeta Q8_0 del archivo: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/tree/main/Q8_0
