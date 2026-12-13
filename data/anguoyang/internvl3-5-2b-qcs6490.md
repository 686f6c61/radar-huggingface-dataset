# anguoyang/internvl3.5-2b-qcs6490

## Resumen

InternVL3.5-2B es un modelo de lenguaje y vision (VLM) desarrollado por OpenGVLab (Shanghai AI Laboratory) que combina un codificador visual con un backbone de lenguaje para tareas multimodales. Esta ficha documenta una reproduccion concreta: el intento de `anguoyang` de medir el modelo en el SoC Qualcomm QCS6490 (kit Dragonwing RB3 Gen 2 Vision), perfilado sobre silicio real mediante Qualcomm AI Hub Workbench. No se distribuyen pesos ni artefactos compilados en este repositorio; solo se publican mediciones, metodo y job IDs.

El resultado es parcial: 6 de 9 grafos se midieron correctamente, pero los 3 restantes no pueden ejecutarse en el dispositivo. La razon, confirmada por el mantenedor de qualcomm/ai-hub-models (#369, 2026-11-16), es que el asset pre-cuantizado del proveedor mantiene intencionadamente una capa en coma flotante para mejorar la calidad de salida, y el RB3 Gen 2 solo soporta aritmetica entera. No es un defecto del asset, sino una incompatibilidad de diseno de precision mixta con la ruta integer-only del dispositivo.

La relevancia de esta ficha es doble: por un lado documenta el rendimiento real de InternVL3.5-2B en hardware edge de Qualcomm; por otro, deja constancia publica de una ruta de fallo concreta con cadenas de error y job IDs, algo poco habitual y util para quien intente reproducir el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (codificador visual + backbone de lenguaje transformer); InternVL3.5-2B |
| Parametros totales | 2B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en las mediciones realizadas (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits) en las mediciones; asset pre-cuantizado del proveedor con una capa en coma flotante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no se distribuyen pesos en este repositorio; asset AOT de 9,39 GB (formato Qualcomm) |

## Arquitectura y entrenamiento

InternVL3.5-2B es un modelo vision-lenguaje de la familia InternVL, con un codificador visual que procesa imagenes de 448x448 y las proyecta a 256 tokens visuales, alimentando un backbone de lenguaje transformer. El modelo base fue entrenado por OpenGVLab; en esta ficha no se dispone de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

La contribucion tecnica de este repositorio no es el entrenamiento, sino el pipeline de despliegue en edge: exportacion a ONNX, division del backbone de texto en 4 partes (capas 0-8, 9-17, 18-26 y 27+lm_head), compilacion mediante la cadena manual de la API de AI Hub (opciones oficiales sin `--output_names`, formas de entrada fijadas desde los grafos ONNX) y perfilado por grafo. El asset del proveedor usa precision mixta intencionada: una capa se mantiene en coma flotante para preservar calidad, lo que resulta incompatible con la aritmetica entera del QCS6490.

## Capacidades

- Generacion de texto y razonamiento multimodal (el modelo base es un VLM).
- Procesamiento de imagenes: el codificador visual convierte entradas de 448x448 en 256 tokens visuales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, audio): no disponible.
- En este repositorio concreto, capacidad efectiva limitada: solo 6 de 9 grafos ejecutan en QCS6490; el modelo completo no es desplegable en ese dispositivo.

## Casos de uso

- Evaluacion de viabilidad en hardware edge: usar este repositorio como referencia para decidir si InternVL3.5-2B puede desplegarse en un QCS6490 antes de invertir en integracion; la respuesta documentada es negativa por incompatibilidad de precision.
- Seleccion de dispositivo Qualcomm: comparar el comportamiento de precision mixta frente a SoCs con soporte de coma flotante en la ruta NPU, usando los job IDs y errores como criterio tecnico.
- Reproduccion de pipelines AI Hub: reutilizar la cadena de compilacion manual (sin `--output_names`, formas fijadas desde ONNX) para otros modelos de la serie qcs-bench (Qwen3-0.6B, Llama 3.2 1B).
- Benchmarking per-grafo en silicio real: emplear la metodologia de perfilado por grafo (`estimated_inference_time`) para medir modelos sin ejecutar el pipeline Genie completo.
- Documentacion de rutas de fallo: usar las cadenas de error y job IDs como plantilla para reportar fallos de despliegue en proyectos de IA edge.
- Planificacion de presupuesto de latencia: los subtotales medidos (174.113 us por prompt de 128 tokens y 62.815 us por token en las partes 2-4) sirven para estimar costes parciales en estudios de arquitectura.
- Analisis de cuantizacion: estudiar el impacto de mantener una capa en coma flotante sobre la compatibilidad con aceleradores integer-only.

## Benchmarks y rendimiento

Mediciones per-grafo en QCS6490, contexto 512, w4a16. Tiempos en microsegundos segun `estimated_inference_time` de AI Hub.

| Grafo | Prompt (ar128) | Token (ar1) |
|---|---|---|
| Parte 1 de 4 - capas 0-8 | compose FAILED | compose FAILED |
| Parte 2 de 4 - capas 9-17 | 68.980 us | 20.224 us |
| Parte 3 de 4 - capas 18-26 | 69.011 us | 20.300 us |
| Parte 4 de 4 - capa 27 + lm_head | 36.122 us | 22.291 us |
| Codificador visual (448x448 a 256 tokens) | compose FAILED | - |

Subtotal medido de las partes 2-4: 174.113 us por prompt de 128 tokens y 62.815 us por token en decodificacion. No se declara tok/s del modelo completo porque la parte 1 esta en la ruta critica de cada forward pass. Las cifras son derivadas de perfil por grafo, no de una ejecucion Genie end-to-end.

## Requisitos de hardware

- Dispositivo objetivo: Qualcomm QCS6490 (Dragonwing RB3 Gen 2 Vision Kit), aritmetica entera exclusivamente.
- VRAM/RAM: no disponible; el asset AOT descargado ocupa 9,39 GB.
- GPU recomendadas: no aplica; el despliegue es en NPU/SoC Qualcomm.
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: Qualcomm AI Hub Workbench, cadena manual de compilacion AI Hub, runtime Genie (no se ejecuto end-to-end en este caso).
- Latencia: partes 2-4 medidas (ver tabla de benchmarks); parte 1 y codificador visual no ejecutan.
- Throughput: no se declara tok/s del modelo completo por la razon indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto medido | Estado en QCS6490 | Licencia |
|---|---|---|---|---|
| InternVL3.5-2B (esta ficha) | 2B | 512 | 6 de 9 grafos; modelo completo no soportado | Apache 2.0 |
| Qwen3-0.6B (serie qcs-bench) | 0,6B | no disponible | medido en la misma serie | no disponible |
| Llama 3.2 1B (serie qcs-bench) | 1B | no disponible | medido en la misma serie | no disponible |

Los dos modelos de la serie qcs-bench se citan en la model card como entradas previas con la misma metodologia de perfilado; no se dispone de sus resultados numericos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo completo no es desplegable en QCS6490: la parte 1 del backbone y el codificador visual fallan en `QnnModel_composeGraphsFromDlc: MODEL_GRAPH_ERROR`; el enlazado falla por un tensor en coma flotante (`Conv_bias`) no soportado por el dispositivo.
- La precision mixta es un diseno intencionado del proveedor, no un defecto; no se corrige cambiando opciones de compilacion (probado con `-O1` frente a `-O0`, mismo fallo).
- No se distribuyen pesos ni artefactos compilados; el repositorio solo publica mediciones, metodo y job IDs.
- No se declara throughput del modelo completo; sumar las partes 2-4 omitiendo la parte 1 produciria una cifra falsa.
- Las cifras son perfil por grafo, no una ejecucion Genie end-to-end.
- Riesgo de alucinacion, sesgos conocidos y limitaciones de idioma del modelo base: no disponible en la informacion proporcionada.
- Restricciones de licencia para uso comercial: Apache 2.0 permite uso comercial; verificar los terminos del asset pre-cuantizado del proveedor, no cubiertos en esta ficha.
- Notas de reproduccion: el template del modelo fija transformers 5.7.0 y torch 2.10.0; `aimet-onnx` no tiene wheel para aarch64/CP312; la descarga del asset de 9,39 GB puede estancarse al ~70% en el descargador integrado y requiere descarga reanudable (HTTP Range).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anguoyang/internvl3.5-2b-qcs6490
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-2B
- Leaderboard qcs-bench: https://github.com/anguoyang/qcs-bench
- Issue de aclaracion del mantenedor: https://github.com/qualcomm/ai-hub-models/issues/369
- Solicitudes de evaluacion: https://forwarddeployedge.com/solutions/evaluation/
