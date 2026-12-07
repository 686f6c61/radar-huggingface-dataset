# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-OpenVINO

## Resumen

K2-Horizon-4x0.9B-MoE-heretic-OpenVINO es la version en formato OpenVINO IR del modelo K2-Horizon-4x0.9B-MoE-heretic, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con cuatro expertos y aproximadamente 0,9 mil millones de parametros por experto. El autor, Lucasgitguy-co, ha exportado y comprimido el modelo mediante optimum-intel y NNCF (con la herramienta lvw-calibrate) para que pueda ejecutarse en CPUs, GPUs y NPUs de Intel, asi como en CPUs de Apple silicon.

El interes de esta publicacion no reside en el modelo base sino en el proceso de cuantizacion y portabilidad: se ofrecen dos variantes, int8 (2934 MiB) e int4 (1619 MiB, con cuantizacion AWQ y estimacion de escala calibrada sobre wikitext2). El autor documenta que, dado que optimum-intel no reconoce la arquitectura `k2_horizon`, la exportacion se realizo clonando los pesos bajo nombres de tensores de Mixtral, ya que el router top-k softmax sobre expertos SwiGLU es funcionalmente equivalente. La diferencia maxima de logits frente al codigo original es de 0,00003, lo que respalda la fidelidad numerica de la conversion.

La relevancia actual es la de un artefacto de despliegue en entornos Intel: permite servir un MoE pequeno en hardware sin GPU dedicada, algo poco comun en el ecosistema. No obstante, la informacion publica sobre el modelo base (idiomas, contexto, datos de entrenamiento, benchmarks) es muy limitada, por lo que esta ficha debe leerse como una evaluacion del artefacto OpenVINO mas que del modelo en si.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con router top-k softmax sobre expertos SwiGLU; exportada bajo nombres de tensores de Mixtral |
| Parametros totales | 4 expertos x ~0,9B (aproximadamente 3,6B totales; no confirmado de forma explicita) |
| Parametros activos | no disponible (el numero de expertos activos por token no se especifica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos int8) e int4 (pesos int4, NNCF AWQ + estimacion de escala con calibracion wikitext2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (carpetas `int8/` e `int4/`); el modelo base en formato original no se detalla |
| Tamano del repositorio | 4,8 GB |
| Libreria | openvino (optimum-intel, NNCF) |
| Modelo base | Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con cuatro expertos de aproximadamente 0,9 mil millones de parametros cada uno. El router es un top-k softmax sobre expertos con activacion SwiGLU, el mismo esquema que utiliza Mixtral, lo que permitio al autor reetiquetar los tensores y exportar con optimum-intel sin modificar el grafo funcional. La verificacion reportada (diferencia maxima de logits de 0,00003 frente al codigo original) sugiere que la conversion es numericamente fiel.

Respecto al entrenamiento del modelo base, la model card del artefacto OpenVINO remite a una carpeta `training/` del repositorio original que explica como se entreno y como ajustarlo finamente, pero no se incluyen en la informacion disponible datos sobre numero de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones de decodificacion. El sufijo "heretic" en el nombre sugiere un ajuste orientado a reducir rechazos o censura en las respuestas, pero esto no se confirma en la documentacion proporcionada. La cuantizacion int4 se realizo con AWQ y estimacion de escala calibrada sobre wikitext2, con conjuntos de calibracion y validacion incluidos en la carpeta `calibration/`.

## Capacidades

- Generacion de texto autoregresiva en el marco de un modelo de lenguaje causal.
- Razonamiento y respuesta a instrucciones: no confirmado explicitamente en la model card; el sufijo "heretic" apunta a un ajuste de comportamiento conversacional, sin detalle publicado.
- Generacion de codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion en CPU, GPU y NPU de Intel, y en CPU de Apple silicon, gracias al formato OpenVINO IR.

## Casos de uso

- Despliegue en equipos sin GPU dedicada: la variante int4 (1619 MiB) permite ejecutar el modelo en CPUs Intel modernas con OpenVINO Runtime, util para prototipos y demos locales en portatiles.
- Inferencia en NPU de Intel: al estar exportado con optimum-intel y NNCF, el modelo puede aprovechar la NPU integrada en procesadores Intel Core Ultra para tareas de baja latencia y bajo consumo.
- Servicio de chat ligero en el edge: con 1,6-2,9 GB de pesos, cabe en dispositivos con memoria limitada y permite asistentes conversacionales offline sin depender de la nube.
- Evaluacion de tecnicas de cuantizacion: la carpeta `calibration/` con conjuntos de calibracion y validacion convierte este repositorio en un banco de pruebas para comparar int8 frente a int4 AWQ en un MoE pequeno.
- Integracion en pipelines de Python con optimum-intel: la API `OVModelForCausalLM` permite sustituir el modelo original por la version OpenVINO con cambios minimos de codigo, util para experimentar con portabilidad.
- Fine-tuning y experimentacion sobre el modelo base: la carpeta `training/` del repositorio original documenta como ajustar el modelo, lo que facilita adaptaciones a dominios concretos antes de reexportar a OpenVINO.
- Investigacion sobre alineacion y comportamiento: el sufijo "heretic" sugiere un modelo con rechazos reducidos, interesante para estudiar el efecto de tecnicas de ablacion de alineacion, aunque sin documentacion publica que lo confirme.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es la diferencia maxima de logits de 0,00003 entre la exportacion OpenVINO y el codigo original del modelo base, que mide fidelidad de conversion, no calidad del modelo.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,6 GB para la variante int4 y 2,9 GB para la variante int8, segun los tamanos de carpeta reportados (1619 MiB y 2934 MiB).
- GPU recomendadas: no se especifican modelos concretos; el artefacto esta pensado para iGPU y NPU de Intel, asi como CPU. Para GPU dedicadas seria necesario verificar compatibilidad con OpenVINO GPU plugin.
- Cabe en GPU de consumo: si, en terminos de memoria; cualquier GPU con 4 GB o mas podria alojar la variante int4, aunque el soporte real depende del plugin de OpenVINO para esa GPU.
- Opciones de despliegue: OpenVINO Runtime mediante `optimum.intel.OVModelForCausalLM`; tambien es posible exportar a otros formatos, pero no se documenta en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-heretic-OpenVINO | 4 expertos x ~0,9B | no disponible | Apache 2.0 | OpenVINO IR (int8/int4) | Artefacto de despliegue Intel; autor individual; sin benchmarks |
| K2-Horizon-4x0.9B-MoE-heretic (base) | 4 expertos x ~0,9B | no disponible | Apache 2.0 | no disponible | Modelo original del que deriva esta exportacion |
| Mixtral 8x7B | 8 expertos x ~7B | 32k (segun documentacion publica de Mixtral) | Apache 2.0 | safetensors, GGUF | Referencia arquitectonica del router top-k softmax; mucho mayor |
| Qwen1.5-MoE-A2.7B | 60 expertos, 2,7B activos | 32k (segun documentacion publica) | Apache 2.0 | safetensors, GGUF | Alternativa MoE pequena con benchmarks publicos |

La comparacion con Mixtral y Qwen1.5-MoE es solo orientativa a nivel de arquitectura y categoria: no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia casi total de documentacion sobre el modelo base: no se declaran idiomas, contexto, datos de entrenamiento ni benchmarks, lo que impide evaluar su calidad de forma rigurosa.
- El sufijo "heretic" sugiere un ajuste para reducir rechazos de contenido; esto puede implicar menor seguridad y mayor probabilidad de respuestas inapropiadas o daninas en produccion. No hay documentacion que lo confirme ni que lo descarte.
- Riesgo de alucinacion: inherente a modelos de lenguaje de este tamano, agravado por la falta de evaluaciones publicadas.
- La exportacion se realizo reetiquetando tensores como Mixtral; aunque la diferencia de logits reportada es minima (0,00003), no se documentan pruebas exhaustivas de comportamiento tras la conversion.
- La cuantizacion int4 con AWQ puede degradar la calidad respecto a int8; el autor incluye conjuntos de validacion, pero no publica resultados comparativos de perplejidad o exactitud.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio tiene 0 descargas y 1 like, lo que indica nula validacion por parte de la comunidad.
- Compatibilidad limitada al ecosistema OpenVINO; no se ofrecen pesos GGUF ni safetensors en este repositorio.
- No se especifica el numero de expertos activos por token, dato critico para estimar coste computacional real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- optimum-intel (documentacion): https://github.com/huggingface/optimum-intel
- NNCF (Neural Network Compression Framework): https://github.com/openvinotoolkit/nncf
- OpenVINO Runtime: https://github.com/openvinotoolkit/openvino
