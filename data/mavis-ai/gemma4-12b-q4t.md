# mavis-ai/Gemma4-12B-Q4T

## Resumen

mavis-ai/Gemma4-12B-Q4T es una cuantizacion sin datos (data-free) del checkpoint oficial google/gemma-4-12B-it, un modelo denso multimodal de Google DeepMind que procesa texto, imagenes, video y audio. La build la publica mavis-ai para su motor de inferencia propietario R.E.V.I.S., un "Cognitive OS" local orientado a IA multiagente en Apple silicon. No es un fine-tune: no se aplico entrenamiento de ningun tipo y todos los derechos del modelo subyacente siguen en manos de sus autores originales, redistribuyendose bajo Apache 2.0.

El modelo base tiene 48 capas (40 de atencion de ventana deslizante de 1.024 tokens y 8 de atencion completa), tamano oculto 3.840, MLP intermedio de 15.360, vocabulario de 262.144 tokens y una longitud de contexto de 262.144 tokens. La cuantizacion Q4T combina MLP en 4 bits con codificacion trellis (estilo EXL3, codebook MCG) y proyecciones de atencion en 6 bits afines, reduciendo el peso a 7,38 GB decimales (6,9 GiB) e incluyendo un drafter de decodificacion especulativa MTP de 0,58 GB.

Su relevancia es doble: por un lado muestra una receta de cuantizacion novedosa (trellis + rotacion Hadamard + vectores de signo por canal) sin calibracion; por otro, ilustra un caso de empaquetado vertical en el que el formato de pesos solo es utilizable dentro de un motor concreto, lo que restringe seriamente su portabilidad fuera del ecosistema R.E.V.I.S.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (48 capas: 40 sliding-window attention de 1.024 tokens + 8 full attention), hidden size 3.840, MLP intermedio 15.360 |
| Parametros totales | 5.592.395.824 (segun safetensors del repo cuantizado; el modelo base se denomina 12B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4T: MLP en 4 bits trellis (K4, codebook MCG EXL3, receta v3-gss110, rotacion Hadamard 128 puntos); proyecciones de atencion 6 bits afines (grupo 64); embeddings y LM head 8 bits afines (grupo 64); normas y layer_scalar en BF16; embedders de vision y audio en BF16; KV cache en 8 bits en runtime |
| Idiomas soportados | No disponible (la model card no detalla idiomas; el modelo base Gemma 4 es multilingue) |
| Licencia | Apache 2.0 (con license_link a la licencia oficial de Gemma 4 de Google) |
| Formato de pesos | safetensors (core + 6 ficheros trellis), mas drafter MTP en safetensors; requiere decodificacion trellis especifica |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal de 48 capas con un esquema hibrido de atencion: 40 capas usan atencion de ventana deslizante de 1.024 tokens y 8 capas usan atencion completa, lo que reduce el coste computacional en contextos largos manteniendo acceso global periodico. El vocabulario es de 262.144 tokens y el contexto alcanza 262.144 tokens. Acepta texto, imagenes, video y audio como entrada; segun la model card, el motor R.E.V.I.S. todavia no acepta audio aunque el modelo lo soporte.

La cuantizacion Q4T es una receta fija y sin datos: cada clase de modulo tiene un ancho asignado por regla escrita, no por evaluacion. Las proyecciones MLP gate/up/down de las 48 capas (144 tensores) se almacenan como codigos trellis de 4 bits con codebook MCG estilo EXL3, rotacion Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`); la codificacion minimiza el MSE sobre pesos rotados, sin conjunto de calibracion, redondeo Hessiano, matriz de importancia ni QAT. Las proyecciones de atencion q/k/v/o se cuantizan a 6 bits afines (grupo 64) desde el fuente BF16 con `mx.quantize`. Existe una regla R1 que degrada a 8 bits afines cualquier tensor MLP cuyo error relativo MSE supere 1,5 veces la mediana de su clase, aunque ningun tensor de este pack la activa. Normas, layer_scalar y embedders de vision/audio se conservan en BF16. El paquete incluye un drafter MTP de decodificacion especulativa (Draft-Q8 + ProposalHead, 0,58 GB) para acelerar la generacion.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y respuesta a instrucciones (modelo -it, ajustado para seguir instrucciones).
- Entrada multimodal: texto, imagenes y video; audio soportado por el modelo base aunque no por el motor R.E.V.I.S. actual.
- Capacidad de codigo y matematicas heredada del modelo base (no se detallan benchmarks en la informacion disponible).
- Decodificacion especulativa integrada mediante drafter MTP empaquetado, que acelera la inferencia.
- Soporte multilingue heredado de Gemma 4 (idiomas exactos no disponibles en la model card).
- Tool calling y comportamiento agentico: no se documenta explicitamente en la informacion disponible, aunque el motor objetivo (R.E.V.I.S.) esta orientado a IA multiagente.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia conversacional local en Mac: el modelo esta disenado para ejecutarse integramente en Apple silicon dentro de R.E.V.I.S., permitiendo un asistente privado sin conexion con contexto largo de 262.144 tokens.
- Analisis de documentos extensos con imagenes: gracias al contexto de 262.144 tokens y a la entrada image-text-to-text, puede procesar informes, contratos o manuales con figuras en una sola pasada.
- Procesamiento de video para resumenes: al aceptar video como entrada, es adecuado para generar descripciones, resumenes o extraccion de eventos en clips, siempre dentro del motor R.E.V.I.S.
- Pipelines multiagente: el motor R.E.V.I.S. esta orientado a IA multiagente, por lo que este pack sirve como modelo cognitivo central en flujos con varios agentes coordinados en local.
- Prototipado de investigacion en cuantizacion trellis: util para estudiar el impacto de la codificacion K4 con rotacion Hadamard y vectores de signo frente a cuantizaciones afines clasicas, comparando pesos y calidad.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local sobre Apple silicon, encaja en escenarios donde no se permite enviar datos a la nube (sanidad, legal, defensa).
- Evaluacion de decodificacion especulativa: el drafter MTP incluido permite medir ganancias de throughput en hardware Apple frente a decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el pack pesa 7,38 GB decimales (6,9 GiB) mas 0,58 GB del drafter MTP; se recomienda al menos 12-16 GB de memoria unificada para margen de KV cache y overhead del motor.
- Hardware objetivo: Apple silicon (el tag `apple-silicon` y el motor R.E.V.I.S. lo confirman). No se documenta soporte para GPU NVIDIA.
- GPU consumer: no aplica en el sentido tradicional; en Mac, equipos con 16 GB o mas de memoria unificada (M-series) deberian poder alojarlo.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o posterior. No funciona en mlx-lm, mlx-vlm, transformers ni vLLM segun la model card.
- Latencia y throughput: no disponibles; la presencia del drafter MTP sugiere mejoras de velocidad, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-12B-Q4T | 5.592.395.824 (cuantizado) | 262.144 | Texto, imagen, video, audio | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ |
| google/gemma-4-12B-it (base) | 12B (nominal) | 262.144 | Texto, imagen, video, audio | Gemma 4 license | transformers, vLLM, etc. |
| Otras cuantizaciones del mismo base (p. ej. GGUF/AWQ) | Segun formato | 262.144 | Segun base | Segun autor | llama.cpp, vLLM, etc. |

No se dispone de datos de benchmarks para comparar rendimiento numerico entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Portabilidad muy restringida: los tensores MLP estan en formato trellis propietario y solo se decodifican en el motor R.E.V.I.S.; no funciona en mlx-lm, mlx-vlm, transformers ni vLLM.
- Dependencia de un unico proveedor de runtime (mavis-ai), lo que supone riesgo de mantenimiento y de continuidad del proyecto.
- Cuantizacion sin calibracion: aunque la receta es fija y reproducible, no se aportan metricas de degradacion de calidad frente al BF16 original.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en la model card.
- Idiomas exactos no documentados; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- El motor R.E.V.I.S. no acepta audio de entrada aunque el modelo base si lo soporte, limitando una de sus capacidades nativas.
- La licencia Apache 2.0 del pack convive con la licencia oficial de Gemma 4 enlazada; conviene revisar los terminos de uso comercial del modelo base antes de desplegarlo.
- El numero de parametros del repo cuantizado (5,59B) difiere del nombre comercial "12B"; es un dato a tener en cuenta al estimar recursos y capacidades.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de rendimiento ni de calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Gemma4-12B-Q4T
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
