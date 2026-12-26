# mradermacher/Llama-3_2-1B-suicide-related-text-classification-GGUF

## Resumen

`Llama-3_2-1B-suicide-related-text-classification-GGUF` es una cuantizacion en formato GGUF del modelo `AndresR2909/Llama-3_2-1B-suicide-related-text-classification`, un ajuste fino de Llama 3.2 1B orientado a la clasificacion de texto relacionado con suicidio. La cuantizacion la publica mradermacher, conocido por producir versiones GGUF de modelos open source para su uso con llama.cpp, Ollama y otros runtimes de inferencia local. El modelo original lo desarrolla el usuario AndresR2909 y esta pensado como clasificador especializado en ingles.

El modelo cuenta con 1.235.814.432 parametros (aproximadamente 1,2 B) y hereda la arquitectura transformer de Llama 3.2 1B, con una ventana de contexto que en los modelos base de esa familia es de 131.072 tokens (no confirmado en la informacion disponible para este ajuste). Su relevancia actual radica en que permite ejecutar un clasificador sensible a contenido de riesgo en hardware muy modesto, incluso en CPU o GPUs de gama de entrada, gracias a las cuantizaciones de 0,7 a 2,6 GB.

El repositorio ocupa 11,6 GB e incluye 12 variantes GGUF (Q2_K hasta f16), con 152 descargas registradas y 0 likes en el momento de la consulta. La licencia y la pipeline no estan declaradas en los metadatos disponibles, lo que limita su uso directo en produccion sin verificar antes las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama 3.2 1B, no confirmado en detalle) |
| Parametros totales | 1.235.814.432 (~1,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del ajuste (heredada de Llama 3.2 1B: 131.072 tokens segun la familia base, no confirmado aqui) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors/transformers |
| Libreria | transformers |
| Tamano del repo | 11,6 GB |
| Modelo base | AndresR2909/Llama-3_2-1B-suicide-related-text-classification |
| Fecha de creacion | 2024-10-16 |
| Ultima actualizacion | 2026-12-25 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Llama 3.2 1B, un transformer decoder-only de 1,2 B de parametros desarrollado por Meta. La cuantizacion realizada por mradermacher utiliza cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) sobre los pesos del modelo base `AndresR2909/Llama-3_2-1B-suicide-related-text-classification`. No se dispone de informacion sobre el dataset de ajuste, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La model card de la cuantizacion indica que las versiones ponderadas/imatrix no estaban disponibles en el momento de la publicacion. Las cuantizaciones IQ son preferibles frente a cuantizaciones no IQ de tamano similar segun la propia documentacion del autor. No se han documentado innovaciones tecnicas adicionales especificas de este ajuste (por ejemplo, decodificacion especulativa o atencion lineal).

## Capacidades

- Clasificacion de texto relacionado con suicidio en ingles (tarea principal del ajuste).
- Generacion de texto conversacional (el modelo base es de tipo chat y el repositorio incluye la etiqueta `conversational`).
- Soporte de inferencia local via GGUF con llama.cpp, Ollama y runtimes compatibles.
- Endpoints compatibles con la API de Hugging Face (`endpoints_compatible`).
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderacion de contenido en foros y redes sociales: el modelo permite clasificar mensajes de usuarios en busca de texto con indicios de riesgo suicida, ejecutandose en local con cuantizaciones Q4_K_M (0,9 GB) sobre CPU o GPU de gama baja.
- Sistemas de alerta temprana en plataformas de mensajeria: integracion en pipelines que analizan mensajes en tiempo real y escalan a equipos humanos cuando el clasificador detecta riesgo, reduciendo el envio de datos sensibles a APIs externas.
- Investigacion academica en salud mental: procesamiento de corpus en ingles para estudios de prevalencia de lenguaje de riesgo, con la ventaja de ejecucion offline sobre datasets que no pueden salir de un entorno controlado.
- Clasificacion por lotes en entornos con recursos limitados: las cuantizaciones Q2_K y Q3_K (0,7-0,8 GB) permiten desplegar el modelo en servidores sin GPU y procesar grandes volumenes de texto a bajo coste.
- Prototipado rapido de clasificadores especializados: el modelo sirve como base para validar pipelines de moderacion antes de invertir en modelos mas grandes o en etiquetado humano.
- Filtrado previo en pipelines de anotacion: uso como clasificador de primera fase para separar textos candidatos que requieren revision humana o modelos mas capaces.
- Despliegue en dispositivos edge: el tamano del f16 (2,6 GB) y de las cuantizaciones mas pequenas permite ejecucion en portatiles sin GPU dedicada para aplicaciones de salud digital.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,7 y 0,9 GB para cuantizaciones Q2_K a Q4_K_M; 1,0-1,1 GB para Q5/Q6; 1,4 GB para Q8_0; 2,6 GB para f16.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3050, RTX 4060); tambien funciona en CPU sin GPU.
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores GGUF compatibles con la API de OpenAI; el modelo base admite transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dada la escala de 1,2 B de parametros y las cuantizaciones Q4, se espera una ejecucion en tiempo real en CPU moderna y muy rapida en GPU consumer, pero no hay cifras confirmadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este ajuste ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base Llama 3.2 1B de Meta comparte arquitectura y numero de parametros, pero la comparativa de calidad en clasificacion de riesgo suicida no esta documentada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3_2-1B-suicide-related-text-classification-GGUF | 1,2 B | No disponible | No disponible | GGUF en HF (12 quants) |
| Llama 3.2 1B (Meta) | 1,2 B | 131.072 tokens (familia) | Llama 3.2 Community License | HF, GGUF multiples |
| No disponible | - | - | - | - |

## Limitaciones y advertencias

- Tarea de alto riesgo: el modelo esta orientado a deteccion de riesgo suicida y cualquier uso en produccion debe ir acompanado de revision humana y protocolos clinicos; no sustituye a profesionales de salud mental.
- Sesgos conocidos: hereda los sesgos del modelo base Llama 3.2 1B y del dataset de ajuste, cuyo contenido y composicion no estan documentados.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir clasificaciones inconsistentes o texto no relacionado con la tarea si se usa fuera del formato esperado.
- Limitacion de idioma: solo ingles segun la etiqueta; su rendimiento en castellano u otros idiomas no esta verificado.
- Licencia no declarada: la licencia del ajuste no aparece en los metadatos; es necesario revisar la licencia del modelo base de Meta (Llama 3.2 Community License) y las condiciones del repositorio original antes de cualquier uso comercial.
- Cuantizaciones de baja precision: Q2_K y Q3 pueden degradar significativamente la calidad de clasificacion; los autores recomiendan Q4_K_M o superiores para uso general.
- Ausencia de documentacion de entrenamiento: no se describen datos, metricas de evaluacion ni protocolo de ajuste, lo que impide estimar su fiabilidad en poblaciones reales.
- Tamano reducido: con 1,2 B de parametros, la profundidad de razonamiento y la cobertura de casos limite es limitada en comparacion con modelos de mayor escala.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-3_2-1B-suicide-related-text-classification-GGUF
- Modelo base: https://huggingface.co/AndresR2909/Llama-3_2-1B-suicide-related-text-classification
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama-3_2-1B-suicide-related-text-classification-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
