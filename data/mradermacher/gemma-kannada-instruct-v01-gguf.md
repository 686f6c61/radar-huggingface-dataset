# mradermacher/gemma-Kannada-Instruct-v01-GGUF

## Resumen

gemma-Kannada-Instruct-v01-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo charanhu/gemma-Kannada-Instruct-v01, publicada por el usuario mradermacher. El modelo original es un ajuste fino (fine-tuning) del modelo Gemma de Google orientado a instrucciones en kannada, una lengua dravidica hablada principalmente en el estado de Karnataka (India). Esta version GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, sin necesidad de GPUs de datacenter.

El modelo base cuenta con aproximadamente 2.500 millones de parametros (2.506.172.416 segun los pesos en safetensors), lo que lo situa en la gama de modelos pequenos y eficientes. La cuantizacion la realiza mradermacher, un conocido publicador de cuantizaciones GGUF en Hugging Face, y el repositorio incluye 12 variantes de cuantizacion que van desde Q2_K (1,3 GB) hasta f16 (5,1 GB).

La relevancia de esta ficha radica en que documenta un modelo de nicho linguistico (kannada) empaquetado para inferencia local. Sin embargo, la informacion disponible es muy limitada: no se publican detalles sobre el entrenamiento, los datos utilizados, los benchmarks ni la licencia, lo que condiciona su evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Gemma; detalles no disponibles) |
| Parametros totales | 2.506.172.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun la model card; el modelo esta orientado a kannada) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base charanhu/gemma-Kannada-Instruct-v01 es un ajuste fino del modelo Gemma de Google. Gemma es una familia de transformers decoder-only con atencion multi-cabeza y normalizacion RMSNorm, disenada originalmente por Google DeepMind. El ajuste fino se ha orientado a instrucciones en kannada, segun indica el nombre del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La version aqui documentada es una cuantizacion estatica realizada por mradermacher. La model card indica que no se han generado cuantizaciones ponderadas con imatrix en el momento de la publicacion, y que las cuantizaciones son estaticas (sin calibracion con datos). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en kannada e ingles, orientada a instrucciones.
- Razonamiento basico y respuesta a preguntas, limitado por el tamano del modelo (2.500 millones de parametros).
- Soporte de conversacion multi-turno (etiqueta conversational en los tags).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integracion con APIs de inferencia.
- Capacidades multilingues limitadas: la model card declara solo ingles, aunque el fine-tuning esta orientado a kannada.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Atencion al cliente en kannada: el modelo puede gestionar conversaciones multi-turno en kannada para soporte basico, aprovechando su ajuste fino especifico para ese idioma y su bajo requisito de hardware para despliegue local.
- Traduccion asistida kannada-ingles: dado su entrenamiento orientado a instrucciones en kannada y su base en Gemma, puede emplearse para traduccion bidireccional en entornos con recursos limitados, aunque la calidad no esta validada con benchmarks.
- Procesamiento de texto en dispositivos de borde: con cuantizaciones Q4_K_M (1,7 GB) o Q2_K (1,3 GB), el modelo cabe en dispositivos con poca memoria, permitiendo inferencia local en moviles, Raspberry Pi o portatiles sin GPU dedicada.
- Prototipado rapido de aplicaciones NLP en kannada: desarrolladores que necesiten un modelo ligero para experimentar con generacion de texto en kannada pueden usar las cuantizaciones Q4_K_S o Q4_K_M con llama.cpp u Ollama.
- Educacion y divulgacion: generacion de material didactico o respuestas a preguntas frecuentes en kannada en entornos con conectividad limitada, al poder ejecutarse offline.
- Investigacion linguistica: analisis de la calidad de modelos pequenos en lenguas de bajos recursos, comparando el rendimiento del fine-tuning frente al modelo Gemma original.
- Integracion en pipelines de CI/CD para pruebas de humo: al ser un modelo pequeno y con cuantizaciones ligeras, puede usarse como modelo de prueba en pipelines que validen infraestructura de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para Q4_K_M, 1,3-1,5 GB para Q2_K, 2,8-3,2 GB para Q8_0 y 5,5-6 GB para f16 (incluyendo overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) para cuantizaciones Q4; para f16 se recomienda al menos 8 GB (RTX 3060 Ti, RTX 4060 Ti). En datacenter, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas con 4 GB o mas de VRAM para cuantizaciones Q4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Tambien es posible usar transformers con los pesos safetensors del modelo base.
- Latencia y throughput estimados: no disponibles. Para un modelo de 2.500 millones de parametros en Q4, se espera un throughput de decenas de tokens por segundo en GPU consumer y de varios tokens por segundo en CPU, pero no se proporcionan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| gemma-Kannada-Instruct-v01-GGUF (este) | 2.500 M | no disponible | no disponible | GGUF | Hugging Face |
| Gemma 2B (Google) | 2.000 M | 8.192 tokens | Gemma Terms of Use | safetensors, GGUF | Hugging Face, Kaggle |
| Qwen2.5-3B-Instruct | 3.000 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama 3.2-3B-Instruct | 3.000 M | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |

La comparativa es aproximada: no se dispone de datos de rendimiento del modelo Kannada para comparar calidad. Gemma 2B es el pariente arquitectonico mas cercano; Qwen2.5-3B y Llama 3.2-3B son alternativas de tamano similar con licencias y contextos documentados.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible, lo que impide confirmar si se permite uso comercial. Es imprescindible verificar la licencia del modelo base (charanhu/gemma-Kannada-Instruct-v01) y de Gemma antes de usarlo en produccion.
- No se publican datos de entrenamiento, benchmarks ni evaluaciones de calidad, por lo que el rendimiento real es desconocido.
- Riesgo de alucinacion elevado por el reducido tamano del modelo (2.500 millones de parametros) y la falta de validacion documentada.
- La model card declara solo ingles como idioma, aunque el modelo esta orientado a kannada; esto puede indicar un etiquetado incompleto o una capacidad multilingue limitada.
- Las cuantizaciones son estaticas (sin imatrix), lo que puede degradar la calidad en comparacion con cuantizaciones ponderadas, especialmente en Q2_K y Q3.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para pipelines agenticos complejos.
- El modelo base es un fine-tuning de Gemma; hereda los sesgos y limitaciones del modelo original, no documentados en esta ficha.
- La fecha de actualizacion del repositorio (2026-12-11) es posterior a la de creacion (2024-12-23) y no se especifica que cambios se realizaron.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-Kannada-Instruct-v01-GGUF
- Modelo base: https://huggingface.co/charanhu/gemma-Kannada-Instruct-v01
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#gemma-Kannada-Instruct-v01-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
