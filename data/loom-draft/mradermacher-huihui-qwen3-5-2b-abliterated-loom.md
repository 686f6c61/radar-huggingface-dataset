# loom-draft/mradermacher-Huihui-Qwen3.5-2B-abliterated-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `mradermacher/Huihui-Qwen3.5-2B-abliterated-GGUF`, en concreto la cuantización `Q4_K_M`. El modelo subyacente es una variante "abliterated" de Qwen3.5-2B, es decir, una versión de 2.000 millones de parámetros a la que se ha eliminado o reducido la dirección de rechazo en las capas de atención/MLP, lo que suaviza las negativas del modelo a responder determinados contenidos.

El interés del artefacto es de ingeniería de runtime más que de modelado: demuestra la ejecución de un GGUF de 2B en GPUs AMD Strix Halo mediante el stack Loom/hrx-system, con resultados de rendimiento medidos frente a llama.cpp ROCm. Es un paquete en estado de borrador (draft runtime), pensado para validar el generador `loom-port` y no para producción estable. El tamaño del repositorio aparece como 0,0 GB y no se documentan idiomas ni pipeline en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según el modelo base); detalles de capas y atención no disponibles |
| Parametros totales | 2B (según el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom` + `model.json`) generado desde GGUF Q4_K_M |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: es una conversión de formato de un GGUF existente. El checkpoint de origen es `mradermacher/Huihui-Qwen3.5-2B-abliterated-GGUF`, una cuantización Q4_K_M de la variante abliterated de Qwen3.5-2B publicada por huihui-ai. La técnica de abliteración consiste en identificar la dirección de activación asociada al rechazo y proyectarla fuera de los pesos, de modo que el modelo responde con menos evasivas; no es un fine-tuning con datos nuevos, sino una modificación ortogonal de los pesos.

La capa añadida por este repositorio es la compilación de kernels y programas Loom mediante `loom-port` (commit `c78994a957`), construidos contra ROCm/hrx-system (`4804a0259e`) con backports de runtime. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), un preset con `max_tokens` de 4.096, concurrencia de una petición y decodificación especulativa marcada como no aplicable (el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo exacto).

## Capacidades

- Generación de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición según el preset del paquete.
- Salida máxima de 4.096 tokens por respuesta (límite del preset `max_tokens`).
- Concurrencia limitada a una petición simultánea.
- Tool calling: estado "no determinado" en la tarjeta del autor.
- Razonamiento / modo thinking: estado "no determinado"; no se confirma soporte de etiquetas think.
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo: estado "no determinado".
- Multilingüismo: no documentado en los metadatos disponibles.

## Casos de uso

- Validación de kernels y runtime Loom en GPUs AMD Strix Halo: el paquete sirve para comprobar que los programas `.loom` generados por `loom-port` producen la misma salida que llama.cpp y para medir throughput de decodificación y prefill en un entorno controlado.
- Prototipado de asistentes locales de bajo consumo: un modelo de 2B en Q4_K_M cabe en memoria unificada de un Strix Halo y permite desplegar un chat local con API compatible con OpenAI sin depender de la nube.
- Evaluación de modelos abliterated: útil para estudiar cómo la eliminación de la dirección de rechazo afecta a la tasa de respuestas y a la calidad en tareas de generación, con un checkpoint pequeño y rápido de iterar.
- Pruebas de integración con Lemonade: el paquete se instala con `lemonade pull` y permite verificar el flujo de descubrimiento y carga de modelos en ese servidor, aunque el runtime publicado aún no lo sirve.
- Generación de texto corta en pipelines de CI: con 4.096 tokens de salida y una sola petición concurrente, encaja en tareas de resumen, clasificación o extracción de campos en documentos de hasta 40k tokens.
- Benchmarking comparativo de motores: las métricas de prefill (hasta 7.079,6 tok/s en documentos de 2k) y decodificación (139,8 tok/s en prompt corto) permiten comparar Loom frente a llama.cpp ROCm en el mismo hardware.

## Benchmarks y rendimiento

Los únicos datos publicados son de rendimiento del runtime, no de calidad del modelo. Medidos en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `b1411` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 139,8 | +8 % |
| Decode tok/s, contexto 2k | 136,8 | +5 % |
| Decode tok/s, contexto 32k | 108,4 | +3 % |
| Prefill tok/s, documento 1k | 6.821,9 | +53 % |
| Prefill tok/s, documento 2k | 7.079,6 | +52 % |
| Prefill tok/s, documento 8k | 6.596,0 | +48 % |
| Prefill tok/s, documento 16k | 5.435,7 | +36 % |
| Prefill tok/s, documento 32k | 4.260,4 | +18 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`) aparecen como "sin evidencia" en la tarjeta.

## Requisitos de hardware

- VRAM estimada: un Q4_K_M de 2B ocupa aproximadamente 1,5-2 GB de pesos; con contexto de 40k tokens y caché KV hay que sumar varios GB adicionales, aunque el paquete está pensado para memoria unificada de APU.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), único dispositivo validado en las mediciones.
- GPU consumer: no hay datos de ejecución en RTX 4090 u otras GPU NVIDIA; el runtime Loom/hrx-system está orientado a ROCm/AMD.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit de `loom-port`), Lemonade (`lemonade pull`), y comparativas con llama.cpp ROCm. No se documenta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: 139,8 tok/s de decodificación en prompt corto y 6.821,9 tok/s de prefill en documento de 1k, según las mediciones del autor en Strix Halo a 85 W.
- Nota de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Huihui-Qwen3.5-2B-abliterated, Loom Q4_K_M) | 2B | 40.960 (preset) | Loom (.loom + model.json) | MIT | Runtime draft, solo AMD Strix Halo validado |
| mradermacher/Huihui-Qwen3.5-2B-abliterated-GGUF | 2B | no disponible | GGUF | MIT | Checkpoint de origen, ejecutable en llama.cpp |
| Qwen3.5-2B (upstream) | 2B | no disponible | safetensors/GGUF | no disponible | Modelo original sin abliterar; soporta imagen según la tarjeta |
| Otros GGUF de 2B en llama.cpp ROCm | 2B | variable | GGUF | variable | Referencia de rendimiento usada en el benchmark (+3 % a +53 % a favor de Loom) |

No se dispone de datos de calidad comparativos entre la variante abliterated y el modelo original en la información proporcionada.

## Limitaciones y advertencias

- Paquete en estado de borrador: el runtime publicado (hrx-loom 0.3.0, Lemonade) no puede servirlo; requiere compilar `loom-serve` desde un commit concreto.
- Las puertas de corrección (`kernel_tests`, `golden`, `compare`) no tienen evidencia registrada, por lo que no hay garantía de equivalencia numérica con llama.cpp.
- La abliteración reduce el rechazo del modelo, lo que aumenta el riesgo de generar contenido inapropiado o inseguro; no se documenta ninguna evaluación de seguridad.
- Riesgo de alucinación propio de un modelo de 2B, agravado por la cuantización Q4_K_M.
- Concurrencia limitada a una petición y salida máxima de 4.096 tokens, insuficientes para cargas de producción con múltiples usuarios.
- Sin soporte de imagen en Loom aunque el modelo upstream sí lo tenga.
- Tool calling, razonamiento y muestreo sin determinar en la tarjeta.
- Idiomas soportados no documentados; no se puede asumir buen rendimiento en castellano sin evaluarlo.
- Licencia MIT en el paquete, pero conviene verificar la licencia del checkpoint base y del modelo Qwen3.5 original antes de uso comercial.
- El tamaño del repositorio figura como 0,0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o que la medición es incorrecta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.5-2B-abliterated-loom
- Checkpoint base GGUF: https://huggingface.co/mradermacher/Huihui-Qwen3.5-2B-abliterated-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50191589772
