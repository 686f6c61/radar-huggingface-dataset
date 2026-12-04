# AGofficial/Qwen4-9b-Preview

## Resumen

Qwen4-9B-Preview es un checkpoint experimental de 8.999.835.008 parametros (~9,0B) publicado por el usuario AGofficial en Hugging Face. No se trata de un modelo entrenado, sino de una cirugia de pesos sin entrenamiento (zero-training weight surgery) realizada directamente sobre Qwen/Qwen4-35B-A3B, el modelo MoE de la familia Qwen4 desarrollado por el equipo Qwen de Alibaba. Cada tensor retenido se copia byte a byte de los pesos originales y se reensambla en una arquitectura compacta que corre de forma nativa en CPU y hardware de borde mediante llama.cpp.

El modelo conserva las 40 capas del transformer original (d_model = 2048), la corriente residual de cuatro ramas con hyper-connections, el esquema hibrido Gated DeltaNet + Qwen Sparse Attention y la tabla PLE (Per-Layer N-gram Embedding) compactada de 20,5B a 151,7M parametros. El resultado es un unico fichero GGUF de 3,27 GB que mantiene el contexto nativo de 1.048.576 tokens y las capacidades de razonamiento con etiquetas think del profesor.

Su relevancia es doble: por un lado demuestra que es posible transferir chat, recall factual y razonamiento basico desde un MoE de 35B a un modelo de 9B sin un solo paso de gradiente; por otro, al compartir tokenizer, corriente residual y geometria de representacion con Qwen4-35B-A3B, se postula como modelo borrador nativo para decodificacion especulativa. Es un preview temprano: el autor anuncia escalados a 4B, 2B, 1B y 0,5B y benchmarks ampliados en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet + Qwen Sparse Attention (QSA), 40 capas, hyper-connections de 4 ramas, MoE con 48 expertos enrutados por capa (8 activos + 1 compartido) |
| Parametros totales | 8.999.835.008 (~9,0B) |
| Parametros activos | 8 de 48 expertos enrutados por capa (mas 1 compartido); numero exacto de parametros activos no disponible |
| Longitud de contexto | 1.048.576 tokens (nativa, heredada de Qwen4-35B-A3B) |
| Tipos de cuantizacion | GGUF; la tabla PLE compactada usa filas IQ4_NL; el fichero distribuido es un unico GGUF de 3,27 GB (esquema de cuantizacion global no especificado) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, requiere build con soporte qwen4exp, b12973+) |

## Arquitectura y entrenamiento

La arquitectura replica la del profesor Qwen4-35B-A3B: 40 capas de decoder con dimension oculta 2048 y una corriente residual de cuatro ramas (hyper-connections) que alterna bloques Gated DeltaNet y bloques Qwen Sparse Attention en patron 3:1. El MoE original de 256 expertos enrutados por capa se reduce a 48, conservando intactos los slices gate/up/down de anchura 512 y las filas de router correspondientes. La tabla PLE de 20,5B parametros se compacta a 151,7M (~74k slots de hash por cabeza) reproduciendo el hash nativo de bigramas/trigramas de 64 bits de Qwen4 sobre 2,5M tokens de WikiText-2 en ingles y copiando las filas IQ4_NL de mayor frecuencia.

No hubo entrenamiento: cero pasos de gradiente, cero backpropagation, cero destilacion y cero fine-tuning. El procedimiento consistio en (1) preservar las 40 capas completas para no romper la corriente residual de cuatro ramas, (2) ejecutar forward passes de solo lectura del profesor sobre un corpus de calibracion diverso (chat, razonamiento, matematicas, hechos y codigo) registrando probabilidades de router en todas las posiciones de token de las 40 capas, y (3) retener los 48 expertos mas frecuentes por capa. La innovacion tecnica es, por tanto, el analisis de enrutamiento y la cirugia estructural de tensores, no un nuevo paradigma de atencion.

## Capacidades

- Generacion de texto conversacional fluido en ingles y seguimiento de instrucciones.
- Razonamiento multi-paso con cadena de pensamiento mediante etiquetas think, incluyendo aritmetica y logica transitiva (el autor cita ejemplos como 12 + 9 - 4 = 17 y 7 x 6 = 42).
- Recall factual exacto en pruebas de humo (simbolo quimico del oro, Au; del oxigeno, O).
- Comprension basica de codigo Python (evaluacion de expresiones como len([3, 3, 5]) = 3).
- Dos modos de inferencia: thinking mode y non-thinking mode, con parametros de muestreo heredados de Qwen4.
- Compatibilidad con endpoints OpenAI a traves de llama-server (tag endpoints_compatible).
- Uso como modelo borrador en decodificacion especulativa para acelerar Qwen4-35B-A3B, al compartir tokenizer y geometria de representacion.
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion).
- Capacidades de agente multi-paso: no disponible (no se menciona).
- Vision, audio u otras modalidades: no disponible (modelo solo de texto).
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Razonamiento en CPU sin GPU: desplegar el GGUF de 3,27 GB con llama-cli o llama-server en portatiles y equipos de borde para tareas de chat y aritmetica con etiquetas think, aprovechando que no requiere acelerador dedicado.
- Modelo borrador para decodificacion especulativa: emparejarlo con Qwen4-35B-A3B en produccion para proponer tokens candidatos y reducir la latencia del modelo grande, gracias a que comparte tokenizer, 40 capas de corriente residual y geometria de representacion.
- Asistente conversacional local en ingles: servir una API compatible con OpenAI mediante llama-server --jinja para integrar el modelo en aplicaciones de escritorio o prototipos sin coste de infraestructura cloud.
- Pruebas de humo de recall factual y logica: validar pipelines de evaluacion o demos educativas de razonamiento multi-paso con un modelo de menos de 3,3 GB que conserva parte de las capacidades del profesor.
- Investigacion sobre transferencia de pesos sin entrenamiento: usar el checkpoint como referencia reproducible para estudiar como afecta el recorte de expertos (48 de 256) y la compactacion PLE a la coherencia del modelo.
- Evaluacion comparativa de tecnicas de cirugia de pesos: contrastar este resultado con el control de pesos aleatorios y el recorte de profundidad a 12 capas que el autor reporta como completamente corruptos, para medir el impacto de preservar las 40 capas.
- Prototipado rapido de interfaces de chat con contexto largo: el contexto nativo de 1.048.576 tokens permite experimentar con ventanas extensas en local, aunque el rendimiento practico a esa longitud no esta validado en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye observaciones cualitativas de pruebas de humo (chat fluido, recall factual, aritmetica multi-paso y evaluacion basica de Python) frente a un control de pesos aleatorios y a un recorte de profundidad a 12 capas, ambos descritos como corruptos. El autor indica que los benchmarks ampliados estan en curso.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 3,27 GB; la VRAM necesaria sera algo superior al tamano del fichero mas el contexto KV cache, pero la cifra exacta no esta disponible.
- GPU recomendadas: no disponible en la informacion; el modelo esta disenado para CPU y hardware de borde.
- Cabe en GPU de consumo: si, dado el tamano de 3,27 GB, cabe en cualquier GPU consumer con 6 GB o mas de VRAM, aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli) con build b12973+ con soporte qwen4exp; vLLM, Ollama y TGI no estan confirmados como compatibles en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-9B-Preview | ~9,0B (8 de 48 expertos activos) | 1.048.576 | Apache 2.0 | GGUF (3,27 GB) | Cirugia de pesos sin entrenamiento desde Qwen4-35B-A3B |
| Qwen4-35B-A3B (profesor) | 35B + 20,5B PLE + 2B MTP | 1.048.576 | Apache 2.0 | GGUF (~21,3 GB, 2 shards, UD-IQ1_S) | Modelo MoE completo de referencia, entrenado y post-entrenado |
| Control de pesos aleatorios 9B | ~9B | no disponible | no disponible | no disponible | Referencia del autor; salida completamente corrupta |
| Recorte de profundidad a 12 capas (9B) | ~9B | no disponible | no disponible | no disponible | Referencia del autor; salida completamente corrupta |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo experimental y preview: el autor lo describe como un checkpoint temprano con benchmarks y escalados de familia en curso.
- Sin entrenamiento: al conservar solo 48 de 256 expertos por capa, pueden aparecer glitches de token, artefactos de formato y fallos factuales frente al profesor de 35B.
- Solo ingles declarado; no se garantiza comportamiento correcto en castellano u otros idiomas.
- El contexto nativo de 1.048.576 tokens es heredado del profesor, pero no hay validacion publicada del rendimiento real a longitudes largas tras la cirugia de pesos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni tasas de alucinacion.
- Requiere un build especifico de llama.cpp (b12973+ con qwen4exp); otras herramientas de inferencia no estan confirmadas.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo deriva de Qwen4-35B-A3B y debe conservarse la atribucion al equipo Qwen de Alibaba.
- Sin soporte documentado de tool calling, agentes o modalidades distintas del texto.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AGofficial/Qwen4-9B-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp (requerido, build b12973+ con soporte qwen4exp): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
