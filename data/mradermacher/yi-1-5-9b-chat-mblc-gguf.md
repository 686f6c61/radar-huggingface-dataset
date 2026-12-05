# mradermacher/Yi-1.5-9B-Chat-MBLC-GGUF

## Resumen

Yi-1.5-9B-Chat-MBLC-GGUF es una distribucion de cuantizaciones estaticas en formato GGUF del modelo Superoisesuki/Yi-1.5-9B-Chat-MBLC, un fine-tuning del Yi-1.5-9B-Chat de 01.AI. La publica mradermacher, un conocido cuantizador de la comunidad que mantiene un catalogo amplio de versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles. El modelo subyacente sigue la arquitectura transformer densa de la familia Yi-1.5, con 8.829.407.232 parametros (aproximadamente 8,8 mil millones) y entrenamiento orientado a conversacion.

El interes de esta publicacion es practico: ofrece el modelo en 12 variantes de cuantizacion que van desde Q2_K (3,5 GB) hasta f16 (17,8 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo. No incluye cuantizaciones con imatrix (weighted), segun indica el propio autor, por lo que la calidad relativa de cada variante depende del esquema estandar de llama.cpp.

La informacion disponible sobre el modelo base es escasa: la model card del repositorio GGUF solo documenta el proceso de cuantizacion, no los datos de entrenamiento ni los benchmarks del fine-tuning MBLC. Esta ficha recoge lo verificable y marca explicitamente como no disponible todo lo que no consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Yi-1.5) |
| Parametros totales | 8.829.407.232 (~8,8 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Yi-1.5, con 8,8 mil millones de parametros. Yi-1.5 es la segunda generacion de la familia Yi de 01.AI, que combina un preentrenamiento sobre un corpus ampliado con un proceso de alineacion posterior (SFT y preferencia) para el modelo chat. No obstante, la informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si el fine-tuning MBLC aplico RLHF o DPO especificos.

El repositorio que nos ocupa no entrena el modelo: solo lo cuantiza. mradermacher aplica el pipeline estandar de llama.cpp para generar cuantizaciones estaticas (k-quants e IQ-quants) a partir de los pesos en safetensors del modelo base, con el objetivo de reducir el peso en disco y la VRAM necesaria para inferencia. La model card indica que las cuantizaciones con imatrix no estan disponibles por el momento.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento general y respuesta a preguntas, heredado del modelo Yi-1.5-9B-Chat.
- Generacion de codigo y matematicas (capacidades propias de la familia Yi-1.5, aunque no se documentan resultados concretos para este fine-tuning).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card (el modelo Yi original soporta chino e ingles, pero este fine-tuning declara solo en).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional en ingles sobre hardware modesto: con la variante Q4_K_M (5,4 GB) el modelo cabe en GPUs de consumo de 8 GB y permite mantener un chatbot local sin dependencia de la nube.
- Prototipado rapido de aplicaciones de chat: la disponibilidad de 12 cuantizaciones permite empezar con Q2_K en entornos con muy poca VRAM y escalar a Q8_0 o f16 cuando el hardware lo permita.
- Despliegue en portatiles y equipos sin GPU dedicada: las variantes Q2_K y Q3_K_S (3,5-4,0 GB) pueden ejecutarse en CPU con llama.cpp, utiles para demos y pruebas de concepto.
- Generacion de codigo asistida en local: el modelo base Yi-1.5-9B-Chat tiene capacidades de programacion; las variantes Q5_K_M o Q6_K ofrecen un equilibrio razonable entre calidad y requisitos de memoria para integrarlo en editores o scripts.
- Fine-tuning adicional sobre el modelo cuantizado: no recomendado directamente sobre GGUF, pero el modelo base en safetensors puede servir de punto de partida para ajustes especificos de dominio.
- Evaluacion comparativa de cuantizaciones: el catalogo de 12 variantes permite medir el impacto de la cuantizacion en la calidad de salida para un mismo modelo, util en investigacion aplicada.
- Educacion e investigacion: al ser un modelo pequeno y desplegable en local, sirve para experimentar con tecnicas de prompting y evaluacion sin costes de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y longitud de contexto):
  - Q2_K: ~3,5-4,5 GB
  - Q4_K_M: ~5,4-6,5 GB
  - Q6_K: ~7,3-8,5 GB
  - Q8_0: ~9,5-11 GB
  - f16: ~17,8-20 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para las variantes de mayor precision o contextos largos.
- Cabe en GPU de consumo: si, desde 8 GB de VRAM con Q4_K_M; las variantes Q2_K y Q3_K_S pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Yi-1.5-9B-Chat-MBLC-GGUF (este) | ~8,8 B | no disponible | no disponible | GGUF | Fine-tuning MBLC cuantizado por mradermacher |
| Yi-1.5-9B-Chat (01.AI) | ~8,8 B | 32 K (segun documentacion publica de Yi-1.5) | Apache 2.0 (modelo original) | safetensors, GGUF | Modelo base oficial |
| Llama 3.1 8B Instruct | ~8 B | 128 K | Llama 3.1 Community License | safetensors, GGUF | Alternativa popular de tamano similar |
| Qwen2.5 7B Instruct | ~7,6 B | 128 K | Apache 2.0 | safetensors, GGUF | Alternativa con buen rendimiento en codigo y multilingue |

Nota: los datos de contexto y licencia de las alternativas provienen de documentacion publica de sus respectivos proyectos; la informacion proporcionada para este modelo no los confirma.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del fine-tuning MBLC; se heredan los del modelo base Yi-1.5-9B-Chat, no evaluados aqui.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no hay evaluaciones de fidelidad publicadas para este fine-tuning.
- Idioma limitado al ingles segun la model card; el rendimiento en castellano no esta garantizado ni documentado.
- Licencia no disponible: antes de un uso comercial es imprescindible verificar la licencia del modelo base Superoisesuki/Yi-1.5-9B-Chat-MBLC y la del Yi-1.5 original de 01.AI.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- No hay cuantizaciones imatrix disponibles, lo que limita la calidad relativa de las variantes pequenas frente a otros modelos cuantizados por el mismo autor.
- El repositorio ocupa 78,2 GB en total; la descarga de todas las variantes no es necesaria, pero conviene seleccionar solo la deseada.
- No se documentan resultados de benchmarks ni evaluaciones de seguridad para este fine-tuning.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Yi-1.5-9B-Chat-MBLC-GGUF
- Modelo base del fine-tuning: https://huggingface.co/Superoisesuki/Yi-1.5-9B-Chat-MBLC
- Pagina de descargas del autor: https://hf.tst.eu/model#Yi-1.5-9B-Chat-MBLC-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
