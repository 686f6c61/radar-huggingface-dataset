# ggufvault/gemma-4-E4B-GGUF

## Resumen

gemma-4-E4B-GGUF es la version cuantizada en formato GGUF del modelo multimodal google/gemma-4-E4B, publicada por el usuario ggufvault. El modelo base pertenece a la familia Gemma 4 de Google y emplea la arquitectura Gemma4ForConditionalGeneration, con capacidad de procesar entradas de texto e imagen (pipeline image-text-to-text) y un total de aproximadamente 7.518 millones de parametros segun los metadatos del Hub. La cuantizacion esta pensada para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El repositorio ofrece cuatro niveles de cuantizacion estatica K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generados con llama.cpp y su modulo de proyeccion multimodal mmproj, lo que permite desplegar el modelo con capacidades de vision en hardware de consumo. El archivo recomendado, Q4_K_M, ocupa 6,18 GB y requiere unos 7,6 GB de VRAM o RAM, lo que lo situa al alcance de GPUs consumer de gama alta.

Su relevancia actual radica en que facilita el uso offline y privado de un modelo multimodal de casi 8.000 millones de parametros bajo licencia Apache 2.0, con soporte documentado de tool calling mediante el formato de turnos de Gemma 4 y una calibracion orientada a chat, codigo y razonamiento matematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, texto + vision) |
| Parametros totales | 7.518.069.290 (~8,00 B segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de Ollama usa num_ctx 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-quant); variantes IQ4_NL, IQ4_XS, IQ3_M en el repositorio ggufvault/gemma-4-E4B-i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivo mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma4ForConditionalGeneration, un transformer multimodal que combina un decodificador de lenguaje con un codificador de vision y un proyector multimodal (mmproj en el ecosistema GGUF). El pipeline declarado es image-text-to-text, con la etiqueta any-to-any, lo que indica soporte de entradas y salidas multimodales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La cuantizacion se realizo con llama.cpp mediante K-quants estaticas y una calibracion propia denominada GGUFVault v6 Hybrid (chat + tool + code + CoT). El corpus de calibracion combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). Los valores por defecto de generacion del modelo base son temperature=1.0, top_p=0.95 y top_k=64, y el formato de prompt emplea los tokens de parada `<turn|>` y `<eos>`.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con el formato de turnos de Gemma 4.
- Comprension de imagenes y texto (image-text-to-text) mediante el modulo mmproj.
- Soporte de tool calling y function calling nativo al ejecutarse con `--jinja` en llama-server.
- Razonamiento matematico y de cadena de pensamiento, reforzado por la inclusion de GSM8K en la calibracion.
- Generacion de codigo, con calibracion especifica sobre instrucciones de Python.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la informacion disponible.

## Casos de uso

- Asistente local con vision: el modelo puede describir, resumir o extraer informacion de imagenes en un equipo sin conexion a internet, usando llama-mtmd-cli o llama-server con mmproj y cuantizacion Q4_K_M para caber en una GPU consumer.
- Atencion al cliente automatizada: con el formato de turnos de Gemma 4 y soporte de tool calling via `--jinja`, se puede integrar en un servidor OpenAI-compatible (llama-server) para gestionar conversaciones multi-turno y consultar sistemas externos.
- Generacion de codigo en pipelines de desarrollo: la calibracion sobre instrucciones de Python y su integracion en Open WebUI o LM Studio permiten usarlo como asistente de programacion local con privacidad de datos.
- Analisis de documentos con imagenes: extraccion de datos de capturas, formularios o graficos combinando entrada de imagen y texto en un flujo any-to-any.
- Prototipado de agentes con function calling: el soporte de tool calling y el servidor compatible con OpenAI facilitan conectar el modelo a APIs y herramientas en entornos de prueba.
- Educacion y resolucion de problemas matematicos: la inclusion de GSM8K en la calibracion y el razonamiento por pasos lo hacen adecuado para tutoria local sin coste de API.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M caben en RAM de equipos con 8-10 GB, permitiendo inferencia en CPU via llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye una guia de ajuste de hardware y una tabla comparativa de huella de memoria entre cuantizaciones, sin metricas de precision (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM/RAM minima estimada segun la model card: Q8_0 ~9,8 GB (pesos 8,00 GB); Q6_K ~8,7 GB (7,05 GB); Q5_K_M ~8,1 GB (6,60 GB); Q4_K_M ~7,6 GB (6,18 GB).
- GPU recomendadas: no se especifican modelos concretos en la informacion proporcionada; por tamano, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPUs consumer de gama alta con 8-12 GB de VRAM, y Q8_0 requiere alrededor de 10 GB.
- Cabe en GPU consumer: si, con Q4_K_M y Q5_K_M en tarjetas de 8 GB o mas; Q8_0 necesita aproximadamente 10 GB.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli, llama-server con `--jinja`), Ollama (Modelfile con num_ctx 8192, temperature 0.7 y stops `<turn|>` y `<eos>`), LM Studio, Jan, Open WebUI y llama-swap.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-E4B-GGUF (este) | ~8,00 B | no disponible | apache-2.0 | GGUF (K-quants) | Multimodal, con mmproj |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo de lenguaje entrenado con datos web, es previsible que herede sesgos del corpus del modelo base, pero no hay documentacion al respecto en esta ficha.
- Riesgo de alucinacion: no cuantificado; las cuantizaciones Q4_K_M y Q5_K_M introducen perdida adicional de precision frente a BF16, aunque la model card las describe como de alta calidad.
- Limitaciones de contexto o idioma: la longitud de contexto del modelo base no esta documentada en la informacion proporcionada; el ejemplo de Ollama fija num_ctx en 8192. Los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base google/gemma-4-E4B, ya que la model card de la cuantizacion solo declara apache-2.0 para el repositorio derivado.
- Caveats para produccion: el repositorio es una cuantizacion de terceros (ggufvault), no oficial de Google; la calibracion es propia y no se acompanan evaluaciones de precision. Para vision es necesario cargar el archivo mmproj correspondiente. Los archivos pueden estar divididos en shards y hay que pasar solo el primer shard a llama.cpp, Ollama o LM Studio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Variantes iQuant: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q4_K_M: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF/resolve/main/gemma-4-E4B-Q4_K_M.gguf
