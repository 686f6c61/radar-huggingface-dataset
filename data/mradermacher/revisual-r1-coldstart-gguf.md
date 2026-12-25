# mradermacher/Revisual-R1-Coldstart-GGUF

## Resumen

Revisual-R1-Coldstart-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo csfufu/Revisual-R1-Coldstart, publicada por el usuario mradermacher. Se trata de una variante multimodal (etiquetada como tal en el Hub) orientada a la conversacion en ingles, derivada de un modelo de aproximadamente 7.615.616.512 parametros (unos 7,6 miles de millones). El repositorio tiene un tamano total de 70,4 GB e incluye tanto pesos de lenguaje cuantizados como los ficheros mmproj necesarios para el componente multimodal.

El modelo resuelve el problema de ejecutar localmente un modelo multimodal conversacional de tamano medio en hardware con recursos limitados, ofreciendo desde cuantizaciones Q2_K de 3,1 GB hasta pesos f16 de 15,3 GB, ademas de variantes imatrix (i1) en un repositorio hermano. La relevancia practica radica en que los ficheros GGUF son compatibles con llama.cpp y sus derivados (Ollama, LM Studio y similares), lo que permite inferencia en CPU o GPU de consumo sin necesidad de infraestructura de servidor dedicada. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

No se dispone de informacion detallada sobre la arquitectura interna ni sobre los datos de entrenamiento del modelo base en la documentacion consultada, por lo que los datos de esta ficha se limitan a los metadatos del Hub y a la estructura de ficheros publicada por el cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con componente de vision, segun etiquetas del Hub) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 mil millones) |
| Parametros activos | no aplica / no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Los metadatos del Hub indican que el modelo base es csfufu/Revisual-R1-Coldstart y que el modelo resultante es multimodal y conversacional. El cuantizador emplea el flujo de conversion a GGUF mediante llama.cpp (etiquetas `convert_type: hf` y `quantize_version: 2`), generando pesos de lenguaje en varios niveles de cuantizacion y dos ficheros `mmproj` (Q8_0 de 1,0 GB y f16 de 1,5 GB) que contienen el proyector multimodal necesario para procesar imagenes junto al modelo de lenguaje.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas (por ejemplo, decodificacion especulativa o atencion lineal). Tampoco se detalla la arquitectura subyacente (tipo transformer, hibrida, etc.) mas alla de la referencia a `transformers` como libreria. Existe un repositorio complementario con cuantizaciones ponderadas por imatrix (`Revisual-R1-Coldstart-i1-GGUF`) que, segun el autor, suele ofrecer mejor calidad para tamano similar que las cuantizaciones estaticas incluidas en este repositorio.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno (pipeline conversacional declarado en tags).
- Procesamiento multimodal mediante los ficheros `mmproj`, lo que permite manejar imagenes y texto en la misma conversacion.
- Cuantizaciones ligeras disponibles (Q2_K de 3,1 GB) que facilitan la ejecucion en equipos modestos.
- Repositorio con variantes de alta precision (Q8_0 de 8,2 GB y f16 de 15,3 GB) para entornos con mas recursos.
- Compatilidad con endpoints (`endpoints_compatible` en metadatos del Hub).
- No se dispone de informacion confirmada sobre tool calling, function calling, capacidades de agente, modo de razonamiento explicito u otras habilidades especificas.

## Casos de uso

- Descripcion y analisis de imagenes en local: el fichero `mmproj` permite alimentar imagenes a un modelo multimodal ejecutado con llama.cpp u Ollama, util para clasificacion rudimentaria o generacion de descripciones en entornos sin GPU dedicada.
- Prototipado de asistentes conversacionales ligeros: gracias a las cuantizaciones Q4_K_S y Q4_K_M (4,6-4,8 GB) se puede desplegar un asistente textual en una estacion de trabajo con GPU de consumo, reduciendo costes frente a APIs externas.
- Investigacion en tecnicas de cuantizacion: el repositorio expone 12 niveles de cuantizacion distintos sobre el mismo modelo, lo que permite comparar perdida de calidad frente a tamano y velocidad en experimentos reproducibles.
- Integracion en herramientas de escritorio tipo LM Studio o interfaces basadas en llama.cpp: el formato GGUF y los diferentes tamanos permiten elegir el compromiso entre VRAM y calidad segun la maquina del usuario final.
- Evaluacion de modelos旋即 cuantizados en idioma ingles: util en entornos educativos o de pruebas internas para validar modelos antes de pasar a produccion.
- Uso en entornos aislados o sin red: al ser pesos descargables y ejecutables en local con llama.cpp, permite procesar datos que no deben salir de la organizacion, siempre que se acepte la licencia Apache 2.0 y las limitaciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos de lenguaje, sin contar el mmproj): Q2_K ~3,1 GB; Q3_K_S ~3,6 GB; Q3_K_M ~3,9 GB; Q3_K_L ~4,2 GB; IQ4_XS ~4,4 GB; Q4_K_S ~4,6 GB; Q4_K_M ~4,8 GB; Q5_K_S ~5,4 GB; Q5_K_M ~5,5 GB; Q6_K ~6,4 GB; Q8_0 ~8,2 GB; f16 ~15,3 GB. Hay que anadir el `mmproj` Q8_0 (1,0 GB) o f16 (1,5 GB) si se usa la parte multimodal y un margen para el contexto KV.
- GPU recomendadas: para f16 se necesita al menos una GPU con ~16-18 GB (RTX 4080/4090, A10G, L40S, A100 40 GB); para Q8_0 una GPU con hardware de ~10 GB (RTX 3080 12 GB, RTX 4070 Ti, A100 16 GB); para Q4_K_M basta con una GPU de 6-8 GB (RTX 3060, RTX 4060 Ti, RTX 4070).
- Cabe en GPU de consumo: si. Las cuantizaciones Q4_K_S/Q4_K_M (~4,6-4,8 GB) son viables en tarjetas de 8 GB; las Q2_K y Q3 encajan incluso en tarjetas de 4-6 GB. Con contexto muy largo o uso multimodal conviene reservar 2-4 GB adicionales.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, servidores compatibles con GGUF. vLLM y TGI son compatibles con los pesos originales en safetensors del modelo base, pero no necesariamente con los ficheros GGUF de este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de informacion detallada sobre modelos comparables de la misma categoria en la informacion proporcionada. A modo de referencia estructural (solo por tamano de pesos y formato, no por rendimiento):

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Revisual-R1-Coldstart-GGUF | ~7,6 mil millones | no disponible | Apache 2.0 | GGUF | Multimodal, ingles |
| Modelos GGUF genericos de ~7B (p. ej. Llama-2-7B derivados) | ~7 mil millones | depende del modelo base | variable | GGUF | Referencia estructural; no se comparan rendimientos |
| Modelos multimodales GGUF publicados por el mismo autor | no disponible | no disponible | varian | GGUF | Incluye ficheros mmproj similares |

## Limitaciones y advertencias

- Solo ingles declarado: no hay evidencia de soporte multilingue; no se debe asumir traduccion o generacion en castellano.
- No se dispone de informacion sobre la ventana de contexto ni sobre el rendimiento en tareas concretas; el uso en produccion deberia acompanarse de evaluacion propia.
- Riesgo de alucinacion inherente a modelos de lenguaje de este tamano: conviene aplicar verificacion en aplicaciones criticas.
- Sesgos desconocidos: no se documentan datos de entrenamiento ni procesos de alineacion, por lo que no se pueden anticipar sesgos concretos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base csfufu/Revisual-R1-Coldstart y las condiciones de los datos de entrenamiento si se redistribuye.
- Los ficheros gguf estaticos pueden ofrecer menor calidad que las variantes imatrix (i1) publicadas en el repositorio hermano; para tareas sensibles, priorizar i1 o Q5/Q6/Q8.
- No es un modelo MoE ni se declara soporte de agentes o tool calling: no asumir estas capacidades sin validacion.
- El pipeline declarado en el Hub no esta especificado, lo que limita saber si el repositorio es directamente compatible con la libreria `transformers` sin llama.cpp.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Revisual-R1-Coldstart-GGUF
- Modelo base: https://huggingface.co/csfufu/Revisual-R1-Coldstart
- Repositorio de cuantizaciones imatrix: https://huggingface.co/mradermacher/Revisual-R1-Coldstart-i1-GGUF
- Pagina auxiliar del autor para este modelo: https://hf.tst.eu/model#Revisual-R1-Coldstart-GGUF
- Instrucciones generales de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Repositorio de peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
