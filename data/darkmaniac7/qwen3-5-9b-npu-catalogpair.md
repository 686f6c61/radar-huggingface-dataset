# darkmaniac7/Qwen3.5-9B-NPU-catalogpair

## Resumen

Qwen3.5-9B-NPU-catalogpair es un paquete de ejecución (NPU pack) para el modelo Qwen3.5 9B, desarrollado por el equipo Qwen y empaquetado por el usuario darkmaniac7 para TokForge. No se trata de un modelo nuevo ni de un ajuste fino: es una compilación de las capas del modelo en formato QNN context binary para la NPU Hexagon V81 de los SoC Qualcomm Snapdragon 8 Elite Gen 5 (SM8850). Su función es acelerar la lectura de prompts largos en dispositivos móviles, delegando la fase de prefill a la NPU mientras la generación de respuestas sigue ejecutándose en la CPU con el modelo MNN emparejado.

El paquete se distribuye como un conjunto de 49 binarios de contexto QNN (`graph0.bin` a `graph48.bin`), junto con un grafo MNN reducido (`llm.mnn`), ficheros de configuración y un manifiesto con hashes SHA-256. Ocupa 3,97 GB en 54 ficheros y requiere aproximadamente 6,6 GB adicionales de memoria durante la carga, lo que en la práctica limita su uso a teléfonos con 24 GB de RAM. Está compilado con QAIRT 2.51.40.260930 y necesita la app TokForge 1.3.9.6 o superior, que incluye las librerías de runtime de Qualcomm.

La relevancia de este paquete es acotada pero concreta: demuestra la viabilidad de ejecutar un modelo de 9B parámetros cuantizado a int4 en la NPU de un teléfono de gama alta, con un enfoque híbrido NPU/CPU que aprovecha la NPU solo para la fase de prefill. No aporta pesos nuevos ni mejoras de calidad respecto al modelo base; su interés es exclusivamente de despliegue en hardware móvil específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), compilada como grafos QNN para Hexagon NPU V81; grafo MNN auxiliar en CPU |
| Parametros totales | 9B (modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 en bloques de 64 en las 32 capas; escalas y offsets redondeados a fp16; embeddings en bf16 |
| Idiomas soportados | multilingue (segun tag de la model card; lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binaries (`.bin`), grafo MNN (`llm.mnn`, `llm.mnn.weight`), `embeddings_bf16.bin`, `tokenizer.txt` |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: reutiliza los pesos del modelo Qwen3.5-9B a través de la conversión MNN publicada por taobao-mnn (`taobao-mnn/Qwen3.5-9B-MNN`). La transformación aplicada consiste en compilar las capas del transformer en 49 context binaries QNN ejecutables en la NPU Hexagon V81, manteniendo los mismos códigos int4 en bloques de 64 en las 32 capas del modelo; únicamente se redondean las escalas y offsets a los valores fp16 que maneja la NPU. El grafo MNN (`llm.mnn`) actúa como orquestador y controla la ejecución sobre los binarios QNN.

La innovación técnica del paquete es el reparto de cómputo entre unidades: la NPU procesa la fase de prefill (lectura de prompts largos) y la CPU genera los tokens de respuesta con el modelo MNN emparejado. TokForge verifica cada fichero por SHA-256 y compara el rendimiento NPU frente a CPU en el propio dispositivo antes de activar la NPU; si la comprobación no pasa, se recurre a la CPU. El paquete está vinculado a un commit concreto del repositorio MNN emparejado (`c674515e3aa3`), cuyos ficheros de modelo son idénticos byte a byte a los de taobao-mnn.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen3.5-9B.
- Aceleración de prefill en NPU para prompts largos, con generación de respuestas en CPU.
- Soporte multilingüe según la etiqueta de la model card (lista de idiomas no detallada).
- Ejecución totalmente en dispositivo (on-device), sin dependencia de servicios en la nube.
- Verificación de integridad por SHA-256 y comprobación de rendimiento en el dispositivo antes de habilitar la NPU.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido para este paquete.

## Casos de uso

- Asistentes conversacionales en dispositivo: el paquete permite mantener conversaciones multi-turno en el propio teléfono, con la NPU absorbiendo el coste de procesar historiales largos y la CPU generando las respuestas.
- Procesamiento de documentos largos en movilidad: resúmenes o extracción de información de textos extensos se benefician del prefill en NPU, que reduce la latencia inicial en prompts de muchos tokens.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en el dispositivo, es adecuado para escenarios donde los datos no pueden salir del teléfono (notas personales, correo, documentos internos).
- Demostraciones y pruebas de concepto de inferencia NPU: útil para equipos que evalúan el rendimiento de la Hexagon V81 con modelos de 9B cuantizados a int4.
- Asistentes offline: funciona sin conectividad, lo que lo hace apto para entornos sin red o con conectividad intermitente.
- Integración en la app TokForge: el caso de uso directo es la app TokForge en Android (Google Play) e iOS (TestFlight), que descarga el paquete desde el catálogo y lo activa mediante la opción "Faster long prompts (NPU)".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una prueba de carga en un RedMagic 11 Pro (Snapdragon 8 Elite Gen 5, 24 GB): los 49 grafos se cargaron en la NPU y la parte NPU ocupó hasta 6,62 GB de memoria. No se aportan métricas de latencia, throughput ni calidad.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 6,6 GB para la parte NPU, además del modelo MNN emparejado; en la práctica requiere un teléfono con 24 GB de RAM.
- SoC: exclusivamente Snapdragon 8 Elite Gen 5 (SM8850, Hexagon V81). No es compatible con otras variantes de Snapdragon ni con GPUs de escritorio.
- App: TokForge 1.3.9.6 o superior, que incluye el runtime Qualcomm QAIRT 2.51.40.260930; versiones anteriores no pueden usar el paquete.
- Despliegue: únicamente a través de la app TokForge, que descarga el paquete desde `darkmaniac7/TokForge-NPU-packs`, verifica hashes y comprueba el rendimiento NPU frente a CPU en el dispositivo.
- No aplica a vLLM, llama.cpp, Ollama ni TGI: el formato QNN context binary está atado al runtime Qualcomm y al hardware Hexagon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-NPU-catalogpair | 9B | no disponible | QNN + MNN (int4) | Apache-2.0 | Hugging Face; requiere TokForge y Snapdragon 8 Elite Gen 5 |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | safetensors (presumiblemente) | Apache-2.0 | Hugging Face; ejecutable en GPU/CPU con runtimes estándar |
| taobao-mnn/Qwen3.5-9B-MNN | 9B | no disponible | MNN (int4) | Apache-2.0 | Hugging Face; ejecutable en CPU móvil mediante MNN |
| darkmaniac7/Qwen3.5-9B-MNN | 9B | no disponible | MNN (int4) | Apache-2.0 | Hugging Face; pareja exacta del paquete NPU |

La comparativa se limita a variantes del mismo modelo base, ya que la información disponible no incluye datos de rendimiento que permitan contrastar con otras familias. La diferencia entre ellas es exclusivamente el formato de ejecución y el hardware objetivo.

## Limitaciones y advertencias

- Compatibilidad de hardware extremadamente restringida: solo Snapdragon 8 Elite Gen 5 (SM8850, Hexagon V81); no funciona en otros SoC ni en GPU de escritorio.
- Requiere un teléfono con 24 GB de RAM en la práctica; en dispositivos con menos memoria TokForge desactiva la NPU y usa la CPU.
- Dependencia de una versión concreta de la app TokForge (1.3.9.6 o superior) y del runtime Qualcomm QAIRT 2.51.40.260930.
- El paquete solo funciona emparejado con un commit concreto del repositorio MNN (`c674515e3aa3`); un cambio en los ficheros del modelo rompe la correspondencia por hashes.
- No es un modelo autónomo: sin el modelo MNN emparejado no puede generar respuestas, ya que la NPU solo cubre el prefill.
- No se documentan sesgos, tasas de alucinación ni evaluación de calidad; estos dependen del modelo base Qwen3.5-9B y no han sido caracterizados en esta ficha.
- La lista concreta de idiomas soportados no está disponible; solo se indica "multilingüe".
- La licencia Apache-2.0 permite uso comercial, pero el uso práctico está limitado por el hardware y la app requeridos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria adicional más allá de la prueba del autor.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/darkmaniac7/Qwen3.5-9B-NPU-catalogpair
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Conversión MNN de referencia: https://huggingface.co/taobao-mnn/Qwen3.5-9B-MNN
- Modelo MNN emparejado: https://huggingface.co/darkmaniac7/Qwen3.5-9B-MNN/tree/c674515e3aa300f157797dc04a77a8828247a86d
- Catálogo de paquetes NPU: https://huggingface.co/darkmaniac7/TokForge-NPU-packs
- Colección TokForge NPU Packs: https://huggingface.co/collections/darkmaniac7/tokforge-npu-packs-6ace2a2701fa913ff8ff1515
- Web de TokForge: https://tokforge.ai
- Discord de TokForge: https://discord.gg/Acv3CBtfVm
- Google Play (TokForge): https://play.google.com/store/apps/details?id=dev.tokforge
- iOS TestFlight (TokForge): https://testflight.apple.com/join/jnufjzRr
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
