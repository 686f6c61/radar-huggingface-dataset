# Inaba2Meguru/DiffusorRT-Android-Qwen3.5-4B-Q4-V79

## Resumen

DiffusorRT-Android-Qwen3.5-4B-Q4-V79 es un paquete de ejecución compilado para Android derivado del modelo Qwen3.5-4B de Qwen (Alibaba), requantizado a 4 bits mediante GPTQ y empaquetado en formato de contexto QNN HTP para ejecutarse en la NPU Hexagon V79 de los SoC Qualcomm Snapdragon 8 Elite (SM8750). Lo publica el usuario Inaba2Meguru y no es un checkpoint de Transformers ni una aplicación: es un conjunto de binarios de contexto (QAIRT 2.45.0.260326), la model card de la app (`phone.json`), los activos del tokenizador (`bpe.json`) y un manifiesto `android-pack.json` con rutas, tamaños y hashes SHA-256.

El modelo base es un transformer autorregresivo de 4B parámetros con modo de chat, que admite opcionalmente un modelo borrador DFlash separado para decodificación especulativa. La relevancia de este paquete es que permite ejecutar un LLM de 4B en la NPU de un teléfono de gama alta, algo poco habitual en el ecosistema open source, donde la inferencia móvil suele recaer en GPU o CPU. El repo ocupa 9,9 GB y se distribuye bajo licencia Apache 2.0, con atribución al checkpoint upstream de Qwen fijado en el commit 851bf6e8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (modelo base Qwen3.5-4B) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit simetrica, requantizada con GPTQ desde el checkpoint upstream |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | qnn.htp context binaries (QAIRT 2.45.0.260326) para NPU Hexagon V79; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete no incluye información sobre el entrenamiento del modelo base: no se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta es el proceso de adaptación: los pesos de 4 bits se obtienen requantizando de forma simétrica el checkpoint upstream de Qwen3.5-4B con GPTQ, lo que según el autor queda más cerca del checkpoint original que la cuantización afín de 4 bits de MLX. Por esa razón el paquete de ejecución es propio y no reutiliza el del pack de iPhone.

La innovación técnica principal es el empaquetado para NPU: los binarios de contexto QNN HTP se compilan para el Hexagon V79 del Snapdragon 8 Elite (SM8750) y se ejecutan únicamente en esa NPU. El sistema admite además un modelo borrador DFlash separado para decodificación especulativa, que acelera la generación al proponer tokens que el modelo principal verifica. El manifiesto `android-pack.json` indica la ruta de cada archivo dentro de la carpeta de modelos de la app (`Android/data/ai.diffusorrt.phone/files/models/qwen35-4b-q4-v79/`), su tamaño y su SHA-256, y para los archivos que provienen del pack de iPhone especifica repositorio, revisión y ruta de descarga (4,85 GB en total).

## Capacidades

- Generación de texto y conversación multi-turno en modo chat, heredadas del modelo base Qwen3.5-4B.
- Ejecución en la NPU Hexagon V79 del Snapdragon 8 Elite, sin depender de la GPU ni de la CPU del teléfono.
- Decodificación especulativa opcional mediante un modelo borrador DFlash separado.
- Tokenización incluida en el paquete mediante `bpe.json`.
- Integración con la app DiffusorRT para Android a través de `phone.json` y `android-pack.json`.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada (dependen del modelo base y no se documentan en esta model card).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional offline en teléfono: la app DiffusorRT carga el paquete en la NPU y mantiene conversaciones multi-turno sin conexión, aprovechando que el modelo de 4B cabe en un dispositivo de gama alta.
- Privacidad en el dispositivo: al ejecutarse íntegramente en la NPU local, el modelo procesa texto sensible (notas, mensajes, documentos personales) sin enviar datos a servidores externos.
- Autocompletado y redacción en apps de notas o correo: el modelo puede sugerir continuaciones de texto en tiempo real dentro de una app Android, con latencia baja al ejecutarse en hardware dedicado.
- Integración en pipelines de desarrollo móvil: el manifiesto `android-pack.json` con hashes SHA-256 permite fijar el paquete a un commit y verificar la integridad de los archivos en el proceso de build de la app.
- Evaluación de inferencia en NPU para investigación: sirve como referencia para medir rendimiento y consumo energético de un LLM de 4B en Hexagon V79 frente a ejecuciones en GPU o CPU.
- Prototipado de agentes locales: si el modelo base soporta tool calling, el paquete permite probar flujos de agentes en un teléfono sin infraestructura cloud, aunque esta capacidad no está documentada en la ficha.
- Distribución controlada de modelos en dispositivos corporativos: el empaquetado con rutas, tamaños y hashes facilita desplegar el modelo en flotas de teléfonos Snapdragon 8 Elite con verificación de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que los resultados de hardware, cuando se reportan, son específicos del dispositivo y del prompt utilizado.

## Requisitos de hardware

- NPU Hexagon V79 del Qualcomm Snapdragon 8 Elite (SM8750): único hardware compatible con los binarios de contexto QNN HTP.
- VRAM/RAM: no disponible; el repo ocupa 9,9 GB y el pack completo de descarga se cifra en 4,85 GB según el manifiesto.
- GPU recomendadas: no aplica; el paquete no está pensado para GPU de escritorio ni para GPUs de teléfono.
- ¿Cabe en GPU consumer? No aplica: los binarios son específicos de la NPU Hexagon V79 y no se ejecutan en RTX 4090, A100, H100 ni similares.
- Opciones de despliegue: app DiffusorRT para Android con QAIRT 2.45.0.260326; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no se distribuyen pesos en safetensors ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusorRT-Android-Qwen3.5-4B-Q4-V79 | 4B | no disponible | qnn.htp (NPU Hexagon V79) | Apache 2.0 | Hugging Face, solo Snapdragon 8 Elite |
| Qwen/Qwen3.5-4B (upstream) | 4B | no disponible | safetensors (Transformers) | Apache 2.0 | Hugging Face, multiplataforma |
| Pack DiffusorRT para iPhone (mencionado en la model card) | 4B | no disponible | formato propio para iPhone | Apache 2.0 | Hugging Face, solo iPhone |

La diferencia clave frente al checkpoint upstream es el formato: el paquete de Inaba2Meguru solo se ejecuta en la NPU Hexagon V79, mientras que el checkpoint de Qwen es portable a cualquier stack de inferencia. Frente al pack de iPhone, el autor señala que los pesos de 4 bits son propios porque la requantización GPTQ simétrica queda más cerca del original que la cuantización afín de MLX.

## Limitaciones y advertencias

- Dependencia total del hardware: los binarios de contexto QNN HTP solo se ejecutan en la NPU Hexagon V79 del Snapdragon 8 Elite (SM8750); en cualquier otro dispositivo no funcionan.
- No es un checkpoint de Transformers ni una aplicación: es un paquete de datos compilados para la app DiffusorRT, por lo que no se puede cargar con `from_pretrained` ni con llama.cpp.
- Sesgos conocidos: no disponibles en la información proporcionada; dependen del modelo base Qwen3.5-4B.
- Riesgo de alucinación: no documentado en la ficha; es inherente a los modelos generativos de 4B.
- Limitaciones de contexto e idioma: no disponibles; la model card no especifica ventana de contexto ni idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero el autor recuerda que los derechos del checkpoint upstream pertenecen a Qwen y remite a LICENSE y NOTICE.
- Resultados de rendimiento: el autor advierte que cualquier resultado de hardware es específico del dispositivo y del prompt, por lo que no debe generalizarse.
- Integridad: conviene fijar el repositorio a un commit y verificar los SHA-256 de `android-pack.json` antes de desplegar, ya que parte de los archivos se descargan de otro repositorio (el pack de iPhone).

## Enlaces

- Hugging Face: https://huggingface.co/Inaba2Meguru/DiffusorRT-Android-Qwen3.5-4B-Q4-V79
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint upstream fijado: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Licencia del repositorio: https://huggingface.co/Inaba2Meguru/DiffusorRT-Android-Qwen3.5-4B-Q4-V79/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/Inaba2Meguru/DiffusorRT-Android-Qwen3.5-4B-Q4-V79/blob/main/NOTICE
