# mradermacher/Klyra-350M-Support-GGUF

## Resumen

Klyra-350M-Support-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Klyra-350M-Support, un modelo de lenguaje compacto de 354.483.968 parametros orientado a tareas de atencion al cliente y soporte tecnico. El modelo original fue publicado por Jahirrrr y esta cuantizacion la mantiene mradermacher, que distribuye las versiones estaticas en distintos niveles de precision (de Q2_K a f16) para facilitar la inferencia local.

El modelo esta etiquetado para tareas de soporte al cliente, helpdesk, triage, tool calling y function calling, y emplea la arquitectura LFM2 (familia de modelos pequenos de lenguaje eficientes). Se trata de un modelo de tipo SLM (small language model) pensado para despliegue ligero en entornos donde el coste por inferencia y la huella de memoria son criticos.

La relevancia actual de esta ficha radica en su formato GGUF, que lo hace directamente ejecutable con herramientas como llama.cpp u Ollama en hardware modesto, y en su orientacion a pipelines de soporte automatizado con funcionamiento de herramientas, una combinacion poco frecuente en modelos de tan solo 350 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (tag: lfm2); detalles internos no disponibles |
| Parametros totales | 354.483.968 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) segun la model card |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM2, segun la etiqueta declarada en la model card. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas adicionales en la informacion disponible.

La model card indica que las cuantizaciones son estaticas (quantize_version: 2, convert_type: hf) y que no se han generado, de momento, cuantizaciones con imatrix o ponderadas por este autor. El repo cuantizado ocupa 3,3 GB en total e incluye hasta doce ficheros GGUF que cubren un rango de 0,3 GB (cuantizaciones bajas) a 0,8 GB (f16).

## Capacidades

- Generacion de texto en ingles orientada a conversaciones de atencion al cliente y helpdesk.
- Tool calling y function calling, segun las etiquetas declaradas del modelo.
- Triage: clasificacion y enrutamiento de tickets o consultas de soporte.
- Razonamiento conversacional multi-turno (tag: conversational).
- Modo de cuantizacion optimizado para inferencia local en formato GGUF.
- Capacidad de fine-tuning derivada de ser un modelo de 350M con checkpoint base publico.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de soporte, aunque la longitud de contexto no esta documentada, lo que obliga a validarla antes de produccion.
- Triage y enrutamiento de tickets: clasificacion de consultas entrantes por categoria o urgencia gracias a la cuantizacion ligera y al bajo coste de inferencia por peticion.
- Enlazado con herramientas de helpdesk: function calling para invocar APIs de ticketing, consulta de estado de pedidos o apertura de incidencias desde un flujo conversacional.
- Despliegue en pasarelas conversacionales de bajo coste: por su tamano (0,3-0,5 GB en cuantizaciones recomendadas) cabe en CPUs y GPUs modestas, permitiendo servidores de inferencia economicos.
- Prototipado rapido de asistentes verticales: base para fine-tuning adicional en dominios de soporte especificos antes de escalar a modelos mayores.
- Filtrado y preprocesado previo a modelos mayores: uso como clasificador o extractor de intenciones en pipelines hibridos donde el modelo grande solo interviene en casos complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en Q4_K_M/IQ4_XS, 0,5 GB en Q8_0 y 0,8 GB en f16 (mas overhead de contexto y runtime).
- Cabe holgadamente en cualquier GPU consumer, incluidas integradas y GPUs de portatil con 2 GB o menos.
- Tambien ejecutable en CPU razonablemente rapida gracias al formato GGUF y al tamano de los pesos.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (etiqueta endpoints_compatible en el Hub).
- Latencia y throughput: no disponibles; se esperan valores altos de tokens por segundo en hardware modesto por el tamano del modelo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Klyra-350M-Support-GGUF | 354,5M | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Klyra-350M-Support (base) | 354,5M | no disponible | no disponible | safetensors/transformers | Hugging Face (Jahirrrr) |
| Alternativas comparables de ~350M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria con datos verificables en la busqueda proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La licencia no figura en los metadatos del Hub ni en la model card, por lo que el uso comercial queda sin garantia hasta confirmarla con el autor del modelo base.
- La longitud de contexto no esta especificada, lo que impide dimensionar ventanas conversacionales en produccion sin pruebas previas.
- Un modelo de 350M tiene capacidad de razonamiento y generacion limitada; es esperable riesgo de alucinacion en consultas ambiguas o fuera de dominio.
- No se han publicado benchmarks que validen la calidad de tool calling o triage frente a alternativas.
- Las cuantizaciones muy bajas (Q2_K, Q3_K_M) pueden degradar la calidad; la model card recomienda Q4_K_M/Q4_K_S para uso general y advierte de calidad inferior en Q3_K_M.
- Al ser una cuantizacion creada por terceros, cualquier incidencia de la cuantizacion debe reportarse a mradermacher y no al autor original.

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/mradermacher/Klyra-350M-Support-GGUF
- Modelo base: https://huggingface.co/Jahirrrr/Klyra-350M-Support
- Pagina del autor con vista general de cuantizaciones: https://hf.tst.eu/model#Klyra-350M-Support-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa de mradermacher: https://www.nethype.de/
