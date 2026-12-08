# matsuxr/kimodo-gemma-multilingual

## Resumen

El repositorio `matsuxr/kimodo-gemma-multilingual` no es un modelo de lenguaje generativo al uso, sino un paquete de tres artefactos de inferencia que en conjunto implementan la función de sugerencia de movimiento (motion suggestion) de la aplicación de escritorio AvaAvaDance para Windows. El autor, matsuxr, combina un codificador de texto multilingüe derivado de `google/embeddinggemma-2` con una cabeza de condicionamiento propia y una exportación ONNX del desnoizador de difusión `nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2`. El resultado convierte una frase en japonés, inglés, chino o español en una secuencia de pose humana de 30 fps en el esqueleto SOMA30.

El problema que resuelve es concreto: traducir instrucciones en lenguaje natural a propuestas de animación de un humanoide sin depender de servicios en la nube, ya que la app distribuye los tres ficheros para ejecución local. La parte lingüística es un EmbeddingGemma 2 afinado y cuantizado a Q8_0 en GGUF (271.002.648 parámetros según los safetensors del repo), que produce embeddings de 768 dimensiones; la parte generativa es un modelo de difusión para movimiento, no un transformer autoregresivo de texto.

Es relevante ahora por dos motivos. Primero, muestra un patrón de empaquetado híbrido GGUF + ONNX para pipelines multimodales ligeros que caben en un equipo de consumo. Segundo, porque la licencia es un compuesto (`component-licenses`) donde conviven Apache 2.0 para la parte derivada de EmbeddingGemma y la NVIDIA Open Model License para la parte derivada de Kimodo, lo que obliga a revisar el NOTICE antes de cualquier uso comercial. El contexto de texto está limitado a 128 tokens por diseño del codificador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: codificador de texto tipo transformer (EmbeddingGemma 2 afinado) + cabeza densa de condicionamiento (ONNX) + desnoizador de difusión para movimiento (ONNX, Kimodo SOMA30) |
| Parámetros totales | 271.002.648 (safetensors del repo, corresponden al codificador de texto) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens de entrada para el codificador de texto (BOS y EOS incluidos) |
| Tipos de cuantización | Q8_0 para el GGUF del codificador; los ficheros ONNX se distribuyen sin cuantización declarada |
| Idiomas soportados | ja, en, zh, es |
| Licencia | `component-licenses`: Apache 2.0 para el derivado de EmbeddingGemma 2, NVIDIA Open Model License para el derivado de Kimodo |
| Formato de pesos | GGUF (`ardy-text-v4-Q8_0.gguf`) y ONNX (`condition-head-v4.onnx`, `kimodo-denoiser.onnx`) |

## Arquitectura y entrenamiento

El sistema se compone de tres etapas encadenadas. La primera es un EmbeddingGemma 2 afinado que recibe el texto con el prefijo `task: sentence similarity | query: `, procesa hasta 128 tokens, aplica mean pooling y L2-normaliza para devolver un vector `float32[1,768]`. La segunda es `condition-head-v4.onnx`, una cabeza que proyecta ese embedding a un vector de condicionamiento de 2048 dimensiones, donde los primeros 1024 elementos codifican la raíz (root) del movimiento y los 1024 restantes el cuerpo. La tercera es `kimodo-denoiser.onnx`, la exportación del desnoizador de difusión de NVIDIA Kimodo, que recibe el movimiento ruidoso `float32[1,T,366]`, el condicionamiento `float32[1,1,2048]` y el timestep `int64[1]`, y predice las características de pose.

El bucle de muestreo no vive en el modelo sino en la aplicación: AvaAvaDance ejecuta 100 pasos de DDIM actualizando la salida `clean` y utiliza en el último paso las salidas `pose` y `reference`. La representación de salida es SOMA30 a 30 fps. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card describe los artefactos y su uso, no el proceso de entrenamiento. La innovación destacable es de ingeniería de despliegue: separar el codificador de texto en GGUF (aprovechando llama.cpp) y el resto del pipeline en ONNX para inferencia local en Windows, con una interfaz de tensores explícita y verificable.

## Capacidades

- Conversión de texto a propuesta de movimiento de humanoide: transforma una descripción en lenguaje natural en una secuencia de pose SOMA30 a 30 fps.
- Codificación de texto multilingüe en japonés, inglés, chino y español con embeddings de 768 dimensiones normalizados.
- Condicionamiento desacoplado de raíz y cuerpo: el vector de 2048 dimensiones separa en dos mitades el control de la trayectoria raíz y de la pose corporal.
- Generación por difusión con muestreo DDIM configurable (la app usa 100 pasos).
- Ejecución totalmente local y offline, sin llamadas a servicios externos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: no es un modelo de lenguaje generativo.
- No tiene capacidades de visión, audio ni generación de texto libre.
- El pipeline de retargeting al avatar la aporta la aplicación AvaAvaDance, no el modelo.

## Casos de uso

- Previsualización de animaciones en herramientas de creación de avatares: el usuario escribe "saluda y da dos pasos a la derecha" y el pipeline devuelve una propuesta de pose que se retargetiza al avatar; encaja porque el condicionamiento separa raíz y cuerpo, lo que permite controlar desplazamiento y gesto por separado.
- Prototipado rápido de clips de movimiento en estudios pequeños: al ejecutarse en local con un GGUF Q8_0 y dos ONNX, no requiere GPU de datacenter ni cuotas de API, y sirve como borrador antes de una captura de movimiento real.
- Accesibilidad en creación de contenido: personas sin formación en animación pueden describir en su idioma (japonés, inglés, chino o español) el movimiento deseado y obtener una base editable.
- Integración en motores de juego o simuladores de humanoides: la salida SOMA30 a 30 fps y el control explícito de la raíz facilitan el volcado a un rig compatible con el motor.
- Generación por lotes de variaciones de movimiento: al ser un modelo de difusión, distintos ruidos iniciales sobre el mismo condicionamiento producen propuestas distintas, útil para explorar opciones de un mismo prompt.
- Docencia e investigación en generación de movimiento: el pipeline expone tensores de entrada y salida documentados (`motion`, `condition`, `timestep`, `pose`, `reference`), lo que permite instrumentar y comparar variantes de muestreo.
- Aplicaciones de escritorio offline con requisitos de privacidad: todo el procesamiento ocurre en la máquina del usuario, sin enviar prompts a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo ocupa 1,5 GB en total; el GGUF Q8_0 de un modelo de 271 millones de parámetros ronda los 0,3 GB y los dos ONNX suman el resto, por lo que la inferencia completa debería caber holgadamente en GPUs de consumo con 4-8 GB de VRAM.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) es candidata; no se documenta soporte CUDA, DirectML o CPU-only para los ONNX.
- Cabe en GPU de consumo: sí, por el tamaño del conjunto (1,5 GB de repo), aunque el rendimiento real no está medido en la información disponible.
- Opciones de despliegue: llama.cpp u otro runtime GGUF para el codificador de texto; ONNX Runtime para `condition-head-v4.onnx` y `kimodo-denoiser.onnx`; la app AvaAvaDance incluye un sampler en C# (`KimodoMotionSuggestion.cs`). No se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La app usa 100 pasos DDIM por propuesta, lo que condiciona el coste por generación, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| matsuxr/kimodo-gemma-multilingual | Pipeline texto-a-movimiento (GGUF + ONNX) | 271 M (codificador) | 128 tokens | component-licenses (Apache 2.0 + NVIDIA Open Model License) | Hugging Face, 266 descargas |
| google/embeddinggemma-2 | Codificador de texto (modelo base) | no disponible | no disponible | no disponible en la información | Hugging Face |
| nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2 | Desnoizador de difusión para movimiento (modelo base) | no disponible | no aplica | NVIDIA Open Model License | Hugging Face |

No se dispone de datos de benchmarks ni de otros pipelines texto-a-movimiento comparables en la información proporcionada, por lo que la comparación se limita a origen, licencia y formato.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite tool calling; usarlo como chatbot no es un caso válido.
- Ventana de entrada de solo 128 tokens, incluidos BOS y EOS: prompts largos se truncan y pierden información.
- Cobertura lingüística limitada a ja, en, zh y es; otros idiomas no están garantizados.
- Riesgo de alucinación en el sentido de movimientos plausibles pero no solicitados: al ser un modelo de difusión, el resultado depende del ruido inicial y del muestreo, sin garantía de fidelidad exacta al prompt.
- Licencia compuesta: es obligatorio revisar `NOTICE.txt`, `LICENSE-Apache-2.0.txt` y `LICENSE-NVIDIA-Open-Model.txt` antes de uso comercial; la NVIDIA Open Model License impone condiciones adicionales sobre el derivado de Kimodo.
- Dependencia de la app AvaAvaDance para el muestreo DDIM y el retargeting: el repo no incluye el sampler, solo los pesos.
- El pipeline está orientado a Windows y a la integración con AvaAvaDance; el uso fuera de ese contexto requiere reimplementar la orquestación.
- No hay métricas publicadas de calidad de movimiento, latencia ni consumo, lo que dificulta evaluar su idoneidad en producción.
- El repositorio tiene 0 likes y 266 descargas, con creación y actualización en la misma fecha: madurez y mantenimiento no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matsuxr/kimodo-gemma-multilingual
- Repositorio AvaAvaDance: https://github.com/matsuvr/AvaAvaDance
- Documentación de integración de motion suggestion: https://github.com/matsuvr/AvaAvaDance/blob/main/Docs/motion-suggestion.md
- Implementación del sampler en C#: https://github.com/matsuvr/AvaAvaDance/blob/main/Native/Desktop/Windows/KimodoMotionSuggestion.cs
- Código nativo de Windows: https://github.com/matsuvr/AvaAvaDance/tree/main/Native/Desktop/Windows
- NOTICE con atribuciones: https://huggingface.co/matsuxr/AvaAvaDance-MotionSuggestion/blob/main/NOTICE.txt
- Modelo base del codificador: https://huggingface.co/google/embeddinggemma-2
- Modelo base del desnoizador: https://huggingface.co/nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2
