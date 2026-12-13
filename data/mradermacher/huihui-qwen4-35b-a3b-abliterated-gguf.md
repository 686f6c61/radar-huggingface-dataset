# mradermacher/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-GGUF es la versión cuantizada en formato GGUF del modelo huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, un derivado de la familia Qwen4 con arquitectura de mezcla de expertos (MoE) y 35 mil millones de parámetros nominales. La cuantización la ha realizado mradermacher, un conocido publicador de versiones GGUF de modelos abiertos, manteniendo la licencia Apache 2.0 del modelo original. El sufijo "abliterated" indica que se ha aplicado una técnica de eliminación de la dirección de rechazo (refusal direction) en el espacio de activaciones, lo que produce un modelo "descensurado" que responde a peticiones que el modelo base rechazaría.

El modelo resuelve el problema de ejecutar un MoE de gran tamaño en hardware de consumo mediante cuantizaciones que van desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), además de incluir los ficheros mmproj necesarios para el procesamiento multimodal (visión). Con 56.376.690.560 parámetros totales en safetensors y aproximadamente 3 mil millones de parámetros activos por token según la nomenclatura A3B, ofrece un equilibrio entre capacidad y coste computacional por inferencia.

Es relevante ahora porque permite desplegar localmente un modelo multimodal de gran escala con la censura suprimida, algo útil para investigación sobre alineación, red teaming y generación de contenido sin restricciones, aunque con implicaciones éticas y de seguridad que deben considerarse cuidadosamente antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, derivada de Qwen4 |
| Parametros totales | 56.376.690.560 (dato real de safetensors) |
| Parametros activos | Aproximadamente 3 mil millones (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Inglés (según model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 56,4 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token. La variante "abliterated" se obtiene mediante una modificación post-entrenamiento que identifica y elimina la dirección de activación asociada al rechazo de peticiones, técnica conocida como abliteration. Esto no requiere reentrenamiento completo, sino una intervención sobre los pesos o activaciones del modelo original.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original Qwen4, ya que la model card proporcionada solo documenta la cuantización. La inclusión de ficheros mmproj confirma que el modelo conserva capacidades multimodales (visión) del modelo base. La cuantización se ha realizado con llama.cpp, con versiones estáticas y disponibles también en formato imatrix en un repositorio separado.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Procesamiento multimodal de imágenes gracias a los ficheros mmproj incluidos (visión).
- Razonamiento y respuesta a peticiones que el modelo base rechazaría, por la eliminación de la dirección de rechazo.
- Capacidad de seguir instrucciones y mantener conversaciones (tag "conversational").
- Compatible con endpoints (tag "endpoints_compatible").
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües limitadas al inglés según la model card; no se detallan otros idiomas.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar qué tipos de contenido genera un LLM sin la capa de rechazo, comparándolo con el modelo base para analizar sesgos y comportamientos.
- Red teaming y evaluación de robustez: útil para generar prompts adversarios y probar sistemas de moderación frente a respuestas descensuradas.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (36,7 GB) y Q5_K_M (41,6 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta o en configuraciones multi-GPU.
- Generación de contenido creativo sin restricciones temáticas: escritura de ficción, guiones o material que el modelo base podría rechazar por políticas de contenido.
- Análisis de imágenes en local: con los ficheros mmproj, se puede usar para descripción de imágenes y tareas visión-lenguaje sin depender de APIs externas.
- Experimentación con arquitecturas MoE: el modelo sirve para medir el rendimiento real de un MoE de 56B totales y 3B activos en hardware modesto, comparando latencia y calidad entre cuantizaciones.
- Fine-tuning o destilación sobre respuestas sin censura: como generador de datos sintéticos para entrenar modelos más pequeños en dominios donde la censura es un obstáculo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~25,7 GB; Q3_K_M ~29,6 GB; IQ4_XS ~31,8 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Añadir ~1 GB para el mmproj f16 si se usa visión.
- GPU recomendadas: para Q4_K_M o superiores, una RTX 4090 (24 GB) no es suficiente en una sola unidad; se requiere A100 40/80 GB, H100, o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 o 2x RTX 3090 con 48 GB combinados).
- En GPU de consumo: Q2_K (25,7 GB) puede caber en una RTX 4090 con offload parcial a CPU; Q3_K_S (27,9 GB) requiere ajustes de offload. Para ejecución completamente en GPU consumer se necesita al menos 32 GB (RTX 5090 o similar).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. Para el modelo en safetensors se puede usar vLLM o TGI, pero no se documenta en esta ficha.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B activos, el throughput por token debería ser notablemente superior al de un modelo denso de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Multimodal, descensurado |
| Qwen4-35B-A3B (base, sin abliterar) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original con alineación |
| Otros MoE abliterated de la familia Qwen | variable | no disponible | Apache 2.0 | GGUF | Depende del tamaño base |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes. La comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- La abliteration elimina la capa de rechazo, lo que puede producir contenido ofensivo, ilegal o peligroso; no es apto para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S) donde la pérdida de precisión degrada la coherencia.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no documentada; no se debe asumir una ventana grande sin verificar en el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar normativas locales; la responsabilidad recae en el desplegador.
- El repositorio ocupa 413 GB; la descarga de todas las cuantizaciones no es práctica, conviene seleccionar una sola.
- No se documenta soporte de tool calling ni agentes; no asumir estas capacidades sin probarlas.
- La fecha de creación (2026-12-10) es futura respecto a la información habitual; verificar la vigencia del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Huihui-Qwen4-35B-A3B-abliterated-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
