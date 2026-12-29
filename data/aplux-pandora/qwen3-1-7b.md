# APLUX-Pandora/Qwen3-1.7B

## Resumen

APLUX-Pandora/Qwen3-1.7B es una adaptación del modelo Qwen/Qwen3-1.7B de Alibaba preparada por APLUX-Pandora para ejecutar inferencia en la NPU integrada de plataformas Qualcomm (QCS8550, QCS9075, QCS8625 y QCS8275). El repositorio no distribuye pesos en safetensors ni GGUF: empaqueta el modelo en el formato propietario AIDEM, con paquetes cifrados `.pnpu` para el backend PNPU y carpetas específicas por SoC para el backend QNN, que se cargan mediante el SDK del repositorio de demostración.

El objetivo es ofrecer un asistente de generación de texto completamente local sobre hardware embebido, con streaming, modo de razonamiento (etiquetas think), caché KV multi-turno, tool calling, salida estructurada y una API HTTP compatible con OpenAI. Con ~1,7B parámetros y cuantizaciones Q4_0 (~0,99 GiB) y Q4_K_M (~1,03 GiB), está pensado para dispositivos con memoria limitada donde no cabe un modelo mayor.

Es relevante porque demuestra que un modelo de la familia Qwen3 puede desplegarse en NPU de Qualcomm sin instalación separada de QNN, aunque con licencia adicional de APLUX para sus contribuciones y con el modelo base bajo Apache-2.0. El repo ocupa 10,4 GB en total porque incluye todos los targets y variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-1.7B); formato de distribución AIDEM para NPU |
| Parametros totales | 1.700 millones (1.7B) según el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (~0,99 GiB), Q4_K_M (~1,03 GiB) en PNPU; targets QNN por SoC |
| Idiomas soportados | no disponibles |
| Licencia | `other` con nombre `aplux-pandora-model-adaptations` (acuerdo Pandora SDK); archivos originales de Qwen bajo Apache-2.0 |
| Formato de pesos | AIDEM (`.pnpu` cifrado para PNPU; carpetas `qcs8550_qnn248`, `qcs9075_qnn248`, `qcs8625_qnn248`, `qcs8275_qnn248` para QNN) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, una arquitectura transformer decoder-only de 1,7B parámetros desarrollada por Alibaba. Esta ficha no aporta detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, porque la model card del repositorio describe la integración con NPU, no el entrenamiento del modelo base. Los datos de entrenamiento del base Qwen3-1.7B no se reproducen aquí por no estar en la información proporcionada.

La innovación técnica destacable de esta adaptación es la ejecución en la NPU de Qualcomm vía dos backends: PNPU (paquetes `.pnpu` cifrados, un único paquete válido para los cuatro SoC) y QNN (carpetas específicas por SoC `qcs8550_qnn248`, `qcs9075_qnn248`, `qcs8625_qnn248`, `qcs8275_qnn248`, con QNN 2.48 según el nombre de las carpetas). El SDK requiere Aidlux LMS activo (`sudo lms check` debe devolver true) y no necesita instalación separada de QNN. Se expone una API HTTP compatible con OpenAI y soporte de streaming, modo de razonamiento (etiquetas think), caché KV multi-turno, concurrencia de instancia única, tool calling y salida estructurada.

## Capacidades

- Generación de texto autoregresiva con decodificación en streaming.
- Modo de razonamiento activable mediante etiquetas think.
- Tool calling y function calling.
- Salida estructurada (structured output).
- Caché KV multi-turno para conversaciones largas dentro de la ventana del modelo base.
- Concurrencia de instancia única (single-instance concurrency): una sesión activa a la vez.
- API HTTP compatible con OpenAI para integrar con clientes estándar.
- Capacidades multilingües: no disponibles (el repo no declara lista de idiomas).
- Sin soporte de visión ni audio según la información disponible.

## Casos de uso

- Asistente local en hardware embebido: ejecutar Qwen3-1.7B en la NPU de un QCS8550 o QCS9075 sin conexión a internet, usando los paquetes QNPU/QNN para mantener los datos en dispositivo; su ~1 GiB por variante encaja en memorias de SoC de borde.
- Automatización de atención al cliente en dispositivos: el modelo se expone vía API HTTP compatible con OpenAI y mantiene conversaciones multi-turno gracias a la caché KV; útil en terminales de borde con privacidad.
- Extracción de campos estructurados en pipelines de formularios: usar structured output para convertir texto libre en JSON validable en un servicio local.
- Agentes de borde con tool calling: conectar el modelo a APIs locales (sistemas de ficheros, bases de datos SQLite) mediante function calling en un dispositivo IoT o robot embebido.
- Pruebas de razonamiento con modo de pensamiento: habilitar etiquetas think para tareas de matemáticas o lógica en entornos sin acceso a la nube.
- Evaluación de despliegue en borde para I+D: comparar latencia y consumo entre los backends PNPU y QNN en los cuatro SoC soportados antes de decidir producción.
- Demostraciones con interfaz web: el repo incluye una web demo para probar streaming y razonamiento sobre el dispositivo.
- Prototipado de copilotos de texto offline: integrar el SDK de Python (`pandora_qwen3_1_7b`) en una aplicación de escritorio o industrial para asistencia de documentación local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU Qualcomm integrada: SoC soportados QCS8550, QCS9075, QCS8625 y QCS8275 (plataformas Aidlux LMS).
- Memoria de modelo: ~0,99 GiB (Q4_0) y ~1,03 GiB (Q4_K_M) para los paquetes PNPU; los targets QNN por SoC no indican tamaño en la información proporcionada.
- No está planteado para GPU de escritorio ni para consumer GPU: la información disponible solo describe ejecución en NPU de Qualcomm.
- Sistema previo requerido: Aidlux LMS con `sudo lms check` devolviendo true; no requiere instalación separada de QNN.
- Opciones de despliegue: SDK del repositorio de demostración `APLUX-Pandora/qwen3-1.7b-demo`, con API Python `pandora_qwen3_1_7b` y API HTTP compatible con OpenAI; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formatos | Licencia | Plataforma | Observaciones |
|---|---|---|---|---|---|---|
| APLUX-Pandora/Qwen3-1.7B | 1,7B | no disponible | AIDEM (`.pnpu`, QNN) | Pandora SDK + Apache-2.0 base | NPU Qualcomm (QCS8550/9075/8625/8275) | Adaptación NPU de Qwen3-1.7B |
| Qwen/Qwen3-1.7B | 1,7B | no disponible | safetensors (base) | Apache-2.0 | GPU/CPU estándar | Modelo base oficial |
| Llama 3.2 1B | 1,2B | no disponible | safetensors, GGUF | Llama Community License | GPU/CPU/edge | Alternativa generalista de tamaño similar |
| Gemma 3 1B | 1B | no disponible | safetensors, GGUF | Gemma Terms | GPU/CPU/edge | Alternativa generalista de tamaño similar |

La comparativa con Llama 3.2 1B y Gemma 3 1B se ofrece como referencia de categoría; no se dispone de benchmarks de esta adaptación que permitan comparar rendimiento numérico.

## Limitaciones y advertencias

- Licencia restrictiva: las contribuciones de APLUX se rigen por el acuerdo Pandora Model SDK (`aplux-pandora-model-adaptations`), no por Apache-2.0; revisar `LICENSES/Pandora-Model-SDK.en.txt` antes de uso comercial.
- Dependencia de hardware: solo se soporta NPU Qualcomm con Aidlux LMS; no hay pesos safetensors ni GGUF en el repo para usarlo en GPU o CPU estándar.
- Modelo pequeño (1,7B): mayor riesgo de alucinación y menor calidad de razonamiento que modelos de mayor tamaño; validar salidas en producción.
- Longitud de contexto e idiomas no declarados: no se puede garantizar el comportamiento multilingüe ni conversaciones largas sin pruebas propias.
- Concurrencia de instancia única: no apto para servidores con múltiples usuarios concurrentes.
- Paquetes cifrados: los `.pnpu` no son inspeccionables ni modificables por el usuario.
- Repositorio de 10,4 GB: la descarga completa es pesada; usar los filtros `--include`/`--exclude` de `hf download` para bajar solo un target.
- Sin benchmarks publicados ni grabación de demo disponible aún ("reserved for a post-release recording").
- Sesgos del modelo base Qwen3-1.7B no auditados en esta adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/Qwen3-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de demostración (GitHub): https://github.com/APLUX-Pandora/qwen3-1.7b-demo
- Licencia Pandora SDK: https://huggingface.co/APLUX-Pandora/Qwen3-1.7B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Licencia Apache-2.0 del base: LICENSES/Apache-2.0.txt (en el repo)
- Python API: https://github.com/APLUX-Pandora/qwen3-1.7b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/qwen3-1.7b-demo/blob/main/examples/README.md
