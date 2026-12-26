# fdzsergio/embedding-gemma-2

## Resumen

`fdzsergio/embedding-gemma-2` es una conversion independiente del modelo de embeddings `google/embeddinggemma-2` de Google para ejecutarse en el Apple Neural Engine mediante Core ML. El autor, fdzsergio, ha reescrito unicamente el codificador de texto del modelo original (que tambien acepta imagen, audio y video) y lo ha cuantizado a 8 bits por peso, con el objetivo de habilitar inferencia de embeddings completamente en dispositivo en iPhone y Mac.

El resultado es un paquete Apple Archive de 254 MB (282 MB descomprimido) que contiene el modelo compilado (`EmbeddingGemma2Text.mlmodelc`), la tabla de tokens (`Words.bin`) y los datos del tokenizador (`Pieces.bin`). El modelo procesa un unico texto de hasta 128 tokens por inferencia y produce un vector de 768 dimensiones en `Float32`, pensado para busqueda semantica y similitud de frases en aplicaciones moviles.

Su relevancia radica en que demuestra que un modelo de embeddings multilingue de Google puede ejecutarse en hardware de consumo Apple con una latencia de 10 ms por texto en un iPhone 13 mini, manteniendo una similitud coseno media de 0.9999 respecto al modelo original. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (codificador de texto de EmbeddingGemma 2, convertido a Core ML) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (fija) |
| Tipos de cuantizacion | 8 bits lineal y simetrica, una escala por canal (pesos); calculos en Float16 |
| Idiomas soportados | Multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`mlmodelc` dentro de Apple Archive `.aar`); tabla de tokens en `Words.bin` (Int8 + Float16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el codificador de texto de `google/embeddinggemma-2`, un transformer de la familia Gemma adaptado para generacion de embeddings de frases. El autor no ha reentrenado el modelo: ha tomado el codificador de texto del original y lo ha reescrito para Core ML con una longitud fija de 128 tokens. Los pesos se han cuantizado a 8 bits de forma lineal y simetrica con una escala por canal, y los calculos se realizan en Float16.

Como innovaciones tecnicas destacables de la conversion: la tabla de tokens se ha extraido del modelo y cuantizado tambien a 8 bits para que la aplicacion pueda leerla in situ y evitar que Core ML la desempaquete y mantenga una segunda copia; ademas, cada normalizacion divide primero por su valor maximo para que los cuadrados permanezcan dentro del rango de los numeros de 16 bits. El modelo realiza internamente el escalado por la raiz cuadrada de 512 sobre los embeddings de entrada. No se dispone de informacion sobre los datos de entrenamiento originales ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de embeddings de texto para similitud de frases y busqueda semantica.
- Extraccion de caracteristicas (`feature-extraction`) con salida de vector de 768 dimensiones en Float32.
- Procesamiento multilingue (heredado del modelo base de Google).
- Inferencia en dispositivo en Apple Neural Engine (iPhone y Mac con iOS 18 / macOS 15 o superior).
- Entrada de hasta 128 tokens por texto, con soporte de mascara de atencion (`mask`).
- Tokenizacion integrada mediante `Pieces.bin` (merges, caracteres unicos y bytes).
- Comparacion de vectores mediante producto escalar (dot product).
- No incluye las capacidades multimodales del modelo original (imagen, audio y video): solo el codificador de texto.

## Casos de uso

- Busqueda semantica en aplicaciones moviles: el modelo genera embeddings de 768 dimensiones en 10 ms por texto en un iPhone 13 mini, lo que permite indexar y consultar notas, contactos o mensajes localmente sin enviar datos a la nube.
- Clasificacion y agrupacion de textos cortos en el dispositivo: con textos de hasta 128 tokens, es adecuado para etiquetar correos, titulares o comentarios por similitud con prototipos precalculados.
- Deteccion de duplicados y near-duplicates: el producto escalar entre vectores permite identificar contenido repetido en bases de datos locales de forma privada.
- Recomendacion de contenido en apps offline: al ejecutarse en el Neural Engine sin conexion, puede sugerir articulos o productos similares a partir de la descripcion del usuario.
- Filtrado de spam o moderacion local: comparando el embedding de un mensaje contra vectores de referencia de contenido no deseado, sin salida de datos del dispositivo.
- Autocompletado y recuperacion aumentada (RAG) en el movil: integrado en un pipeline local, permite recuperar fragmentos relevantes de documentos del usuario antes de pasarlos a un LLM en dispositivo.
- Procesamiento por lotes en Mac: al ser Core ML, puede ejecutarse en macOS 15 o superior para tareas de indexacion y analisis de similitud en equipos de escritorio Apple.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Similitud coseno media respecto al original (192 parrafos) | 0.9999 |
| Similitud coseno peor caso respecto al original | 0.9990 |
| Latencia por texto en iPhone 13 mini (Neural Engine, solo modelo) | 10 ms |
| Primera carga en iPhone 13 mini | 12 s (iOS prepara copia de ~300 MB) |
| Cargas posteriores | 0.1 s |

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete ocupa 254 MB en disco (282 MB descomprimido); en ejecucion, iOS mantiene una copia de aproximadamente 300 MB.
- GPU recomendadas: Apple Neural Engine (ANE) en chips Apple A-series y M-series; el modelo esta compilado para iOS 18 y macOS 15 o superior.
- Cabe en hardware de consumo: si, en iPhone (probado en iPhone 13 mini) y en Mac con Apple Silicon.
- Opciones de despliegue: Core ML / Apple Neural Engine mediante AppleArchive y el framework Core ML; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato `.mlmodelc` es especifico de Apple).
- Latencia y throughput: 10 ms por texto en iPhone 13 mini (solo modelo); primera carga de 12 s y cargas posteriores de 0.1 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fdzsergio/embedding-gemma-2 | no disponible | 128 tokens | Coseno 0.9999 vs original; 10 ms en iPhone 13 mini | Apache 2.0 | Hugging Face (Core ML) |
| google/embeddinggemma-2 | no disponible | no disponible | Modelo de referencia | Apache 2.0 | Hugging Face |
| Otras alternativas de embeddings en dispositivo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria (por ejemplo, otros modelos de embeddings cuantizados para Core ML o para movil).

## Limitaciones y advertencias

- Solo se incluye el codificador de texto: no soporta imagen, audio ni video, a diferencia del modelo original de Google.
- Longitud de contexto fija de 128 tokens: los textos mas largos solo se representan por su comienzo, lo que puede degradar la calidad en documentos extensos.
- Conversion independiente no oficial: no esta hecha ni respaldada por Google; el autor lo indica explicitamente.
- La cuantizacion a 8 bits introduce una perdida minima (coseno 0.9990 en el peor caso), pero no es identica al modelo original en Float16/BF16.
- Requiere iOS 18 o macOS 15 o superior y hardware con Apple Neural Engine; no es portable a otras plataformas sin reconversion.
- La primera carga tarda 12 s porque iOS prepara una copia de ~300 MB; debe tenerse en cuenta en la experiencia de usuario.
- Riesgo de alucinacion no aplica directamente (es un modelo de embeddings, no generativo), pero la similitud semantica puede verse afectada por sesgos heredados del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base de Google.

## Enlaces

- Hugging Face: https://huggingface.co/fdzsergio/embedding-gemma-2
- Modelo base: https://huggingface.co/google/embeddinggemma-2
