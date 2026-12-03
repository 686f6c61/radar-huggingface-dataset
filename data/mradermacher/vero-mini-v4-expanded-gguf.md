# mradermacher/VERO-Mini-V4-Expanded-GGUF

## Resumen

VERO-Mini-V4-Expanded es un modelo de lenguaje de 3.085.938.688 parametros (aproximadamente 3,1 mil millones) derivado del modelo base MagmaStudios/VERO-Mini-V4-Expanded, un fine-tuning mediante LoRA fusionado sobre la arquitectura Qwen2.5. La version aqui descrita es una cuantizacion estatica en formato GGUF publicada por mradermacher, un conocido creador de cuantizaciones para el ecosistema llama.cpp.

El modelo esta orientado a tareas conversacionales y presenta etiquetas que sugieren capacidades de busqueda web o recuperacion de informacion (tavily), asi como un enfasis en el idioma espanol (tag spanish) pese a que la model card declara unicamente en como idioma soportado. Esta inconsistencia entre las etiquetas y el campo language es relevante para evaluar su idoneidad en produccion.

La relevancia de esta ficha radica en que ofrece un modelo compacto (3B) con licencia Apache 2.0, desplegable en hardware de consumo, y con multiples niveles de cuantizacion que van desde 1,4 GB (Q2_K) hasta 6,3 GB (f16). Es una opcion practica para entornos con recursos limitados que necesiten inferencia local en castellano o ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun model card); tag spanish sugiere espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); safetensors en el modelo base |
| Tamano del repo | 27,9 GB |
| Metodo de ajuste | LoRA fusionado sobre Qwen2.5 |
| Cuantizador | mradermacher |
| Descargas | 1.918 |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2.5, un transformer decoder-only con atencion por ventanas deslizantes y RoPE para codificacion posicional. Sobre esta base, MagmaStudios aplico un ajuste fino mediante LoRA que posteriormente fue fusionado en los pesos, dando lugar a VERO-Mini-V4-Expanded. La etiqueta tavily sugiere que el entrenamiento pudo incluir datos o herramientas de busqueda web de ese proveedor, aunque la model card no detalla la composicion del dataset ni el numero de tokens utilizados.

No se dispone de informacion sobre el proceso de alineacion (RLHF, DPO o similares), la composicion del corpus de entrenamiento ni innovaciones tecnicas especificas mas alla del ajuste LoRA. Las cuantizaciones publicadas por mradermacher son estaticas (no ponderadas ni imatrix), lo que implica que no se ha aplicado la optimizacion por importancia de pesos que suele mejorar la calidad en cuantizaciones bajas.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogos.
- Capacidades de razonamiento y respuesta a instrucciones heredadas del base Qwen2.5.
- Posible integracion con busqueda web o recuperacion de informacion (tag tavily), aunque no confirmada en la model card.
- Soporte bilingue potencial (ingles declarado; espanol por etiqueta), sin garantia documentada.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.
- Capacidades de codigo y matematicas: no documentadas especificamente; se asumen las del base Qwen2.5 de 3B, sin datos verificables en esta ficha.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede desplegarse en equipos de consumo con cuantizaciones Q4_K_M (2,0 GB) para gestionar dialogos multi-turno sin conexion a la nube, gracias a su tamano reducido.
- Prototipado rapido de chatbots: su licencia Apache 2.0 y su formato GGUF permiten iterar en entornos de desarrollo sin coste de licencia ni infraestructura GPU dedicada.
- Inferencia en el borde (edge computing): con Q2_K (1,4 GB) o Q3_K_S (1,6 GB) puede ejecutarse en dispositivos con poca memoria, como mini-PC o Raspberry Pi de gama alta con llama.cpp.
- Generacion de texto asistida en espanol: si se confirma su capacidad multilingue, podria emplearse para redaccion y resumen en castellano en herramientas internas.
- Educacion e investigacion: modelo ligero para experimentar con fine-tuning, cuantizacion y evaluacion de tecnicas de alineacion sin grandes recursos.
- Filtrado y clasificacion de texto: tareas de moderacion o etiquetado semantico en pipelines donde la latencia y el coste por token son criticos.
- Integracion en aplicaciones de escritorio: al ser GGUF, puede embeberse en herramientas locales (Ollama, LM Studio) para asistentes personales sin dependencia de API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB (Q2_K), 2,0 GB (Q4_K_M), 3,4 GB (Q8_0) y 6,3 GB (f16), mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este tamano pero validas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas (GTX 1650 4 GB en adelante) con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF limitado), TGI (via conversion a safetensors).
- Latencia y throughput: no disponibles; al ser un modelo de 3B, se espera un throughput alto en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VERO-Mini-V4-Expanded (este) | 3,1B | no disponible | Apache 2.0 | GGUF | Base Qwen2.5 con LoRA fusionado, tag spanish/tavily |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Base original, ampliamente evaluado |
| Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Licencia restrictiva para uso comercial |
| Phi-3.5-mini | 3,8B | 128.000 tokens | MIT | safetensors, GGUF | Mayor contexto y licencia permisiva |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no se dispone de datos de rendimiento comparativo para VERO-Mini-V4-Expanded.

## Limitaciones y advertencias

- Inconsistencia linguistica: la model card declara `en` como unico idioma, pero incluye el tag `spanish`; no hay garantia documentada de calidad en castellano.
- Ausencia de benchmarks: no se han publicado evaluaciones que permitan validar su rendimiento frente al base Qwen2.5-3B.
- Riesgo de alucinacion: inherente a modelos de 3B; la falta de datos de alineacion documentados incrementa la incertidumbre.
- Cuantizaciones estaticas: no se han generado versiones ponderadas ni imatrix, por lo que las cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar la calidad mas de lo habitual.
- Contexto no documentado: se desconoce la longitud de contexto efectiva, lo que limita su uso en tareas de contexto largo.
- Sesgos: no documentados; se heredan los del corpus de entrenamiento de Qwen2.5 y del ajuste LoRA, sin informacion sobre mitigacion.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo base y los datos de entrenamiento pueden arrastrar obligaciones adicionales no detalladas.
- Fecha de creacion futura (2026-11-30): la metadata indica una fecha posterior a la actual, lo que sugiere posible error de registro o publicacion programada; conviene verificar la integridad del repositorio.
- Sin soporte documentado de tool calling ni agentes: no apto para pipelines que requieran function calling sin validacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/VERO-Mini-V4-Expanded-GGUF
- Modelo base: https://huggingface.co/MagmaStudios/VERO-Mini-V4-Expanded
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#VERO-Mini-V4-Expanded-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
