# mradermacher/Sophea-Qwen3.6-v1.1-GGUF

## Resumen

Sophea-Qwen3.6-v1.1-GGUF es la version cuantizada en formato GGUF del modelo Sophea-Qwen3.6-v1.1, desarrollado por ayoubkirouane y distribuida por mradermacher. Se trata de un modelo multimodal de tipo Mixture of Experts (MoE) construido sobre la familia Qwen3.6, con 35.505.251.456 parametros totales y especial enfasis en razonamiento (reasoning), modo thinking y alineamiento linguistico (language-matched) para griego (el) e ingles (en). Su publicacion responde a la necesidad de disponer de un modelo de razonamiento de gran tamano ejecutable en hardware de consumo mediante cuantizacion.

El modelo incorpora tecnicas de RLVR (Reinforcement Learning with Verifiable Rewards) y capacidades multimodales, lo que lo situa en la categoria de modelos de razonamiento con soporte de vision. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en produccion comercial. El repo GGUF ocupa 244,4 GB e incluye un conjunto completo de cuantizaciones estaticas, desde Q2_K hasta Q8_0, ademas de los suplementos multimodales mmproj en f16 y Q8_0.

Esta ficha se centra en la version GGUF publicada por mradermacher, pensada para inferencia local con llama.cpp y derivados. La relevancia actual del modelo radica en combinar un MoE de 35,5 mil millones de parametros con cuantizaciones que permiten desplegarlo en GPUs de consumo, manteniendo el soporte de razonamiento y multimodalidad que caracteriza a la familia Qwen3.6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen3.6, multimodal |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | Griego (el), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers como libreria declarada) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) derivada de Qwen3.6, segun indican las etiquetas de la model card. La presencia de la etiqueta `multimodal` y de los ficheros mmproj en el repo GGUF confirma que incorpora un proyector visual para procesar imagenes junto con texto. El modelo ha sido entrenado con RLVR (Reinforcement Learning with Verifiable Rewards), una tecnica que emplea recompensas verificables automaticamente para mejorar el razonamiento, y esta disenado con un enfoque `language-matched`, orientado a mantener coherencia linguistica entre griego e ingles.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF/DPO en la informacion proporcionada. La model card original referencia el paper arXiv:2608.17744, que presumiblemente contiene los detalles tecnicos del entrenamiento, pero su contenido no se incluye en los datos disponibles. La cuantizacion ha sido realizada por mradermacher con `convert_type: hf` y `output_tensor_quantised: 1`, generando cuantizaciones estaticas; adicionalmente existen cuantizaciones con imatrix en el repo i1-GGUF del mismo autor.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking (etiquetas think) para cadenas de razonamiento extendidas.
- Procesamiento multimodal: acepta imagenes mediante el proyector mmproj incluido en el repo.
- Razonamiento matematico y logico reforzado mediante RLVR.
- Soporte bilingue griego-ingles con alineamiento linguistico declarado.
- Capacidad de conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: inferidas del tag `reasoning`, sin detalle adicional disponible.

## Casos de uso

- Razonamiento en griego para atencion al cliente: el modelo mantiene coherencia linguistica en griego gracias a su entrenamiento language-matched, adecuado para asistentes conversacionales multi-turno en ese idioma.
- Analisis de documentos con imagenes: la combinacion del modelo base y el proyector mmproj permite extraer informacion de capturas, graficos o formularios escaneados junto con texto.
- Investigacion en razonamiento con RLVR: util como base para experimentos de reinforcement learning con recompensas verificables en entornos academicos, dada la licencia Apache 2.0.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (21,8 GB) permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM.
- Prototipado de asistentes bilingues griego-ingles: el modelo cubre ambos idiomas de forma nativa, reduciendo la necesidad de modelos auxiliares de traduccion.
- Evaluacion de tecnicas de cuantizacion: el repo ofrece un espectro amplio de cuantizaciones (de Q2_K a Q8_0) que permite estudiar el impacto de la compresion en calidad y latencia.
- Generacion de codigo y matematicas: aunque no hay benchmarks publicados, el enfasis en razonamiento lo hace candidato para tareas de resolucion de problemas paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~13,3 GB; Q3_K_M ~17,3 GB; IQ4_XS ~19,5 GB; Q4_K_M ~21,8 GB; Q5_K_M ~25,4 GB; Q6_K ~29,3 GB; Q8_0 ~37,9 GB. Anadir ~0,7-1,0 GB si se usa el proyector multimodal.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o IQ4_XS; A100 40 GB o H100 para Q6_K y Q8_0; RTX 3090 (24 GB) valida para cuantizaciones Q4.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4 o inferiores; Q5_K_M y superiores requieren 32 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere integracion con APIs de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sophea-Qwen3.6-v1.1-GGUF | 35,5 B (MoE) | no disponible | Apache 2.0 | GGUF | Bilingue el/en, multimodal, RLVR |
| Qwen3.6 base (referencia) | no disponible | no disponible | no disponible | no disponible | Modelo origen de la familia |
| Modelos MoE de ~30-40 B con GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos verificados |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3.6, puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: inherente a los modelos generativos de esta escala; el modo thinking no garantiza veracidad de las cadenas de razonamiento.
- Limitaciones de idioma: solo se declaran griego e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: la longitud de contexto no esta especificada en la informacion disponible, lo que impide planificar cargas de trabajo con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original y del paper asociado.
- Cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad del razonamiento; para produccion se recomienda Q4_K_M o superior.
- El modelo es una cuantizacion de terceros: mradermacher no es el autor original, por lo que la responsabilidad sobre el comportamiento del modelo recae en el modelo base.
- El repo ocupa 244,4 GB; la descarga selectiva de una sola cuantizacion es imprescindible para evitar consumos de almacenamiento excesivos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sophea-Qwen3.6-v1.1-GGUF
- Modelo base: https://huggingface.co/ayoubkirouane/Sophea-Qwen3.6-v1.1
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Sophea-Qwen3.6-v1.1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Sophea-Qwen3.6-v1.1-GGUF
- Paper referenciado: arXiv:2608.17744
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
