# mradermacher/Perdix-Coder-1.5B-GGUF

## Resumen

Perdix-Coder-1.5B-GGUF es la colección de cuantizaciones en formato GGUF del modelo Perdix-Coder-1.5B, publicada por el cuantizador mradermacher el 23 de diciembre de 2026. El modelo original lo desarrolla prismdata y está orientado a tareas de programación y conversación multilingüe, con 1.593.427.968 parámetros según los metadatos del Hub. La familia se etiqueta como glm y usa la licencia glm-edge.

La relevancia de esta publicación radica en que permite ejecutar un modelo de 1,5B parámetros en hardware modesto mediante llama.cpp u Ollama, con cuantizaciones desde Q2_K (0,7 GB) hasta f16 (3,3 GB). El repo ocupa 14,3 GB en total porque reúne todos los ficheros de cuantización, no porque cada uno sea grande. Es una opción práctica para entornos con VRAM limitada o CPU.

No obstante, la model card disponible es únicamente la del cuantizador y no incluye información sobre arquitectura interna, contexto, datos de entrenamiento ni benchmarks, por lo que varios campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.593.427.968 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ko, en, de, ja, zh, fr, es, ru, pt, it, ar, vi |
| Licencia | glm-edge (licencia "other" en el Hub, con license_link a LICENSE) |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Perdix-Coder-1.5B en la documentación proporcionada. El tag "glm" sugiere que pertenece a la familia GLM, pero no se especifica si es un transformer denso, MoE híbrido u otra variante. Tampoco hay datos sobre el número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas destacables.

Lo único documentado en la model card del cuantizador es el proceso de cuantización estática aplicado por mradermacher sobre el checkpoint original en safetensors de prismdata/Perdix-Coder-1.5B, con conversión de tipo "hf" y cuantizaciones generadas en formato GGUF. Se indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicación.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational" en el Hub).
- Programación y generación de código, según el nombre del modelo ("Coder").
- Capacidades multilingües: 12 idiomas listados en la model card (coreano, inglés, alemán, japonés, chino, francés, español, ruso, portugués, italiano, árabe y vietnamita).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidad de visión o audio: no disponible.
- Modo de razonamiento explícito (thinking mode): no disponible.

## Casos de uso

- Autocompletado y asistencia de código en el IDE: con 1,5B parámetros y cuantizaciones de 1,0-1,4 GB, el modelo puede ejecutarse localmente en portátiles para sugerencias de código en tiempo real sin enviar datos a la nube.
- Generación de código en pipelines de integración: la versión Q8_0 (1,8 GB) puede invocarse desde scripts mediante llama.cpp como servicio interno para tareas de generación de tests, documentación o migración de fragmentos.
- Procesamiento por lotes en CPU: la cuantización Q4_K_M (1,1 GB) permite procesar grandes volúmenes de texto en servidores sin GPU, útil para tareas offline como reformateo de código o resúmenes.
- Chat conversacional embebido en aplicaciones de escritorio: el tamaño reducido permite integrar un asistente multilingüe en aplicaciones de escritorio (12 idiomas soportados) sin dependencia de APIs externas.
- Filtrado y clasificación de código en repositorios: con Docker o vLLM en un único contenedor, se puede usar el modelo para etiquetar código por lenguaje o propósito antes de indexarlo.
- Prototipado de agentes locales: las cuantizaciones IQ4_XS o Q4_K_S (1,0 GB cada una) permiten experimentar con flujos conversacionales en entornos aislados o de desarrollo donde no se desea llamar a servicios externos.
- Investigación sobre cuantización: el repositorio incluye todos los niveles de cuantización, desde Q2_K hasta f16, lo que permite medir degradación de calidad como material de estudio para experimentos de cuantización en modelos GLM pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K (0,7 GB): ~1 GB de VRAM con overhead de runtime.
  - Q4_K_M (1,1 GB): ~1,5 GB de VRAM.
  - Q6_K (1,4 GB): ~1,8 GB de VRAM.
  - Q8_0 (1,8 GB): ~2,2 GB de VRAM.
  - f16 (3,3 GB): ~3,8 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, según el presupuesto). En GPUs de datacenter (A100, H100) sería sobredimensionada; se usaría por consolidación de servicios, no por necesidad.
- Cabe holgadamente en GPU consumer, incluso en tarjetas de gama baja (4 GB) con cuantizaciones Q4 o Q5.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (importando el GGUF), y motores compatibles con GGUF como KoboldCpp o LM Studio. vLLM y TGI normalmente consumen safetensors y no esta publicación GGUF, aunque podrían usarse con el modelo base original.
- Latencia y throughput estimados: no disponibles. En 1,5B parámetros conviene medirlos en el hardware objetivo antes de producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Perdix-Coder-1.5B-GGUF | 1,59B | no disponible | glm-edge | GGUF en HF (mradermacher) |
| Perdix-Coder-1.5B (base) | 1,59B | no disponible | glm-edge | safetensors en prismdata |
| Otros coder 1,5B (p. ej. familia Qwen-Coder 1.5B, SmolLM2) | ~1,5B | 32k típicos | Apache 2.0 / otras | GGUF y safetensors |

No se dispone de suficiente información pública sobre Perdix-Coder para compararlo en rendimiento numérico con modelos equivalentes. La comparativa se limita a parámetros y formato; el resto de filas requeriría benchmarks no publicados en la información disponible.

## Limitaciones y advertencias

- Licencia glm-edge: no es una licencia permisiva estándar (Apache 2.0 o MIT). Antes de uso comercial conviene leer el enlace LICENSE del repo y verificar restricciones específicas de la familia GLM.
- Sesgos conocidos: no disponibles; no hay documentación publicada en la model card.
- Riesgo de alucinación: al no haber benchmarks ni documentación sobre entrenamiento, no se puede caracterizar el nivel de fiabilidad en código, matemáticas o hechos.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada. Aunque se listan 12 idiomas, el rendimiento relativo entre ellos no está evaluado; los modelos pequeños suelen degradar en idiomas peor representados en entrenamiento.
- Producción: el modelo está cuantizado en GGUF, lo que introduce pérdida de calidad adicional (especialmente en Q2_K y Q3_K_S, que el propio autor marca como "lower quality" en algunos casos). Para producción se recomienda Q5_K_M o superior y validar con datos propios.
- El repo ocupa 14,3 GB porque contiene todos los quant files; para descargar un único cuantizado hay que ir al enlace directo del fichero.
- No se indica que el modelo soporte tool calling ni razonamiento multi-paso, por lo que no debe asumirse un comportamiento de agente sin validación empírica.

## Enlaces

- Hugging Face (repo GGUF): https://huggingface.co/mradermacher/Perdix-Coder-1.5B-GGUF
- Modelo base: https://huggingface.co/prismdata/Perdix-Coder-1.5B
- Página de vista general de cuantizaciones: https://hf.tst.eu/model#Perdix-Coder-1.5B-GGUF
- FAQ del cuantizador: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del cuantizador: https://www.nethype.de/
