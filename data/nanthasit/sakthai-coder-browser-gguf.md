# Nanthasit/sakthai-coder-browser-gguf

## Resumen
SakThai Coder Browser GGUF es una conversión a formato GGUF F16 de un ajuste fino de Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario Nanthasit, orientado a la automatización de navegador mediante agentes web que emiten llamadas a herramientas en XML estructurado. El modelo base tiene 1.777.088.000 parámetros y está pensado para ejecutarse en CPU con llama.cpp, llama-cpp-python u Ollama, lo que permite desplegar un agente de navegador en un portátil sin GPU dedicada.

El estado actual del artefacto es crítico: los pesos fusionados del modelo padre están corruptos por un fallo de fusión de LoRA. Según la model card, los 84 tensores de sesgo de las proyecciones de atención son distintos de cero cuando Qwen2 los inicializa a cero (por ejemplo, el sesgo `k_proj.bias` de la capa 0 tiene una media absoluta de 27,7 y un máximo de 354). Como consecuencia, la inferencia multi-intento produce bucles de espacios en blanco o cero tokens de salida, sin llamadas a herramientas válidas ni JSON válido, incluso a temperatura ≤ 0,7 con las semillas 7, 42 y 1337.

Por tanto, el modelo no es desplegable en su estado actual. La corrección requiere volver a fusionar limpiamente el adaptador LoRA en los pesos completos y regenerar el GGUF. El repositorio tiene 0 descargas y 0 likes, y su tamaño total es de 7,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder-1.5B-Instruct, base Qwen2) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF F16 (el autor indica que un Q4_K_M podría publicarse según demanda) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16); archivo `sakthai-coder-browser-f16.gguf`, 7.111.586.219 B (7,11 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer denso de la familia Qwen2.5 con 1,777 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino mediante LoRA para especializarlo en automatización de navegador y llamadas a herramientas, con el objetivo de que emita una llamada `browser_navigate` o `browser_click` en JSON por prompt. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica pretendida es la especialización en tool calling estructurado para agentes web, pero el proceso de fusión del adaptador LoRA falló. Los 84 sesgos de las proyecciones de atención quedaron con valores no nulos, lo que rompe el comportamiento esperado del modelo. El diagnóstico, fechado el 31 de julio de 2026, concluye que el fallo está en los pesos y no en la conversión a GGUF ni en el formato de prompt: el diseño de tensores del GGUF es estructuralmente idéntico al del GGUF funcional `sakthai-plus-1.5b`. Se requiere una nueva fusión limpia del adaptador LoRA antes de que este build sea utilizable.

## Capacidades
- Generación de texto en inglés orientada a agentes de navegador.
- Llamadas a herramientas (tool calling) y function calling mediante etiquetas XML `<tool_call>`.
- Acciones de navegador previstas: `browser_navigate` y `browser_click`, con salida en JSON.
- Integración con llama.cpp, llama-cpp-python y Ollama para inferencia en CPU.
- Capacidad multilingüe: no disponible; solo se declara inglés.
- Modo de razonamiento o etiquetas think: no disponible.
- Visión, audio u otras modalidades: no disponible.
- Advertencia: en el estado actual de los pesos, estas capacidades no se manifiestan; la inferencia devuelve bucles de espacios o cero tokens.

## Casos de uso
- Agente de navegador local en portátil: el modelo está pensado para ejecutarse en CPU con llama.cpp y emitir llamadas `browser_navigate` o `browser_click` en JSON, lo que permitiría automatizar tareas web sin GPU. No obstante, no es utilizable hasta que se corrija la fusión de pesos.
- Automatización de pruebas de interfaz web: un agente que recibe el estado de la página y decide la siguiente acción podría integrarse en pipelines de pruebas end-to-end. Requiere pesos limpios y verificación previa.
- Extracción de datos de páginas: el modelo podría encadenar navegación y clic para recorrer listados o formularios. Su ventana de contexto no está documentada, por lo que la viabilidad en páginas largas no puede evaluarse.
- Asistente de investigación web en entornos sin GPU: al ser un GGUF F16 de 7,11 GB, podría desplegarse en máquinas con RAM suficiente mediante Ollama o llama.cpp. El estado corrupto impide su uso real.
- Integración en flujos de function calling: el formato `<tool_call>` en XML permitiría conectarlo a orquestadores de agentes que parseen llamadas estructuradas. No hay evidencia de que funcione con los pesos actuales.
- Prototipado de agentes web en investigación: el repositorio incluye un adaptador LoRA separado (`sakthai-coder-browser-lora`) que podría servir para experimentar con PEFT una vez resuelto el fallo de fusión.

## Benchmarks y rendimiento
La model card declara un resultado en el benchmark SakThai Bench v3 para la tarea Browser Tool Calling, pero el valor es nulo y está marcado como placeholder no verificado. El autor indica que los pesos están rotos y que las cifras no son significativas hasta repetir la evaluación con pesos fusionados limpios.

| Modelo | Tarea | Dataset | Metrica | Valor | Estado |
|---|---|---|---|---|---|
| SakThai Coder Browser GGUF | Browser Tool Calling | SakThai Bench v3 | Tool Calling Accuracy | null | Placeholder, no verificado; pesos rotos |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada: el archivo GGUF F16 ocupa 7,11 GB, por lo que se necesita al menos esa cantidad de memoria más el overhead de contexto; en CPU, alrededor de 8 GB de RAM como mínimo.
- GPU recomendadas: no disponible; el modelo está orientado a CPU.
- Cabe en GPU consumer: sí, en GPUs con 8 GB o más de VRAM si se carga el GGUF F16, aunque el diseño apunta a inferencia en CPU.
- Opciones de despliegue: llama.cpp, llama-cpp-python y Ollama.
- Latencia y throughput: no disponibles. El autor menciona que una sonda con GGUF Q4_K_M devolvió cero tokens de salida en los tres intentos, lo que refleja el fallo de pesos y no un rendimiento representativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Coder Browser GGUF | 1,78 B | No disponible | Pesos rotos; sin métricas válidas | Apache 2.0 | GGUF en HF, no desplegable |
| Qwen2.5-Coder-1.5B-Instruct | 1,5 B | No disponible en la información | Modelo base funcional; sin datos en esta ficha | Apache 2.0 | Disponible en HF |
| SakThai Coder Browser (merged) | 1,78 B | No disponible | Pesos corruptos por fusión LoRA | Apache 2.0 | Disponible en HF, no desplegable |
| SakThai Coder Browser LoRA | Adaptador sobre 1,5 B | No disponible | No evaluado en la información | Apache 2.0 | Disponible en HF |

## Limitaciones y advertencias
- Pesos corruptos: los 84 sesgos de atención son no nulos (media absoluta de 27,7 y máximo de 354 en `k_proj.bias` de la capa 0), lo que provoca bucles de espacios o cero tokens de salida.
- No desplegar: la model card marca explícitamente el modelo como roto a fecha de 31 de julio de 2026 y pide no descargarlo para despliegue hasta una nueva fusión y verificación.
- Riesgo de alucinación: no evaluable en el estado actual, ya que no se generan llamadas a herramientas ni JSON válido.
- Idioma: solo inglés; no se declara soporte de otros idiomas.
- Contexto: la longitud de contexto no está documentada, lo que limita la planificación de tareas web con páginas largas.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el artefacto no es funcional.
- Benchmarks: el resultado en SakThai Bench v3 es un placeholder con valor nulo y no debe citarse como rendimiento real.
- Restricciones del autor: el desarrollo se realizó con restricciones de coste cero (sin GPUs ni endpoints de pago, solo nivel gratuito), lo que puede explicar la falta de verificación completa.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-coder-browser-gguf
- Modelo fusionado padre: https://huggingface.co/Nanthasit/sakthai-coder-browser
- Adaptador LoRA: https://huggingface.co/Nanthasit/sakthai-coder-browser-lora
- Evidencia de evaluación: https://huggingface.co/Nanthasit/sakthai-coder-browser/blob/main/.eval_results/benchmark-20260731_052122.yaml
- Colección SakThai: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Modelo base Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- Ollama: https://ollama.com
- Paper de referencia Qwen2.5: https://arxiv.org/abs/2412.15115
