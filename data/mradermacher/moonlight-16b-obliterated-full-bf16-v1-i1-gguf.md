# mradermacher/Moonlight-16B-OBLITERATED-Full-BF16-v1-i1-GGUF

## Resumen

Moonlight-16B-OBLITERATED-Full-BF16-v1-i1-GGUF es una cuantizacion en formato GGUF, generada por mradermacher mediante el metodo imatrix (i1), del modelo OBLITERATUS/Moonlight-16B-OBLITERATED-Full-BF16-v1, que a su vez deriva de MoonshotAI/Moonlight-16B-A3B-Instruct. El modelo base emplea una arquitectura Mixture-of-Experts (MoE) con 15.960.110.208 parametros totales segun los metadatos del Hub, orientada a tareas conversacionales y de razonamiento en ingles.

La variante OBLITERATED aplica tecnicas de "abliteration" (abliteracion) para eliminar los mecanismos de rechazo del modelo original, lo que permite obtener respuestas sin las restricciones de seguridad tipicas de los modelos alineados. Esta cuantizacion concreta ofrece un amplio abanico de niveles de compresion (desde IQ1_S de 5,2 GB hasta Q6_K y superiores), lo que facilita su despliegue en hardware muy diverso, desde GPUs de consumo hasta servidores.

El modelo resulta relevante para desarrolladores e investigadores que necesitan ejecutar localmente un modelo MoE de ~16B con comportamiento sin censura, usando llama.cpp u otros runtimes compatibles con GGUF, y que requieren control total sobre el comportamiento del modelo en entornos de investigacion o aplicaciones donde las politicas de rechazo resultan un obstaculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), derivada de Moonlight-16B-A3B-Instruct |
| Parametros totales | 15.960.110.208 (~16B) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, sin confirmar en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, entre otras |
| Idiomas soportados | Ingles (segun la model card: `language: en`) |
| Licencia | MIT (con `license_name: other` y enlace a la licencia de MoonshotAI/Moonlight-16B-A3B-Instruct) |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base esta en BF16 |

## Arquitectura y entrenamiento

El modelo base Moonlight-16B-A3B-Instruct, desarrollado por MoonshotAI, emplea una arquitectura Mixture-of-Experts (MoE) con aproximadamente 16.000 millones de parametros totales y un subconjunto de parametros activos por token (el sufijo A3B sugiere ~3B activos, aunque este dato no se confirma en la informacion disponible). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La variante OBLITERATED ha sido sometida a un proceso de abliteration, una tecnica que identifica y elimina las direcciones de activacion responsables de los comportamientos de rechazo, manteniendo el resto de capacidades del modelo. Posteriormente, mradermacher ha generado cuantizaciones GGUF con el metodo imatrix (i1), que utiliza una matriz de importancia calculada sobre un corpus de calibracion para preservar mejor la calidad en niveles de compresion bajos. El repositorio incluye tambien el fichero imatrix (0,2 GB) para que los usuarios puedan crear sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno.
- Razonamiento y respuesta a instrucciones, heredado de Moonlight-16B-A3B-Instruct.
- Comportamiento sin rechazo (abliterated): el modelo no aplica las politicas de seguridad del modelo original, lo que permite respuestas directas a solicitudes que normalmente serian rechazadas.
- Capacidad de ejecucion local mediante llama.cpp y runtimes compatibles con GGUF.
- Soporte de cuantizaciones desde ~5,2 GB (IQ1_S) hasta niveles de mayor precision, permitiendo ajustar el equilibrio calidad/recursos.
- No se dispone de informacion sobre soporte de tool calling, function calling, capacidades de agente, vision, audio o modo thinking en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration en el comportamiento del modelo, comparando respuestas con la version original para analizar que capacidades se preservan y cuales se degradan.
- Despliegue local en GPU de consumo: con cuantizaciones Q4_K_M (10,6 GB) o IQ4_XS (8,8 GB), el modelo puede ejecutarse en GPUs como RTX 4090 (24 GB) o incluso RTX 3090, ofreciendo un MoE de ~16B en hardware asequible.
- Generacion de texto creativo sin restricciones: para aplicaciones de escritura creativa, guiones o narrativa donde las politicas de rechazo del modelo original interrumpen el flujo, la variante abliterated permite continuidad sin bloqueos.
- Prototipado de chatbots personalizados: en entornos de desarrollo donde se necesita un asistente conversacional con comportamiento controlado por el desarrollador y no por las politicas del proveedor, el modelo ofrece una base ejecutable localmente.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye mas de 20 niveles de cuantizacion, lo que permite a investigadores medir el impacto de la compresion en la calidad de un modelo MoE abliterated, usando el fichero imatrix proporcionado.
- Educacion y formacion en IA: el modelo sirve como ejemplo practico de arquitectura MoE y de tecnicas de abliteration, ejecutable en laboratorios con recursos limitados gracias a las cuantizaciones de bajo bit.
- Procesamiento de texto en ingles en pipelines offline: para tareas de generacion de texto por lotes en entornos sin conexion, el modelo GGUF puede integrarse en scripts con llama.cpp sin dependencias de API externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni otros indicadores, y tampoco se proporcionan datos de rendimiento comparativo frente al modelo base sin abliterar.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero GGUF, sin contar overhead de contexto):
  - i1-IQ1_S: 5,2 GB
  - i1-IQ2_M: 6,6 GB
  - i1-IQ3_S: 7,7 GB
  - i1-IQ4_XS: 8,8 GB
  - i1-Q4_K_M: 10,6 GB (recomendada por el autor como "fast, recommended")
  - i1-Q5_K_M: no disponible en el fragmento proporcionado (el listado se corta en Q5)
  - i1-Q6_K: no disponible en el fragmento proporcionado
- GPU recomendadas: no se especifican en la informacion proporcionada. Por el tamano de las cuantizaciones, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar comodamente cuantizaciones Q4_K_M o superiores; GPUs con 8-12 GB pueden usar cuantizaciones IQ3/IQ4 con contexto reducido.
- Cabe en consumer GPU: si, en cuantizaciones IQ3_S (7,7 GB) o IQ4_XS (8,8 GB) en GPUs de 12 GB o superiores; en GPUs de 8 GB, las cuantizaciones IQ2/IQ3 de menor tamano.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), y runtimes compatibles con GGUF como Ollama o LM Studio (no confirmados explicitamente en la informacion, pero estandar para GGUF). El autor enlaza a READMEs de TheBloke para uso de GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a los datos estructurales disponibles:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Moonlight-16B-OBLITERATED-Full-BF16-v1-i1-GGUF (este) | ~16B (MoE) | no disponible | MIT / other | GGUF (i1) | Abliterated, cuantizado por mradermacher |
| OBLITERATUS/Moonlight-16B-OBLITERATED-Full-BF16-v1 | ~16B (MoE) | no disponible | MIT / other | BF16 | Modelo base abliterated sin cuantizar |
| MoonshotAI/Moonlight-16B-A3B-Instruct | ~16B (MoE) | no disponible | MIT (segun enlace de licencia) | BF16 | Modelo original alineado, con politicas de rechazo |

No se dispone de informacion sobre otros modelos de la misma categoria (MoE ~16B abliterated) para ampliar la comparativa.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo original, por lo que el modelo puede generar contenido que el modelo base rechazaria. Esto implica riesgos de seguridad y de cumplimiento normativo si se despliega en produccion sin filtros adicionales.
- La abliteration puede degradar capacidades del modelo original (razonamiento, coherencia, instrucciones complejas); no se proporcionan benchmarks que cuantifiquen esta degradacion.
- El modelo esta entrenado y orientado al ingles (`language: en`); no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La licencia se declara como MIT en los tags, pero la model card especifica `license_name: other` con enlace a la licencia de MoonshotAI/Moonlight-16B-A3B-Instruct; es necesario revisar esa licencia antes de uso comercial.
- Las cuantizaciones de muy bajo bit (IQ1_S, IQ1_M, IQ2_XXS) tienen calidad muy reducida, segun las propias notas del autor ("for the desperate", "mostly desperate", "very low quality").
- No se dispone de informacion sobre la longitud de contexto soportada, lo que impide planificar aplicaciones que requieran ventanas largas.
- El modelo puede alucinar; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- El repositorio ocupa 197,5 GB, lo que refleja el conjunto completo de cuantizaciones; descargar solo el fichero GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Moonlight-16B-OBLITERATED-Full-BF16-v1-i1-GGUF
- Modelo base (OBLITERATUS): https://huggingface.co/OBLITERATUS/Moonlight-16B-OBLITERATED-Full-BF16-v1
- Modelo original (MoonshotAI): https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct
- Licencia del modelo original: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct/blob/main/LICENSE
- Pagina de descarga de cuantizaciones (mradermacher): https://hf.tst.eu/model#Moonlight-16B-OBLITERATED-Full-BF16-v1-i1-GGUF
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Moonlight-16B-OBLITERATED-Full-BF16-v1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
