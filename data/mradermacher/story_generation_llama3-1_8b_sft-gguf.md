# mradermacher/story_generation_Llama3.1_8B_SFT-GGUF

## Resumen

`mradermacher/story_generation_Llama3.1_8B_SFT-GGUF` es un repositorio de cuantizaciones GGUF estáticas generadas por mradermacher a partir del modelo `HeAAAAA/story_generation_Llama3.1_8B_SFT`, un ajuste fino supervisado (SFT) de Llama 3.1 8B orientado a la generación de historias en inglés. El repositorio no contiene un modelo nuevo, sino los pesos convertidos y cuantizados en 12 variantes de precisión (desde Q2_K de 3,3 GB hasta f16 de 16,2 GB) para su uso con llama.cpp y derivados.

Los metadatos del Hub indican 8.030.261.312 parámetros de pesos completos, librería `transformers`, etiqueta `gguf`, idioma inglés y compatibilidad con endpoints conversacionales. El repositorio ocupa 71,8 GB, lo que refleja la suma de las 12 cuantizaciones publicadas.

Su relevancia práctica es acotada pero clara: permite ejecutar en hardware de consumo un modelo de 8B especializado en narrativa, sin necesidad de GPU de datacenter, y con licencia heredada del Llama 3.1 original (los metadatos del repo no la declaran explícitamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), derivada de Llama 3.1 8B; detalles específicos del ajuste no disponibles |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3.1 soporta hasta 128K tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (`en` según metadatos y model card) |
| Licencia | no disponible en los metadatos (heredada de Llama 3.1 y del modelo base; consultar la model card de `HeAAAAA/story_generation_Llama3.1_8B_SFT`) |
| Formato de pesos | GGUF (cuantizaciones estáticas, sin imatrix ni ponderadas por el momento) |

## Arquitectura y entrenamiento

El repositorio es un paquete de cuantizaciones estáticas, no un entrenamiento nuevo. El modelo subyacente es un Llama 3.1 8B sometido a un ajuste fino supervisado (SFT) por el autor `HeAAAAA` con el objetivo declarado de generar historias. No se publican en la información disponible detalles sobre la composición del dataset de SFT, número de tokens de entrenamiento, uso de RLHF/DPO, ni hiperparámetros.

Las cuantizaciones se han generado con el flujo estándar de mradermacher (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`), que convierte los pesos originales en Hugging Face a GGUF y aplica cuantización k-quant estática. La model card señala que no existen, por ahora, versiones ponderadas o con matriz de importancia (imatrix) producidas por este autor; los IQ4_XS están presentes, pero no hay variantes IQ2/IQ3 ponderadas.

## Capacidades

- Generación de texto narrativo en inglés: cuentos, relatos, continuaciones de ficción.
- Diálogo conversacional por turnos (etiqueta `conversational` y formato chat heredado de Llama 3.1).
- Generación de texto general en inglés, con rendimiento degradado por el ajuste específico a narrativa.
- Compatibilidad con endpoints de inferencia estándar de Hugging Face (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido en la información proporcionada.
- No se documenta soporte multimodal (visión, audio) ni capacidades de código o matemáticas específicas.

## Casos de uso

- Generación automatizada de relatos cortos: el modelo acepta una premisa en inglés y produce ficción narrativa coherente; está ajustado específicamente para este dominio, lo que reduce la necesidad de prompts complejos.
- Prototipado de videojuegos narrativos y aventuras conversacionales: se puede integrar en un bucle de inferencia local con llama.cpp para generar diálogos de personajes no jugadores y descripciones ambientales bajo demanda.
- Herramienta de escritura creativa en local: la cuantización Q4_K_M (5,0 GB) permite ejecutar el modelo en un portátil con 8 GB de VRAM o incluso en CPU, útil para autores que no quieren enviar borradores a servicios en la nube.
- Generación de contenido para juguetes educativos o dispositivos de bajo consumo: las cuantizaciones Q2_K (3,3 GB) y Q3_K_S (3,8 GB) permiten desplegar el modelo en Raspberry Pi 5 con 8 GB de RAM o en mini-PC sin GPU.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes del mismo modelo, por lo que sirve como banco de pruebas para medir el impacto de Q2_K frente a Q5_K_M o Q8_0 en calidad narrativa y velocidad.
- Filtrado o clasificación por similitud estilística: en un pipeline offline, el modelo puede servir de generador de variantes sintéticas para aumentar datos de entrenamiento de detectores de texto generado en inglés.
- Investigación sobre degradación de calidad en SFT específicos tras cuantización agresiva: el modelo es un caso de estudio útil dado su ajuste fino a una tarea estrecha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones narrativas (como ppl o estudios ciegos) en la model card ni en los metadatos facilitados.

## Requisitos de hardware

- VRAM mínima estimada para inferencia, según cuantización y longitud de contexto:
  - Q2_K (3,3 GB de pesos): ~4 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L (3,8–4,4 GB): ~5 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M (4,6–5,0 GB): ~6 GB.
  - Q5_K_S / Q5_K_M (5,7–5,8 GB): ~7 GB.
  - Q6_K (6,7 GB): ~8 GB.
  - Q8_0 (8,6 GB): ~10 GB.
  - f16 (16,2 GB): ~18 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para las variantes Q5 y superiores con contexto amplio; A100/H100 solo si se busca alto throughput en producción.
- Cabe en GPU de consumo: sí, desde una RTX 3060 12 GB o una RTX 4070 con cuantizaciones Q4_K_M o Q5_K_M cómodamente. En tarjetas de 8 GB, Q4_K_S funciona si el contexto se mantiene moderado. En CPU con 8 GB de RAM, Q3_K_S o Q2_K son viables con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, koboldcpp, text-generation-webui; en servidores, llama-cpp-python o vLLM (vLLM necesita conversión a safetensors, no usa GGUF directamente).
- Latencia y throughput: no disponibles en la información proporcionada. La model card indica que Q4_K_S y Q4_K_M están marcados como "fast, recommended" y Q8_0 como "fast, best quality".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/story_generation_Llama3.1_8B_SFT-GGUF | 8,03B densos | no disponible (base 128K) | no disponible | GGUF (12 variantes) | Cuantizaciones estáticas de un SFT en narrativa |
| HeAAAAA/story_generation_Llama3.1_8B_SFT | 8,03B densos | no disponible (base 128K) | no disponible | safetensors (probablemente) | Modelo base sin cuantizar, referencia para comparar calidad |
| Llama 3.1 8B Instruct | 8,03B densos | 128K | Llama 3.1 Community License | safetensors / GGUF | Modelo generalista; menos especializado en narrativa pero más versátil en tareas |
| SAILOR2-8B o modelos narrativos de la familia Llama 3 8B | 8B densos | variable | variable | safetensors / GGUF | Alternativas de la comunidad especializadas en escritura creativa; comparación directa no disponible |

Los modelos comparables directos no están documentados en la información proporcionada; la tabla anterior es orientativa a partir de la arquitectura base.

## Limitaciones y advertencias

- Sesgos: no hay análisis de sesgos publicado en la model card; al derivar de Llama 3.1 8B hereda los sesgos conocidos del modelo base en inglés.
- Alucinación: un modelo ajustado a narrativa tiende a inventar hechos cuando se le pide información factual; no debe usarse como fuente de datos verificados.
- Limitación de idioma: los metadatos declaran solo inglés (`en`); no hay evaluación de calidad en castellano ni en otros idiomas.
- Licencia: la licencia no está declarada en el repositorio; el modelo base Llama 3.1 impone la Llama 3.1 Community License (uso comercial permitido bajo condiciones, con obligaciones de atribución y umbrales de usuarios). Antes de usarlo en producción, verificar la licencia del modelo `HeAAAAA/story_generation_Llama3.1_8B_SFT`.
- Contexto: la longitud de contexto efectiva no está documentada; no asumir 128K sin verificar el ajuste del modelo base.
- Cuantizaciones agresivas: Q2_K y Q3_K_S degradan la coherencia narrativa; mradermacher no ha publicado imatrix ponderadas, lo que habría mejorado la calidad de estas variantes.
- Modelo de nicho: 70 descargas y 0 likes en el Hub a la fecha de los datos; no hay comunidad ni garantías de mantenimiento. El repositorio pesa 71,8 GB, lo que exige espacio en disco considerable si se descargan todas las variantes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/story_generation_Llama3.1_8B_SFT-GGUF
- Modelo base: https://huggingface.co/HeAAAAA/story_generation_Llama3.1_8B_SFT
- Página de resumen de cuantizaciones del autor: https://hf.tst.eu/model#story_generation_Llama3.1_8B_SFT-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Empresa patrocinadora: https://www.nethype.de/
- Perfil de nicoboss (colaborador en imatrix quants): https://huggingface.co/nicoboss
