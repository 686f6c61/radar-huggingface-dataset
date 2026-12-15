# kanweishui/sst2-distilbert-onnx

## Resumen

`sst2-distilbert-onnx` es un modelo de clasificación de sentimiento binaria publicado por el usuario `kanweishui`, consistente en un ajuste fino de `distilbert-base-uncased` sobre el subconjunto SST-2 del benchmark GLUE y exportado a formato ONNX para su ejecución en el navegador mediante Transformers.js. El modelo devuelve dos etiquetas, `NEGATIVE` y `POSITIVE`, y está pensado para inferencia ligera en cliente (navegador o Node.js) sin necesidad de backend.

Se trata de un experimento de curso sobre ajuste fino y despliegue de transformers, no de un modelo de propósito general. El repositorio ocupa apenas 0,1 GB e incluye un único artefacto ONNX cuantizado dinámicamente a uint8 (67,4 MB). Su relevancia es práctica: sirve como ejemplo reproducible de un pipeline completo de fine-tuning en CPU, exportación a ONNX y consumo desde JavaScript con la librería `@huggingface/transformers`.

Al estar basado en DistilBERT (arquitectura transformer encoder de 6 capas), el modelo es muy pequeño y rápido, pero sus capacidades se limitan estrictamente a clasificación de sentimiento en inglés con entradas cortas (longitud máxima de secuencia de 64 tokens durante el entrenamiento).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas) |
| Parametros totales | 66 millones (distilbert-base-uncased) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima usada en entrenamiento); límite arquitectónico de DistilBERT: 512 tokens |
| Tipos de cuantizacion | ONNX dynamic uint8 (q8); se menciona también un export fp32 de 268 MB usado solo para validación local |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 67,4 MB); sin safetensors ni GGUF en el repo |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder destilado de BERT-base con 6 capas y 66 millones de parámetros, al que se añade una cabeza de clasificación binaria. El ajuste fino se realizó sobre 8.000 ejemplos muestreados del split de entrenamiento de SST-2 (el split completo tiene 67.349 ejemplos), con un conjunto de desarrollo de 872 ejemplos. El entrenamiento duró 3 épocas, con batch size 32, learning rate 2e-5, longitud máxima de secuencia 64 y semilla 42, ejecutado en CPU con PyTorch y Transformers 4.57.6.

La exportación a ONNX se validó comparando los logits fp32 con los de PyTorch, con una diferencia absoluta máxima inferior a `1e-6`. El artefacto servido en el repositorio es la versión cuantizada dinámicamente a uint8 (67,4 MB), orientada a inferencia en navegador; el export fp32 de 268 MB se usó únicamente para validación local y no se distribuye. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa; es un ajuste supervisado estándar con pérdida de entropía cruzada.

## Capacidades

- Clasificación de sentimiento binaria en inglés (`NEGATIVE` / `POSITIVE`) sobre textos cortos.
- Inferencia en navegador y en Node.js mediante Transformers.js con `dtype: "q8"`.
- Salida con probabilidades por etiqueta (`top_k` configurable en la pipeline).
- Ejecución en CPU sin GPU, gracias al tamaño reducido del modelo cuantizado.
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés; el vocabulario uncased de DistilBERT no está adaptado a otros idiomas.

## Casos de uso

- Análisis de sentimiento en el cliente: la pipeline de Transformers.js permite clasificar reseñas o comentarios directamente en el navegador, sin enviar datos a un servidor, gracias a los 67,4 MB del ONNX q8.
- Moderación ligera de comentarios: filtrar mensajes negativos en foros o chats en tiempo real con latencia de milisegundos en CPU.
- Procesamiento por lotes de reseñas de producto: clasificar grandes volúmenes de textos cortos en inglés en un pipeline de Node.js o en un worker de navegador.
- Enriquecimiento de formularios web: etiquetar encuestas de satisfacción o feedback de usuarios al vuelo mientras se rellena el formulario.
- Demo educativa de despliegue de transformers: el repositorio sirve como ejemplo reproducible de fine-tuning en CPU, exportación a ONNX y consumo con `@huggingface/transformers@3.8.1`.
- Clasificación de titulares o tuits en inglés: entradas de menos de 64 tokens encajan en la ventana de entrenamiento del modelo.
- Preetiquetado en pipelines de anotación: generar etiquetas preliminares de sentimiento para que anotadores humanos las revisen, reduciendo el coste de etiquetado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo de SST-2 (872 ejemplos):

| Modelo | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| PyTorch fp32 | 0,8945 | 0,8929 | 0,9009 | 0,8969 |
| ONNX fp32 | 0,8945 | no disponible | no disponible | no disponible |
| ONNX q8 | 0,8979 | no disponible | no disponible | no disponible |

Los logits ONNX fp32 coinciden con PyTorch con una diferencia absoluta máxima inferior a `1e-6`. La versión q8 muestra una accuracy ligeramente superior (0,8979 frente a 0,8945), aunque no se reportan precision, recall ni F1 para las variantes ONNX.

## Requisitos de hardware

- VRAM estimada: no aplica en la práctica; el modelo q8 ocupa 67,4 MB en disco y puede ejecutarse íntegramente en memoria RAM de CPU.
- GPU recomendadas: innecesarias; el entrenamiento y la inferencia se documentan en CPU.
- Cabe en cualquier GPU consumer (incluso integradas) y en navegadores modernos con WebAssembly o WebGPU.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers@3.8.1`), ONNX Runtime (web, Node.js o Python); no se documenta soporte con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no se publican cifras; por el tamaño (67,4 MB, 66 M de parámetros) se espera latencia de milisegundos por ejemplo en CPU, pero no hay mediciones en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 dev accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanweishui/sst2-distilbert-onnx | 66 M | 64 tokens (entrenamiento); 512 arquitectónico | 0,8979 (ONNX q8) | Apache 2.0 | Hugging Face, ONNX |
| distilbert/distilbert-base-uncased-finetuned-sst-2-english | 66 M | 512 tokens | no disponible en la información proporcionada | Apache 2.0 | Hugging Face, safetensors |
| textattack/bert-base-uncased-SST-2 | 110 M | 512 tokens | no disponible en la información proporcionada | Apache 2.0 | Hugging Face, safetensors |
| ProsusAI/finbert (sentimiento financiero) | 110 M | 512 tokens | no disponible en la información proporcionada | Apache 2.0 | Hugging Face, safetensors |

Los tres modelos comparables son alternativas de la misma categoría (clasificación de sentimiento en inglés basadas en BERT/DistilBERT). El modelo de este repositorio destaca por su exportación ONNX cuantizada lista para navegador, pero se entrenó con solo 8.000 ejemplos y secuencia máxima de 64 tokens, frente a los 512 tokens de contexto de las alternativas.

## Limitaciones y advertencias

- Entrenado con solo 8.000 ejemplos de SST-2 (frente a los 67.349 del split completo), por lo que la cobertura de dominios y estilos es limitada.
- Longitud máxima de secuencia de 64 tokens durante el entrenamiento: textos más largos se truncan y pueden perder información relevante.
- Solo inglés; no soporta otros idiomas.
- Modelo de clasificación binaria: no genera texto ni razona; cualquier uso fuera de clasificación de sentimiento requiere otro modelo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede producir etiquetas erróneas en dominios fuera de distribución (sarcasmo, jerga, sentimiento mixto).
- No se documentan sesgos específicos; al estar entrenado con reseñas de películas de SST-2, el dominio es cinematográfico y la generalización a otros dominios no está evaluada.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el modelo se publica como experimento de curso, sin soporte ni mantenimiento declarado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Solo se distribuye el artefacto ONNX q8; no hay safetensors ni pesos PyTorch en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/kanweishui/sst2-distilbert-onnx
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Librería Transformers.js: https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1
- Dataset GLUE / SST-2: https://huggingface.co/datasets/glue
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
