# istitov/Qwen3.6-35B-A3B-llmfan46-Heretic-NPU2

## Resumen

Qwen3.6-35B-A3B-llmfan46-Heretic-NPU2 es una conversion no oficial del modelo Qwen3.6-35B-A3B (un MoE de 35.000 millones de parametros con unos 3.000 millones activos) realizada por el usuario istitov para el runtime FastFlowLM, orientado a las NPU AMD XDNA 2 de los procesadores Ryzen AI 300 y posteriores. Se trata de una re-cuantizacion al formato propietario Q4NX del modelo base llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved, que a su vez es una edicion "abliterated" del Qwen3.6 oficial que reduce los rechazos del modelo.

El repositorio ocupa 22,1 GB, declara licencia Apache 2.0 y pipeline image-text-to-text, por lo que acepta entradas de texto e imagen. No es un GGUF y no carga en Transformers, llama.cpp ni Ollama: solo funciona a traves de FastFlowLM sobre NPU AMD. Su relevancia radica en que permite ejecutar localmente un MoE de 35B en un portatil Ryzen AI sin GPU dedicada ni servicios en la nube, con un contexto probado de 32.768 tokens y 14-18 tokens/s de decodificacion en un Ryzen AI 9 HX 370.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, familia qwen3_5_moe / qwen3.6-moe |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) |
| Longitud de contexto | 32.768 tokens probados (valor por defecto del registro) |
| Tipos de cuantizacion | Q4NX (formato propietario de FastFlowLM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (FastFlowLM); no compatible con GGUF ni safetensors estandar |
| Tamano del repositorio | 22,1 GB |
| Runtime | FastFlowLM 1.0.7 probado; 1.0.12 con prompt corto; 1.0.15 recomendado |
| Hardware objetivo | NPU AMD XDNA 2 (Ryzen AI 300 y posteriores) |
| Pipeline | image-text-to-text (texto e imagen) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-35B-A3B, un transformer de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La conversion parte de la variante "Heretic" de llmfan46, que modifica los pesos para suprimir rechazos sin reentrenar el modelo; segun las cifras del autor original, las negativas bajan de 83/100 en el Qwen3.6 de serie a 10/100, con una divergencia KL de 0,0015 y un MMLU de 83,4% frente al 83,7% del modelo oficial. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La conversion de istitov no entrena nada: solo re-cuantiza y reempaqueta los pesos al formato Q4NX de FastFlowLM y los asocia a los kernels de stock de la familia Qwen3.6-35B-A3B-NPU2. Se elimino la cabeza MTP (multi-token prediction) del modelo fuente porque el motor Qwen3.6 de FastFlowLM no la utiliza. La plantilla de chat es la propia de FastFlowLM para Qwen3.6, copiada sin cambios, y el registro la marca como modelo de razonamiento con modo "thinking" desactivable (etiquetas think).

## Capacidades

- Generacion de texto conversacional en modo chat con plantilla Qwen3.6.
- Modo de razonamiento (thinking) activable y desactivable segun la configuracion de FastFlowLM.
- Entrada de imagen y texto (pipeline image-text-to-text).
- Capacidades de codigo, matematicas y razonamiento heredadas de Qwen3.6-35B-A3B, segun la model card del autor original.
- Comportamiento "uncensored": los rechazos se reducen de forma significativa respecto al modelo de serie.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en portatil Ryzen AI: ejecutar un MoE de 35B en la NPU del propio equipo sin GPU dedicada ni conexion a la nube, con 32.768 tokens de contexto y 14-18 tokens/s en un Ryzen AI 9 HX 370.
- Analisis de imagenes en local: gracias al pipeline image-text-to-text, el modelo puede describir o razonar sobre imagenes capturadas en el dispositivo sin enviar datos a terceros.
- Trabajo creativo y de ficcion sin filtros: el ajuste Heretic reduce los rechazos en peticiones legtimas que se parecen a solicitudes sensibles, util en escritura de ficcion o guiones.
- Revision de seguridad y analisis de codigo malicioso: el modelo puede discutir contenido que otros modelos rechazan, util para analistas que necesitan explicaciones tecnicas sobre exploits o malware en entornos controlados.
- Prototipado de aplicaciones con razonamiento: el modo thinking desactivable permite alternar entre respuestas rapidas y cadenas de razonamiento mas largas segun la tarea.
- Despliegue como servicio HTTP interno: mediante `flm serve` el modelo queda expuesto como endpoint local (`qwen3.6-35b-a3b-llmfan46-heretic-npu2:local`) para integrarlo en herramientas internas de desarrollo.

## Benchmarks y rendimiento

| Metrica | Valor | Fuente |
|---|---|---|
| MMLU | 83,4% (modelo fuente Heretic) frente a 83,7% del Qwen3.6 de serie | llmfan46, medido antes de la conversion |
| Rechazos | 10/100 frente a 83/100 del Qwen3.6 de serie | llmfan46, medido antes de la conversion |
| Divergencia KL | 0,0015 | llmfan46 |
| Velocidad de decodificacion | 14-18 tokens/s en Ryzen AI 9 HX 370 | istitov, en NPU AMD XDNA 2 |
| Contexto probado | 32.768 tokens | istitov |

No se han publicado resultados de benchmarks del modelo convertido a Q4NX en la informacion disponible; las cifras de MMLU y rechazos corresponden al modelo fuente antes de la cuantizacion.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria: Ryzen AI 300 o posteriores. El modelo no se ejecuta en GPU ni en CPU.
- Tamano en disco: 22,1 GB de descarga.
- Memoria: no se especifica el consumo de RAM o de memoria compartida en la informacion disponible.
- Runtime: FastFlowLM 1.0.7 probado; 1.0.15 o posterior recomendado para usar `--model-dir`; OpenFlowLM funciona con `OFLM_QWEN36_ENGINE=closed`.
- Sistema operativo: Linux; Windows no fue probado.
- Rendimiento observado: 14-18 tokens/s de decodificacion en un Ryzen AI 9 HX 370.
- Opciones de despliegue: `flm run` y `flm serve` con `--family qwen3.6-moe --xclbin-folder Qwen3.6-35B-A3B-NPU2`, o instalacion registrada mediante la herramienta comunitaria `flm-add` (version 0.2.0) para versiones antiguas de FastFlowLM.
- No compatible con vLLM, llama.cpp, Ollama ni Transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-llmfan46-Heretic-NPU2 | 35B MoE (3B activos) | 32.768 tokens probados | Q4NX / FastFlowLM en NPU AMD | Apache 2.0 | Conversion no oficial, sin cabeza MTP |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved | 35B MoE (3B activos) | No disponible | Modelo fuente sin cuantizar | Apache 2.0 | Conserva la cabeza MTP; no optimizado para NPU |
| Qwen/Qwen3.6-35B-A3B | 35B MoE (3B activos) | No disponible | Pesos originales de Qwen | Apache 2.0 | Modelo oficial con filtros de seguridad completos; rechazos 83/100 |

No se dispone de datos comparativos de rendimiento entre estas variantes en NPU en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido sin filtrar: el modelo fuente fue modificado para rechazar menos y puede generar material danino, ofensivo o falso. El despliegue requiere una capa de moderacion propia.
- Los rechazos se reducen, no se eliminan; las cifras de rechazo son del autor original y la cuantizacion puede alterarlas en cualquier direccion.
- Efectos de la edicion Heretic sobre capacidades generales desconocidos segun la model card.
- Conversion no oficial: no esta respaldada por Qwen, llmfan46, AMD ni el proyecto FastFlowLM.
- Compatibilidad restringida: solo funciona en NPU AMD XDNA 2 con FastFlowLM; no carga en Transformers, llama.cpp ni Ollama.
- FastFlowLM no puede verificar que los archivos coincidan con los kernels de stock referenciados; la ruta `--model-dir` se probo con otra conversion de la misma familia, no con estos archivos.
- Solo Linux; Windows no probado.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- La cabeza MTP fue eliminada, por lo que no se dispone de decodificacion especulativa nativa del modelo fuente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/istitov/Qwen3.6-35B-A3B-llmfan46-Heretic-NPU2
- Modelo base (Heretic, MTP preservado): https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- FastFlowLM: https://github.com/ROCm/FastFlowLM
- Herramienta flm-add: https://pypi.org/project/flm-add/
- Coleccion de conversiones NPU2 Heretic: https://huggingface.co/collections/istitov/fastflowlm-npu2-heretic-conversions-6af22b7bf264c137a0b92875
