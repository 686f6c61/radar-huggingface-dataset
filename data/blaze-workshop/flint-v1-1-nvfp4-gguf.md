# Blaze-Workshop/Flint-v1.1-NVFP4-GGUF

## Resumen

Flint-v1.1-NVFP4-GGUF es una conversión al formato GGUF del modelo RecursiveSI/flint-v1.1-nvfp4, publicada por el usuario Blaze-Workshop. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 39.785 millones de parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, según indica la model card. La conversión emplea un esquema de cuantización NVFP4 de solo pesos (W4A16_NVFP4) que reduce el peso del repositorio a 22,9 GB, lo que facilita su despliegue en entornos con memoria limitada.

El modelo se distribuye bajo licencia Apache 2.0 e incluye la plantilla de chat oficial (chat_template.jinja) embebida en el archivo GGUF. Está etiquetado como compatible con endpoints y orientado a generación de texto conversacional. La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de casi 40.000 millones de parámetros en hardware de consumo gracias a la cuantización de 4 bits, manteniendo solo una fracción reducida de parámetros activos por token.

No obstante, la información pública disponible es muy escasa: la model card original no detalla la longitud de contexto, los idiomas soportados, la composición del dataset de entrenamiento ni resultados de benchmarks. Esta ficha refleja únicamente los datos verificables y marca explícitamente como "no disponible" todo aquello que no aparece en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), clase FlintForCausalLM |
| Parametros totales | 39.785.323.896 (≈39,8B) |
| Parametros activos | ≈2.500 millones (2,5B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, solo pesos; file_type=39) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único Flint-v1.1-NVFP4.gguf, 22.912.367.424 bytes / 21,34 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) identificado en la model card como `FlintForCausalLM`, con 39,8B parámetros totales y 2,5B activos por token. Esta proporción de activación (aproximadamente un 6 % del total) es característica de los diseños MoE dispersos, que buscan reducir el coste computacional por token manteniendo una gran capacidad de parámetros. La model card menciona la etiqueta "KineT-rex", presumiblemente asociada a la familia o al método de entrenamiento, pero no se aporta documentación técnica sobre su significado.

Esta ficha corresponde a una conversión de cuantización, no a un entrenamiento nuevo: el repositorio Blaze-Workshop toma los pesos NVFP4 de RecursiveSI/flint-v1.1-nvfp4 y los reempaqueta en GGUF con esquema W4A16 (pesos de 4 bits, activaciones de 16 bits). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, según el pipeline declarado (text-generation) y la plantilla de chat embebida.
- Razonamiento y generación de contenido general, implícito en un modelo de 39,8B parámetros, aunque no se documentan capacidades específicas.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que sugiere integración con infraestructuras de servicio de inferencia.
- Soporte de la plantilla de chat oficial mediante chat_template.jinja incluida en el GGUF.
- Parámetros de muestreo recomendados por el autor: temperature=1.0, top_p=0.95, top_k=20, min_p=0.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Tool calling, function calling, modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en hardware de consumo: gracias a la cuantización NVFP4 y a sus 2,5B parámetros activos, el modelo puede ejecutarse en GPUs con 24 GB de VRAM (por ejemplo, RTX 4090) usando llama.cpp u Ollama, algo inviable con los pesos originales de mayor precisión.
- Asistentes conversacionales locales: la plantilla de chat embebida y el formato GGUF permiten montar un chatbot multi-turno en estaciones de trabajo sin conexión a servicios en la nube.
- Prototipado rápido de aplicaciones de texto: al ser compatible con endpoints y con runtimes GGUF estándar, sirve para validar pipelines de generación antes de escalar a infraestructura mayor.
- Investigación sobre cuantización: el repositorio es útil para estudiar el impacto del esquema W4A16_NVFP4 en la calidad de un MoE de 39,8B frente a los pesos de origen.
- Generación de texto en entornos con restricciones de memoria: el archivo único de 21,34 GiB cabe en sistemas con 24 GB de RAM/VRAM combinados, permitiendo inferencia en portátiles de gama alta.
- Evaluación comparativa de MoE dispersos: con solo un 6 % de parámetros activos, es adecuado para experimentos de eficiencia computacional frente a modelos densos de tamaño similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las páginas de RecursiveSI/flint-v1.1 y RecursiveSI/flint-v1.1-nvfp4 para consultar benchmarks, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 22-23 GB para cargar el archivo GGUF completo (21,34 GiB) más overhead de contexto y KV cache.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB); en GPUs de 24 GB el margen es ajustado y limita la longitud de contexto.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB), con contexto reducido; no cabe en GPUs de 16 GB o menos sin offloading a RAM.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; la etiqueta endpoints_compatible sugiere también servidores de inferencia con soporte GGUF.
- Latencia y throughput: no disponibles. Al activar solo 2,5B parámetros por token, se espera un throughput superior al de un modelo denso de 39,8B, pero no se aportan mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas (contexto, idiomas) que permitan una comparación rigurosa con alternativas. La model card no identifica modelos comparables. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- Información técnica muy limitada: se desconoce la longitud de contexto, los idiomas soportados y la composición del entrenamiento, lo que dificulta evaluar su idoneidad para producción.
- Sin benchmarks publicados en la información disponible: no es posible verificar la calidad del modelo ni el impacto de la cuantización NVFP4 en tareas concretas.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan medidas de mitigación.
- Sesgos: no documentados por el autor; al no conocerse el dataset de entrenamiento, no pueden evaluarse sesgos conocidos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base RecursiveSI/flint-v1.1-nvfp4 y de los datos de entrenamiento originales.
- Cuantización de 4 bits: puede degradar la precisión frente a los pesos originales, especialmente en tareas de razonamiento matemático o código; no hay evaluaciones que lo cuantifiquen.
- Repositorio con 0 descargas y 3 likes en el momento de la consulta: ecosistema de validación muy reducido, lo que implica menor probabilidad de que la conversión haya sido probada por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Blaze-Workshop/Flint-v1.1-NVFP4-GGUF
- Modelo base (NVFP4): https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4
- Modelo de origen (referencia de benchmarks): https://huggingface.co/RecursiveSI/flint-v1.1
