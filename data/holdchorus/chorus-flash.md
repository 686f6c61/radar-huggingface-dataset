# HoldChorus/chorus-flash

## Resumen

Chorus · LLaDA2.1-flash, 4-bit ONNX slices es una exportación por capas del modelo base inclusionAI/LLaDA2.1-flash, un modelo de lenguaje de difusión por bloques con arquitectura mixture-of-experts (MoE) de 102.900 millones de parámetros. Lo publica el usuario HoldChorus bajo licencia Apache-2.0 y su propósito no es servir como modelo monolítico, sino como pieza de un sistema distribuido llamado Chorus: un coordinador ejecuta los embeddings, las tres primeras capas, la última capa y el LM head, mientras cada pestaña del navegador descarga y ejecuta una de las capas intermedias mediante onnxruntime-web sobre WebGPU o WASM.

El interés técnico reside en el formato de despliegue: cada capa se serializa como un grafo ONNX independiente, cuantizado a 4 bits, con las entradas y salidas explícitas (activaciones, claves y valores de la caché KV) y una fidelidad numérica verificada frente a la implementación de referencia en PyTorch con un error absoluto máximo de 6e-7 sobre los pesos dequantizados. Esto permite repartir la inferencia de un modelo de más de 100.000 millones de parámetros entre varios clientes sin que ninguno de ellos vea los pesos completos ni el estado interno más allá de las activaciones intermedias.

La relevancia actual es doble: por un lado, demuestra que la inferencia de un MoE de difusión de gran tamaño puede fragmentarse por capas y ejecutarse en el navegador; por otro, abre la puerta a arquitecturas de servicio donde el cómputo se distribuye entre voluntarios o clientes, con implicaciones directas en privacidad y en coste de infraestructura. El repositorio ocupa 57,4 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión por bloques (diffusion-language-model) con MoE; exportado como grafos ONNX por capa |
| Parametros totales | 102.900 millones (modelo base) |
| Parametros activos | 8 expertos enrutados de 256 más un experto compartido por capa MoE (número exacto de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits: `MatMulNBits` con bloque 32 en matrices densas; `com.microsoft.QMoE` con bloque 64 en expertos enrutados (gate/up fusionados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`layer_XX.onnx` más `layer_XX.onnx.data`), aproximadamente 1,85 GB por capa MoE |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión por bloques con mezcla de expertos: cada capa de decoder combina atención con máscara block-causal y caché KV con una capa MoE de 256 expertos enrutados de los que se activan 8, más un experto compartido. La exportación replica esa estructura capa a capa en ONNX, con entradas `h [B,T,4096]`, `past_k`/`past_v [B,4,P,128]` y `past_len [B]`, y salidas `h_out` junto con las claves y valores de los tokens nuevos. Las matrices densas se cuantizan con `MatMulNBits` a 4 bits con bloque 32, mientras que los expertos enrutados usan el operador `com.microsoft.QMoE` a 4 bits con bloque 64 y las proyecciones gate y up fusionadas.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; la model card solo describe el proceso de exportación y cuantización. La innovación destacable es la verificación de equivalencia numérica: el grafo de cada capa coincide con la capa de referencia en PyTorch con un error absoluto máximo de 6e-7 dados los mismos pesos dequantizados, comprobación realizada sobre LLaDA2.1-mini, que comparte arquitectura. El sistema Chorus reparte la ejecución entre un coordinador y pestañas de navegador, de modo que cada cliente solo recibe activaciones intermedias y nunca los pesos del modelo completo.

## Capacidades

- Generación de texto mediante difusión por bloques, con decodificación iterativa en lugar de generación autorregresiva token a token.
- Razonamiento y generación de contenido en el modelo base, aunque las capacidades concretas del checkpoint cuantizado no están documentadas en la model card.
- Ejecución distribuida por capas: cada pestaña del navegador ejecuta una única capa del decoder y devuelve las activaciones y la caché KV al coordinador.
- Compatibilidad con onnxruntime-web en dos backends: WebGPU para aceleración por GPU del navegador y WASM como alternativa por CPU.
- Soporte de caché KV incremental con máscara block-causal, lo que permite reutilizar el contexto entre pasos de difusión.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito; no disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia distribuida en el navegador: desplegar un coordinador que sirva los embeddings, las tres primeras capas, la última capa y el LM head, mientras los clientes ejecutan capas intermedias con onnxruntime-web; adecuado para experimentar con cómputo voluntario sin exponer los pesos completos.
- Investigación sobre privacidad en inferencia: cada pestaña solo ve activaciones intermedias, lo que permite estudiar qué información se filtra en cada capa y diseñar esquemas de reparto que minimicen la exposición del estado interno.
- Docencia y demostraciones de arquitecturas MoE: al estar cada capa aislada en un grafo ONNX de unos 1,85 GB, resulta viable mostrar en un aula cómo se comporta una capa de atención con máscara block-causal y una capa MoE con 256 expertos.
- Pruebas de cuantización a 4 bits: los operadores `MatMulNBits` y `com.microsoft.QMoE` con bloques de 32 y 64 sirven como banco de pruebas para medir la degradación numérica frente a la referencia en PyTorch, dado el margen de 6e-7 documentado.
- Prototipado de servicios peer-to-peer de inferencia: el formato por capas encaja en arquitecturas donde varios nodos aportan cómputo y un coordinador orquesta el pipeline, útil para validar latencia y throughput antes de invertir en GPU dedicadas.
- Evaluación de WebGPU en producción: permite medir el rendimiento real de onnxruntime-web con un modelo de gran tamaño y comparar WebGPU frente a WASM en distintos navegadores y hardware de cliente.
- Reproducción de la equivalencia numérica: usar los grafos exportados para verificar de forma independiente que la cuantización a 4 bits mantiene la fidelidad declarada frente a la implementación de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la equivalencia numérica de cada capa frente a la referencia en PyTorch (error absoluto máximo de 6e-7) y el tamaño aproximado de 1,85 GB por capa MoE.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; cada capa MoE ocupa aproximadamente 1,85 GB en disco, por lo que una pestaña que ejecute una sola capa necesita espacio para ese grafo más las activaciones y la caché KV.
- GPU recomendadas: no disponibles; el sistema está pensado para GPU de cliente accesibles vía WebGPU, no para A100 o H100, aunque el coordinador que ejecuta embeddings, primeras capas, última capa y LM head requeriría hardware más capaz.
- Compatibilidad con GPU de consumo: no confirmada; depende del soporte de WebGPU del navegador y de la memoria disponible en el cliente.
- Opciones de despliegue: onnxruntime-web con backend WebGPU o WASM, integrado en el sistema Chorus; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chorus · LLaDA2.1-flash 4-bit ONNX slices | 102.900 M (base) | no disponible | ONNX por capas, 4 bits | Apache-2.0 | Hugging Face, 0 descargas |
| inclusionAI/LLaDA2.1-flash (base) | 102.900 M | no disponible | no disponible | no disponible | Hugging Face |
| inclusionAI/LLaDA2.1-mini | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes ni de alternativas de difusión por bloques con las que contrastar parámetros, contexto o latencia.

## Limitaciones y advertencias

- El repositorio no es un modelo autónomo: sin el coordinador de Chorus y sin el resto de capas, los grafos ONNX aislados no producen texto.
- La cuantización a 4 bits con bloques de 32 y 64 introduce degradación numérica no cuantificada en la model card más allá de la equivalencia de los grafos frente a los pesos dequantizados.
- No hay información sobre sesgos, alucinación, idiomas soportados ni comportamiento en dominios sensibles; el modelo base tampoco los documenta en la información disponible.
- El tamaño del repositorio (57,4 GB) y el requisito de descargar capas completas en el cliente limitan su uso a entornos con ancho de banda suficiente.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas en esta ficha; conviene verificar la licencia de inclusionAI/LLaDA2.1-flash antes de producción.
- La verificación de equivalencia se realizó sobre LLaDA2.1-mini, que comparte arquitectura, no sobre el checkpoint flash; la validez para este último se infiere, no se demuestra en la model card.
- No se documentan garantías de soporte, mantenimiento ni actualizaciones del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HoldChorus/chorus-flash
- Modelo base: https://huggingface.co/inclusionAI/LLaDA2.1-flash
