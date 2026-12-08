# hex-community/qwen4-35b-a3b-vision

## Resumen

Qwen4 35B-A3B Vision es una conversión del modelo Qwen4 35B-A3B del equipo Qwen (Alibaba) al formato HNF v10, empaquetada por el usuario hex-community para su uso con el motor de inferencia local Héctor (C++/CUDA). Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, capaz de procesar texto e imágenes como entrada y generar texto como salida.

El modelo original resuelve tareas multimodales de imagen-a-texto manteniendo la eficiencia computacional propia de una arquitectura MoE: al activar solo 3B parámetros por token, el coste de inferencia se aproxima al de un modelo denso de ese tamaño, mientras que la capacidad representacional corresponde a los 35B totales. La conversión a HNF v10 incluye la torre de visión y aplica cuantización calibrada por experto.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue local: no es un modelo nuevo entrenado desde cero, sino un repackaging cuantizado del Qwen4 35B-A3B oficial, con una fidelidad declarada del 90,6 % en la predicción del siguiente token respecto a la implementación de referencia en transformers con cómputo fp32. El repositorio ocupa 36 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal, texto e imagen a texto |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HQ8 (mayoría del texto), HQ52 (proyecciones down de expertos en 40 capas), HQ44 (expertos), calibración por importancia de experto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | HNF v10 (contenedor propietario del motor Héctor); no safetensors ni GGUF |
| Tamano del repositorio | 36,0 GB (fichero `qwen4-35b-a3b-hq4-vision.v10.hnf` de 36,03 GB) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-12-08 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, según declara el autor de la conversión. Incorpora una torre de visión que permite la entrada de imágenes junto con texto, con salida exclusivamente textual. No se dispone de información detallada sobre el número de capas, dimensión de los expertos, número de expertos por capa ni mecanismo de enrutamiento, más allá de la mención a 40 capas con proyecciones `down` por experto.

En cuanto al entrenamiento, esta ficha no aporta datos propios: el repositorio es una conversión de pesos, no un reentrenamiento. No se especifican tokens de entrenamiento, composición del dataset, ni si el modelo original empleó RLHF o DPO. La innovación técnica destacable de este artefacto es la cuantización calibrada por experto: los expertos se almacenan en HQ44, las proyecciones `down` de los 40 capas en HQ52 y el resto del texto mayoritariamente en HQ8, con una calibración basada en la importancia de cada experto. El tokenizador, la plantilla de chat y las marcas de chat se almacenan dentro del propio fichero HNF.

## Capacidades

- Generación de texto a partir de entradas multimodales (texto e imagen), con pipeline `image-text-to-text`.
- Comprensión de imágenes integrada mediante torre de visión incluida en el contenedor.
- Razonamiento y generación de texto heredados del modelo base Qwen4 35B-A3B.
- Eficiencia de inferencia propia de MoE: solo 3B parámetros activos por token.
- Ejecución local mediante el motor Héctor (C++/CUDA), sin dependencia de frameworks Python en tiempo de inferencia.
- Plantilla de chat y tokenizador embebidos, lo que facilita el uso conversacional directo.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingües específicas: no disponible en la información proporcionada (se remite a la model card original de Qwen4 35B-A3B).

## Casos de uso

- Descripción y análisis de imágenes en local: el modelo acepta imágenes y genera texto descriptivo o analítico, adecuado para entornos con requisitos de privacidad donde no se quiere enviar datos a la nube, ejecutándose con el motor Héctor en hardware propio.
- Asistencia conversacional multimodal: gracias a la plantilla de chat embebida en el fichero HNF, puede desplegarse como chatbot que recibe capturas, diagramas o fotografías junto con preguntas en lenguaje natural.
- Procesamiento de documentación técnica escaneada: al combinar visión y generación de texto, puede extraer y resumir información de figuras, esquemas o capturas dentro de pipelines internos de documentación.
- Inferencia local con presupuesto de VRAM ajustado: al activar solo 3B parámetros por token, el coste por token se mantiene contenido frente a un modelo denso de 35B, lo que permite servir la carga en una sola GPU de gama alta o en varias consumer con cuantización HQ.
- Evaluación de motores de inferencia alternativos: útil para investigadores que comparan el rendimiento del motor Héctor frente a vLLM o llama.cpp sobre el mismo modelo base, midiendo fidelidad (90,6 % de coincidencia de siguiente token) y throughput.
- Prototipado de aplicaciones de visión por computador con LLM: integrable en scripts C++/CUDA que necesiten un modelo multimodal sin pila Python, por ejemplo en robótica o sistemas embebidos con GPU.
- Reproducción de investigación sobre cuantización: el esquema HQ8/HQ52/HQ44 calibrado por experto sirve como caso de estudio para medir el impacto de la cuantización selectiva en modelos MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento declarado por el autor es una métrica de fidelidad:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia del siguiente token más probable vs. implementación oficial (transformers, fp32) | 90,6 % | Teacher-forced, 3.591 posiciones, 35,14 GB de pesos de texto |

Esta métrica mide la fidelidad de la cuantización respecto al modelo original, no la calidad de las respuestas en tareas concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero HNF ocupa 36,03 GB, por lo que se necesita al menos ese espacio en memoria de GPU (o en memoria unificada) para cargar los pesos completos; no se especifica overhead adicional del motor.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, encaja en GPUs con 40-48 GB o más (A100 40/80 GB, H100, L40S 48 GB) y en configuraciones multi-GPU consumer.
- ¿Cabe en GPU consumer? Con 36 GB de pesos, no cabe en una RTX 4090 (24 GB) en una sola tarjeta; requeriría reparto entre varias GPUs o una GPU con memoria unificada de gran capacidad. No se confirma soporte de offloading.
- Opciones de despliegue: exclusivamente el motor Héctor, versión `engine-2026.12.08` o posterior, mediante el comando `helios_runtime --model qwen4-35b-a3b-hq4-vision.v10.hnf --ctx auto`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al usar el formato propietario HNF v10.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| hex-community/qwen4-35b-a3b-vision (esta ficha) | 35B | 3B | no disponible | HNF v10 | Apache 2.0 | Motor Héctor |
| Qwen/Qwen4-35B-A3B (original) | 35B | 3B | no disponible | safetensors (presumible) | Apache 2.0 | transformers, vLLM, etc. |
| Alternativas de mismo tamano y tarea | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es contra el modelo base original: misma arquitectura y parámetros, pero distinto formato (HNF v10 frente a safetensors), distinta cuantización (HQ8/HQ52/HQ44 frente a precisión completa) y distinto ecosistema de despliegue (Héctor frente a transformers/vLLM). No se dispone de datos para comparar con otros modelos MoE multimodales de la competencia.

## Limitaciones y advertencias

- Es una conversión cuantizada, no un modelo nuevo: la calidad final depende de la fidelidad del 90,6 % declarado y puede degradarse en tareas sensibles a errores de cuantización.
- Dependencia total del motor Héctor: no es utilizable con vLLM, llama.cpp, Ollama, TGI ni transformers, lo que limita su portabilidad y el soporte de la comunidad.
- El formato HNF v10 es propietario y solo lo soporta la release `engine-2026.12.08` o posterior; versiones anteriores no cargarán el fichero.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin consultar la model card original.
- Idiomas soportados no disponibles en esta ficha; se remite a la documentación de Qwen4 35B-A3B.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de sesgo o robustez para esta conversión.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original y del motor Héctor por separado.
- La model card no detalla limitaciones específicas de la torre de visión (resolución de imagen, tipos de imagen soportados), por lo que deben consultarse en la documentación del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hex-community/qwen4-35b-a3b-vision
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Héctor: https://github.com/andres-agv/Hector-engine-v1.1
