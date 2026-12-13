# Cortex-SuperLab/Cortex-001nano-onnx

## Resumen

Cortex-001nano-onnx es la exportación a formato ONNX del modelo Cortex-001nano, publicado por el colectivo Cortex-SuperLab. Se trata de un modelo de generación de texto de tipo transformer con arquitectura derivada de la familia Llama (según la etiqueta `llama` del repositorio), empaquetado específicamente para su uso con Transformers.js tanto en navegador como en Node.js. El repositorio contiene únicamente un artefacto cuantizado en int8 dinámico (q8) de aproximadamente 440 MB, dentro de un repo de 0,5 GB.

El modelo base, Cortex-001nano, no dispone de model card pública en la información consultada, por lo que no se conocen detalles sobre su entrenamiento, número de parámetros, composición del dataset ni licencia. La relevancia de esta exportación radica en que permite ejecutar inferencia de un modelo Llama directamente en el cliente (navegador o entorno Node) sin necesidad de infraestructura de servidor GPU, lo que habilita casos de uso de privacidad y despliegue en el borde.

La información disponible sobre este modelo es extremadamente limitada: no hay datos de benchmarks, idiomas soportados, licencia ni especificaciones técnicas detalladas más allá de lo que indica la propia model card del export ONNX. Esta ficha refleja fielmente lo que se puede verificar y marca como "no disponible" todo aquello que no consta en las fuentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según etiqueta del repo); detalles no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 dinámico (q8) en ONNX; único artefacto publicado |
| Idiomas soportados | no disponible (el ejemplo de la model card usa francés) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), con KV cache |
| Tamaño del artefacto | ~440 MB (repo total 0,5 GB) |
| Librería de despliegue | transformers.js |
| Modelo base | Cortex-SuperLab/Cortex-001nano |

## Arquitectura y entrenamiento

La única información verificable es que el modelo base se etiqueta como `llama` y que la exportación es un transformer estándar convertido a ONNX con cuantización int8 dinámica y soporte de KV cache. No se dispone de datos sobre el número de capas, dimensión oculta, número de cabezas de atención, vocabulario ni función de activación.

Respecto al entrenamiento, no hay información pública en las fuentes consultadas sobre el número de tokens, la composición del dataset, si se aplicaron técnicas de RLHF, DPO o instrucción tuning, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. El proceso de exportación a ONNX con cuantización dinámica int8 es la única transformación documentada, y su objetivo es reducir el peso del modelo para facilitar su carga en entornos con recursos limitados como navegadores.

## Capacidades

- Generación de texto autoregresiva, según la pipeline `text-generation` declarada.
- Inferencia en navegador y en Node.js mediante Transformers.js, sin backend de servidor.
- Soporte de KV cache en el grafo ONNX, lo que permite generación incremental token a token.
- Capacidades multilingües: no confirmadas; el ejemplo de la model card emplea una frase en francés, pero no se documenta el conjunto de idiomas.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Capacidades de visión, audio o modo thinking: no disponibles.

## Casos de uso

- Generación de texto en el navegador: el modelo puede cargarse con Transformers.js y ejecutar inferencia local en el cliente, sin enviar datos a un servidor, lo que resulta adecuado para aplicaciones donde la privacidad del texto es crítica.
- Autocompletado y sugerencias en formularios web: dado su tamaño reducido (~440 MB en q8) y su integración con la API de pipeline, puede emplearse para sugerir texto mientras el usuario escribe en una aplicación web.
- Prototipado rápido de aplicaciones de chat: al ejecutarse en Node.js con una sola dependencia (`@huggingface/transformers`), permite montar un servidor de generación de texto sin GPU ni infraestructura de inferencia dedicada.
- Educación y demos interactivas: su despliegue en navegador facilita tutoriales y demos de generación de texto que funcionan sin conexión a un backend, reduciendo costes de hosting.
- Procesamiento de texto en el borde (edge computing): en dispositivos con recursos limitados donde no es viable desplegar un servidor de inferencia, el modelo puede ejecutarse localmente para tareas de generación acotada.
- Filtrado y clasificación ligera de texto: aunque no está entrenado específicamente para ello, la generación condicionada por prompt puede emplearse en tareas simples de reescritura o normalización de texto dentro de pipelines ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el artefacto q8 ocupa ~440 MB, por lo que la huella de memoria en CPU/GPU rondaría ese orden de magnitud más el overhead del runtime y la KV cache.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución en CPU (navegador/Node), por lo que no requiere GPU.
- ¿Cabe en GPU de consumo? Sí, por tamaño del artefacto, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: Transformers.js (navegador y Node.js) es la vía documentada. No consta soporte oficial para vLLM, llama.cpp, Ollama ni TGI con este artefacto ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia, tamaño o tarea con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Información muy escasa: no hay model card del modelo base, ni datos de entrenamiento, benchmarks, licencia o idiomas, lo que impide evaluar su calidad y adecuación para producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue comercial.
- Riesgo de alucinación: inherente a los modelos generativos; sin datos de evaluación no puede cuantificarse.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: desconocidas; el ejemplo en francés no implica soporte multilingüe verificado.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día, lo que sugiere un artefacto recién publicado y sin validación comunitaria.
- El artefacto es únicamente ONNX q8; no se ofrecen pesos en safetensors ni otras precisiones en este repositorio.

## Enlaces

- Hugging Face (export ONNX): https://huggingface.co/Cortex-SuperLab/Cortex-001nano-onnx
- Modelo base: https://huggingface.co/Cortex-SuperLab/Cortex-001nano
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
