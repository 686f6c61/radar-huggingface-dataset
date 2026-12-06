# mradermacher/TinyJ.O.S.I.E.-3x1.1B-32k-Base-GGUF

## Resumen

TinyJ.O.S.I.E.-3x1.1B-32k-Base-GGUF es la version cuantizada en formato GGUF del modelo TinyJ.O.S.I.E.-3x1.1B-32k-Base, un modelo de lenguaje de tipo mezcla de expertos (MoE) construido mediante la tecnica frankenmoe con mergekit. El modelo original fue desarrollado por Goekdeniz-Guelmez y esta cuantizado por mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad. Combina tres instancias del modelo TinyJ.O.S.I.E.-1.1B-32k-Base de Isaak-Carter en una arquitectura MoE con aproximadamente 2.620 millones de parametros totales.

El modelo esta disenado para generacion de texto en ingles con una longitud de contexto de 32.000 tokens, lo que lo hace adecuado para tareas que requieren manejar documentos largos o conversaciones multi-turno extensas. Su reducido tamano (2,6 mil millones de parametros totales) permite desplegarlo en hardware de consumo, especialmente en sus cuantizaciones mas agresivas que ocupan tan solo 1,1 GB.

La relevancia de este modelo radica en su enfoque de construccion mediante fusion de modelos pequenos (frankenmoe), una tecnica que permite crear modelos MoE sin entrenamiento desde cero, aprovechando el conocimiento de modelos existentes. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) construida mediante frankenmoe con mergekit |
| Parametros totales | 2.622.814.208 (aproximadamente 2,62 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.000 tokens (segun el nombre del modelo) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) generada mediante la tecnica frankenmoe, implementada a traves de mergekit y lazymergekit. Esta tecnica consiste en combinar las capas de alimentacion hacia delante (FFN) de tres instancias del modelo TinyJ.O.S.I.E.-1.1B-32k-Base, cada una de las cuales actua como un experto independiente. El modelo resultante tiene aproximadamente 2.620 millones de parametros totales, aunque solo una fraccion de ellos se activa por token durante la inferencia, lo que reduce el coste computacional.

El modelo base TinyJ.O.S.I.E.-1.1B-32k-Base fue desarrollado por Isaak-Carter y esta disenado para manejar contextos de 32.000 tokens. No se dispone de informacion detallada sobre el proceso de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO). La cuantizacion ha sido realizada por mradermacher utilizando cuantizaciones estaticas, con una advertencia sobre la ausencia de matriz de importancia (imatrix) para el tensor `blk.0.ffn_gate_exps.weight` en cuantizaciones de muy bajo bit, lo que puede afectar a la calidad en las versiones mas comprimidas.

## Capacidades

- Generacion de texto en ingles con contexto largo de hasta 32.000 tokens.
- Razonamiento basico y respuesta a preguntas, limitado por el tamano reducido del modelo.
- Procesamiento de documentos extensos gracias a la ventana de contexto de 32k tokens.
- Capacidad multilingue limitada: solo se declara soporte para ingles.
- No se ha documentado soporte explicito de tool calling o function calling.
- No se ha documentado soporte de agentes o razonamiento multi-paso.
- No se ha documentado modo de pensamiento (thinking mode), vision ni audio.
- Al ser un modelo base (no instruct), no incluye alineacion conversacional por defecto.

## Casos de uso

- Procesamiento de documentos largos: el modelo puede ingerir hasta 32.000 tokens en una sola pasada, lo que permite resumir o extraer informacion de articulos, informes o contratos extensos sin necesidad de fragmentacion.
- Generacion de texto asistida en ingles: util para completar borradores, redactar parrafos o generar variaciones de texto en aplicaciones de escritura, aprovechando su bajo coste de inferencia.
- Clasificacion y etiquetado de texto: con su contexto amplio, puede clasificar documentos completos o secciones largas en categorias predefinidas, adecuado para pipelines de moderacion o enrutamiento.
- Experimentacion e investigacion en tecnicas MoE: al ser un modelo frankenmoe de codigo abierto, sirve como banco de pruebas para estudiar el comportamiento de mezclas de expertos construidas por fusion.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (1,1 GB) y Q4_K_M (1,7 GB) permiten ejecutar el modelo en portatiles o dispositivos de borde con CPU y poca RAM.
- Generacion aumentada por recuperacion (RAG) en ingles: su contexto de 32k tokens permite inyectar varios fragmentos de documentos recuperados en el prompt sin truncar, adecuado para asistentes documentales.
- Prototipado rapido de aplicaciones de PLN: gracias a su licencia Apache 2.0 y su reducido tamano, es viable para pruebas de concepto y demos sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,1 GB (Q2_K) y 5,3 GB (f16), pasando por 1,7 GB (Q4_K_M) y 2,9 GB (Q8_0).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM para cuantizaciones bajas (GTX 1050 Ti, RTX 3050); para f16 se recomienda una GPU con 6 GB o mas (RTX 2060, RTX 3060).
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Para el modelo original en safetensors, vLLM o TGI (sujeto a soporte de la arquitectura MoE fusionada).
- Latencia y throughput estimados: no disponible. Dado el reducido numero de parametros activos por token (arquitectura MoE), se espera una latencia baja en hardware consumer, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TinyJ.O.S.I.E.-3x1.1B-32k-Base-GGUF | 2,62 mil millones (MoE) | 32.000 | Apache 2.0 | GGUF | Modelo frankenmoe cuantizado, solo ingles |
| TinyLlama-1.1B | 1,1 mil millones | 2.048 | Apache 2.0 | safetensors, GGUF | Modelo denso, contexto mucho menor |
| Qwen2.5-1.5B | 1,5 mil millones | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo denso, multilingue, contexto comparable |
| SmolLM2-1.7B | 1,7 mil millones | 8.192 | Apache 2.0 | safetensors, GGUF | Modelo denso, contexto menor |

La comparativa con modelos densos de tamano similar es aproximada, ya que la arquitectura MoE del TinyJ.O.S.I.E. activa solo una fraccion de sus parametros por token, lo que puede ofrecer un equilibrio distinto entre calidad y coste computacional. No se dispone de datos de rendimiento comparativo para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Modelo base sin alineacion: al ser un modelo base (no instruct), no esta optimizado para seguir instrucciones ni para mantener conversaciones; requiere prompting cuidadoso o fine-tuning.
- Solo ingles: no se declara soporte para castellano ni otros idiomas, por lo que su uso en espanol producira resultados de baja calidad.
- Riesgo de alucinacion: como todo modelo de lenguaje de pequeno tamano, es propenso a generar informacion incorrecta o inventada, especialmente en tareas de conocimiento factual.
- Calidad en cuantizaciones bajas: la advertencia sobre la ausencia de imatrix en el tensor `blk.0.ffn_gate_exps.weight` sugiere que las cuantizaciones de muy bajo bit (Q2_K, Q3_K_S) pueden degradar notablemente la calidad.
- Parametros activos no documentados: se desconoce cuantos parametros se activan por token, lo que dificulta estimar con precision el coste real de inferencia.
- Sin benchmarks publicados: no hay datos objetivos de rendimiento que permitan validar su calidad frente a alternativas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base subyacente y los modelos expertos originales deben verificarse para confirmar compatibilidad de licencias en produccion.
- Fecha de actualizacion del repositorio (2026) posterior a la de creacion (2024): conviene verificar que los archivos no hayan sido modificados o retirados.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/TinyJ.O.S.I.E.-3x1.1B-32k-Base-GGUF
- Modelo base original: https://huggingface.co/Goekdeniz-Guelmez/TinyJ.O.S.I.E.-3x1.1B-32k-Base
- Modelo experto original: https://huggingface.co/Isaak-Carter/TinyJ.O.S.I.E.-1.1B-32k-Base
- Pagina de overview del cuantizador: https://hf.tst.eu/model#TinyJ.O.S.I.E.-3x1.1B-32k-Base-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
