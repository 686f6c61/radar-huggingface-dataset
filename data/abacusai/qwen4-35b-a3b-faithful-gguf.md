# abacusai/Qwen4-35B-A3B-Faithful-GGUF

## Resumen

Qwen4-35B-A3B-Faithful-GGUF es una coleccion de builds GGUF de Qwen4-35B-A3B-Faithful, un modelo derivado de Qwen/Qwen4-35B-A3B al que Abacus.AI ha fusionado una DIAL (Dynamic Inference-Time Activation Levels) directamente en los pesos. La DIAL es un fichero pequeno de niveles de activacion que modifica el comportamiento del modelo sin necesidad de fine-tuning, adaptador ni prompt de sistema. El resultado principal que reporta el autor es una reduccion del 96,5 % en la tasa de alucinacion medida con HHEM sobre el conjunto publico de Vectara: de 5,49 % a 0,60 %.

La relevancia de esta publicacion reside en que traslada esa mejora a formatos ejecutables en local (llama.cpp, Ollama, LM Studio) con cuantizaciones desde IQ4_XS hasta Q8_0, incluyendo matriz de importancia, proyector multimodal F16 y cabezas de prediccion multi-token para decodificacion especulativa. El modelo base es de tipo MoE con 35B parametros activos sobre un total de 55.518.065.792 parametros segun los metadatos del Hub, y la ventana de contexto operativa documentada en los comandos de ejemplo es de 32.768 tokens.

La ficha se publica con informacion limitada: algunos datos (idiomas, benchmarks detallados) no estan disponibles en el material proporcionado y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (35B activos); transformer con atencion por capas no detallada; capacidades multimodales via proyector |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible (la denominacion "35B-A3B" sugiere ~35B totales y ~3B activos, dato no confirmado en la informacion disponible) |
| Longitud de contexto | 32.768 tokens (contexto usado en los comandos de ejemplo y en las cifras de VRAM de la model card) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector F16; MTP draft en Q4_K_M y Q8_0 |
| Idiomas soportados | no disponible (no listados en el repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal F16 en GGUF; cabezas MTP en GGUF |
| Tamano del repo | 222,9 GB (incluye todos los niveles de cuantizacion) |
| Modelo base | abacusai/Qwen4-35B-A3B-Faithful (relacion: quantized) |
| Libreria | gguf |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen4-35B-A3B, un transformer con capas de mezcla de expertos (MoE). Sobre el, Abacus.AI aplica una modificacion DIAL (Dynamic Inference-Time Activation Levels): un conjunto de niveles de activacion que altera el comportamiento interno del modelo sin reentrenamiento, adaptador ni instrucciones en el prompt. La DIAL queda fusionada en los pesos del repositorio principal, y los GGUF aqui publicados son cuantizaciones de esos pesos en bf16.

La generacion de los ficheros se realizo con llama.cpp b12969 a partir de los pesos bf16, empleando una matriz de importancia (imatrix.gguf, 0,39 GB) para minimizar el error de cuantizacion. Se incluye ademas el proyector multimodal `mmproj-Qwen4-35B-A3B-Faithful-F16.gguf` (0,90 GB) para entrada de imagenes y dos cabezas de prediccion multi-token (MTP) que actuan como modelos borrador para decodificacion especulativa (`mtp-...-Q4_K_M.gguf`, 1,29 GB; `mtp-...-Q8_0.gguf`, 2,02 GB). El repositorio con la version sin DIAL, a los mismos niveles de cuantizacion, esta en abacusai/Qwen4-35B-A3B-GGUF. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas no especificados.
- Razonamiento con modo "thinking" activable o desactivable: la model card indica `{"enable_thinking": false}` y senala que las cifras de cabecera se obtuvieron con el modo desactivado. Las etiquetas think no se muestran como literal en la configuracion recomendada.
- Entrada de imagenes mediante el proyector multimodal F16 (`--mmproj`).
- Llamada a herramientas (tool calling): el repositorio incluye pruebas de carga con una solicitud de tool call en todos los ficheros.
- Decodificacion especulativa con las cabezas MTP proporcionadas (`-md mtp-...`).
- Uso en modo servidor compatible con endpoints (tag `endpoints_compatible`), operativo en llama.cpp, Ollama y LM Studio.
- Reduccion de alucinaciones medida con HHEM: 0,60 % frente al 5,49 % del modelo base sin DIAL (medido en bf16, no en GGUF).

## Casos de uso

- Atencion al cliente automatizada con respuestas verificables: el descenso de la tasa de alucinacion en HHEM (5,49 % -> 0,60 %) hace al modelo adecuado para asistentes que generan respuestas sobre documentacion de producto, donde la probabilidad de inventar hechos debe ser baja. Con 32.768 tokens de contexto puede atender conversaciones multi-turno con el historial completo y el articulo de base.
- Generacion de documentacion tecnica con auditoria de contenido: en pipelines de documentacion interna, el modelo puede redactar resumenes y fichas y luego molerse mediante otro modelo juez; la DIAL reduce la tasa de afirmaciones no respaldadas sin cambiar el prompt.
- Asistentes RAG en local: instalado con llama-server (Q4_K_M) o Ollama, el modelo consume 21,8 GiB de VRAM a 32K, de modo que un bucle de recuperacion aumentada con contexto de 32K cabe en una GPU de 24 GB como la RTX 4090. Es aplicable a legal, soporte tecnico y consulta de manuales dentro de la red local.
- Analisis de imagenes con instrucciones de texto: el proyector multimodal permite extraer campos de capturas, formularios escaneados o diagramas, con el modelo generando resumenes en texto. Los ficheros de prueba cubren solicitudes con imagen.
- Procesamiento de llamadas a herramientas (function calling): el modelo puede integrarse como agente que decide que funcion invocar en APIs internas; el repositorio verifica la carga con al menos una solicitud de tool call.
- Generacion asistida en editor de codigo y refactoring: por su naturaleza MoE y el modo thinking desactivable, la inferencia en local con Q4_K_M puede emplearse para completar y revisar codigo; con las cabezas MTP se acelera la decodificacion en escritorio.
- Extraccion de informacion estructurada de informes largos: con 32.768 tokens de contexto, permite cargar un articulo o expediente completo y devolver un resumen o campo JSON; la reduccion de alucinacion reportada en HHEM hace mas fiable la salida.
- Comparativa A/B con el modelo base: el repositorio paralelo abacusai/Qwen4-35B-A3B-GGUF permita evaluar el efecto de la DIAL a niveles de cuantizacion identicos, util en experimentos de investigacion interna.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B-Faithful (bf16) | Modelo base sin DIAL |
|---|---|---|
| Tasa de alucinacion HHEM (conjunto publico de Vectara) | 0,60 % | 5,49 % |

Los datos anteriores se midieron sobre los pesos bf16 del repositorio principal, no sobre los ficheros GGUF. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

| Fichero | Cuantizacion | Tamano | VRAM a 32K (todos los layers en GPU, sin proyector) |
|---|---|---:|---:|
| Qwen4-35B-A3B-Faithful-IQ4_XS.gguf | IQ4_XS | 31,02 GB | 19,5 GiB |
| Qwen4-35B-A3B-Faithful-Q4_K_M.gguf | Q4_K_M | 36,01 GB | 21,8 GiB |
| Qwen4-35B-A3B-Faithful-Q5_K_M.gguf | Q5_K_M | 40,84 GB | 25,0 GiB |
| Qwen4-35B-A3B-Faithful-Q6_K.gguf | Q6_K | 51,01 GB | 28,5 GiB |
| Qwen4-35B-A3B-Faithful-Q8_0.gguf | Q8_0 | 59,40 GB | 36,2 GiB |

- VRAM adicional: el proyector F16 ocupa ~0,90 GB; las cabezas MTP ocupan 1,29 GB (Q4_K_M) y 2,02 GB (Q8_0); la matriz de importancia (0,39 GB) se usa en cuantizacion, no inferencia.
- GPU recomendadas: para Q4_K_M a 32K, una GPU con 24 GB (RTX 4090, RTX 3090) es el minimo recomendado; IQ4_XS cabe en una RTX 4090 con margen. Para Q5_K_M y superiores son necesarias GPUs de 32-48 GB (A6000, L40S, A100 40 GB). Q8_0 a 32K requiere 36,2 GiB, apto para A100 80 GB, H100 o dos GPU consumer de 24 GB.
- Despliegue: llama.cpp (`llama-server -hf abacusai/...:Q4_K_M --jinja -c 32768 --temp 0 --chat-template-kwargs '{"enable_thinking": false}'`), Ollama (`ollama run hf.co/abacusai/...:Q4_K_M`) y LM Studio. El flag `--jinja` es obligatorio para el chat template; el `--mmproj` activa la entrada de imagenes y `-md` selecciona la cabeza MTP como borrador para decodificacion especulativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| abacusai/Qwen4-35B-A3B-Faithful-GGUF | 55.518.065.792 totales (35B activos, MoE) | 32.768 tokens | HHEM 0,60 % | Apache 2.0 | GGUF en llama.cpp, Ollama, LM Studio |
| abacusai/Qwen4-35B-A3B-GGUF (base sin DIAL) | 55.518.065.792 totales (35B activos, MoE) | 32.768 tokens | HHEM 5,49 % | Apache 2.0 | GGUF en llama.cpp, Ollama, LM Studio |
| Qwen/Qwen4-35B-A3B (modelo original) | ~35B（no confirmado en el repo） | no disponible | no disponible | no disponible | pesos originales en Hugging Face |
| Otros modelos MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de benchmarks comparativos con otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente que la cifra de HHEM (0,60 %) se midio sobre pesos bf16 del repositorio principal; los ficheros GGUF cuantizados "pueden comportarse ligeramente distinto".
- La cuantizacion tiene impacto variable segun el fichero: IQ4_XS y Q4_K_M son los mas reducidos (31-36 GB), con mas derivacion que Q6_K y Q8_0.
- La mejora reportada es especifica de la tarea de fidelidad (HHEM sobre el conjunto de Vectara); no se presentan resultados en razonamiento, codigo, matematicas u otros dominios que permitan extrapolar.
- El modo thinking debe desactivarse para reproducir las cifras de cabecera; con thinking activado el comportamiento puede diferir.
- La ventana operativa documentada en los comandos de ejemplo es de 32.768 tokens; no se aportan datos de extension de contexto ni de degradacion a contextos mayores.
- Los idiomas soportados no estan listados en el repositorio; no es posible afirmar cobertura multilingue sin verificacion.
- El tag `dial` en el nombre corresponde a Dynamic Inference-Time Activation Levels y no a un mecanismo diferente; el repositorio depende de llama.cpp b12969 o posterior para las funcionalidades MTP y proyector descritas.
- Licencia Apache 2.0: uso comercial permitido con atribucion y avisos segun los terminos; debe revisarse `LICENSE` y `NOTICE` del repositorio principal.
- No hay informacion sobre sesgos conocidos, ni sobre volumen de datos de entrenamiento o alineacion del modelo original.
- Riesgo de alucinacion residual: la propia model card indica que la DIAL reduce la tasa HHEM, no que la elimine; no existe garantia de fidelidad fuera del dominio medido.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/abacusai/Qwen4-35B-A3B-Faithful-GGUF
- Hugging Face (modelo principal): https://huggingface.co/abacusai/Qwen4-35B-A3B-Faithful
- Hugging Face (GGUF base sin DIAL): https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- DIAL (Abacus.AI): https://abacus.ai
