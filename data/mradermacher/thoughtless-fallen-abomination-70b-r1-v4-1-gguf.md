# mradermacher/Thoughtless-Fallen-Abomination-70B-R1-v4.1-GGUF

## Resumen

Thoughtless-Fallen-Abomination-70B-R1-v4.1-GGUF es la version cuantizada en formato GGUF del modelo base ReadyArt/Thoughtless-Fallen-Abomination-70B-R1-v4.1, un modelo de lenguaje de 70.553 millones de parametros (70,55 B) orientado a generacion conversacional sin restricciones de alineamiento. La cuantizacion la ha realizado mradermacher, un actor habitual en la comunidad de cuantizacion GGUF que publica versiones estaticas y con imatrix de modelos populares. El modelo esta etiquetado explicitamente como nsfw, explicit, roleplay, unaligned, dangerous y ERP, lo que delimita su ambito de uso previsto al roleplay adulto y la generacion de contenido sin filtros.

Tecnicamente se trata de un transformer denso de ~70 B de parametros, heredado del modelo base del que procede, con licencia llama3.3 y soporte exclusivo del idioma ingles. La relevancia de esta ficha es acotada: no es un modelo de proposito general ni compite en benchmarks de razonamiento o codigo, sino una opcion para despliegue local de un modelo grande sin alineamiento en tareas de conversacion creativa. El repo ocupa 481,3 GB en total, con cuantizaciones individuales que van desde 26,5 GB (Q2_K) hasta 75,1 GB (Q8_0).

La informacion disponible no incluye datos sobre arquitectura interna detallada, composicion del dataset de entrenamiento ni resultados de benchmarks. Esta ficha refleja exclusivamente los datos verificables presentes en la model card y en los metadatos de Hugging Face, indicando "no disponible" cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalle interno no disponible) |
| Parametros totales | 70.553.706.560 (70,55 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base mas alla de que se trata de un transformer denso de aproximadamente 70,55 B de parametros. El sufijo "R1" en el nombre sugiere una posible influencia de estilos de razonamiento tipo DeepSeek-R1, pero la model card del cuantizador no confirma ni detalla este extremo, por lo que debe considerarse no verificado. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado.

Lo unico verificable es el proceso de cuantizacion: mradermacher ha generado cuantizaciones estaticas (no imatrix) con quantize_version 2 y output_tensor_quantised 1, partiendo de una conversion de tipo hf. Las cuantizaciones ponderadas con imatrix estan disponibles en un repositorio separado (mradermacher/Thoughtless-Fallen-Abomination-70B-R1-v4.1-i1-GGUF). Las cuantizaciones Q6_K y Q8_0 se dividen en dos partes (part1of2, part2of2) debido a su tamano.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay y dialogo multi-turno.
- Generacion de contenido explicito y adulto (ERP) sin filtros de alineamiento, segun las etiquetas del autor.
- Estilo "unaligned": el modelo no incorpora los rechazos ni las salvaguardas tipicas de los modelos alineados.
- Capacidad de razonamiento y codigo: no documentada ni verificada; el sufijo R1 no se traduce en datos publicados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Roleplay conversacional local: el modelo esta disenado para mantener personajes y dialogos largos en ingles; su tamano de 70 B permite una coherencia narrativa superior a la de modelos de 7-13 B, y las cuantizaciones Q4_K_M (42,6 GB) permiten ejecutarlo en estaciones de trabajo con GPU de 48 GB o en configuraciones multi-GPU.
- Generacion creativa de ficcion adulta: para autores que necesitan un modelo sin censura en entornos controlados; la licencia llama3.3 debe revisarse antes de cualquier uso comercial.
- Investigacion sobre alineamiento y seguridad: util como modelo "unaligned" de referencia para estudiar comportamientos sin salvaguardas, comparandolo con variantes alineadas del mismo tamano.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece once niveles de cuantizacion distintos, lo que permite medir el impacto de la compresion en la calidad conversacional (perplejidad) sobre un mismo modelo base.
- Despliegue en hardware consumer de gama alta: con Q2_K (26,5 GB) o Q3_K_S (31,0 GB) puede ejecutarse en GPUs de 32-48 GB o en configuraciones CPU+GPU mediante llama.cpp, aunque con perdida notable de calidad en los niveles mas bajos.
- Prototipado de interfaces de chat sin restricciones: para desarrolladores que construyen frontends de chat y necesitan un backend local que no rechace peticiones por politicas de contenido, en entornos de prueba aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~26,5 GB; Q3_K_S ~31,0 GB; Q3_K_M ~34,4 GB; Q3_K_L ~37,2 GB; IQ4_XS ~38,4 GB; Q4_K_S ~40,4 GB; Q4_K_M ~42,6 GB; Q5_K_S ~48,8 GB; Q5_K_M ~50,0 GB; Q6_K ~58,0 GB; Q8_0 ~75,1 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para Q6_K y Q8_0; A100 40 GB, L40S 48 GB o RTX 6000 Ada 48 GB para Q4_K_M y Q5; configuraciones multi-GPU (2x RTX 4090 24 GB) para cuantizaciones de 40 GB o superiores.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) solo con Q2_K parcial o mediante offloading a RAM; las cuantizaciones Q4 requieren al menos 48 GB de VRAM total, por lo que una unica RTX 4090 no es suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no son la via natural para GGUF, aunque existen soportes parciales.
- Latencia y throughput estimados: no disponibles; dependeran de la GPU, la cuantizacion y el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Thoughtless-Fallen-Abomination-70B-R1-v4.1 (este) | 70,55 B | No disponible | llama3.3 | Roleplay sin alineamiento, ingles | GGUF en HF |
| Llama 3.3 70B Instruct | 70 B | 128 K (segun documentacion oficial de Meta) | llama3.3 | Proposito general alineado | Pesos oficiales y multiples cuantizaciones |
| Midnight Rose 70B (variantes roleplay) | ~70 B | No disponible | llama3.3 | Roleplay sin censura | GGUF en HF |
| Euryale 70B (variantes roleplay) | ~70 B | No disponible | llama3.3 | Roleplay sin censura | GGUF en HF |

La comparativa con Llama 3.3 70B Instruct es la mas relevante en cuanto a tamano y licencia: este modelo parte de la misma familia pero renuncia al alineamiento. Frente a otras variantes roleplay de 70 B, la diferencia principal es el nivel de explicitud declarado en las etiquetas y la disponibilidad de cuantizaciones imatrix en un repo separado. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Contenido explicito y potencialmente danino: el autor etiqueta el modelo como nsfw, explicit, dangerous y unaligned; no es apto para uso general ni para entornos sin supervision.
- Sesgos conocidos: no documentados, pero al carecer de alineamiento es probable que reproduzca sesgos del corpus de entrenamiento sin mitigacion.
- Riesgo de alucinacion: no cuantificado; en modelos sin alineamiento el riesgo de afirmaciones falsas con tono seguro es habitualmente alto.
- Limitacion de idioma: solo ingles; el rendimiento en castellano no esta soportado ni verificado.
- Contexto: no disponible; no debe asumirse una ventana larga sin verificacion empirica.
- Licencia llama3.3: impone restricciones de uso comercial y requiere revision de los terminos de la licencia de Llama 3.3 antes de cualquier despliegue productivo.
- Calidad de cuantizaciones bajas: Q2_K y Q3_K_S degradan notablemente la coherencia; para uso real se recomienda Q4_K_M o superior.
- Repositorio de gran tamano (481,3 GB): la descarga completa es costosa; conviene descargar solo la cuantizacion necesaria.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia objetiva de calidad frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Thoughtless-Fallen-Abomination-70B-R1-v4.1-GGUF
- Modelo base: https://huggingface.co/ReadyArt/Thoughtless-Fallen-Abomination-70B-R1-v4.1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Thoughtless-Fallen-Abomination-70B-R1-v4.1-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Thoughtless-Fallen-Abomination-70B-R1-v4.1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
