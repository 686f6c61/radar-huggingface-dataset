# ggufvault/NeuralDaredevil-8B-abliterated-GGUF

## Resumen

NeuralDaredevil-8B-abliterated-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo mlabonne/NeuralDaredevil-8B-abliterated, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 8.030 millones de parametros con arquitectura LlamaForCausalLM, derivado de la familia Llama 3 y afinado con mezclas de DPO/ORPO, en una variante "abliterated" que elimina (o reduce) los mecanismos de rechazo aprendidos durante el alineamiento.

El repositorio no contiene el modelo original, sino conversiones estaticas K-Quant generadas con llama.cpp en cuatro precisiones (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensadas para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La ventana de contexto maxima es de 8.192 tokens y la licencia es llama3. Es relevante ahora porque permite desplegar un modelo conversacional de 8B en hardware de consumo con un equilibrio razonable entre calidad y huella de memoria (desde ~5,3 GB en Q4_K_M hasta ~8,5 GB en Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, familia Llama 3) |
| Parametros totales | 8.030.261.248 (~8,03B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado |
| Idiomas soportados | no disponibles (la model card no declara lista de idiomas) |
| Licencia | llama3 |
| Formato de pesos | GGUF (generado con llama.cpp); plantilla de chat Llama 3 embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de la familia Llama 3 con 8,03B de parametros y 8.192 tokens de contexto. El linaje es: mlabonne/Daredevil-8B-abliterated → mlabonne/NeuralDaredevil-8B-abliterated → esta conversion GGUF. La variante "abliterated" se obtiene mediante tecnicas de abliteracion que identifican y suprimen la direccion de rechazo en el espacio de activaciones, de modo que el modelo responde a peticiones que el modelo alineado original rechazaria.

El ajuste fino documentado en la model card usa el dataset `mlabonne/orpo-dpo-mix-40k`, una mezcla de preferencias con ORPO y DPO. No se detallan en la informacion disponible el numero total de tokens de preentrenamiento, la composicion completa del corpus base ni si hubo fases adicionales de RLHF. La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant; el corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat multiturno, tool calling, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibracion). Los valores por defecto de muestreo del modelo fuente son temperatura 0,6 y top_p 0,9.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla de chat Llama 3 (`<|begin_of_text|>`, `<|start_header_id|>`, `<|eot_id|>`).
- Razonamiento y matematicas basicas: el modelo fuente reporta 71,8 en GSM8k (5-shot), lo que indica capacidad de resolver problemas aritmeticos de varios pasos.
- Generacion de codigo: el corpus de calibracion incluye instrucciones de codigo Python, y el modelo fuente obtiene resultados razonables en tareas de programacion aunque no se reportan benchmarks especificos de codigo.
- Respuestas a peticiones que modelos alineados rechazan, gracias a la abliteracion (util para investigacion sobre seguridad, red teaming o generacion sin filtros).
- Soporte de tool calling / function calling: inferido del corpus de calibracion y de los tags del repositorio (no se documenta un formato especifico de herramientas).
- Capacidad multilingue: no documentada; la model card no declara idiomas soportados, por lo que se asume un sesgo hacia el ingles.
- No dispone de vision, audio ni modo de razonamiento explicito (etiquetas think) segun la informacion disponible.

## Casos de uso

- Asistente conversacional local sin conexion: con Q4_K_M (5,31 GB) cabe en una GPU de consumo de 8 GB y permite mantener conversaciones multiturno de hasta 8.192 tokens en Ollama o LM Studio, util para entornos con requisitos de privacidad donde los datos no pueden salir de la maquina.
- Investigacion sobre seguridad y alineamiento: la variante abliterated permite estudiar el comportamiento de modelos sin mecanismos de rechazo, comparar respuestas frente al modelo alineado y evaluar riesgos de jailbreak en pipelines controlados.
- Generacion de codigo en local: el modelo se puede integrar en editores (por ejemplo, mediante extensiones que hablen con llama.cpp) para autocompletado y generacion de funciones Python, aprovechando el ajuste sobre instrucciones de codigo del corpus de calibracion.
- Prototipado de agentes y tool calling: la plantilla Jinja embebida y el soporte de `--jinja` en llama.cpp permiten usar el modelo como backend de agentes que invocan funciones, aunque la ventana de 8K limita la longitud de las trazas.
- Clasificacion y extraccion de informacion en lotes: con Q8_0 (8,54 GB) se obtiene una calidad casi identica a BF16, adecuada para tareas de etiquetado, resumen y extraccion estructurada en servidores con GPU de 12-16 GB.
- Educacion y tutoria tecnica: el modelo puede explicar conceptos de programacion y matematicas paso a paso, con la advertencia de que la variante abliterated no aplica filtros de contenido.
- Redaccion creativa sin restricciones: para casos donde se necesita generar texto sin rechazos tematicos, siempre que el uso cumpla la licencia Llama 3.

## Benchmarks y rendimiento

Resultados reportados por el modelo base upstream (mlabonne/NeuralDaredevil-8B-abliterated), copiados en la model card:

| Benchmark | Puntuacion |
|---|---:|
| AI2 Reasoning Challenge (25-shot, accuracy normalizada) | 69,28 |
| HellaSwag (10-shot, accuracy normalizada) | 85,05 |
| MMLU (5-shot, accuracy) | 69,1 |
| TruthfulQA (0-shot, mc2) | 60 |
| Winogrande (5-shot, accuracy) | 78,69 |
| GSM8k (5-shot, accuracy) | 71,8 |

No se han publicado en la informacion disponible resultados de benchmarks especificos para las versiones cuantizadas GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0); los datos anteriores corresponden al modelo fuente sin cuantizar.

## Requisitos de hardware

- VRAM/RAM minima segun cuantizacion (datos de la model card): Q8_0 ~10,4 GB; Q6_K ~8,3 GB; Q5_K_M ~6,9 GB (estimado a partir del tamano de fichero de 6,85 GB); Q4_K_M ~6,5 GB (fichero de 5,31 GB).
- GPU recomendadas: Q8_0 en RTX 4080/4090 (16-24 GB) o A100/H100 para servidores; Q6_K en RTX 4070 Ti o superiores (12-16 GB); Q5_K_M y Q4_K_M en RTX 3060/4060 de 8 GB o GPUs con 8 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con Q4_K_M y en tarjetas de 12 GB o mas con Q6_K y Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card); tambien es compatible con endpoints de Hugging Face segun los tags.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia general, un modelo de 8B en Q4_K_M suele generar decenas de tokens por segundo en GPUs de consumo, pero no se han publicado mediciones para esta conversion concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NeuralDaredevil-8B-abliterated-GGUF (este) | 8,03B | 8.192 | llama3 | GGUF (Q4_K_M a Q8_0) | Variante abliterated, sin filtros de rechazo, calibracion multi-dominio |
| mlabonne/NeuralDaredevil-8B-abliterated | 8,03B | 8.192 | llama3 | safetensors (BF16) | Modelo fuente sin cuantizar; requiere ~16 GB en BF16 |
| Llama 3 8B Instruct | 8,03B | 8.192 | llama3 | safetensors, GGUF | Modelo oficial alineado con RLHF; rechaza peticiones daninas |
| Mistral 7B Instruct | 7,24B | 32.768 | Apache 2.0 | safetensors, GGUF | Contexto mucho mayor y licencia permisiva, pero menor tamano |

La comparativa se limita a modelos de la misma categoria (8B densos, familia Llama/Mistral); no se dispone de datos de benchmarks de esta conversion GGUF para comparar directamente con las alternativas.

## Limitaciones y advertencias

- La abliteracion elimina o reduce los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o sesgado sin advertir; no es apto para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion propio de un modelo de 8B: el 69,1 en MMLU y el 60 en TruthfulQA indican una fiabilidad moderada, insuficiente para tareas de alta precision sin verificacion humana.
- La ventana de contexto de 8.192 tokens es limitada frente a modelos actuales de 32K o 128K; no es adecuada para documentos largos o conversaciones extensas.
- Sesgos conocidos: no se documentan analisis de sesgo en la informacion disponible, pero los modelos Llama 3 presentan sesgos de genero, raza y cultura que la abliteracion puede amplificar.
- Restricciones de licencia: la licencia llama3 impone condiciones de uso (politica de uso aceptable de Meta, obligaciones de atribucion y umbrales para uso comercial a gran escala); es necesario revisar los terminos antes de desplegar en produccion.
- La cuantizacion Q4_K_M introduce perdida de calidad frente a BF16, especialmente en tareas de razonamiento y codigo; para aplicaciones sensibles se recomienda Q6_K o Q8_0.
- No se declaran idiomas soportados; el rendimiento en castellano no esta garantizado y probablemente sea inferior al ingles.
- El repositorio tiene 0 likes y 1.417 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-GGUF
- Modelo base: https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated
- Linaje upstream: https://huggingface.co/mlabonne/Daredevil-8B-abliterated
- Variante iQuant: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de ajuste: https://huggingface.co/datasets/mlabonne/orpo-dpo-mix-40k
