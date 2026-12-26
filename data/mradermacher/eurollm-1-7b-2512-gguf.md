# mradermacher/EuroLLM-1.7B-2512-GGUF

## Resumen
EuroLLM-1.7B-2512-GGUF es la distribucion en formato GGUF del modelo EuroLLM-1.7B-2512, publicado por mradermacher a partir de los pesos oficiales de utter-project/EuroLLM-1.7B-2512. El modelo base es un transformer decoder-only de 1,66 mil millones de parametros desarrollado en el contexto del proyecto EuroLLM, orientado a cubrir las lenguas oficiales de la Union Europea y otros idiomas europeos.

El problema que resuelve es doble: por un lado, ofrece cobertura multilingue de 35 idiomas (incluido el castellano) con un tamano reducido; por otro, esta distribucion GGUF permite ejecutar el modelo en CPU o GPU de consumo mediante llama.cpp, Ollama o servidores compatibles con GGUF, sin depender de cuantizacion dinamica en tiempo de carga.

Es relevante ahora por su fecha de publicacion reciente (diciembre de 2026) y porque proporciona cuantizaciones curadas desde Q2_K (0,8 GB) hasta f16 (3,4 GB), con licencia Apache 2.0, lo que facilita el despliegue en entornos con recursos limitados y la integracion en aplicaciones multilingues europeas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no disponible mas detalle en la informacion proporcionada) |
| Parametros totales | 1.656.850.432 (1,66 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (ademas de variantes i1 en el repo hermano) |
| Idiomas soportados | 35: en, de, es, fr, it, pt, pl, nl, tr, sv, cs, el, hu, ro, fi, uk, sl, sk, da, lt, lv, et, bg, no, ca, hr, ga, mt, gl, zh, ru, ko, ja, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (y pesos originales en transformers en el repo base) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base mas alla de tratarse de un transformer decoder-only de 1,66 B de parametros. El repositorio indica que los pesos originales estan en formato transformers y que esta distribucion es una cuantizacion estatica (static quants) generada por mradermacher a partir de utter-project/EuroLLM-1.7B-2512.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El autor del repo de cuantizacion indica que existe una version con cuantizacion ponderada/imatrix (i1) en un repositorio separado.

## Capacidades
- Generacion de texto en 35 idiomas, con especial cobertura de lenguas europeas (castellano, catalan, gallego, frances, aleman, italiano, portugues, griego, hungaro, finlandes, ucraniano, etc.).
- Capacidades de conversacion multilingue en formato texto.
- Compatibilidad con el ecosistema GGUF: ejecucion via llama.cpp, Ollama y servidores compatibles.
- Compatibilidad con endpoints de Hugging Face (tag endpoints_compatible).
- Soporte de tool calling, function calling, modo agente, razonamiento multi-paso, pensamiento explicito o capacidades multimodales: no disponibles en la informacion proporcionada.

## Casos de uso
- Traduccion y generacion de texto multilingue europea: el modelo cubre 35 idiomas, incluidos idiomas menos representados en modelos cerrados de gran tamano como el maltes, el gaélico o el esloveno, lo que permite construir servicios de traduccion o redaccion local en entornos sin dependencia de APIs externas.
- Atencion al cliente en castellano y otras lenguas cooficiales: al soportar en, es, ca, gl y 31 idiomas adicionales, puede desplegarse en chat multi-turno para usuarios de distintos paises de la UE sobre infraestructura propia.
- Procesamiento de documentos administrativos europeos: resumen y clasificacion de textos legales o institucionales multilingues en maquinas modestas gracias a las cuantizaciones Q4_K (1,1 GB).
- Generacion de contenido editorial: asistencia de redaccion o reescritura en 35 idiomas para redacciones con diversidad linguistica, ejecutandose en portatiles con CPU.
- Prototipado en investigacion sobre NLP europeo: experimentos comparativos con un modelo de 1,66 B, Apache 2.0 y cuantizaciones de baja precision para evaluar el impacto de la cuantizacion en tareas multilingues.
- Despliegue en entornos embebidos o edge: la version Q2_K ocupa 0,8 GB y puede ejecutarse en dispositivos con memoria restringida para tareas de generacion textual offline.
- Datos sinteticos y aumentacion multilingue: generacion a gran escala de corpus en idiomas con pocos recursos dentro del conjunto europeo cubierto por el modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,8 GB (Q2_K), 1,0-1,1 GB (Q3/IQ4/Q4), 1,3 GB (Q5), 1,5 GB (Q6), 1,9 GB (Q8_0) y 3,4 GB (f16) solo para los pesos; hay que anadir el espacio para el contexto KV, no cuantificado en esta ficha.
- GPU recomendadas: cualquier GPU con al menos 1,5-2 GB de VRAM libre es suficiente para cuantizaciones Q4-Q8; en entornos de servidor se puede ejecutar en A100, H100 o L4, aunque el modelo es muy pequeno para aprovechar dichas GPU.
- Cabe en GPUs de consumo: si, en practicamente cualquier GPU consumer (GTX 1650, RTX 3050, RTX 4060, RTX 4090) e incluso en CPU de consumo.
- Opciones de despliegue: llama.cpp, Ollama, servidores GGUF compatibles con endpoints; tambien la version transformers del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EuroLLM-1.7B-2512-GGUF | 1,66 B | No disponible | Apache 2.0 | GGUF | 35 idiomas, cuantizaciones Q2_K-f16 |
| EuroLLM-1.7B-2512 (base) | 1,66 B | No disponible | Apache 2.0 | transformers | Mismos pesos sin cuantizar |
| EuroLLM-1.7B-2512-i1-GGUF | 1,66 B | No disponible | Apache 2.0 | GGUF imatrix | Cuantizacion ponderada, repo hermano del mismo autor |
| Alternativas de ~1-2 B multilingues | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo entrenado previsiblemente con datos web y de la UE caben sesgos linguisticos y culturales estandar, pero no estan documentados.
- Riesgo de alucinacion: intrínseco a modelos de 1,66 B; se recomienda verificar hechos en aplicaciones de produccion.
- Limitaciones de contexto o idioma: el tamano de contexto no se indica en la informacion disponible; la cobertura de 35 idiomas no garantiza calidad uniforme, y los idiomas con menos datos pueden tener rendimiento inferior.
- Restricciones de licencia: licencia Apache 2.0, permite uso comercial con atribucion y sin obligacion de compartir derivados, pero el repo del modelo base incluye un formulario de acceso (extra_gated_fields) que solicita datos de contacto al equipo EuroLLM; debe revisarse si dicho formulario aplica al repo base y no a esta cuantizacion.
- Caveats para produccion: no hay informacion sobre tool calling, razonamiento o capacidades de agente; las cuantizaciones Q2_K y Q3 pueden degradar tareas de razonamiento y generacion multilingue; el modelo es de pequeno tamano y no debe usarse en tareas de alta exigencia sin validacion previa.

## Enlaces
- Repo GGUF: https://huggingface.co/mradermacher/EuroLLM-1.7B-2512-GGUF
- Modelo base: https://huggingface.co/utter-project/EuroLLM-1.7B-2512
- Repo hermano con cuantizacion imatrix: https://huggingface.co/mradermacher/EuroLLM-1.7B-2512-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#EuroLLM-1.7B-2512-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitud de cuantizaciones: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
