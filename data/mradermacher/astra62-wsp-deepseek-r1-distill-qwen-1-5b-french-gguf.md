# mradermacher/Astra62-WSP-DeepSeek-R1-Distill-Qwen-1.5B-French-GGUF

## Resumen

Astra62-WSP-DeepSeek-R1-Distill-Qwen-1.5B-French es un modelo de lenguaje de 1.777 millones de parametros derivado de DeepSeek-R1-Distill-Qwen-1.5B mediante la tecnica de weight-space programming (WSP) aplicada por el usuario jpacifico, y posteriormente cuantizado a formato GGUF por mradermacher. El objetivo declarado es adaptar el modelo original a un uso preferente en frances e ingles, manteniendo la base de razonamiento del destilado de DeepSeek-R1 sobre Qwen2.5-1.5B. La ficha que nos ocupa corresponde exclusivamente a la version cuantizada en GGUF, publicada el 11 de diciembre de 2026, con licencia MIT y un tamano de repositorio de 16,2 GB que agrupa todas las variantes de cuantizacion.

Se trata de un modelo pequeno (1.5B) pensado para ejecucion local en hardware de consumo, con una ventana de contexto heredada de la familia Qwen2.5 (habitualmente 32.768 tokens en el modelo base, aunque no se confirma en la informacion disponible). Su relevancia actual radica en la combinacion de tres factores: la popularidad de los destilados de DeepSeek-R1 para tareas de razonamiento, la tecnica WSP como alternativa ligera al ajuste fino clasico, y la disponibilidad de cuantizaciones GGUF listas para llama.cpp y Ollama.

No se dispone de informacion detallada sobre la composicion del dataset de entrenamiento ni sobre el proceso exacto de WSP aplicado por el autor original. La model card de la cuantizacion es puramente mecanica y no aporta datos tecnicos sobre el modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B, destilado de DeepSeek-R1) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5, habitualmente 32.768 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | fr, en |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B, un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), RoPE y normalizacion RMSNorm, que fue destilado por DeepSeek a partir de su modelo R1 para transferir capacidades de razonamiento. Sobre esa base, el autor jpacifico aplico weight-space programming (WSP), una tecnica que modifica directamente los pesos del modelo en el espacio de parametros para inducir un comportamiento objetivo (en este caso, uso preferente de frances) sin recurrir a un ajuste fino supervisado convencional con pares instruccion-respuesta. La model card no detalla el numero de tokens empleados, la composicion del dataset ni si se aplico RLHF o DPO adicional.

La version aqui descrita es la cuantizacion estatica realizada por mradermacher, que no incluye cuantizaciones ponderadas por imatrix segun se indica en la propia model card. El proceso de cuantizacion se realizo con convert_type hf y quantize_version 2, generando doce variantes desde Q2_K (0,9 GB) hasta f16 (3,7 GB). No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en frances e ingles, con herencia del estilo de razonamiento de DeepSeek-R1 (etiquetas think en la salida del modelo base).
- Razonamiento multi-paso y resolucion de problemas matematicos basicos, gracias al destilado de R1.
- Generacion de codigo en lenguajes habituales, aunque con limitaciones propias de un modelo de 1.5B.
- Soporte de conversaciones multi-turno mediante plantilla de chat (tag conversational).
- Capacidad multilingue limitada a frances e ingles segun la model card; el resto de idiomas no esta garantizado.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- No se documenta soporte de agentes, vision, audio ni otras modalidades.
- Compatible con endpoints (tag endpoints_compatible) para despliegue via API.

## Casos de uso

- Asistente conversacional local en frances: el modelo puede gestionar dialogos multi-turno en un equipo de sobremesa o portatil, ejecutado con llama.cpp u Ollama sobre la cuantizacion Q4_K_M (1,2 GB), lo que lo hace adecuado para prototipos y demos sin conexion.
- Generacion de borradores de texto en frances: redaccion de correos, resumenes y parrafos descriptivos en un contexto profesional francoparlante, con la ventaja de no requerir GPU dedicada en cuantizaciones bajas.
- Traduccion asistida frances-ingles: el modelo puede emplearse como motor de traduccion ligero en pipelines de preprocesamiento o en aplicaciones de escritorio, dado su soporte declarado de ambos idiomas.
- Educacion y tutoria basica: explicacion de conceptos y resolucion guiada de problemas matematicos sencillos, aprovechando la herencia de razonamiento del destilado de R1 y su bajo coste de inferencia.
- Prototipado rapido de aplicaciones de IA generativa: al ser un GGUF de 1,2 GB, permite iterar en local con llama.cpp o Ollama antes de migrar a modelos mayores, reduciendo el ciclo de desarrollo.
- Filtrado y clasificacion de texto en frances: tareas de etiquetado, deteccion de intencion o extraccion de entidades en corpus franceses, donde un modelo pequeno y rapido es suficiente y el coste por token es minimo.
- Integracion en entornos con recursos limitados: despliegue en Raspberry Pi 5 o mini-PC con 8 GB de RAM usando Q4_K_S, para asistentes de voz o chatbots embebidos en frances.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q2_K ~0,9 GB; Q4_K_M ~1,2 GB; Q8_0 ~2,0 GB; f16 ~3,7 GB. Anadir aproximadamente 0,5-1 GB adicionales para el contexto KV cache segun la longitud de contexto utilizada.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090). En GPU profesional, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe holgadamente en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU con 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI mediante llama.cpp server o vLLM (soporte GGUF limitado en vLLM).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (1.5B) y las cuantizaciones de 1-2 GB, se espera una generacion en tiempo real en GPU consumer y en CPU moderna, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Astra62-WSP-DeepSeek-R1-Distill-Qwen-1.5B-French (este) | 1,77B | no disponible | MIT | GGUF | Especializado en frances, derivado por WSP |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,78B | 32.768 (segun modelo base) | MIT | safetensors, GGUF | Modelo original sin especializacion linguistica |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | safetensors, GGUF | Base instructiva multilingue, sin razonamiento destilado |
| Llama-3.2-1B-Instruct | 1,24B | 131.072 | Llama 3.2 Community License | safetensors, GGUF | Alternativa de Meta, contexto mucho mayor pero licencia restrictiva |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada para establecer diferencias cuantitativas entre estos modelos.

## Limitaciones y advertencias

- Modelo de 1.5B parametros: capacidad limitada para tareas complejas de razonamiento, codigo avanzado o conocimiento factual extenso; propenso a errores en dominios especializados.
- Riesgo elevado de alucinacion en hechos, citas y datos numericos, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S).
- La especializacion en frances procede de weight-space programming, una tecnica menos documentada que el ajuste fino clasico; no se dispone de evaluacion independiente de su calidad real en frances.
- Idiomas soportados limitados a frances e ingles; el uso en castellano u otros idiomas no esta garantizado y probablemente degrade la calidad.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse su disponibilidad en produccion.
- Las cuantizaciones Q2_K y Q3_K_S reducen notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre el comportamiento del modelo.
- La model card de la cuantizacion no aporta informacion sobre sesgos, evaluaciones de seguridad ni limitaciones especificas del proceso WSP.
- No se dispone de informacion sobre el proceso de entrenamiento del modelo base modificado, lo que dificulta auditar su comportamiento.

## Enlaces

- Repositorio Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/Astra62-WSP-DeepSeek-R1-Distill-Qwen-1.5B-French-GGUF
- Modelo base original: https://huggingface.co/jpacifico/Astra62-WSP-DeepSeek-R1-Distill-Qwen-1.5B-French
- Pagina de descargas del autor de la cuantizacion: https://hf.tst.eu/model#Astra62-WSP-DeepSeek-R1-Distill-Qwen-1.5B-French-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de la cuantizacion: https://www.nethype.de/
