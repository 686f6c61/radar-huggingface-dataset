# mradermacher/Ranat-1.1-30B-GGUF

## Resumen

Ranar-1.1-30B-GGUF es la version cuantizada en formato GGUF del modelo Ranat-1.1-30B, desarrollado por wowshowman y cuantizado por mradermacher. Se trata de un modelo multimodal de tipo vision-language de aproximadamente 27 850 millones de parametros, con licencia Apache 2.0 y capacidad declarada para razonamiento, tool calling y conversacion multilingue en tailandes e ingles. Su relevancia inmediata radica en que permite ejecutar un modelo de casi 30B en hardware de consumo o en servidores modestos gracias a las cuantizaciones GGUF publicadas, que van desde Q2_K (10,8 GB) hasta Q8_0 (29,7 GB).

La ficha se centra en el repositorio de cuantizaciones estaticas de mradermacher, que incluye tambien los archivos `mmproj` necesarios para habilitar la entrada de imagen en modelos multimodales. No se han publicado datos sobre arquitectura interna, longitud de contexto ni resultados de benchmarks en la informacion disponible, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal con soporte de vision; etiquetado `muse-glimmer`) |
| Parametros totales | 27 854 794 240 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; complementos multimodales mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (derivado del modelo base en formato Hugging Face/transformers) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base: la model card del repositorio cuantizado no especifica si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni el numero exacto de capas, cabezas de atencion o dimensiones del modelo. El etiquetado del Hub indica que es un modelo multimodal con soporte de vision, y la presencia de archivos `mmproj` confirma la integracion de un proyector multimodal que permite procesar entradas de imagen junto al texto.

En cuanto al entrenamiento, las etiquetas del repositorio mencionan SFT (supervised fine-tuning) y DPO (direct preference optimization), asi como capacidades de tool calling y razonamiento, lo que indica una fase de ajuste supervisado seguida de optimizacion por preferencias. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si existio una fase adicional de RLHF. Tampoco hay informacion sobre innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en tailandes e ingles.
- Razonamiento y capacidad de tool calling / function calling, segun las etiquetas del modelo.
- Capacidad multimodal con entrada de imagenes (soportada mediante los archivos `mmproj`).
- Posible modo de razonamiento explicito, si bien la model card no detalla etiquetas think ni parametros de control.
- Ajuste mediante SFT y DPO, orientado a calidad conversacional y alineacion con preferencias.
- Compatibilidad con despliegue en Ollama y en el ecosistema GGUF (llama.cpp y derivados).
- Sin informacion sobre soporte de audio, agentes multi-paso o capacidades de codigo verificadas.

## Casos de uso

- Atencion al cliente en tailandes e ingles: el modelo puede gestionar conversaciones multi-turno en ambos idiomas gracias a su entrenamiento bilingue declarado, con la ventaja de desplegarse en infraestructura modesta mediante cuantizaciones Q4_K_M (17 GB).
- Analisis de imagenes con descripcion textual: los archivos `mmproj` permiten procesar imagenes y generar descripciones o respuestas contextualizadas, util para clasificacion visual asistida o revision de documentos escaneados.
- Asistentes con tool calling: las etiquetas de tool-calling sugieren la posibilidad de conectar el modelo con APIs externas para consulta de datos estructurados, integrable en pipelines de agentes mediante Ollama o llama.cpp.
- Despliegue local en estaciones de trabajo: la cuantizacion Q4_K_S (16,2 GB) es adecuada para GPUs de consumo de gama alta como la RTX 4090 (24 GB), permitiendo prototipado sin depender de la nube.
- Generacion de contenido bilingue para mercados del sudeste asiatico: el soporte de tailandes es poco comun en modelos abiertos de este tamano, lo que lo hace util para localizacion de contenidos y traduccion asistida entre th y en.
- Investigacion en modelos multimodales cuantizados: permite evaluar el impacto de distintas cuantizaciones (de Q2_K a Q8_0) en tareas de vision y razonamiento sobre un modelo de ~27,8B con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~10,8 GB; Q4_K_S ~16,2 GB; Q4_K_M ~17,0 GB; Q6_K ~23,0 GB; Q8_0 ~29,7 GB. A ello hay que sumar el complemento multimodal mmproj (2,2 GB en Q8_0 o 3,9 GB en f16) si se usa entrada de imagen, mas el overhead de contexto KV.
- GPU recomendadas: para Q8_0, una A100 40GB o H100; para Q6_K, una RTX 3090/4090 (24 GB) queda muy justa y podria requerir offloading parcial; para Q4_K_M y Q4_K_S, una RTX 4090 (24 GB) o RTX 4080 (16 GB, ajustada) son opciones realistas.
- Cabe en GPU de consumo: si, en configuraciones Q4_K_S/Q4_K_M (16-17 GB) en tarjetas de 24 GB; en GPUs de 12 GB habria que recurrir a Q2_K o Q3_K_S con riesgo de perdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama (soporte etiquetado en el repo), y servidores compatibles con GGUF. No se indica soporte de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: no se dispone de datos de rendimiento ni de modelos comparables identificados en la informacion proporcionada para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- No hay informacion sobre sesgos; el entrenamiento bilingue th/en puede implicar un rendimiento desigual en espanol u otros idiomas no declarados.
- Riesgo de alucinacion inherente a modelos conversacionales de ~27,8B; no se han publicado evaluaciones de fidelidad factual.
- Todos los benchmarks y metricas de calidad estan ausentes, por lo que no es posible verificar afirmaciones sobre razonamiento o tool calling.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad, especialmente en tareas multimodales; el autor recomienda Q4_K_S y Q4_K_M como opciones equilibradas.
- No existen cuantizaciones ponderadas/imatrix en el momento de la publicacion; el autor indica que podrian no estar planificadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base procede de un autor no evaluado y sin documentacion tecnica detallada.
- El soporte de idiomas se limita a tailandes e ingles; el uso en castellano debe validarse empiricamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ranat-1.1-30B-GGUF
- Modelo base: https://huggingface.co/wowshowman/Ranat-1.1-30B
- Guia de uso GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
