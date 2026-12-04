# mradermacher/Llama-Theorem-SFT-3B-GGUF

## Resumen

Llama-Theorem-SFT-3B-GGUF es la version cuantizada en formato GGUF del modelo Ivine111/Llama-Theorem-SFT-3B, un ajuste fino mediante LoRA (posteriormente fusionado) sobre la familia Llama 3.2. El trabajo de cuantizacion lo firma mradermacher, un autor habitual en el ecosistema de publicacion de variantes GGUF para su uso en llama.cpp y herramientas compatibles. El modelo resultante conserva la licencia Llama 3.2 y esta orientado exclusivamente al idioma ingles.

El modelo base cuenta con 3.212.749.888 parametros (aproximadamente 3,2 mil millones), lo que lo situa en la gama compacta de la familia Llama 3.2. El nombre "Theorem-SFT" sugiere un ajuste supervisado orientado a tareas de razonamiento formal o demostracion de teoremas, aunque la model card no aporta detalles sobre la composicion del dataset de entrenamiento ni sobre el proceso de ajuste. La relevancia practica de esta ficha radica en que ofrece un abanico de cuantizaciones estaticas (desde Q2_K hasta f16) que permiten desplegar el modelo en hardware de consumo.

El repositorio ocupa 29,3 GB en total y contiene once archivos GGUF con distintos niveles de compresion. No se han registrado descargas ni interacciones en el momento de la consulta, y no se dispone de informacion sobre benchmarks, contexto nativo ni capacidades especificas mas alla de las heredadas de la arquitectura Llama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, ajuste LoRA fusionado) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Llama 3.2 en su variante de aproximadamente 3,2 mil millones de parametros, un transformer decoder-only con atencion causal estandar. El modelo original Ivine111/Llama-Theorem-SFT-3B se construyo mediante un ajuste LoRA sobre un checkpoint Llama 3.2, y posteriormente los pesos del adaptador se fusionaron con los del modelo base (tags "merged" y "lora"). Esta ficha documenta unicamente la version cuantizada, no el proceso de entrenamiento original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni sobre innovaciones tecnicas especificas del ajuste. La model card del repositorio de cuantizacion no incluye ninguno de estos datos, y el autor de la cuantizacion se limita a indicar que se trata de cuantizaciones estaticas generadas a partir del modelo HF original. Tampoco se han publicado cuantizaciones ponderadas o con imatrix para este modelo, segun la propia model card.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de la arquitectura Llama 3.2.
- Razonamiento y posible resolucion de problemas formales o matematicos, segun sugiere el nombre "Theorem" del ajuste, aunque no hay documentacion que lo confirme.
- Soporte de conversacion multi-turno (tag "conversational" en Hugging Face).
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- Capacidades multilingues limitadas: solo se declara ingles.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.
- No se documenta un modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: la cuantizacion Q4_K_M (2,1 GB) permite ejecutar el modelo en portatiles con GPU modesta o incluso en CPU, lo que facilita iterar sobre prompts y flujos conversacionales sin infraestructura dedicada.
- Experimentacion con razonamiento formal: dado el nombre del ajuste, resulta adecuado para probar generacion de demostraciones o explicaciones matematicas en entornos de investigacion, siempre validando las salidas por la ausencia de benchmarks publicados.
- Despliegue en dispositivos de borde: las variantes Q2_K (1,5 GB) y Q3_K_S (1,6 GB) caben en sistemas con poca memoria, utiles para demos offline o entornos embebidos con llama.cpp.
- Generacion de texto asistida en herramientas de escritorio: integrable en aplicaciones tipo Ollama o LM Studio para autocompletado y redaccion en ingles.
- Filtrado y clasificacion de texto: el modelo puede emplearse para tareas de etiquetado o resumen en pipelines donde el coste por token sea critico y el volumen alto.
- Educacion y tutoria automatizada: con la cuantizacion Q8_0 (3,5 GB) se obtiene la mejor calidad dentro del formato GGUF para generar explicaciones paso a paso en ingles, con la salvedad de validar la correccion matematica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,5 GB (Q2_K) y 6,5 GB (f16), pasando por 2,1 GB (Q4_K_M) y 3,5 GB (Q8_0). A esta cifra hay que sumar el espacio para el contexto KV cache, que depende de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar Q4_K_M; una RTX 3060 de 12 GB o superior permite Q8_0 con contexto amplio. Para f16 se recomienda una RTX 4070 o superior. En el segmento profesional, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4-8 GB de VRAM, y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa, por lo que requeririan el modelo en safetensors.
- Latencia y throughput estimados: no disponibles. Al ser un modelo de 3,2B, se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Theorem-SFT-3B-GGUF | 3,21B | no disponible | llama3.2 | GGUF | Hugging Face |
| Llama 3.2 3B Instruct (Meta) | 3,21B | 128K | llama3.2 | safetensors, GGUF | Hugging Face, oficial |
| Qwen2.5 3B Instruct | 3,09B | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Phi-3.5-mini Instruct | 3,82B | 128K | MIT | safetensors, GGUF | Hugging Face |

La comparativa se limita a datos estructurales, ya que no hay benchmarks publicados para el modelo de esta ficha. Frente a Llama 3.2 3B Instruct oficial, comparte arquitectura y licencia pero carece de documentacion sobre contexto y evaluacion. Qwen2.5 3B y Phi-3.5-mini ofrecen licencias mas permisivas (Apache 2.0 y MIT) y contextos documentados, lo que puede resultar decisivo en produccion.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente al modelo base ni frente a alternativas.
- Solo soporta ingles; no se declaran capacidades multilingues.
- Riesgo de alucinacion inherente a los modelos de 3B, especialmente en tareas de razonamiento formal o matematicas, donde el nombre del ajuste podria generar expectativas no respaldadas por datos.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de la licencia Llama 3.2 antes de desplegar en produccion.
- No se documenta la longitud de contexto nativa, lo que impide planificar aplicaciones con ventanas largas.
- El repositorio no registra descargas ni validacion comunitaria, por lo que no hay evidencia externa de calidad o estabilidad.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; la propia model card advierte que Q3_K_M es de "lower quality".
- No hay cuantizaciones ponderadas ni con imatrix, que suelen ofrecer mejor relacion calidad/tamano en modelos pequenos.

## Enlaces

- Repositorio Hugging Face (cuantizacion): https://huggingface.co/mradermacher/Llama-Theorem-SFT-3B-GGUF
- Modelo base: https://huggingface.co/Ivine111/Llama-Theorem-SFT-3B
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama-Theorem-SFT-3B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
