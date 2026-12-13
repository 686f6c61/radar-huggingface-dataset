# mradermacher/Noctorne-12B-GGUF

## Resumen

Noctorne-12B-GGUF es la version cuantizada en formato GGUF del modelo Noctorne-12B, desarrollado originalmente por priyansupanda y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 11.900 millones de parametros, construido sobre la arquitectura Gemma (etiquetado como gemma4 en los tags del repositorio), y afinado especificamente para roleplay, narrativa, escritura creativa y conversacion. La version "uncensored" sugiere que el ajuste fino no aplica las restricciones de alineamiento habituales en modelos instruct convencionales.

El modelo resuelve la necesidad de quienes quieren ejecutar localmente (mediante llama.cpp, Ollama u otros motores compatibles con GGUF) un modelo de 12B orientado a generacion creativa sin filtros de contenido, en hardware de consumo. Al estar empaquetado en multiples cuantizaciones (desde Q2_K de 4,9 GB hasta Q8_0 de 12,8 GB), permite elegir el equilibrio entre calidad y requisitos de memoria.

Es relevante ahora porque la cuantizacion GGUF de mradermacher incluye variantes estaticas e imatrix (esta ultima en un repositorio separado), lo que facilita el despliegue en GPU de consumo y en CPU. La licencia Apache 2.0 permite uso comercial, aunque el caracter "uncensored" exige evaluacion de riesgos antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma, etiqueta gemma4; detalles no disponibles) |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y variantes imatrix en repo separado) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base priyansupanda/Noctorne-12B. Los tags indican la familia Gemma (gemma4) y el recuento real de parametros en safetensors es de 11.907.350.576, lo que lo situa en la clase de 12B. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o ajuste fino supervisado. El tag "uncensored" sugiere que el ajuste fino se realizo sobre un dataset sin las restricciones de rechazo tipicas de los modelos alineados, pero no se aportan detalles tecnicos.

La contribucion de este repositorio es la cuantizacion: mradermacher ha generado cuantizaciones estaticas (Q2_K a Q8_0) y ofrece cuantizaciones ponderadas/imatrix en el repositorio Noctorne-12B-i1-GGUF. No se documentan innovaciones arquitectonicas propias (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto creativo: narrativa, storytelling y escritura creativa en ingles.
- Roleplay conversacional: disenado para mantener personajes y dialogos multi-turno.
- Conversacion general sin filtros de rechazo (variante uncensored).
- Generacion de texto en ingles; no se declaran capacidades multilingues.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo thinking.
- No se documentan capacidades de codigo o matematicas como objetivo de entrenamiento.

## Casos de uso

- Roleplay interactivo local: el modelo puede mantener conversaciones de personaje multi-turno en ingles, ejecutandose en llama.cpp u Ollama con cuantizaciones Q4_K_M (7,5 GB) en GPUs de consumo.
- Escritura creativa asistida: generacion de relatos, dialogos y ficcion en ingles, aprovechando el ajuste fino especifico para storytelling.
- Prototipado de narrativa interactiva: integracion en motores de ficcion interactiva o videojuegos donde se necesita generacion de dialogo sin restricciones de contenido, con la salvedad de revisar el filtrado en produccion.
- Experimentacion en investigacion sobre modelos sin alineamiento: util para estudiar comportamiento, sesgos y riesgos de modelos uncensored en entornos controlados.
- Despliegue en hardware modesto: las variantes Q2_K (4,9 GB) y Q3_K_S (5,6 GB) permiten ejecucion en CPU o GPUs con poca VRAM para pruebas de concepto.
- Generacion de contenido editorial en ingles: borradores de ficcion y material creativo, con revision humana obligatoria dado el caracter uncensored.
- Fine-tuning posterior: al estar bajo Apache 2.0, puede servir como base para ajustes adicionales en dominios creativos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q2_K ~5 GB, Q3_K_S ~6 GB, Q4_K_M ~8 GB, Q5_K_M ~9 GB, Q6_K ~10 GB, Q8_0 ~13 GB (mas overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 4090 para cuantizaciones altas; A100/H100 para despliegues concurrentes o contexto largo.
- Cabe en GPU de consumo: si, con Q4_K_M o inferiores en tarjetas de 8-12 GB; Q8_0 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros motores compatibles con GGUF. El modelo base (safetensors) puede servirse con vLLM o TGI, pero este repositorio es exclusivamente GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Noctorne-12B-GGUF | 11,9B | no disponible | Apache 2.0 | GGUF | Roleplay/creativo, uncensored, solo ingles |
| Modelos de 12B de la familia Gemma (base) | ~12B | no disponible | Gemma license (segun version) | safetensors/GGUF | Uso general, alineados |
| Otros GGUF de 12-13B para roleplay (p. ej. variantes de Mistral/Llama fine-tuned) | 12-13B | variable | variable | GGUF | Ecosistema amplio de fine-tunes creativos |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Modelo "uncensored": puede generar contenido sensible, ofensivo o inapropiado; requiere moderacion y revision antes de cualquier uso publico.
- Solo soporta ingles; no se declaran capacidades multilingues.
- Riesgo de alucinacion inherente a modelos de 12B sin datos de evaluacion publicados.
- No hay informacion sobre la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- No se documentan sesgos especificos, pero el ajuste fino sin alineamiento puede amplificar sesgos del dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al desplegador la responsabilidad legal y etica del contenido generado.
- El repositorio pesa 83,4 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.
- Fecha de creacion indicada como 2026-12-10, lo que puede indicar un error en los metadatos; verificar antes de citar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Noctorne-12B-GGUF
- Modelo base: https://huggingface.co/priyansupanda/Noctorne-12B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Noctorne-12B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Noctorne-12B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
