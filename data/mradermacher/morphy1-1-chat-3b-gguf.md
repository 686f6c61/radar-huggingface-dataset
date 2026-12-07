# mradermacher/Morphy1.1-Chat-3B-GGUF

## Resumen

Morphy1.1-Chat-3B-GGUF es la distribucion en formato GGUF del modelo Morphy1.1-Chat-3B, un modelo de lenguaje conversacional de aproximadamente 3.086 millones de parametros (3,08B) desarrollado originalmente por moolvylabs y cuantizado por mradermacher. El modelo base esta pensado para tareas de chat y conversacion multirretorno, con soporte declarado de ingles y ruso. Esta publicacion concreta no es un modelo nuevo, sino un conjunto de cuantizaciones estaticas listas para su uso con llama.cpp y herramientas compatibles con GGUF.

La relevancia de esta ficha radica en que ofrece el modelo en tamanos que van desde 1,4 GB (Q2_K) hasta 6,3 GB (f16), lo que permite desplegarlo en hardware de consumo modesto. Al tratarse de una cuantizacion, las capacidades reales dependen del modelo base moolvylabs/Morphy1.1-Chat-3B, del que no se dispone de model card detallada en la informacion proporcionada.

La licencia declarada es Apache 2.0, lo que facilita su uso comercial y su integracion en productos. El repositorio tiene 27,9 GB de tamano total y registra 433 descargas, lo que indica un uso moderado dentro del ecosistema de modelos pequenos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de chat, inferido del pipeline conversacional; no confirmado) |
| Parametros totales | 3.085.938.688 (3,08B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 27,9 GB |
| Cuantizaciones con imatrix | disponibles en mradermacher/Morphy1.1-Chat-3B-i1-GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base moolvylabs/Morphy1.1-Chat-3B en la informacion proporcionada. Por el numero de parametros (3,08B) y la etiqueta de pipeline conversacional, se trata de un modelo de lenguaje de tipo transformer orientado a chat, pero no se confirma la arquitectura exacta, el numero de capas, la dimension oculta ni el mecanismo de atencion.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO o tecnicas de alineacion. La model card de esta publicacion corresponde unicamente al proceso de cuantizacion realizado por mradermacher, que incluye cuantizaciones estaticas (version 2 del proceso de cuantizacion, con cuantizacion de tensores de salida) y una version alternativa con imatrix para mejorar la calidad en tamanos bajos. No se han documentado innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional en ingles y ruso, segun los idiomas declarados en la model card.
- Uso como modelo de chat multirretorno (pipeline conversacional).
- Despliegue en entornos con llama.cpp y herramientas compatibles con GGUF.
- Posibilidad de ejecucion en CPU y GPU de consumo gracias a las cuantizaciones de bajo tamano.
- Soporte de cuantizaciones con imatrix para mejorar la fidelidad en tamanos reducidos.
- No se ha confirmado soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se ha confirmado capacidad multilingue mas alla del ingles y el ruso.

## Casos de uso

- Chat local en equipos de consumo: con cuantizaciones Q4_K_M (2,0 GB) o Q5_K_M (2,3 GB) el modelo cabe en GPU con 4-6 GB de VRAM o incluso en CPU, lo que permite prototipar asistentes conversacionales sin infraestructura dedicada.
- Asistente de escritorio offline: al ser un GGUF ligero, se puede integrar en aplicaciones de escritorio con llama.cpp para tareas de conversacion y generacion de texto sin conexion.
- Procesamiento de texto en ruso e ingles: util para traduccion asistida, resumen o reescritura en entornos bilingues, aunque sin datos de calidad publicados.
- Prototipado rapido de chatbots: su tamano reducido permite iterar sobre prompts y flujos conversacionales antes de escalar a modelos mayores.
- Educacion e investigacion: sirve como modelo de referencia para experimentos con cuantizacion, comparacion de tamanos y evaluacion de calidad en modelos pequenos.
- Despliegue en entornos con recursos limitados: contenedores o dispositivos edge donde el presupuesto de memoria es reducido y se prioriza la latencia sobre la calidad maxima.
- Generacion de texto en pipelines por lotes: con Q8_0 (3,4 GB) se obtiene la mejor calidad dentro de las cuantizaciones practicas para tareas de generacion masiva en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y contexto):
  - Q2_K: ~1,4 GB de pesos, ~2-3 GB con contexto moderado.
  - Q4_K_M: ~2,0 GB de pesos, ~3-4 GB con contexto moderado.
  - Q5_K_M: ~2,3 GB de pesos, ~4-5 GB con contexto moderado.
  - Q8_0: ~3,4 GB de pesos, ~5-6 GB con contexto moderado.
  - f16: ~6,3 GB de pesos, ~8 GB con contexto moderado.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para cuantizaciones Q4/Q5 (RTX 3060, RTX 4060, RTX 2070, etc.); para f16 se recomienda 8 GB o mas (RTX 3070/4060 Ti, A10, etc.).
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6 GB o mas para cuantizaciones Q4/Q5; las cuantizaciones Q2/Q3 pueden ejecutarse incluso en iGPU o CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). No se ha confirmado soporte en vLLM o TGI para este formato.
- Latencia y throughput: no disponibles; dependeran del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo orientativo, se puede comparar por categoria (modelos de ~3B en GGUF), pero sin cifras de benchmarks verificadas:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Morphy1.1-Chat-3B-GGUF | 3,08B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Alternativas de ~3B (p. ej. Llama 3.2 3B, Qwen2.5 3B) | ~3B | 128K en algunos casos | licencias variables | GGUF/safetensors | Hugging Face |
| Modelos de ~1-2B cuantizados | 1-2B | variable | variable | GGUF | Hugging Face |

Los datos de las alternativas no se han verificado en la informacion proporcionada y se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo base; se recomienda evaluacion propia antes de uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones de fidelidad.
- Contexto maximo no documentado; no se debe asumir una ventana larga sin verificacion.
- Idiomas limitados a ingles y ruso segun la model card; el rendimiento en castellano no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base moolvylabs/Morphy1.1-Chat-3B por si hubiera condiciones adicionales.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior para uso real.
- No se ha confirmado soporte de tool calling ni de funciones de agente; no asumir estas capacidades sin pruebas.
- El repositorio tiene pocas descargas (433) y ningun like, lo que sugiere poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Morphy1.1-Chat-3B-GGUF
- Modelo base: https://huggingface.co/moolvylabs/Morphy1.1-Chat-3B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Morphy1.1-Chat-3B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Morphy1.1-Chat-3B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
