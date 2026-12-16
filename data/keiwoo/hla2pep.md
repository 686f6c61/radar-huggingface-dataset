# keiwoo/HLA2Pep

## Resumen

HLA2Pep es un modelo encoder-decoder especializado en la generacion de peptidos presentados por moleculas HLA (antigenos leucocitarios humanos) a partir de pseudo-secuencias de HLA. Lo desarrolla el usuario keiwoo y se publica en Hugging Face con licencia Apache 2.0. El modelo parte de un backbone derivado de RoBERTpep (keiwoo/RoBERTpep) y se ha afinado para la tarea de prediccion de peptidos inmunogenicos, un problema central en el diseno de vacunas y la inmunoterapia contra el cancer.

Con 434.929.376 parametros y un tamano de repositorio de 1,7 GB, el modelo emplea una arquitectura encoder-decoder con soporte nativo para secuencias de la proteina ESMC (ESM Cambrian) en el encoder, lo que permite codificar pseudo-secuencias de HLA como entrada. La salida es una secuencia de peptido de hasta 16 tokens generados de forma autorregresiva, con la posibilidad de generar hasta 1024 secuencias candidatas por invocacion mediante muestreo (top-k, top-p, temperatura).

Su relevancia actual radica en que combina representaciones de proteinas de ultima generacion (ESMC) con generacion condicionada de peptidos, una tarea que tradicionalmente se aborda con modelos discriminativos. El pipeline declarado en el Hub es text-generation, aunque la aplicacion real es bioinformatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (transformer) con backbone RoBERTpep y soporte ESMC en el encoder |
| Parametros totales | 434.929.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de entrada; max_new_tokens de 16 en generacion) |
| Tipos de cuantizacion | no disponible (se usa float16 o bfloat16 en inferencia) |
| Idiomas soportados | no disponible (modelo de dominio biologico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un `EncoderDecoderModel` de Hugging Face construido sobre el backbone `keiwoo/RoBERTpep`, un modelo tipo RoBERTa adaptado a peptidos. El encoder procesa pseudo-secuencias de HLA (cadenas de aminoacidos con separadores `|` para concatenar hasta seis HLA por invocacion) y el decoder genera la secuencia del peptido token a token. La model card indica que el entrenamiento se realizo con una version de `transformers` anterior a la integracion nativa de ESMC (v5.16.0), por lo que se distribuye un wheel especifico (`transformers-4.57.6`) y se requiere `esm==3.4.0` para reproducir el entorno.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La generacion se realiza con decodificacion por muestreo (do_sample=True, top_k=50, top_p=0.9, temperature=0.95) y permite `num_return_sequences` de hasta 1024, lo que sugiere un uso orientado a la generacion masiva de candidatos peptidicos para cribado posterior. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion condicionada de peptidos a partir de pseudo-secuencias de HLA (hasta seis HLA por invocacion, separadas por `|`).
- Generacion masiva de candidatos: hasta 1024 secuencias por llamada con muestreo estocastico.
- Codificacion de secuencias de proteina mediante ESMC en el encoder.
- Salida de secuencias de peptido de hasta 16 tokens.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de capacidades multilingues (dominio biologico, no linguistico).
- No dispone de modo de razonamiento (thinking) ni capacidades de vision o audio.

## Casos de uso

- Diseno de vacunas basadas en peptidos: el modelo genera candidatos de peptido para un conjunto de alelos HLA del paciente, que despues se criban con modelos de union peptido-MHC y se validan experimentalmente.
- Inmunoterapia contra el cancer: a partir de las pseudo-secuencias HLA del paciente y de antigenos tumorales, se generan peptidos candidatos para terapias de celulas T o vacunas personalizadas.
- Cribado masivo de repertorio: la capacidad de generar 1024 secuencias por llamada permite construir librerias de peptidos candidatos para experimentos de binding o de inmunogenicidad.
- Analisis de presentacion antigenica: integrado en pipelines de prediccion de epitopos, el modelo complementa a predictores discriminativos al proponer secuencias plausibles en lugar de solo puntuar las existentes.
- Investigacion en inmunologia computacional: generacion de conjuntos sinteticos de peptidos para aumentar datos de entrenamiento de otros modelos o para estudiar sesgos de presentacion por alelo HLA.
- Priorizacion de neoantigenos: combinado con datos de secuenciacion tumoral, el modelo propone peptidos derivados de mutaciones para su validacion en ensayos de respuesta inmune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en float16 o bfloat16 para los 434,9 M de parametros, mas el overhead de activaciones y del tokenizer; en la practica se recomienda al menos 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte de float16 o bfloat16; se menciona explicitamente compatibilidad con arquitecturas NVIDIA Ampere y posteriores para bfloat16 (A100, H100, RTX 30xx/40xx).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores con al menos 4 GB de VRAM.
- Opciones de despliegue: inferencia via `transformers` con `EncoderDecoderModel.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM estandar y requiere el entorno especifico de ESMC).
- Latencia y throughput estimados: no disponible. La generacion de 1024 secuencias por llamada con `max_new_tokens=16` sugiere un throughput alto en GPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HLA2Pep (keiwoo) | 434,9 M | 256 tokens | Generacion de peptidos desde HLA | Apache 2.0 | Hugging Face |
| RoBERTpep (keiwoo) | no disponible | no disponible | Modelo base de peptidos | no disponible | Hugging Face |
| NetMHCpan / NetMHCIIpan | no disponible | no disponible | Prediccion discriminativa de union peptido-MHC | no disponible | Academica |
| MHCflurry | no disponible | no disponible | Prediccion discriminativa de presentacion | Apache 2.0 | GitHub |

La comparativa con modelos discriminativos como NetMHCpan o MHCflurry no es directa: HLA2Pep genera secuencias mientras que aquellos puntuan secuencias existentes. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse sobre datos de HLA y peptidos, puede reflejar sesgos de representacion de alelos y de composicion de aminoacidos del dataset de entrenamiento.
- Riesgo de alucinacion: alto en el sentido de que el modelo puede generar peptidos plausibles pero no necesariamente presentados in vivo; toda salida requiere validacion experimental o con predictores discriminativos.
- Limitaciones de contexto o idioma: el contexto maximo de entrada es de 256 tokens y la salida de 16 tokens; no es un modelo linguistico y no soporta idiomas naturales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `keiwoo/RoBERTpep` tiene licencia no disponible, lo que puede afectar a la redistribucion.
- Caveats para produccion: requiere un entorno especifico (`python=3.12`, `esm==3.4.0`, wheel `transformers-4.57.6`) que no es compatible con la version estandar actual de `transformers`; la model card advierte de incompatibilidades si no se sigue el setup. El pipeline declarado (text-generation) no refleja la naturaleza biologica del modelo. No se documentan procesos de evaluacion ni validacion experimental.

## Enlaces

- Hugging Face: https://huggingface.co/keiwoo/HLA2Pep
- Repositorio GitHub: https://github.com/keiwoo/HLA2Pep
- Releases (wheel de transformers): https://github.com/keiwoo/HLA2Pep/releases
- Modelo base: https://huggingface.co/keiwoo/RoBERTpep
