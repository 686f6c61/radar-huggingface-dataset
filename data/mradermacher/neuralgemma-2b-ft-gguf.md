# mradermacher/NeuralGemma-2b-FT-GGUF

## Resumen
NeuralGemma-2b-FT-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Kukedlc/NeuralGemma-2b-FT, generada y publicada por el usuario mradermacher. El modelo base es un ajuste fino sobre Gemma de aproximadamente 2,5 mil millones de parametros (2.506.172.416 segun los metadatos del Hub), orientado a tareas de generacion de texto en ingles. Esta publicacion no entrena un modelo nuevo: transforma los pesos originales en versiones cuantizadas listas para inferencia con llama.cpp y herramientas compatibles.

La aportacion practica de esta ficha es disponer de los pesos en distintos niveles de compresion (desde Q2_K de 1,3 GB hasta f16 de 5,1 GB) con un mapeo claro de tipo, tamano y calidad recomendada, lo que facilita el despliegue en equipos con poca memoria. El repositorio ocupa 23,4 GB y acumula 102 descargas y 0 likes en el momento de la consulta.

La relevancia de esta publicacion es sobre todo operativa: permite ejecutar localmente un ajuste fino derivado de Gemma 2B sin infraestructura GPU de gama alta, aunque con un aval practico limitado (proyecto comunitario, sin benchmarks publicados ni licencia explicita en la ficha).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma, segun el nombre y el modelo base) |
| Parametros totales | 2.506.172.416 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (principal), libreria declarada transformers |

## Arquitectura y entrenamiento
El modelo base Kukedlc/NeuralGemma-2b-FT deriva de la familia Gemma, una arquitectura transformer decoder-only; a partir de los metadatos (~2,506 mil millones de parametros) y del nombre se infiere un ajuste fino de la variante de 2B, aunque la informacion proporcionada no detalla la configuracion exacta de capas, atencion ni dimensiones internas.

No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens usados, la composicion del dataset, ni la existencia de fases de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del ajuste fino. La cuantizacion realizada por mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1, convert_type hf), y no hay por el momento cuantizaciones ponderadas con imatrix para este modelo.

## Capacidades
- Generacion de texto en ingles a partir de prompts.
- Inferencia conversacional basica en un solo idioma (ingles).
- Ejecucion local en entornos con recursos limitados mediante GGUF y llama.cpp.
- Compatibilidad con endpoints Hugging Face (tag endpoints_compatible) y con librerias que consumen formato GGUF (llama.cpp, Ollama, LM Studio, entre otras).
- No se documentan capacidades de razonamiento avanzado, codigo especializado, matematicas, vision, audio, tool calling ni comportamiento agentico.
- No se documenta soporte multilingue fuera del ingles.

## Casos de uso
- Prototipado local de asistentes de texto en ingles: con cuantizaciones de 1,7 a 2,2 GB (Q4_K_M, Q6_K) el modelo cabe en un portatil con 8 GB de RAM y permite iterar sobre prompts sin depender de una API externa.
- Educacion y demostraciones de machine learning: el rango de cuantizaciones desde Q2_K (1,3 GB) hasta f16 (5,1 GB) permite comparar visualmente el impacto de la compresion en la calidad de la salida.
- Despliegue en hardware modesto (edge, mini-PC, Raspberry Pi con RAM suficiente segun cuantizacion): f16 y Q8_0 no serian viables, pero Q3_K_S (1,4 GB) o Q4_K_S (1,7 GB) son opciones realistas para inferencia en CPU.
- Generacion de texto por lotes en pipelines sin GPU: llama.cpp con cuantizacion Q4_K_M ofrece un equilibrio razonable entre velocidad y calidad para tareas de resumen o redaccion en ingles.
- Base para experimentos de evaluacion de robustez de cuantizaciones: la tabla comparativa de tipos y tamanos del autor sirve como punto de partida para medir perplejidad o calidad subjetiva entre variantes.
- Integracion en aplicaciones de escritorio que consumen GGUF via Ollama o LM Studio, al ofrecer un modelo de ~2B que no satura memoria en equipos de usuario final.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada segun cuantizacion: Q2_K ~1,3 GB; Q3_K_S ~1,4 GB; Q3_K_M ~1,5 GB; Q3_K_L ~1,6 GB; IQ4_XS ~1,6 GB; Q4_K_S y Q4_K_M ~1,7 GB; Q5_K_S y Q5_K_M ~1,9 GB; Q6_K ~2,2 GB; Q8_0 ~2,8 GB; f16 ~5,1 GB. A esas cifras hay que sumar overhead de KV cache y runtime (no determinado, variable segun contexto).
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU con al menos ~3 GB de VRAM puede ejecutar Q4_K_M mientras quepa el contexto, y con ~6 GB se puede usar f16.
- Cabe en GPU de consumo: si, en tarjetas con 4-8 GB (GTX 1650, RTX 3050, RTX 3060, RTX 4060) segun cuantizacion y longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y, mediante conversion o carga compatible, transformers con librerias GGUF; no se documenta soporte especifico en vLLM ni TGI para esta variante.
- Latencia y throughput: no disponibles; depende completamente del hardware, la cuantizacion y el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| NeuralGemma-2b-FT-GGUF | 2,506 M | no disponible | no disponible | GGUF | Cuantizaciones estaticas de mradermacher del ajuste Kukedlc |
| Kukedlc/NeuralGemma-2b-FT (base) | 2,506 M | no disponible | no disponible | pesos HF (no GGUF indicado) | Modelo original no cuantizado |
| Gemma 2B (Google) | ~2,500 M | no disponible en esta ficha | Gemma Terms of Use (segun origen, no confirmado aqui) | safetensors y GGUF de terceros | Referencia arquitectonica de la que deriva el ajuste |
| Otros GGUF de ~2-3B en llama.cpp | variable | variable | variable | GGUF | No se identifican candidatos concretos en la informacion disponible |

La comparativa con modelos alternativos concretos no esta documentada en la informacion proporcionada; la unica referencia clara es el propio modelo base y la familia Gemma.

## Limitaciones y advertencias
- La ficha del modelo no declara licencia; antes de cualquier uso comercial o distribucion debe consultarse la licencia del modelo base (Kukedlc/NeuralGemma-2b-FT) y, por herencia, las condiciones de la familia Gemma de Google.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado y probablemente sea limitado.
- La longitud de contexto no esta documentada, lo que impide planificar casos de uso que dependan de ventanas largas.
- Riesgo de alucinacion tipico de modelos de ~2B ajustados por la comunidad; sin benchmarks publicados no hay medicion de fiabilidad.
- No se documentan capacidades de tool calling, agentes, codigo, matematicas especializadas ni vision.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar la perplejidad de forma notable; el propio autor advierte "lower quality" en Q3_K_M y sugiere Q4_K_S/Q4_K_M como opciones recomendadas.
- El proyecto tiene un perfil muy bajo (102 descargas, 0 likes) y carece de documentacion tecnica del ajuste fino, por lo que su madurez y soporte son limitados.
- No hay cuantizaciones ponderadas con imatrix publicadas para este modelo en el momento de la consulta.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/NeuralGemma-2b-FT-GGUF
- Modelo base: https://huggingface.co/Kukedlc/NeuralGemma-2b-FT
- Listado y descargas del autor: https://hf.tst.eu/model#NeuralGemma-2b-FT-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
