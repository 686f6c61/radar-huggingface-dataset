# aether-models/qwen3-4b-instruct-2507

## Resumen

Qwen3 4B Instruct 2507 es una conversión del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado originalmente por Alibaba Qwen, publicada por aether-models como bundle para el SDK Aether en iOS y macOS 27 o superior. El repositorio no contiene pesos en formato PyTorch ni GGUF, sino artefactos Core AI (`.aimodel` y `.aimodelc`) con pesos int8 por canal, pensados para ejecutarse en el hardware de Apple mediante el framework Core AI. El modelo base es un transformer denso de 4 mil millones de parámetros, ajustado para instrucciones y con una ventana de contexto nativa de 262 144 tokens según la especificación de la familia Qwen3-4B-Instruct-2507.

La relevancia de esta ficha es doble. Por un lado, documenta una vía de despliegue on-device en el ecosistema Apple: el bundle incluye variantes compiladas para el chip H18 Pro (iPhone) y una variante genérica para cualquier GPU de macOS, con verificación criptográfica del binario. Por otro, sirve de ejemplo de empaquetado reproducible: el autor registra el commit exacto del modelo fuente, conserva la licencia Apache-2.0 y publica registros de verificación por digest del bundle.

Conviene subrayar que el repositorio tiene un volumen de descargas muy bajo (3 descargas, 0 likes en el momento de la consulta) y que la model card no aporta datos de entrenamiento, benchmarks ni lista de idiomas. Todo lo que sigue distingue explícitamente entre lo que declara el bundle y lo que corresponde al modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507); bundle convertido a Core AI |
| Parametros totales | 4 mil millones (según el modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens según la especificación de la familia Qwen3-4B-Instruct-2507; no verificado en este bundle |
| Tipos de cuantizacion | int8 linear per-channel (8 bits por peso) en el bundle; el modelo base admite otras cuantizaciones fuera de este repositorio |
| Idiomas soportados | no disponible en la model card de este repositorio |
| Licencia | Apache-2.0 (se incluye el fichero LICENSE del modelo fuente) |
| Formato de pesos | Core AI: `.aimodel` (macOS) y `.aimodelc` compilado (iOS); no hay safetensors ni GGUF en el repo |

Datos adicionales del bundle:

| Parametro | Valor |
|---|---|
| Revision del modelo fuente | `cdbee75f17c01a7cc42f958dc650907174af0554` |
| Tamano del repo | 8,1 GB |
| Variante macOS | `macos-any-gpu`, `.aimodel` de 4,03 GB, descarga 4,04 GB, no compilada (se especializa en la primera carga) |
| Variante iOS | `ios-h18p-gpu`, `.aimodelc` de 4,03 GB, descarga 4,04 GB, compilada para h18p |
| Requisito iOS | entitlement `com.apple.developer.kernel.increased-memory-limit` |
| Plataformas | iOS y macOS 27 o superior |
| Fecha de creacion / actualizacion | 2026-09-23 / 2026-09-29 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 4 mil millones de parámetros de la familia Qwen3, en su variante Instruct de julio de 2025. La model card de este repositorio no describe la arquitectura interna, los datos de entrenamiento, el número de tokens vistos ni las etapas de alineación (RLHF, DPO u otras); esa información corresponde a la model card original de Qwen, que no se reproduce aquí. Lo que sí documenta el bundle es la transformación aplicada: conversión de PyTorch a Core AI mediante la receta `qwen3-4b-instruct-2507@1` de Aether forge, cuantización int8 linear per-channel y conservación de los ficheros de tokenizer originales.

La innovación técnica del repositorio no está en el modelo, sino en el pipeline de empaquetado y verificación. Cada variante se valida contra un fixture concreto (`20fd9acbecb58090`) y se registra por digest del bundle, con niveles T0, T1 y T2. La variante macOS supera T0, T1 y T2; la variante iOS supera T0 y T2. En T2 estricto ambas obtienen 17 de 18 aciertos, frente a 18 de 18 del export sin cuantizar usado como referencia, lo que cuantifica la pérdida introducida por la cuantización de 8 bits. La variante macOS se especializa en la primera carga en lugar de distribuirse compilada, lo que reduce el tamaño de descarga a costa de un coste inicial de compilación.

## Capacidades

- Generación de texto conversacional y de instrucciones, heredada del ajuste Instruct del modelo base.
- Razonamiento multi-paso en modo presupuestado: los registros de verificación mencionan el perfil `think-prime`, es decir, el bundle soporta el modo de razonamiento con etiquetas think del modelo fuente.
- Ejecución on-device en iPhone y Mac sin conexión a servicios externos, al estar empaquetado para Core AI.
- Inferencia en GPU de Apple mediante el backend Core AI, tanto en la variante genérica de macOS como en la compilada para h18p.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este bundle.
- Capacidades de agente y multi-step reasoning: no disponible en la información proporcionada para este bundle.
- Capacidades multilingües: no disponible en la model card de este repositorio.
- Capacidades de visión o audio: no disponibles; el pipeline declarado es únicamente text-generation.

## Casos de uso

- Asistentes conversacionales dentro de aplicaciones iOS: el bundle `ios-h18p-gpu` está compilado para el chip h18p y se integra con el SDK Aether mediante una API Swift (`aether.chat(...)`), de modo que la app puede responder sin llamadas a servidor y sin coste por token.
- Funciones de escritura y resumen en macOS: la variante `macos-any-gpu` se ejecuta en cualquier GPU de Mac con macOS 27 o superior y permite ofrecer resumen, reescritura y generación de borradores dentro de una app de escritorio sin depender de la red.
- Procesamiento por lotes de documentos largos en local: con la ventana de contexto de 262 144 tokens del modelo base, un Mac puede resumir o extraer información de contratos y expedientes extensos manteniendo los datos en el dispositivo, algo relevante para sectores con requisitos de confidencialidad.
- Prototipado de pipelines de IA en Swift: el ejemplo de la model card muestra cómo instanciar `Aether()` y abrir un chat en pocas líneas, lo que sirve para validar flujos de generación antes de invertir en infraestructura de servidor.
- Evaluación comparativa de cuantización: los registros T2 con 17 de 18 aciertos frente a 18 de 18 del export sin cuantizar permiten a un equipo medir el coste real de bajar a int8 en su propia tarea antes de adoptar el bundle.
- Distribución de funcionalidades de IA en apps sin backend propio: al ser un artefacto de 4,04 GB con licencia Apache-2.0, un desarrollador puede incluirlo en el flujo de descarga de su aplicación y evitar mantener GPUs en la nube para cargas moderadas.
- Investigación sobre despliegue en el ecosistema Apple: la estructura de verificación por digest y los niveles T0/T1/T2 sirven como plantilla para auditar bundles de modelos en dispositivos concretos.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar. Lo único medible que aporta son los registros de verificación del propio bundle:

| Variante | Nivel | Resultado | Detalle | Dispositivo | Build de SO |
|---|---|---|---|---|---|
| `ios-h18p-gpu` | T0 | pass | sin detalle | iPhone18,2 | 24A437 |
| `ios-h18p-gpu` | T2 | pass | 17/18 estricto; perfil quantized-8bit; budgeted: think-prime | iPhone18,2 | 24A437 |
| `macos-any-gpu` | T0 | pass | sin detalle | Mac17,6 | 26A428 |
| `macos-any-gpu` | T1 | pass | sin detalle | Mac17,6 | 26A428 |
| `macos-any-gpu` | T2 | pass | 17/18 estricto; perfil quantized-8bit; budgeted: think-prime | Mac17,6 | 26A428 |
| Referencia sin cuantizar (no publicada) | T2 | pass | 18/18 estricto; perfil strict | Mac17,6 | 26A428 |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el bundle ocupa 4,03 GB de pesos; en Apple Silicon la memoria unificada debe alojar además el contexto y el estado de inferencia, por lo que conviene reservar un margen por encima de los 4 GB.
- GPU recomendadas: cualquier GPU de Mac con macOS 27 o superior para la variante `macos-any-gpu`; chip h18p (iPhone18,2) para la variante `ios-h18p-gpu`.
- GPU de consumo: el bundle está pensado exclusivamente para hardware Apple; no se documenta soporte para RTX 4090, A100, H100 ni otras GPU NVIDIA o AMD.
- Despliegue: SDK Aether (`aether run qwen3-4b-instruct-2507 --prompt "Hello"`) o API Swift con `import Aether`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos artefactos.
- Requisito adicional en iOS: entitlement `com.apple.developer.kernel.increased-memory-limit`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aether-models/qwen3-4b-instruct-2507 (este bundle) | 4 mil millones | 262 144 tokens según el modelo base | Core AI `.aimodel` / `.aimodelc`, int8 | Apache-2.0 | iOS y macOS 27+ |
| Qwen/Qwen3-4B-Instruct-2507 (fuente) | 4 mil millones | 262 144 tokens | safetensors en PyTorch | Apache-2.0 | Hugging Face, multiplataforma |
| Otras conversiones del mismo modelo base | 4 mil millones | 262 144 tokens | GGUF, MLX u otros | Apache-2.0 | según el publicador |

La comparación con alternativas de otros tamaños o familias no está disponible en la información proporcionada. La diferencia práctica frente al modelo fuente es el formato: el bundle de Aether solo se ejecuta con Core AI en plataformas Apple, mientras que el original en safetensors requiere un runtime de PyTorch o una conversión adicional.

## Limitaciones y advertencias

- El repositorio no documenta sesgos conocidos; cualquier evaluación de sesgo debe remitirse al modelo base Qwen3-4B-Instruct-2507.
- Riesgo de alucinación: inherente a un modelo de 4 mil millones de parámetros; la model card no aporta mitigaciones específicas.
- La cuantización int8 reduce la fidelidad: los registros T2 muestran 17 de 18 aciertos frente a 18 de 18 del export sin cuantizar, una pérdida medible que puede ampliarse en tareas distintas del fixture de verificación.
- Idiomas soportados no declarados en este repositorio; no se puede asumir cobertura multilingüe sin consultar la model card del modelo fuente.
- La ventana de contexto de 262 144 tokens corresponde a la especificación del modelo base y no está verificada en este bundle; la memoria disponible en iPhone limita en la práctica el contexto utilizable.
- Restricción de plataforma severa: los artefactos Core AI solo funcionan en iOS y macOS 27 o superior; no hay pesos utilizables en Linux, Windows ni servidores con GPU NVIDIA.
- La variante iOS exige el entitlement de memoria ampliada, lo que condiciona la firma y la distribución de la app.
- La variante macOS no se distribuye compilada y se especializa en la primera carga, lo que introduce una latencia inicial no cuantificada.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar los avisos de licencia y atribución del modelo fuente.
- Madurez baja del artefacto: 3 descargas y 0 likes en el momento de la consulta, con dos únicas fechas de publicación y actualización; conviene tratarlo como experimental.
- El modelo base no se publica en este repositorio; la referencia sin cuantizar usada en la verificación no está disponible para descarga.

## Enlaces

- Repositorio del bundle: https://huggingface.co/aether-models/qwen3-4b-instruct-2507
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Revision concreta del modelo fuente: `cdbee75f17c01a7cc42f958dc650907174af0554`
- Documentación del SDK Aether, papers, blogs o demos: no disponibles en la información proporcionada.
