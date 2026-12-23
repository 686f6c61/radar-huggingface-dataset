# mradermacher/Open-Skydive-Reflex-4B-v5.0-i1-GGUF

## Resumen

Open-Skydive-Reflex-4B-v5.0-i1-GGUF es la distribucion en formato GGUF del modelo Open-Skydive-Reflex-4B-v5.0, cuantizada por mradermacher a partir de los pesos originales de zachreichert2000. El modelo base es un VLM de 4.022.468.096 parametros orientado a computer-use, gui-grounding y agentes de escritorio, con arquitectura derivada de Qwen3-VL y capacidad de streaming de vision.

Esta ficha cubre especificamente la variante cuantizada con ficheros imatrix/i1, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados. El repositorio, de 48,0 GB en total (suma de todas las cuantizaciones), se publico el 20 de diciembre de 2026 bajo licencia Apache 2.0 y acumula 2814 descargas. Los ficheros GGUF individuales oscilan entre 1,2 GB (IQ1_S) y 3,4 GB (Q6_K).

Su relevancia actual reside en que ofrece un agente visual de escritorio de 4B parametros ejecutable en local con cuantizaciones de 2,4-3,0 GB, lo que lo hace viable en GPU consumer y equipos sin aceleracion dedicada para tareas de grounding de interfaz grafica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como qwen3-vl / VLM) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (variantes i1/imatrix) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizacion imatrix i1); ficheros mmproj en el repositorio estatico |

## Arquitectura y entrenamiento

Los metadatos del Hub identifican el modelo con las etiquetas qwen3-vl y streaming-vlm, lo que apunta a una arquitectura de modelo de lenguaje multimodal basada en Qwen3-VL con capacidad de procesamiento de vision en streaming. No se dispone de informacion detallada en la model card sobre el numero de capas, dimension del modelo, mecanismo de atencion ni sobre si emplea atencion lineal o decodificacion especulativa.

Tampoco se detallan en la informacion disponible los datos de entrenamiento: no consta el numero de tokens, la composicion del dataset, ni si se aplico RLHF, DPO u otra fase de alineacion. Las etiquetas indican especializacion en computer-use, gui-grounding y desktop-agent, pero no se especifica en la model card el proceso de entrenamiento o ajuste que dio lugar a esas capacidades. Los ficheros que se distribuyen en este repositorio han sido cuantizados con imatrix (tipo i1) a partir de los pesos originales, lo que mejora la fidelidad de las cuantizaciones de baja precision frente a los cuants estaticos disponibles en el repositorio -GGUF.

## Capacidades

- Comprension de imagenes y grounding de elementos de interfaz grafica (gui-grounding).
- Operacion como agente de escritorio (desktop-agent) con planes de accion multi-paso.
- Vision en modo streaming (streaming-vlm), segun la etiqueta del modelo.
- Generacion de texto conversacional.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multilingues: limitadas a ingles (idioma declarado: en).
- Capacidad de razonamiento extendido o "thinking mode": no disponible en la informacion.

## Casos de uso

- Automatizacion de escritorio: el modelo puede actuar como agente guiado por pantalla, identificando ventanas, botones y campos para ejecutar tareas repetitivas de escritorio gracias a su capacidad de gui-grounding.
- Testing de interfaces graficas: dado un flujo de prueba descrito en texto, el modelo localiza los elementos relevantes de la pantalla y propone la secuencia de clics; al ser un modelo de 4B es viable en un pipeline de CI con runner con GPU.
- Asistente de soporte remoto con vision en streaming: al recibir una captura continua de pantalla, el modelo puede sugerir el siguiente paso al usuario, aprovechando la etiqueta streaming-vlm.
- Agente RPA basado en vision para entornos sin API: cuando una aplicacion heredada no expone API, el modelo identifica los controles a partir de capturas y coordina las acciones del sistema.
- Analisis automatico de capturas para documentacion: el modelo puede describir el estado de una interfaz y generar pasos de manual a partir de capturas de pantalla.
- Ejecucion local con privacidad: con cuantizaciones Q4_K_M (2,6 GB) o IQ4_XS (2,4 GB) se despliega en un equipo de sobremesa sin enviar imagenes de pantalla a servicios en la nube, adecuado para entornos con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye tablas de evaluacion (MMLU, HumanEval, GSM8K u otras) ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): aproximadamente 1,2 GB con IQ1_S/M, 1,6 GB con IQ2_M, 2,1 GB con IQ3_M, 2,4 GB con IQ4_XS, 2,6 GB con Q4_K_M y 3,4 GB con Q6_K. A ello hay que sumar el margen para el contexto KV y el proyector de vision (mmproj del repositorio estatico).
- GPU recomendadas: una RTX 3060 12 GB o superior permite ejecutar con holgura las cuantizaciones Q4-Q6; las superficies de consumo de 8 GB admiten Q4_K_M con contexto moderado.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6-8 GB o mas para las cuantizaciones Q4, y en equipos con 4 GB para IQ2/IQ3 con contexto corto.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el repositorio esta marcado como endpoints_compatible. Para usar con el proyector de vision es necesario cargar el fichero mmproj disponible en el repositorio estatico.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Open-Skydive-Reflex-4B-v5.0-i1-GGUF (este) | 4,02B | no disponible | GGUF (i1/imatrix) | Apache 2.0 | Cuantizaciones de 1,2 a 3,4 GB; vision y GUI grounding |
| Open-Skydive-Reflex-4B-v5.0 (base) | 4,02B | no disponible | safetensors (formato base) | Apache 2.0 | Pesos originales sin cuantizar |
| Open-Skydive-Reflex-4B-v5.0-GGUF (estatico) | 4,02B | no disponible | GGUF (sin imatrix) | Apache 2.0 | Cuantizaciones estaticas y ficheros mmproj |
| Otros VLM de ~4B orientados a computer-use | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion suministrada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al tratarse de un modelo en ingles con datos de entrenamiento no detallados, es probable que presente sesgos derivados de la composicion del corpus, que no se cuantifica.
- Riesgo de alucinacion: no hay evaluacion publicada; en tareas de grounding visual y actuacion sobre interfaces el fallo de localizacion de un elemento puede derivar en acciones incorrectas en el escritorio.
- Limitaciones de idioma: solo ingles declarado, por lo que el rendimiento en castellano no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no se publica, lo que impide fijar un presupuesto de ventana para capturas multiples.
- Restricciones de licencia: Apache 2.0 sin restricciones adicionales conocidas para uso comercial, con la obligacion habitual de conservar avisos y licencia.
- Caveats para produccion: las cuantizaciones IQ1/IQ2 y Q2_K se etiquetan en la model card como de calidad muy baja o "para desesperados"; se recomienda Q4_K_M o IQ4_XS como minimo razonable. Para vision es imprescindible el fichero mmproj del repositorio estatico. El repositorio no aporta pipeline declarado ni datos de evaluacion que permitan validar el comportamiento antes del despliegue.

## Enlaces

- Hugging Face (repositorio cuantizado): https://huggingface.co/mradermacher/Open-Skydive-Reflex-4B-v5.0-i1-GGUF
- Modelo base: https://huggingface.co/zachreichert2000/Open-Skydive-Reflex-4B-v5.0
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Open-Skydive-Reflex-4B-v5.0-GGUF
- Resumen y lista de descargas: https://hf.tst.eu/model#Open-Skydive-Reflex-4B-v5.0-i1-GGUF
- Guia de uso de GGUF de referencia enlazada por el autor: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
