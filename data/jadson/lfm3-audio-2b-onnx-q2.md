# Jadson/lfm3-audio-2b-onnx-q2

## Resumen

Repositorio de cuantizacion comunitaria que contiene el decoder de LFM3-Audio-2B (Liquid AI) requantizado a 2 bits en formato ONNX. El autor, Jadson, parte del decoder `q4f16` publicado por Liquid y recompila los 154 nodos `MatMulNBits` hacia 2 bits con bloque 32 y cuantizacion asimetrica, aplicando busqueda de escala estilo HQQ sobre los pesos BF16 originales. El resultado ocupa unos 686 MiB de pesos externos, lo que permite ejecutar el decoder en navegador mediante `onnxruntime-web` con WebGPU.

No se trata de una nueva arquitectura ni de un modelo afinado: es una version comprimida del modelo base de audio de 2.000 millones de parametros de Liquid AI, pensada para reducir la huella de memoria en inferencia local. El precio de la compresion es una perdida de calidad apreciable: el error relativo medio por tensor sube a 0,358 (maximo 0,394) frente a aproximadamente 0,09 del cuantizado a 4 bits original.

Su interes practico reside en que demuestra el encaje de un decoder de audio de 2B en un presupuesto de memoria inferior a 1 GiB con un pipeline ONNX portable, y en que la sesion carga y el paso forward produce logits sin NaN. Es un artefacto experimental con 0 descargas y 0 likes, creado y actualizado el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer del modelo base LFM3-Audio-2B de Liquid AI; el repositorio solo distribuye el grafo ONNX del decoder |
| Parametros totales | El modelo base tiene 2B; el decoder cuantizado a 2 bits ocupa unos 719.078.144 bytes (~686 MiB) en pesos externos |
| Parametros activos | No disponible (no consta que el modelo base utilice arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 2 bits, bloque 32, asimetrica, con busqueda de escala estilo HQQ; embedding y lm_head amarrados en `GatherBlockQuantized` a 2 bits; resto de inicializadores copiados byte a byte del grafo q4f16 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (la requantizacion no altera la licencia del modelo base) |
| Formato de pesos | ONNX: `decoder_q2.onnx` (273.199 bytes) y `decoder_q2.onnx_data` (~686 MiB), pesos externos |

Ficheros del repositorio:

| Fichero | Tamano |
|---|---|
| `decoder_q2.onnx` | 273.199 bytes |
| `decoder_q2.onnx_data` | 719.078.144 bytes (~686 MiB) |

## Arquitectura y entrenamiento

El repositorio no introduce arquitectura nueva: es una transformacion post-entrenamiento del decoder de LFM3-Audio-2B. El proceso parte del decoder `decoder_q4f16` publicado por Liquid AI y recompila sus 154 nodos `MatMulNBits` a 2 bits con bloque de 32 elementos y esquema asimetrico. Las escalas se obtienen mediante una busqueda de tipo HQQ realizada sobre los pesos en BF16 originales, no sobre los ya cuantizados. La matriz de embedding y la `lm_head` amarrada, representadas como `GatherBlockQuantized`, tambien se llevan a 2 bits; el resto de inicializadores se copian sin cambios desde el grafo original.

El autor documenta una verificacion del empacotamiento contra el `q4` de Liquid: la correlacion tras la desquantizacion frente al float es de 0,996, la sesion ONNX carga correctamente y el paso forward devuelve logits sin NaN. No hay informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre etapas de RLHF o DPO, ni en este repositorio ni en la model card reproducida.

Hay que subrayar que este artefacto corresponde al modelo **base** del decoder, sin el entrenamiento full-duplex que el autor indica en curso. Tampoco incluye el encoder, el depth decoder ni el codec: segun la model card, esos grafos siguen procediendo de la publicacion original de Liquid.

## Capacidades

- Decodificacion de audio dentro del pipeline LFM3-Audio-2B: produce logits del decoder a partir de las representaciones generadas por los grafos que no se incluyen en este repositorio.
- Ejecucion en navegador mediante `onnxruntime-web` con WebGPU, con cache KV a 16 bits.
- Carga en memoria reducida: el grafo usa pesos externos de unos 686 MiB, adecuado para entornos con presupuesto de memoria muy ajustado.
- Compatibilidad con el proyecto Alba Web: el autor describe la seleccion de pesos de 2 bits desde la pantalla de ajustes de la aplicacion, que descarga ambos ficheros y los almacena en la cache del navegador.
- Generacion de texto y razonamiento: no disponible como capacidad documentada de este repositorio.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Prueba de concepto de ASR en navegador para el proyecto Alba Web: el decoder de 2 bits se carga junto con los grafos de encoder, depth decoder y codec de la publicacion original de Liquid, permitiendo transcripcion o sintesis local sin servidor y con cache KV de 16 bits.
- Prototipado offline de pipelines de audio en el cliente: al residir los pesos en el repositorio en formato ONNX, la carga se puede instrumentar facilmente en una PWA con WebGPU y cache de navegador.
- Evaluacion del impacto de la cuantizacion a 2 bits sobre modelos de audio: con un error relativo medio por tensor de 0,358 frente a ~0,09 del q4, el artefacto sirve como caso de estudio para medir la degradacion de calidad y decidir si conviene buscar tecnicas de compensacion.
- Comparacion de precisiones (2 vs 4 bits) en un mismo decoder sin cambiar el resto del pipeline: al compartir arquitectura y procedimiento de empaquetado, basta con intercambiar los ficheros de pesos y mantener encoder y codec.
- Desarrollo de adaptadores de runtime ONNX con WebGPU: el grafo contiene 154 nodos `MatMulNBits` y operadores `GatherBlockQuantized`, lo que lo convierte en una prueba util para validar soporte de operadores cuantizados en backends de navegador.
- Despliegue en entornos con menos de 1 GiB de memoria para el decoder: la huella de ~686 MiB en pesos permite integrar el decoder en dispositivos o contenedores donde el `q4f16` no cabe, asumiendo la perdida de calidad.
- Generacion de audio interactiva experimental: siempre que se acepte la limitacion de que el modelo es la variante base y no la version con entrenamiento full-duplex.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de calidad es el error relativo medio por tensor durante la cuantizacion:

| Metrica | q2 (este repo) | q4 (referencia de Liquid) |
|---|---|---|
| Error relativo medio por tensor | 0,358 | ~0,09 |
| Error relativo maximo por tensor | 0,394 | No disponible |
| Correlacion en desquantizacion frente a float | No disponible | 0,996 |
| Nodos `MatMulNBits` | 154 | No disponible |
| Bloque de cuantizacion | 32 (asimetrica) | No disponible |

No hay datos de MMLU, HumanEval, GSM8K, WER ni de ninguna otra tarea evaluada.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 686 MiB solo para los pesos del decoder en 2 bits, mas la cache KV a 16 bits y los activos; el total depende de la longitud de secuencia y del resto de grafos del pipeline.
- GPU recomendadas: no disponible; la model card apunta a WebGPU en navegador, sin modelos de GPU concretos.
- Cabe en GPU de consumo: si, en teoria, dado el tamano reducido de los pesos, aunque el autor no documenta pruebas en tarjetas especificas.
- Opciones de despliegue: `onnxruntime-web` con WebGPU (documentado por el autor); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan contempladas para un artefacto ONNX de audio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Jadson/lfm3-audio-2b-onnx-q2 (este repo) | 2B (decoder) | ONNX, pesos externos | 2 bits, bloque 32 | No disponible | LFM Open License v1.0 | Publico en HF, 0 descargas |
| LiquidAI/LFM3-Audio-2B (q4f16 de Liquid) | 2B | ONNX | 4 bits (`q4f16`) | No disponible | LFM Open License v1.0 | Publicado por Liquid AI |
| LiquidAI/LFM3-Audio-2B (modelo base) | 2B | No disponible | BF16 (referencia) | No disponible | LFM Open License v1.0 | Publicado por Liquid AI |

No se dispone de otros modelos comparables de audio de 2B cuantizados a 2 bits en la informacion disponible. La unica comparacion cuantitativa documentada es la correlacion de desquantizacion de 0,996 frente al float que el autor atribuye al `q4` de Liquid.

## Limitaciones y advertencias

- Calidad notablemente inferior al cuantizado a 4 bits del que deriva: error relativo medio por tensor de 0,358 (maximo 0,394) frente a ~0,09 en el `q4`. Es una perdida esperable en 2 bits sin entrenamiento de compensacion.
- No es la variante full-duplex: la model card indica explicitamente que este es el modelo base y que el entrenamiento full-duplex sigue en curso; los pesos podrian sustituirse en la misma ruta.
- Solo incluye el decoder: el encoder, el depth decoder y el codec deben obtenerse de la publicacion original de Liquid AI, por lo que este repositorio no basta por si solo.
- Licencia LFM Open License v1.0: uso comercial gratuito solo por debajo de los 10 millones de dolares de ingresos anuales; por encima se necesita licencia de Liquid. La requantizacion no altera esas condiciones.
- Sin idiomas declarados: la ficha de Hugging Face marca los idiomas como no disponibles, por lo que no se puede asumir cobertura de castellano.
- Riesgo de alucinacion y sesgos: no se han documentado evaluaciones especificas en recursos escasos como este; la falta de benchmarks impide cuantificar el riesgo.
- Sin informacion de contexto: se desconoce la longitud de ventana soportada y, por tanto, el impacto en conversaciones o audio largos.
- Sin metricas de rendimiento: no hay latencia ni throughput publicados, y la validacion se limita a la carga de sesion y a logits sin NaN.
- Artefacto muy poco adoptado (0 descargas, 0 likes, creado y actualizado el mismo dia) y con un repositorio que la ficha de Hugging Face reporta de 0,0 GB, lo que conviene verificar antes de integrarlo en produccion.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Jadson/lfm3-audio-2b-onnx-q2
- Modelo base: LiquidAI/LFM3-Audio-2B (el enlace de Hugging Face no consta en la informacion proporcionada)
- Descarga directa del grafo: https://huggingface.co/Jadson/lfm3-audio-2b-onnx-q2/resolve/main/decoder_q2.onnx (construido a partir de la URL base citada en la model card)
- Descarga directa de los pesos externos: https://huggingface.co/Jadson/lfm3-audio-2b-onnx-q2/resolve/main/decoder_q2.onnx_data (construido a partir de la URL base citada en la model card)
- Proyecto Alba Web: no disponible
- Paper o blog tecnico: no disponible
