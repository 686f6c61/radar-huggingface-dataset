# mradermacher/Neuron-46x4B-Instruct-GGUF

## Resumen

Neuron-46x4B-Instruct es un modelo de lenguaje de gran escala desarrollado por Neura Tech AI, distribuido en formato GGUF por el cuantizador mradermacher. Se trata de un modelo de arquitectura tipo mezcla de expertos (MoE) con 125.058.592.256 parámetros totales (aproximadamente 125 mil millones) y una nomenclatura que sugiere 46 expertos de 4 mil millones de parámetros cada uno. El modelo está afinado para instrucciones (Instruct) y orientado a conversación multi-turno.

La relevancia de esta ficha radica en que el repositorio original de Neura Tech AI se distribuye en safetensors (con un tamaño de repo de 848,3 GB), mientras que esta versión de mradermacher ofrece cuantizaciones GGUF estáticas desde Q2_K hasta Q8_0, lo que permite desplegar un modelo de 125 mil millones de parámetros en hardware más modesto mediante llama.cpp u otros runners compatibles con GGUF. La licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

El modelo declara soporte para 25 idiomas, incluyendo inglés, chino, hindi, árabe, japonés, coreano y las principales lenguas europeas, además de varias lenguas indias y el persa. No se dispone de información sobre la longitud de contexto, los datos de entrenamiento ni los resultados de benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun nomenclatura 46x4B; detalles no disponibles |
| Parametros totales | 125.058.592.256 (aproximadamente 125 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes i1 (imatrix) en repositorio separado |
| Idiomas soportados | en, zh, hi, ar, ja, ko, fr, de, es, pt, it, ru, tr, vi, th, id, ms, bn, ur, ta, te, mr, gu, pa, fa (25 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el repositorio base |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es Neura-Tech-AI/Neuron-46x4B-Instruct, con 125.058.592.256 parametros totales confirmados a partir de los safetensors. La nomenclatura "46x4B" sugiere una arquitectura de mezcla de expertos con 46 expertos de aproximadamente 4 mil millones de parametros cada uno, aunque no se dispone de documentacion tecnica que confirme la configuracion exacta (numero de expertos activos por token, mecanismo de enrutamiento, atencion utilizada).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado mas alla de la denominacion "Instruct". Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La unica informacion tecnica adicional procede del proceso de cuantizacion de mradermacher, que indica un proceso de conversion tipo HF con cuantizacion de tensores de salida (output_tensor_quantised: 1) y version de cuantizacion 2.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational" del repositorio.
- Afinado para instrucciones (Instruct), lo que implica seguimiento de directrices en formato chat.
- Soporte multilingue declarado para 25 idiomas, con especial cobertura de lenguas europeas, asiaticas meridionales y orientales.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su integracion en servicios de inferencia.
- Capacidad de razonamiento y generacion de codigo: no confirmada explicitamente en la informacion disponible.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Atencion al cliente multilingue: el modelo declara soporte para 25 idiomas, incluidos arabe, hindi, bengali y urdu, lo que permite desplegar un unico sistema de atencion para mercados diversos sin modelos por idioma. La naturaleza conversacional del afinado Instruct es adecuada para dialogos multi-turno, aunque la longitud de contexto no esta documentada y debe validarse antes de produccion.

- Asistentes de documentacion tecnica en varios idiomas: con licencia Apache 2.0 y pesos GGUF, se puede desplegar en infraestructura propia para responder consultas sobre documentacion interna en castellano, ingles, aleman o frances, evitando el envio de datos a APIs externas.

- Traduccion y localizacion asistida: la cobertura de 25 idiomas permite usar el modelo como motor de traduccion preliminar entre pares de lenguas europeas e indias, con revision humana posterior, especialmente en combinaciones con menos recursos como tamil, telugu o guyarati.

- Procesamiento de documentos legales o administrativos: la ventana de contexto no esta documentada, por lo que su uso en documentos largos requiere validacion previa; si el contexto resulta suficiente, el modelo puede resumir y extraer clausulas en entornos con requisitos de soberania de datos.

- Despliegue en entornos con GPU de gama alta: las cuantizaciones Q4_K_M (75,9 GB) o Q5_K_M (88,9 GB) permiten servir el modelo en una o dos GPU profesionales (A100 80 GB, H100 80 GB) mediante llama.cpp, sin necesidad de infraestructura de entrenamiento.

- Experimentacion e investigacion: al estar disponible en GGUF con multiples niveles de cuantizacion, es util para estudiar el comportamiento de modelos MoE de gran escala bajo compresion agresiva (Q2_K, 45,6 GB) en laboratorios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de archivo como referencia minima, mas overhead de contexto y cache KV):
  - Q2_K: 45,6 GB
  - Q3_K_S: 54,0 GB
  - Q3_K_M: 59,8 GB
  - Q3_K_L: 64,8 GB
  - IQ4_XS: 67,4 GB
  - Q4_K_S: 71,1 GB
  - Q4_K_M: 75,9 GB
  - Q5_K_S: 86,2 GB
  - Q5_K_M: 88,9 GB
  - Q6_K: 102,7 GB (dividido en 3 partes)
  - Q8_0: 133,0 GB (dividido en 3 partes)
- GPU recomendadas: para Q4_K_M o Q5_K_M, una A100 80 GB o H100 80 GB puede ser suficiente segun el contexto; para Q6_K y Q8_0 se requieren dos GPU de 80 GB o configuraciones multi-GPU.
- GPU de consumo: ninguna cuantizacion cabe en una RTX 4090 (24 GB) ni en una RTX 3090 (24 GB). Las opciones mas pequenas (Q2_K, 45,6 GB) exigen al menos dos GPU de 24 GB o descarga parcial a RAM/CPU.
- Opciones de despliegue: llama.cpp, Ollama, y runners compatibles con GGUF; el repositorio base en safetensors puede servirse con vLLM o TGI si se dispone de hardware suficiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Neuron-46x4B-Instruct (este) | 125,1 B (MoE) | no disponible | Apache 2.0 | GGUF, safetensors | 25 idiomas; cuantizaciones desde 45,6 GB |
| Modelos MoE de ~100-140 B de la competencia | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas concretas de la misma categoria. Los datos de benchmarks, contexto y parametros activos de este modelo no estan documentados, lo que impide una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Ausencia de benchmarks publicados: no hay resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones, por lo que el rendimiento real es desconocido y debe validarse internamente antes de adoptar el modelo en produccion.
- Longitud de contexto no documentada: limita el diseno de aplicaciones que dependan de ventanas largas (analisis de documentos, agentes con historial extenso).
- Parametros activos desconocidos: al ser un MoE, el coste computacional real por token depende del numero de expertos activos, dato no disponible; el rendimiento puede diferir significativamente de un modelo denso de 125 B.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas ni tasas de error.
- Sesgos: no se documenta la composicion del dataset ni procesos de alineacion, por lo que no se pueden evaluar sesgos conocidos.
- Idiomas: aunque se declaran 25 idiomas, no se especifica el volumen de datos por idioma; la calidad en lenguas de bajos recursos (tamil, telugu, guyarati, punyabi) puede ser inferior a la de ingles o chino.
- Requisitos de hardware elevados: incluso la cuantizacion mas agresiva (Q2_K, 45,6 GB) excede la VRAM de GPU de consumo, lo que limita su despliegue a infraestructura profesional o a inferencia parcial en CPU con latencia alta.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar la procedencia de los datos de entrenamiento del modelo base, no documentada.
- Repositorio de 848,3 GB: la descarga del modelo base en safetensors es costosa en almacenamiento y ancho de banda; las cuantizaciones GGUF son la via practica de adopcion.
- Fecha de creacion futura (2026-08-04): conviene verificar la vigencia y el mantenimiento del repositorio antes de depender de el.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Neuron-46x4B-Instruct-GGUF
- Modelo base: https://huggingface.co/Neura-Tech-AI/Neuron-46x4B-Instruct
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/Neuron-46x4B-Instruct-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Neuron-46x4B-Instruct-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
