# mradermacher/Llama-3.3-70B-Instruct-Faithful-GGUF

## Resumen

Llama-3.3-70B-Instruct-Faithful-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo abacusai/Llama-3.3-70B-Instruct-Faithful, un ajuste fino de Llama-3.3-70B-Instruct de Meta orientado a tareas de sumarizacion fiel y reduccion de alucinaciones. El modelo base fue desarrollado por Abacus.AI y este repositorio ha sido cuantizado por mradermacher para su uso con llama.cpp y entornos compatibles.

El modelo hereda la arquitectura transformer densa de Llama-3.3-70B-Instruct, con aproximadamente 70.553 millones de parametros y ventana de contexto de 128.000 tokens (segun la especificacion de Llama 3.3, aunque la model card de esta ficha no la detalla explicitamente). Su proposito principal es generar resumenes que se mantengan fieles al texto fuente, evaluado mediante la metrica DIAL, y reducir la tasa de afirmaciones no sustentadas en el documento original.

Es relevante porque ofrece una alternativa cuantizada y desplegable localmente de un modelo de 70B especializado en fidelidad, lo que permite ejecutar tareas de sumarizacion y analisis documental en infraestructura propia con distintos niveles de compromiso entre calidad y requisitos de memoria (desde 26,5 GB en Q2_K hasta 75,1 GB en Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.3) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (Llama 3.3 base: 128.000 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; tambien variantes imatrix en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.3-70B-Instruct, un transformer denso de 70.553 millones de parametros desarrollado por Meta. Sobre esa base, Abacus.AI realizo un ajuste fino especifico para mejorar la fidelidad en tareas de sumarizacion y reducir alucinaciones, evaluado con la metrica DIAL (Dialogue-based Assessment of Faithfulness). Los detalles concretos del dataset de ajuste, el numero de tokens de entrenamiento y si se emplearon tecnicas de RLHF o DPO adicionales no estan disponibles en la informacion proporcionada.

Este repositorio concreto no contiene un modelo nuevo, sino cuantizaciones estaticas del modelo ajustado de Abacus.AI, generadas con el flujo de conversion de mradermacher (quantize_version 2, output_tensor_quantised). Se ofrecen once variantes de cuantizacion en el repositorio principal y un repositorio independiente con cuantizaciones ponderadas/imatrix (sufijo i1) que suelen ofrecer mejor calidad por tamano que las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles, con modo instruct.
- Sumarizacion fiel de documentos, con enfasis en reducir afirmaciones no sustentadas en la fuente.
- Reduccion de alucinaciones en tareas de resumen, objetivo principal del ajuste fino.
- Razonamiento y comprension de textos largos (heredado de Llama 3.3).
- Soporte de conversaciones multi-turno (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades de codigo, matematicas y tool calling heredadas de Llama 3.3-70B-Instruct, aunque no se documentan de forma especifica en esta model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Sumarizacion de informes extensos con control de fidelidad: el ajuste especifico en faithfulness permite generar resumenes de documentos largos reduciendo el riesgo de introducir datos no presentes en el original, lo que resulta adecuado para informes legales, financieros o tecnicos donde la exactitud es critica.
- Analisis de documentacion regulatoria o contractual: el modelo puede condensar contratos y normativas manteniendo trazabilidad hacia el texto fuente, gracias a su entrenamiento orientado a reducir alucinaciones y su ventana de contexto amplia heredada de Llama 3.3.
- Resumen de articulos cientificos y literatura tecnica: util para investigadores que necesitan sintesis rapidas de papers en ingles sin perder fidelidad a los resultados reportados.
- Generacion de resumenes de actas o transcripciones de reuniones: el caracter conversacional del modelo permite procesar dialogos multi-turno y producir resumenes estructurados.
- Despliegue local en entornos con requisitos de privacidad: las cuantizaciones GGUF permiten ejecutar el modelo en infraestructura propia (desde Q4_K_M con ~42,6 GB) sin enviar documentos sensibles a servicios en la nube.
- Integracion en pipelines de procesamiento documental: mediante llama.cpp o servidores compatibles con la API de OpenAI, el modelo puede insertarse en flujos automatizados de clasificacion y resumen de documentos en ingles.
- Evaluacion comparativa de fidelidad en investigacion: el modelo sirve como referencia para estudiar tecnicas de reduccion de alucinaciones en tareas de sumarizacion, usando DIAL como metrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de archivo como referencia minima, mas overhead de contexto KV):
  - Q2_K: 26,5 GB (calidad reducida, no recomendado para produccion)
  - Q3_K_S: 31,0 GB
  - Q3_K_M: 34,4 GB (nota del autor: calidad inferior)
  - Q3_K_L: 37,2 GB
  - IQ4_XS: 38,4 GB
  - Q4_K_S: 40,4 GB (recomendado, rapido)
  - Q4_K_M: 42,6 GB (recomendado, rapido)
  - Q5_K_S: 48,8 GB
  - Q5_K_M: 50,0 GB
  - Q6_K: 58,0 GB (muy buena calidad)
  - Q8_0: 75,1 GB (mejor calidad)
- GPU recomendadas: no disponibles de forma explicita en la informacion; por tamano, las cuantizaciones Q4 requieren GPUs con 48 GB o mas (A6000, A100 80GB, H100) o configuraciones multi-GPU. Las variantes Q2_K y Q3_K_S podrian caber en GPUs de 32 GB con contexto corto.
- No cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) en ninguna cuantizacion, salvo con offloading parcial a CPU y contexto muy reducido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con la API de OpenAI, y cualquier runtime que soporte GGUF. El tag "endpoints_compatible" indica compatibilidad con endpoints tipo Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor marca Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality", sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.3-70B-Instruct-Faithful-GGUF (este) | 70,5B | No disponible (base: 128k) | Sumarizacion fiel, reduccion de alucinaciones | llama3.3 | GGUF, 11 cuantizaciones |
| abacusai/Llama-3.3-70B-Instruct-Faithful (base) | 70,5B | No disponible (base: 128k) | Sumarizacion fiel | llama3.3 | Pesos originales HF |
| Llama-3.3-70B-Instruct (Meta) | 70,5B | 128k | Modelo general instruct | llama3.3 | Pesos originales y multiples cuantizaciones |
| mradermacher/Llama-3.3-70B-Instruct-Faithful-i1-GGUF | 70,5B | No disponible | Sumarizacion fiel (cuantizaciones imatrix) | llama3.3 | GGUF con cuantizaciones ponderadas |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- El modelo esta entrenado y orientado al ingles; el soporte multilingue no esta garantizado.
- Aunque el ajuste busca reducir alucinaciones, persiste el riesgo de generar afirmaciones no sustentadas, especialmente con cuantizaciones agresivas (Q2_K, Q3).
- Las cuantizaciones de baja precision (Q2_K, Q3_K_M segun el propio autor) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- La licencia llama3.3 impone restricciones de uso comercial y requiere aceptar los terminos de la licencia de Llama 3.3 de Meta; es necesario revisar las condiciones antes de desplegar en produccion.
- El repositorio ocupa 481,3 GB en total; descargar todas las cuantizaciones no es necesario, pero conviene seleccionar una sola variante.
- La longitud de contexto no se detalla en esta model card; debe verificarse en la documentacion del modelo base antes de asumir 128.000 tokens.
- No se documentan capacidades de tool calling, agentes o vision en esta ficha, aunque puedan existir en el modelo base; conviene validarlas empiricamente.
- El modelo es de 70B, lo que excluye su ejecucion en GPUs de consumo sin offloading y contexto reducido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-3.3-70B-Instruct-Faithful-GGUF
- Modelo base: https://huggingface.co/abacusai/Llama-3.3-70B-Instruct-Faithful
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Llama-3.3-70B-Instruct-Faithful-i1-GGUF
- Pagina de descarga y vision general: https://hf.tst.eu/model#Llama-3.3-70B-Instruct-Faithful-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
