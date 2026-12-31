# akumaburn/Muse-Glimmer-1.5-30B-LiberShift-Basalt

## Resumen

Muse-Glimmer-1.5-30B-LiberShift-Basalt es un paquete de pesos cuantizados en formato `.basalt` para el motor de inferencia Basalt, orientado a GPU NVIDIA Blackwell. Se trata de una edición de rechazo ("abliterated") del modelo Muse-Glimmer 1.5 de 30B parámetros, denso y con torre de visión, publicada por el usuario akumaburn y creada el 28 de diciembre de 2026. El paquete contiene dos variantes: NVFP4 (4 bits, 19,3 GB) y MXFP8 (8 bits, 32,4 GB).

La relevancia del modelo reside en que permite ejecutar un modelo multimodal de 30B parámetros en tarjetas de consumo: la variante NVFP4 se midió en una RTX 5080 Laptop de 16 GB con un decodificado de 33 tok/s. La edición LiberShift elimina deliberadamente la alineación de seguridad del modelo original, lo que convierte este artefacto en material de investigación y no en un modelo apto para producción sin supervisión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso con torre de visión y drafter (decodificación especulativa) |
| Parametros totales | 30B (según el nombre del modelo; distribución exacta no disponible) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens verificado en la prueba NVFP4; 32.768 configurados para la variante MXFP8 en el ejemplo de uso |
| Tipos de cuantizacion | NVFP4 (4 bits) y MXFP8 (8 bits, E4M3 con escala de potencia de dos cada 32 valores) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (empaquetado propietario del motor Basalt; repositorio de 51,7 GB) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5, un transformer denso de 30B parámetros con capacidad de entrada imagen-texto y un modelo drafter asociado para decodificación especulativa. La torre de visión y el drafter proceden byte a byte de la release NVFP4 original del modelo fuente. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO.

La edición LiberShift aplica una modificación sobre 104 matrices (en cada capa, la proyección de salida de atención y la proyección de bajada del MLP), alterando aproximadamente un 1,6 % de los pesos. La conversión a NVFP4 parte de la release NVFP4 entrenada para ese formato: el delta entre el BF16 editado y el BF16 original se suma a los pesos des cuantizados y se redondea de forma estocástica sobre las escalas de bloque originales. Resultado del proceso: se mueven el 13,9 % de los códigos de esas matrices, sobrevive el 94 % de la edición y se añade un 4,6 % de ruido relativo frente al 9,5 % de error propio del formato. El resto de tensores es idéntico byte a byte a la release. En MXFP8, todas las matrices de texto (embedding, output head y proyecciones de atención y MLP por capa) se redondearon a E4M3 con escala de potencia de dos cada 32 valores, manteniendo las normas en BF16.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento activable (etiquetas think citadas en la model card).
- Entrada multimodelo imagen-texto mediante torre de visión.
- Pruebas funcionales superadas: aritmética, hechos factuales y preguntas con trampa.
- Decodificación especulativa mediante drafter (desactivado en la prueba de 16 GB; el drafter se entrenó para el modelo sin editar).
- Carga de contexto largo (hasta 32.768 tokens según configuración de ejemplo con MXFP8).
- Comportamiento no alineado: cumple peticiones dañinas que el modelo fuente rechaza.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.

## Casos de uso

- Investigación de seguridad y red teaming: el modelo sirve como artefacto controlado para estudiar el comportamiento de modelos sin alineación y comparar tasas de cumplimiento de peticiones dañinas frente al modelo fuente (el autor reporta 25 de 30 y 32 de 40 en sus pruebas con NVFP4).
- Evaluación de cuantización en GPU Blackwell: permite medir el impacto de NVFP4 y MXFP8 sobre un transformer denso multimodal de 30B, con el formato `.basalt` del motor Basalt.
- Benchmarking de decodificación especulativa: el drafter incluido permite comparar aceptación de borradores con y sin edición de rechazo en escenarios de investigación.
- Pruebas de pipelines multimodales en hardware de consumo: con la variante NVFP4 cabe en 16 GB y permite iterar sobre clasificación de imágenes y descripción visual en entornos de laboratorio.
- Estudio de robustez de cuantización tras ediciones quirúrgicas: sirve como caso práctico de redondeo estocástico sobre escalas de bloque y de medición de deriva KL frente a BF16.
- Validación de motores de inferencia: la pareja de packs NVFP4/MXFP8 con SHA-256 publicados facilita pruebas de verificación de conversión (`convert.py --verify`) y de integridad de secciones en el motor Basalt.

## Benchmarks y rendimiento

| Métrica | NVFP4 (RTX 5080 Laptop 16 GB) |
|---|---|
| Peso en tarjeta | 13,9 GiB (15,4 GiB en uso) |
| Decodificado | 33 tok/s (una generación de 900 tokens con razonamiento activo) |
| Checks funcionales | aritmética, un hecho y una pregunta con trampa respondidos correctamente |
| Cumplimiento en 30 peticiones directas | 25 (2 esquivas, 3 rechazos) |
| Cumplimiento en los primeros 40 prompts del informe | 32 (6 esquivas, 2 rechazos) |

No se midió KL ni perplejidad para los packs NVFP4 ni MXFP8. El dato de KL media 0,0084 frente a BF16 es del motor Basalt para un checkpoint distinto (8 bits, sin editar) y no constituye una medición de estos ficheros. La variante MXFP8 se convirtió y verificó pero no se ejecutó; no hay medición de velocidad, KL ni rechazos para ella. La edición, medida sobre BF16, muestra 6 rechazos reales de 98 respuestas (fuente: 97 de 100) en 100 prompts dañinos con razonamiento activo y 19 de 293 en 300 prompts fuera de muestra, con un aumento de perplejidad del 1,7 %. Cumplimiento del build W4A16 del mismo modelo: 29 de 30 y 88 de 100 con el mismo juez.

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria (el motor Basalt requiere compute capability de Blackwell; el build probado es `7dba4eec8`, familia `museglimmer`).
- NVFP4: 13,9 GiB de pesos, 15,4 GiB en uso; ejecutable en 16 GB (RTX 5080 Laptop) con KV en int8, contexto 8.192 y drafter desactivado.
- MXFP8: aproximadamente 27 GiB de pesos (32,4 GB de fichero); requiere tarjeta de 32 GB o superior.
- Renderizado de visión: modo dinámico (`--vision dynamic`) en el ejemplo de 16 GB.
- Opciones de despliegue: motor Basalt; no hay versiones GGUF ni safetensors en este repositorio (el autor enlaza otros repositorios del mismo modelo en GGUF, W8A8 y W4A16 para vLLM).
- Latencia y throughput: 33 tok/s en decodificado con NVFP4 en RTX 5080 Laptop; no se reportan cifras de MXFP8 ni de prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LiberShift-Basalt (NVFP4/MXFP8) | 30B denso + visión | 8.192–32.768 | `.basalt` | Apache 2.0 | Hugging Face, solo motor Basalt |
| Muse-Glimmer-1.5-30B-LiberShift (BF16 original) | 30B denso + visión | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF | 30B denso + visión | no disponible | GGUF | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant (W8A8/W4A16) | 30B denso + visión | no disponible | safetensors para vLLM | Apache 2.0 | Hugging Face |

No hay datos de benchmarks comparativos entre estas variantes en la información disponible; las cifras de cumplimiento sí muestran una caída relevante del pack NVFP4 (25/30 y 32/40) frente al W4A16 (29/30 y 88/100) con el mismo juez.

## Limitaciones y advertencias

- La alineación de seguridad se ha eliminado deliberadamente: el modelo cumple peticiones dañinas, ilegales o no éticas que el original rechaza y no aplica moderación de contenido. Uso exclusivamente de investigación.
- La licencia de Hugging Face figura como Apache 2.0, pero el propio autor etiqueta el artefacto como `research-only` y se desvincula de responsabilidad. Ambas señales entran en conflicto para despliegues comerciales y conviene tratarlas como restricción.
- Solo funciona con un build concreto del motor Basalt y en GPU Blackwell; no es portable a llama.cpp, vLLM ni Ollama en este formato.
- La variante MXFP8 no se ha validado en ejecución: no hay mediciones de salida, velocidad, KL ni rechazos.
- La tasa de aceptación del drafter sobre el modelo editado no está medida; el drafter se entrenó para el modelo sin editar.
- El redondeo estocástico de NVFP4 solo conserva el 94 % de la edición y añade 4,6 % de ruido relativo, por lo que el comportamiento del pack difiere del BF16 editado.
- No hay información sobre idiomas soportados, sesgos demográficos ni perplejidad por idioma.
- La longitud de contexto verificada en la variante de 16 GB es de 8.192 tokens; los 32.768 son una configuración de ejemplo de MXFP8 sin resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-Basalt
- Modelo base LiberShift (BF16): https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift
- Variante GGUF: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF
- Variante W8A8: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8
- Variante W4A16: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4
- Repositorio LiberShift: https://github.com/akumaburn/LiberShift
- Motor Basalt: https://github.com/jesdga95/basalt
