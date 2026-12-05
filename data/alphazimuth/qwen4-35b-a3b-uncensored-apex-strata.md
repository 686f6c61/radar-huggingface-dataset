# alphaZimuth/Qwen4-35B-A3B-Uncensored-APEX-Strata

## Resumen

Qwen4-35B-A3B-Uncensored-APEX-Strata es un paquete de inferencia precompilado publicado por alphaZimuth para el motor Strata Terminal, orientado a Windows con GPU NVIDIA CUDA. No se trata de un modelo entrenado desde cero, sino de una redistribucion cuantizada del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de la familia Qwen4 en su variante MoE de 35B parametros totales y 3B activos. El paquete incluye el tronco GGUF dividido, su tabla PLE (lookup table) correspondiente y un engine pack precompilado con tokenizer, todo listo para lanzarse con el launcher Start-Strata.cmd.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de distribucion de modelos pensada para ejecucion local en hardware de consumo, con tres niveles de calidad (Nano, Balanced, Quality) y metricas de prefill y decode medidas en una RTX 5090 D v2 de 24 GB. Por otro, ejemplifica una practica creciente: la publicacion de paquetes de inferencia "listos para usar" que encapsulan cuantizacion, motor y tokenizer, reduciendo la friccion de despliegue a costa de atarse a un runtime concreto.

El modelo subyacente es un transformer con mezcla de expertos (MoE), afinado por OpenUncensored para eliminar restricciones de alineamiento. La licencia declarada es Apache 2.0, lo que permite uso comercial, aunque el autor original del checkpoint base no ha publicado detalles de entrenamiento ni benchmarks en la informacion disponible. El repositorio ocupa 116,6 GB y acumula 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base |
| Parametros totales | 20.480.458.752 (dato real de safetensors); la nomenclatura del nombre indica 35B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | 3B (indicado por el sufijo A3B del nombre) |
| Longitud de contexto | 32K tokens (configurado por el launcher de Strata) |
| Tipos de cuantizacion | GGUF en tres tiers: Nano (Q4_0 PLE, 24,71 GB), Balanced (Q8_0 PLE, 48,80 GB), Quality (Q6_K en expertos enrutados y Q5_0 PLE, 44,76 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido (split GGUF trunk) mas tabla PLE y engine pack propietario de Strata |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos, tal como indica la nomenclatura Qwen4-35B-A3B: 35B parametros totales y 3B activos por token. El checkpoint del que deriva este paquete es OpenUncensored/Qwen4-35B-A3B-Uncensored, en revision e347b9c6954e6a2277e6805247cc8497488b2c2a, un afinamiento del Qwen4 original orientado a eliminar el alineamiento restrictivo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el checkpoint base.

La innovacion tecnica de este paquete no reside en el modelo, sino en el formato de distribucion. Strata Terminal utiliza una tabla PLE (lookup table) separada del tronco GGUF, lo que permite cambiar la precision de esa tabla sin recompilar el modelo completo. El launcher sirve un contexto de 32K con KV cache en INT8 y soporta decodificacion especulativa mediante el flag --spec 2. Los tres tiers permiten al usuario elegir entre velocidad de decode (Nano, 248,7 tok/s), velocidad de prefill (Balanced, 6.062,6 tok/s) o calidad de cuantizacion (Quality, Q6_K en expertos enrutados).

## Capacidades

- Generacion de texto autoregresiva en ingles y, presumiblemente, multilingue, aunque los idiomas no estan declarados en la informacion disponible.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4, si bien no se documentan capacidades especificas en la model card del paquete.
- Modo "uncensored": el checkpoint base ha sido afinado para reducir rechazos y restricciones de contenido.
- Servidor compatible con la API de OpenAI en http://127.0.0.1:8080/v1, lo que facilita la integracion con clientes existentes.
- Soporte de decodificacion especulativa (--spec 2) para acelerar la generacion.
- Gestion de contexto largo de hasta 32K tokens con KV cache INT8.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo Windows con GPU NVIDIA: el paquete esta disenado para lanzarse con doble clic en Start-Strata.cmd, lo que reduce la barrera de entrada para investigadores que quieren probar un MoE de gran tamano sin configurar manualmente llama.cpp o vLLM.
- Prototipado rapido de aplicaciones de texto: el servidor compatible con OpenAI permite apuntar cualquier cliente (LangChain, LlamaIndex, SDK oficial) a http://127.0.0.1:8080/v1 sin cambiar codigo.
- Investigacion sobre alineamiento y censura: al ser un checkpoint "uncensored", resulta util para estudiar el comportamiento del modelo ante prompts que el Qwen4 original rechazaria, comparando respuestas entre el modelo base y este afinamiento.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o material editorial donde las restricciones de contenido del modelo original serian un obstaculo, con la advertencia de que el usuario asume la responsabilidad legal del output.
- Evaluacion comparativa de cuantizaciones: los tres tiers (Nano, Balanced, Quality) permiten medir el impacto de la precision en la calidad del output y en el throughput sobre el mismo hardware, algo util para calibrar pipelines de produccion.
- Procesamiento de documentos largos: con 32K de contexto y KV cache INT8, el modelo puede resumir o extraer informacion de contratos, informes o articulos que no caben en modelos de contexto corto.
- Fine-tuning posterior sobre dominio especifico: al estar bajo Apache 2.0 y distribuirse en GGUF, sirve como punto de partida para adaptaciones con LoRA, aunque el formato GGUF complica el reentrenamiento directo y requeriria volver al checkpoint BF16 original.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de throughput del propio paquete, medidas en una RTX 5090 D v2 de 24 GB con contexto de 32K, KV cache INT8 y --spec 2:

| Tier | Tamano de descarga | PLE | Prefill (tok/s) | Decode (tok/s) |
|---|---:|---|---:|---:|
| Nano | 24,71 GB | Q4_0 | 3.192,0 | 248,7 |
| Balanced | 48,80 GB | Q8_0 | 6.062,6 | 195,4 |
| Quality | 44,76 GB | Q5_0 | 6.000,8 | 171,9 |

El autor indica que la mediana de throughput difirio menos de un 2% entre el paquete precompilado y la misma configuracion leyendo la PLE desde el GGUF original. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni para el modelo base ni para este paquete.

## Requisitos de hardware

- VRAM estimada: el tier Nano (24,71 GB) requiere al menos 24 GB de VRAM para caber con contexto de 32K y KV cache INT8; el tier Balanced (48,80 GB) y el Quality (44,76 GB) exigen 48 GB o mas, por lo que no caben en GPU de consumo de 24 GB.
- GPU recomendadas: RTX 5090 D v2 de 24 GB para el tier Nano (unica configuracion medida por el autor); para Balanced y Quality se necesitan GPUs de 48 GB o superiores, como A6000, A100 80GB o H100.
- Cabe en GPU de consumo: solo el tier Nano en RTX 5090 o RTX 4090 (24 GB), con la advertencia de que el contexto util se vera reducido si se comparte VRAM con el sistema.
- Opciones de despliegue: exclusivamente Strata Terminal (version 0.1.74.4 probada, engine 0.1.74) con el engine q4_lite NVIDIA CUDA. No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput: segun la tabla anterior, el tier Nano alcanza 248,7 tok/s de decode y 3.192,0 tok/s de prefill; el Balanced prioriza prefill (6.062,6 tok/s) a costa de decode (195,4 tok/s).
- Sistema operativo: Windows con NVIDIA CUDA; no se menciona soporte de Linux o macOS.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de este paquete, por lo que la comparativa se limita a caracteristicas estructurales. Se comparan con alternativas MoE de tamano y proposito similares:

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato de despliegue |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-APEX-Strata | 20,48B reales (nominal 35B) / 3B | 32K | Apache 2.0 | GGUF + Strata (Windows/CUDA) |
| Qwen4-35B-A3B (original) | 35B / 3B | no disponible | no disponible | safetensors, GGUF |
| Mixtral 8x7B | 46,7B / 12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | 15,7B / 2,4B | 32K | no disponible | safetensors |

La ventaja principal de este paquete es el throughput medido en hardware de consumo y la integracion con un launcher que abstrae la configuracion. La desventaja es la dependencia de un runtime propietario y la falta de benchmarks de calidad que permitan comparar su rendimiento real frente a Mixtral o DeepSeek-V2-Lite.

## Limitaciones y advertencias

- Discrepancia de parametros: el nombre indica 35B pero el dato real de safetensors es 20,48B. Esta inconsistencia no se aclara en la model card y debe verificarse antes de dimensionar hardware.
- Dependencia de runtime: el paquete solo funciona con Strata Terminal en Windows con CUDA. No es portable a llama.cpp, Ollama, vLLM ni a entornos Linux, lo que limita su uso en produccion o en la nube.
- Modelo "uncensored": el checkpoint base ha sido afinado para eliminar restricciones de contenido, lo que implica riesgo de generar material ofensivo, ilegal o danino. El usuario asume la responsabilidad legal y etica del output.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad, y los modelos afinados para eliminar rechazos suelen mostrar menor calibracion en la deteccion de incertidumbre.
- Idiomas no declarados: no se especifica que lenguas soporta el modelo, por lo que el rendimiento en castellano es desconocido.
- Sin benchmarks de calidad: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones humanas, ni para el modelo base ni para el paquete, lo que impide comparar su calidad real frente a alternativas.
- Licencia: Apache 2.0 permite uso comercial, pero el checkpoint base (OpenUncensored/Qwen4-35B-A3B-Uncensored) podria tener condiciones adicionales no reflejadas en este paquete; conviene revisar la licencia del modelo original.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.
- Variabilidad en outputs largos: el autor reporta que las salidas largas de Balanced y Quality variaron entre reinicios con temperatura 0, lo que indica falta de determinismo incluso con decodificacion greedy.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alphaZimuth/Qwen4-35B-A3B-Uncensored-APEX-Strata
- Checkpoint base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Release GGUF original: https://huggingface.co/alphaZimuth/Qwen4-35B-A3B-Uncensored-APEX-GGUF
- Releases de Strata Terminal: https://github.com/Niko1221/Strata/releases
- Interfaz local de Strata: http://127.0.0.1:8080/
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Resultados A/B: results.json (incluido en el repositorio)
- Checksums: SHA256SUMS.txt (incluido en el repositorio)
