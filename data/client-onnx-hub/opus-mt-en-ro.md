# client-onnx-hub/opus-mt-en-ro

## Resumen

`client-onnx-hub/opus-mt-en-ro` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-ro`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo realiza traducción inglés a rumano y pertenece a la familia Marian NMT, una arquitectura transformer encoder-decoder entrenada específicamente para tareas de traducción neuronal.

El repositorio no contiene pesos nuevos ni un entrenamiento propio: es un espejo de artefactos de inferencia (grafos ONNX y ficheros de tokenizador) empaquetado para su uso con `@huggingface/transformers` (Transformers.js). Incluye variantes cuantizadas `q8` (INT8 para WASM/CPU) y `fp16` (para WebGPU), lo que permite ejecutar traducción inglés-rumano directamente en el navegador o en entornos cliente sin backend de Python.

Su relevancia radica en la facilidad de despliegue: al estar en formato ONNX y con cuantización INT8, el modelo ocupa una fracción de los 0,4 GB del repositorio y puede ejecutarse en dispositivos con recursos limitados, algo útil para aplicaciones web de traducción offline, extensiones de navegador o pipelines edge.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q8 (INT8), fp16 |
| Idiomas soportados | inglés (en) y rumano (ro) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-en-ro`, un sistema de traducción neuronal basado en la arquitectura Marian, un transformer encoder-decoder con atención estándar diseñado para traducción automática. Marian fue desarrollado por el grupo de investigación de la Universidad de Helsinki y se entrenó sobre corpus paralelos del proyecto OPUS, que agrega datos de múltiples fuentes (entre ellas OpenSubtitles, EUROPARL, corpus de la UE y otros dominios).

No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La innovación principal de este repositorio concreto no está en el entrenamiento, sino en la conversión a ONNX con grafos de decodificador fusionados y deduplicados cuando corresponde, junto con la cuantización a INT8 y FP16 para inferencia en cliente.

## Capacidades

- Traducción automática de inglés a rumano, tanto de frases sueltas como de párrafos.
- Generación de texto condicionada a la tarea de traducción (pipeline `translation`).
- Ejecución en navegador mediante Transformers.js con backend WASM/CPU (`q8`) o WebGPU (`fp16`).
- No incluye soporte documentado de tool calling, function calling ni agentes.
- No incluye capacidades multimodales (visión, audio) ni modo de razonamiento extendido.
- Capacidad multilingüe limitada a la pareja inglés-rumano.

## Casos de uso

- Traducción en aplicaciones web sin backend: integración con Transformers.js para traducir contenido inglés a rumano directamente en el navegador del usuario, sin enviar texto a un servidor y con la variante `q8` para CPU/WASM.
- Extensiones de navegador: traducción de páginas o fragmentos seleccionados en tiempo real usando el modelo ONNX empaquetado localmente.
- Atención al cliente multilingüe en entornos rumanos: normalización de consultas en inglés recibidas por equipos internacionales antes de pasarlas a un sistema en rumano.
- Localización de contenido estático: traducción por lotes de cadenas de interfaz o documentación inglesa a rumano en pipelines de build, aprovechando la licencia Apache 2.0.
- Procesamiento edge o dispositivos con recursos limitados: despliegue en Raspberry Pi o portátiles modestos gracias a la cuantización INT8.
- Prototipado rápido de sistemas de traducción: uso como baseline en experimentos de evaluación de calidad de traducción o en comparativas con modelos más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,4 GB, por lo que la variante `q8` es apta para entornos con muy poca memoria (inferencia en CPU/WASM).
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU, ejecutable en GPUs integradas o dedicadas de navegadores modernos.
- Cabe en GPU de consumo: sí, en cualquier GPU con soporte WebGPU o en CPU con WASM.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con backend ONNX Runtime; también puede cargarse con ONNX Runtime directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| `client-onnx-hub/opus-mt-en-ro` | Marian transformer | en→ro | no disponible | apache-2.0 | ONNX (q8, fp16) |
| `Helsinki-NLP/opus-mt-en-ro` | Marian transformer | en→ro | no disponible | apache-2.0 | PyTorch/safetensors |
| `Helsinki-NLP/opus-mt-en-ROMANCE` | Marian transformer | en→varias lenguas romances | no disponible | apache-2.0 | PyTorch/safetensors |

La diferencia clave frente al modelo original de Helsinki-NLP es el formato: este repositorio ofrece artefactos ONNX cuantizados listos para inferencia en cliente, mientras que el original está orientado a PyTorch en servidor. Frente a `opus-mt-en-ROMANCE`, este modelo es monolingüe en el destino (solo rumano), lo que suele implicar mayor especialización pero menor cobertura.

## Limitaciones y advertencias

- Solo traduce de inglés a rumano; no soporta la dirección inversa ni otros pares de idiomas.
- La cuantización INT8 (`q8`) puede introducir una ligera pérdida de calidad respecto a los pesos originales en FP32.
- Riesgo de alucinación y de traducciones literales en dominios muy específicos (técnico, jurídico, jerga) por el entrenamiento sobre corpus generales de OPUS.
- No hay información sobre sesgos documentados ni evaluación de calidad en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la atribución exigida al modelo original de Helsinki-NLP.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documenta la longitud máxima de secuencia soportada; traducciones de documentos largos pueden requerir troceado manual.
- Al ser un espejo de artefactos ONNX, la responsabilidad sobre la calidad del modelo subyacente recae en el repositorio upstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-ro
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-ro
- Transformers.js: https://huggingface.co/docs/transformers.js
