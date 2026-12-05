# AmberHeart/Uni-MOPD-Teacher-GUI

## Resumen

Uni-MOPD-Teacher-GUI es un especialista en GUI grounding (localización de elementos en capturas de pantalla) desarrollado por AmberHeart como parte del banco de modelos Uni-MOPD. Se trata de uno de los cinco especialistas de dominio que componen dicho banco, todos ellos post-entrenados a partir del mismo checkpoint base: Qwen3-VL-30B-A3B-Instruct, un modelo vision-lenguaje con arquitectura mixture-of-experts (MoE) e instrucciones.

El modelo resuelve un problema concreto: dada una captura de pantalla y una descripción de elemento (o una instrucción en lenguaje natural), localizar el elemento objetivo y devolver una acción de clic en formato JSON con coordenadas normalizadas entre 0 y 1000. Es relevante porque forma parte de una metodología de destilación multi-profesor on-policy (MOPD) que integra especialistas de distintos dominios en un único modelo unificado, y este especialista representa la rama de GUI grounding de ese banco.

Con 31.070.754.032 parámetros totales (arquitectura MoE con aproximadamente 3B activos por token, según el nombre del modelo base), pesos en bfloat16 distribuidos en 14 shards de safetensors y licencia Apache 2.0, el modelo está pensado para integrarse en pipelines de automatización de interfaces gráficas y agentes de interacción con aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje con mixture-of-experts (Qwen3-VL-30B-A3B) |
| Parametros totales | 31.070.754.032 |
| Parametros activos | Aproximadamente 3B (según denominación A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (14 shards, bfloat16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base Qwen3-VL-30B-A3B-Instruct: un transformer multimodal con mezcla de expertos (MoE) que procesa entradas de imagen y texto para generar respuestas. Al compartir arquitectura y vocabulario con el resto de especialistas del banco, permite tanto la fusión en espacio de pesos como la destilación a nivel de token.

El entrenamiento sigue la receta Uni-MOPD descrita en el paper: cada especialista se post-entrena desde el mismo checkpoint base por su propia ruta de dominio, terminando con aprendizaje por refuerzo (RL) específico del dominio de GUI grounding. El modelo resultante lidera su propio dominio entre los cinco especialistas del banco. La metodología Uni-MOPD combina un "strong start" (fusión uniforme sin entrenamiento de los especialistas) con una receta simple de destilación multi-profesor on-policy con muestreo uniforme de dominios y KL inversa de vocabulario completo. No se dispone de detalles sobre el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- GUI grounding: localización de elementos en capturas de pantalla a partir de una descripción del elemento o de una instrucción en lenguaje natural.
- Generación de acciones de clic en JSON con coordenadas normalizadas (enteros de 0 a 1000) y metadatos de acción (nombre, botón, tipo de clic).
- Razonamiento breve previo a la acción: el modelo produce una explicación concisa de la ubicación del elemento antes de emitir el JSON.
- Comprensión de imágenes de interfaz de usuario (capturas de pantalla de aplicaciones y sistemas).
- Soporte de dos modos de prompt: grounding por descripción de elemento y grounding por instrucción en lenguaje natural.
- Capacidades heredadas del modelo base Qwen3-VL-30B-A3B-Instruct en visión-lenguaje (no detalladas específicamente para este especialista).
- No se documenta soporte explícito de tool calling, agentes multi-paso ni modo thinking en la información disponible.

## Casos de uso

- Automatización de pruebas de interfaz: el modelo puede localizar botones y campos en capturas de pantalla durante pruebas end-to-end, generando clics con coordenadas normalizadas que el framework de testing traduce a eventos reales.
- Agentes de automatización de escritorio: integrado en un bucle de captura de pantalla y ejecución de acciones, permite a un agente identificar y pulsar elementos descritos en lenguaje natural para completar tareas repetitivas.
- Asistentes de accesibilidad: a partir de una instrucción del usuario, el modelo localiza el control relevante en la pantalla y facilita la interacción para personas con dificultades motoras o visuales.
- RPA (automatización robótica de procesos) sobre aplicaciones legacy: al no depender de selectores DOM, el modelo puede operar sobre aplicaciones sin API accesible identificando elementos visualmente.
- Generación de datasets de grounding: el especialista puede etiquetar capturas de pantalla con coordenadas de clic para entrenar modelos de grounding más pequeños o para aumentar datos de entrenamiento.
- Soporte a agentes conversacionales con capacidad de actuar sobre la pantalla: el modelo traduce una orden del usuario en una acción de clic concreta, habilitando asistentes que ejecutan tareas en el escritorio.
- Extracción de flujos de interacción: a partir de secuencias de capturas, el modelo puede identificar los elementos implicados en cada paso de un proceso y documentar el flujo de una aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 62 GB solo para pesos (31.070.754.032 parámetros × 2 bytes), más memoria para activaciones y caché KV.
- GPU recomendadas para bfloat16: A100 80GB, H100 80GB o configuraciones multi-GPU (por ejemplo, 2× A100 40GB con paralelismo de tensor).
- En GPU de consumo: no cabe en bfloat16 en una RTX 4090 (24 GB). Sería necesaria cuantización (no publicada en el repositorio) o descarga parcial de expertos para reducir la huella.
- Opciones de despliegue: transformers (librería indicada en el repositorio), vLLM y TGI para servir el modelo, sujeto a soporte de la arquitectura qwen3_vl_moe en cada framework.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Uni-MOPD-Teacher-GUI | 31.070.754.032 (MoE, ~3B activos) | No disponible | Apache 2.0 | Hugging Face, ModelScope |
| Qwen3-VL-30B-A3B-Instruct (base) | ~30B (MoE, ~3B activos) | No disponible | No disponible en la información | Hugging Face |
| Uni-MOPD (estudiante unificado) | No disponible | No disponible | Apache 2.0 (según repositorio del banco) | Hugging Face, ModelScope |

El modelo base Qwen3-VL-30B-A3B-Instruct es la referencia directa: mismo tamaño y arquitectura, pero sin el post-entrenamiento específico de GUI grounding. El estudiante Uni-MOPD integra los cinco dominios en un único modelo, mientras que este especialista está optimizado únicamente para GUI grounding. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Especialista de dominio único: está entrenado para GUI grounding y no se documenta su rendimiento en otras tareas de visión-lenguaje.
- Riesgo de alucinación en coordenadas: el modelo puede emitir clics sobre elementos inexistentes o mal localizados, especialmente en interfaces densas o con elementos visualmente similares.
- Dependencia de la normalización: las coordenadas se expresan en el rango 0-1000 relativo a la captura completa; recortes o escalados de la imagen pueden degradar la precisión.
- Idiomas soportados no documentados: no se especifica qué lenguas maneja en las instrucciones en lenguaje natural.
- Longitud de contexto no disponible: no se puede garantizar el manejo de capturas de alta resolución o secuencias largas sin verificación empírica.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-VL-30B-A3B-Instruct, cuyos términos no se detallan en la información disponible.
- Requisitos de memoria elevados: 62 GB en bfloat16 dificultan el despliegue en hardware de consumo sin cuantización.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión en conjuntos de evaluación de GUI grounding en la información disponible.
- Fecha de creación futura (2026-11-13): conviene verificar la vigencia y el soporte del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-GUI
- Paper: https://arxiv.org/abs/2611.34397
- Código: https://github.com/AmberHeart/Uni-MOPD
- Página del proyecto: https://amberheart.github.io/Uni-MOPD/
- Colección en Hugging Face: https://huggingface.co/collections/AmberHeart/uni-mopd
- Colección en ModelScope: https://modelscope.cn/collections/AmberHeart/Uni-MOPD
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
- Modelo unificado Uni-MOPD: https://huggingface.co/AmberHeart/Uni-MOPD
- Fusión Uni-MOPD-Merge: https://huggingface.co/AmberHeart/Uni-MOPD-Merge
- Especialista STEM: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-STEM
- Especialista VQA: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-VQA
- Especialista OCR: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-OCR
- Especialista OCR-Bank2: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-OCR-Bank2
- Especialista Embodied: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-Embodied
