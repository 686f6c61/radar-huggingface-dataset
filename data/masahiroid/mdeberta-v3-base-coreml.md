# masahiroid/mdeberta-v3-base-coreml

## Resumen

mdeberta-v3-base-coreml es una conversión del encoder multilingüe microsoft/mdeberta-v3-base al formato Core ML de Apple, publicada por el usuario masahiroid. No se trata de un modelo nuevo ni de un ajuste fino: es un checkpoint convertido a Core ML ML Program con pesos y cómputo en F32, pensado para ejecutar el encoder en ecosistemas Apple (macOS 14+ e iOS 17+) sin depender de PyTorch en tiempo de inferencia. El modelo base es un transformer encoder de la familia DeBERTa V3, entrenado con sustitución de tokens (RTD) en lugar de enmascaramiento clásico, y orientado a tareas de comprensión del lenguaje mediante ajuste fino posterior.

La conversión no incluye ninguna cabeza de tarea: la salida son estados ocultos a nivel de token, por lo que no sirve por sí sola para clasificación, NER o QA sin un entrenamiento downstream. La entrada está fijada a `[1, 128]` (batch 1, secuencia de 128 tokens), lo que limita su uso a inferencias de una sola muestra y contexto corto. El repositorio ocupa 1,2 GB y acumula 82 descargas en el momento de la consulta.

Su relevancia es acotada pero concreta: permite validar la paridad numérica de una conversión Core ML frente al original en PyTorch (diferencia absoluta máxima de 0,00099360943 y similitud coseno mínima de 0,99999882 en 6 casos deterministas) y sirve como pieza de referencia para pipelines de despliegue en dispositivos Apple. No es un modelo para producción directa sin ajuste fino ni un sustituto de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa V3, con atención disentangled y entrenamiento RTD), convertido a Core ML ML Program |
| Parametros totales | no disponible (el modelo base mdeberta-v3-base ronda los 278 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (forma de entrada fija `[1, 128]`); el modelo base original soporta contextos mayores, pero esta exportacion los trunca |
| Tipos de cuantizacion | F32 (pesos y computo); el autor indica explicitamente que no es una cuantizacion de 4 bits |
| Idiomas soportados | multilingue (heredado de mdeberta-v3-base); lista concreta no disponible |
| Licencia | MIT (pesos); las anadiduras de conversion y runtime tambien son MIT |
| Formato de pesos | Core ML `.mlpackage` (ML Program); existen exportaciones alternativas en MLX, Core AI y GGUF en repos separados |

## Arquitectura y entrenamiento

La arquitectura subyacente es DeBERTa V3 en su variante base multilingue: un encoder transformer con atención disentangled (vectores separados para contenido y posicion relativa) y un objetivo de entrenamiento de sustitución de tokens con un generador y un discriminador, en lugar del enmascaramiento MLM convencional. Esta ficha no cubre el entrenamiento del modelo original, solo la conversion: el autor parte de la revision `a0484667b22365f84929a935b5e50a51f71f159d` de microsoft/mdeberta-v3-base y no realiza ajuste fino ni sustituye el checkpoint.

La conversion produce un Core ML ML Program con computo y pesos en F32, forma de entrada fija `[1, 128]` y objetivo de exportacion macOS 14+/iOS 17+. La validacion numerica se hizo contra la implementacion PyTorch original en 6 casos deterministas (emociones en ingles, texto neutro de recuperacion, japones, entrada vacia y truncamiento), con diferencia absoluta maxima de 0,00099360943 y similitud coseno minima de 0,99999882; los resultados por caso estan en `validation.json`. El autor advierte que son comprobaciones de paridad de conversion, no benchmarks de calidad de tarea ni de latencia. El entorno de reproduccion declarado incluye PyTorch 2.14.1, Transformers 4.57.3, coremltools 9.0 y NumPy 1.26.4, sin garantia de compatibilidad fuera de el. Los scripts de conversion y los metadatos de procedencia (`provenance.json`) estan incluidos en el repositorio.

## Capacidades

- Extraccion de estados ocultos a nivel de token (representaciones contextuales) para una sola secuencia de hasta 128 tokens.
- Base para ajuste fino downstream: clasificacion de texto, NER, similitud semantica, reranking o QA extractiva, siempre que se anada una cabeza y se reentrene.
- Procesamiento multilingue heredado del modelo base (incluye al menos ingles y japones en los casos de validacion; cobertura completa no disponible).
- Inferencia en dispositivos Apple mediante Core ML, sin PyTorch en runtime.
- No incluye cabeza de tarea, tool calling, function calling, modo de razonamiento, vision ni audio.
- No es un modelo generativo: no produce texto, solo representaciones.

## Casos de uso

- Clasificacion de sentimiento o emociones en ingles: se anade una cabeza lineal sobre el estado del token `[CLS]` y se ajusta con un dataset etiquetado; el encoder congelado o con fine-tuning parcial ya aporta representaciones de calidad, y la exportacion Core ML permite ejecutarlo en macOS.
- Busqueda semantica y recuperacion de documentos: se usan los embeddings de los estados ocultos para indexar y comparar fragmentos cortos (hasta 128 tokens), adecuado para consultas y pasajes breves en un pipeline de RAG ligero.
- Reranking de resultados: se puntua la relevancia de pares consulta-documento con una cabeza de clasificacion binaria, integrable en un servicio local de macOS sin dependencia de servidores externos.
- Etiquetado de entidades (NER) en japones o ingles: se entrena una cabeza de clasificacion por token sobre los estados ocultos y se despliega en una app iOS/macOS para anonimizar o estructurar texto.
- Prototipado y validacion de conversiones Core ML: sirve como referencia reproducible para verificar paridad numerica frente a PyTorch antes de convertir modelos propios, gracias a los scripts y a `validation.json` incluidos.
- Filtrado y moderacion de texto en el dispositivo: un clasificador ajustado sobre este encoder puede ejecutarse localmente en macOS para marcar contenido, con la ventaja de no enviar datos a la nube y el limite de 128 tokens por muestra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, GLUE, XNLI, etc.) en la informacion disponible. La unica metrica reportada es la paridad de conversion frente a PyTorch en 6 casos deterministas:

| Metrica | Valor |
|---|---|
| Diferencia absoluta maxima de salida | 0,00099360943 |
| Similitud coseno minima | 0,99999882 |
| Casos evaluados | 6 (deterministas) |
| Latencia / throughput | no disponible |

El autor indica explicitamente que estas cifras no constituyen un benchmark de calidad de tarea ni de latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos F32 y un modelo base de ~278 M de parametros, el peso ronda 1,1 GB, aunque el autor no publica cifras de memoria en runtime.
- GPU recomendadas: el destino es Core ML en Apple Silicon (macOS 14+); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en el ecosistema Apple (Mac con chip M-series); la prediccion se probo en macOS, no en iPhone, segun el autor.
- Opciones de despliegue: Core ML (`coremltools`) como via principal; el autor publica tambien exportaciones en MLX, Core AI y GGUF en repositorios separados.
- Latencia y throughput: no disponibles; el autor no realizo benchmark de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| masahiroid/mdeberta-v3-base-coreml | no disponible (~278 M en el base) | 128 tokens (fijo) | Core ML `.mlpackage` | MIT | Conversion F32 sin cabeza de tarea; paridad validada frente a PyTorch |
| microsoft/mdeberta-v3-base | no disponible (~278 M) | contexto original completo | safetensors (PyTorch) | MIT | Modelo original multilingue; requiere runtime PyTorch o Transformers |
| masahiroid/mdeberta-v3-base-mlx | no disponible | contexto original preservado | MLX | MIT | Misma conversion para el stack MLX de Apple |
| masahiroid/mdeberta-v3-base-gguf | no disponible | contexto original preservado | GGUF | MIT | Misma conversion para llama.cpp y derivados |

La comparativa se limita a variantes de conversion del mismo checkpoint; no se dispone de datos de rendimiento para comparar con otros encoders multilingues de tamano similar.

## Limitaciones y advertencias

- No es un modelo de tarea: sin cabeza ni ajuste fino no produce predicciones utiles, solo estados ocultos.
- Entrada fija de batch 1 y 128 tokens: obliga a rellenar o truncar cada muestra y descarta contextos mas largos; no apto para documentos extensos en una sola pasada.
- La prediccion se probo en macOS, no en iPhone; el soporte en dispositivos iOS no esta verificado por el autor.
- Paridad numerica validada solo en 6 casos deterministas; no hay garantia de comportamiento equivalente en toda la distribucion de entradas.
- Compatibilidad de versiones limitada al entorno declarado (PyTorch 2.14.1, Transformers 4.57.3, coremltools 9.0, NumPy 1.26.4); fuera de el no se garantiza.
- Riesgo de sesgos y alucinacion: no evaluado en la informacion disponible; al ser un encoder, el riesgo de alucinacion se traslada a las cabezas que se entrenen encima.
- Licencia MIT permite uso comercial, pero el autor aclara que no se implica certificacion de seguridad ni licencia comercial adicional; los terminos upstream estan en `LICENSE`.
- El repositorio tiene 82 descargas y 0 likes: adopcion muy baja, sin comunidad que valide el uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/masahiroid/mdeberta-v3-base-coreml
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base/tree/a0484667b22365f84929a935b5e50a51f71f159d
- Version MLX: https://huggingface.co/masahiroid/mdeberta-v3-base-mlx
- Version Core AI: https://huggingface.co/masahiroid/mdeberta-v3-base-coreai
- Version GGUF: https://huggingface.co/masahiroid/mdeberta-v3-base-gguf
