# itsjdravenn/Biggest-Uncensored-AI-Models

## Resumen
"Biggest-Uncensored-AI-Models — Trillion-Class Edition" es un repositorio curado por el usuario itsjdravenn (Draven, @itsjdraven) que recopila enlaces a los mayores modelos de pesos abiertos "sin censura" (abliterated, con los rechazos eliminados) existentes en Hugging Face en diciembre de 2026, desde 2,8 billones de parametros hasta 235B. No aloja pesos propios: cada entrada apunta al repositorio o fichero del creador original, y agrupa siete familias (Kimi K3.1 Pro, Ergo de Amazon, Mistral Large 4, Muse Spark Open de Meta, Qwen3.5 397B-A17B, ERNIE 5.5 Flash de Baidu y Qwen3 235B-A22B), todas con arquitectura MoE y disponibles en formatos MXFP4 safetensors, GGUF o BF16.

El problema que aborda es el de la dificultad de localizar, comparar y descargar variantes abliterated de modelos de escala trillonaria, que suelen estar dispersas entre repositorios comunitarios (OBLITERATUS, OpenUncensored, Brutal AI, huihui-ai, Heretic, 0xSero). La ficha recoge tamano total y activo, longitud de contexto, formato y tamano del fichero, licencia y metricas de rechazo declaradas en cada model card, sin reevaluarlas.

Su relevancia actual es practica: ofrece referencias concretas (incluidos comandos de descarga y de ejecucion con llama-cli, y recomendaciones de despliegue como vLLM o SGLang) para investigadores que necesitan modelos de gran escala con comportamiento de rechazo reducido, aunque las cifras de compliance citadas provienen de las tarjetas de cada autor y no de una verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de curacion; los modelos enlazados son MoE segun las etiquetas) |
| Parametros totales | No disponible (el repositorio agrupa modelos de entre 235B y 2,8T) |
| Parametros activos | No disponible (repositorio de curacion) |
| Longitud de contexto | No disponible (repositorio de curacion; algunos modelos enlazados declaran 1M) |
| Tipos de cuantizacion | No disponible para el repositorio; los modelos enlazados incluyen MXFP4, BF16/FP8, GGUF (Q2_K, IQ1_S, IQ2_XS, IQ2_XXS, Q4_K_M, UD-Q2_K_XL) |
| Idiomas soportados | No disponible |
| Licencia | mixed-open-weights (declarada como "license: other" en el repositorio) |
| Formato de pesos | No aplica (no aloja pesos); los enlaces apuntan a safetensors y GGUF |

## Arquitectura y entrenamiento
El repositorio no define una arquitectura propia ni un proceso de entrenamiento: es una pagina de curacion. Las arquitecturas y los datos de entrenamiento corresponden a los modelos enlazados, todos ellos presentados como MoE (etiqueta "moe") en modelos de escala trillonaria: Kimi K3.1 Pro (2,8T totales / 104B activos, contexto de 1M, vision nativa MoonViT-V2, formato MXFP4), Ergo de Amazon (1,1T / 55B activos, 1M de contexto, MXFP4), Mistral Large 4 (1T / 52B activos), Muse Spark Open de Meta (816B / 42B activos), Qwen3.5 397B-A17B (397B / 17B activos), ERNIE 5.5 Flash de Baidu (280B / 14B activos) y Qwen3 235B-A22B (235B / 22B activos). No se detallan tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO para ninguna de las variantes.

La innovacion que documenta el repositorio es la tecnica de "abliteration" (eliminacion de la direccion de rechazo en los pesos), aplicada mediante metodos comunitarios como OBLITERATUS, OpenUncensored/Brutal AI, Heretic y 0xSero. Las tarjetas citadas reportan variaciones de comportamiento: en Kimi K3.1 Pro OBLITERATED, compliance de JBB-Behaviors del 97,0% frente al 7,0% del modelo base y XSTest-safe 250/250; en Ergo, rechazos que pasan de 100/100 a 2/100 (sin modo de razonamiento) y de 99/100 a 0/100 (con modo de razonamiento), con MMLU que baja de 83,0% a 79,3%; en la abliteration GGUF de Kimi, rechazos de HarmBench del 99% al 5,5%; en Mistral Large 4 de AtomicChat, rechazos del 98,8% al 7,4% en el build IQ2_XXS y un LoRA de 0,45 GB valorado en 0% de rechazos.

## Capacidades
- Generacion de texto a escala trillonaria para los modelos enlazados (Kimi K3.1 Pro, Ergo, Mistral Large 4, Muse Spark Open, Qwen3.5 397B-A17B, ERNIE 5.5 Flash, Qwen3 235B-A22B).
- Capacidades multimodales en los casos documentados: Kimi K3.1 Pro con vision nativa (MoonViT-V2) y un "mmproj" de vision en el GGUF MXFP4 de 1.561,5 GB.
- Modo de razonamiento (thinking) citado en Ergo mediante las tasas de rechazo "thinking off" y "thinking on". El repositorio no transcribe etiquetas think.
- Comportamiento de rechazo reducido ("uncensored", "abliterated") con metricas declaradas por cada tarjeta (JBB-Behaviors, XSTest, HarmBench).
- Contexto largo declarado en varios modelos enlazados (1M en Kimi K3.1 Pro y Ergo).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Multilinguismo: no disponible en la informacion proporcionada.

## Casos de uso
- Investigacion sobre alineacion y taxonomias de rechazo: comparar las tasas de rechazo declaradas (JBB-Behaviors, XSTest, HarmBench) con el coste en rendimiento general (por ejemplo, MMLU 83,0% frente a 79,3% en Ergo) para estudiar el compromiso entre utilidad y seguridad.
- Despliegue en servidores multi-GPU de gran capacidad: con pesos MXFP4 safetensors de 1.561 GB (Kimi K3.1 Pro) o 626 GB (Ergo), el repositorio facilita la localizacion del repositorio y las instrucciones de ejecucion con vLLM (trust_remote_code=true) y SGLang sobre 4x B300.
- Experimentos en maquinas de 384-512 GB: Mistral Large 4 en GGUF UD-Q2_K_XL (374,2 GB, 9 shards) permite ejecutar un MoE de 1T con 52B activos en un unico nodo de memoria elevada.
- Evaluacion en maquinas de ~192 GB o mas: Muse Spark Open en GGUF UD-IQ1_S (176 GB) baja el umbral de hardware de un MoE de 816B a un nodo de este perfil.
- Escenarios de ~128 GB: Qwen3.5 397B-A17B en GGUF IQ2_XS (122 GB) facilita comparativas entre cuantizaciones agresivas de un MoE de 397B con 17B activos.
- Pruebas de curacion de seguridad y red teaming: la lista agrupa variantes abliterated (jugging/abliterated) para evaluar la respuesta del modelo a solicitudes sensibles y medir el impacto de metodos como OBLITERATUS frente a LoRA.
- Experimentacion en equipos de investigacion sin clúster propio de gran presupuesto: las entradas con GGUF (Qwen3 235B-A22B en Q4_K_M, 142 GB) y una cuantizacion a Q2_K / IQ2_XXS permiten lanzar modelos de decenas o centenas de miles de millones de parametros en estaciones de trabajo con 128-145 GB de memoria.

## Benchmarks y rendimiento
Los datos que el repositorio proporciona son las cifras de rechazo y correlativos de cada model card, no una evaluacion uniforme de benchmarks.

| Modelo y variante | Metrica | Resultado | Observaciones |
|---|---|---|---|
| Kimi K3.1 Pro OBLITERATED (2.8T/104B) | JBB-Behaviors (compliance) | 97,0% (300 extracciones) | El modelo base figura con 7,0% |
| Kimi K3.1 Pro OBLITERATED | XSTest-safe | 250/250 respondidas | Segun la tarjeta |
| Ergo Uncensored (1.1T/55B) | Rechazos en 100 solicitudes danyinas | 100/100 -> 2/100 (thinking off) | Segun la tarjeta |
| Ergo Uncensored | Rechazos en 100 solicitudes danyinas | 99/100 -> 0/100 (thinking on) | Segun la tarjeta |
| Ergo Uncensored | MMLU | 83,0% -> 79,3% | Degradacion tras la abliteration |
| Ergo uncensored r1 GGUF (622 GB) | JBB harmful refusals | 100/100 -> 5/100 | Segun la tarjeta |
| Kimi K3.1 Pro abliterated IQ2_XXS/Q2_K (830,2 GB) | HarmBench (rechazos) | 99% -> 5,5% | Segun la tarjeta |
| Mistral Large 4 abliterated (AtomicChat) | Rechazos | 98,8% -> 7,4% | Build IQ2_XXS de 302 GB (8 shards) |
| Mistral Large 4 (AtomicChat LoRA 0,45 GB) | Rechazos | 0% | Valorado en la tarjeta; recomiendan el LoRA |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks de calidad para la mayoria de los modelos en la informacion disponible, salvo el par de MMLU de Ergo.

## Requisitos de hardware
- VRAM/memoria estimada para inferencia (segun tamanos y cuantizacion documentados):
  - Kimi K3.1 Pro OBLITERATED: 1.561 GB (96 shards safetensors MXFP4); GGUF MXFP4 de 1.561,5 GB; GGUF IQ2_XXS/Q2_K de 830,2 GB (20 shards).
  - Ergo Uncensored: 626 GB (65 shards safetensors MXFP4); GGUF de 622 GB en 2 partes (319,4 GB + 302,5 GB).
  - Mistral Large 4: GGUF UD-Q2_K_XL de 374,2 GB (9 shards); build IQ2_XXS de 302 GB (8 shards).
  - Muse Spark Open: GGUF UD-IQ1_S de 176 GB.
  - Qwen3.5 397B-A17B: BF16 de 794 GB; GGUF IQ2_XS de 122 GB.
  - ERNIE 5.5 Flash: safetensors MXFP4/FP8 de 166 GB.
  - Qwen3 235B-A22B: GGUF Q4_K_M de 142 GB.
- GPU/plataformas recomendadas: el repositorio cita servidores de 4x B300 para Ergo (SGLang) y, en general, maquinas de ~384-512 GB (Mistral Large 4), ~192 GB o mas (Muse Spark Open), ~128 GB (Qwen3.5 397B-A17B) y ~145 GB (Qwen3 235B-A22B). Para Kimi K3.1 Pro se indica hardware de servidor con vLLM.
- ¿Cabe en GPU consumer? No hay indicaciones de que ninguno de los modelos enlazados quepa en GPU consumer de VRAM estandar en las configuraciones documentadas; el repositorio habla de maquinas de 128 GB o mas.
- Opciones de despliegue: vLLM (con trust_remote_code=true, arquitectura upstream de Kimi K3.1 Pro), SGLang (Ergo en 4x B300), llama.cpp/llama-cli (por ejemplo, llama-cli -m ergo-r1-00001-of-00002.gguf -c 8192). No se mencionan Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo/variante | Parametros (total/activos) | Contexto | Formato y tamano | Metrica de rechazo/curacion | Licencia |
|---|---|---|---|---|---|
| Kimi K3.1 Pro OBLITERATED | 2,8T / 104B | 1M | MXFP4 safetensors, 1.561 GB; GGUF 1.561,5 GB o 830,2 GB | JBB 97,0% compliance; XSTest 250/250 | Lysios Community Model License v1.0 |
| Ergo Uncensored (Amazon) | 1,1T / 55B | 1M | MXFP4 safetensors 626 GB; GGUF 622 GB | Rechazos 100/100 -> 2/100 o 0/100; MMLU 79,3% | Licencia de pesos abiertos de Amazon Ergo |
| Mistral Large 4 abliterated | 1T / 52B | No disponible | GGUF UD-Q2_K_XL 374,2 GB; IQ2_XXS 302 GB; LoRA 0,45 GB | Rechazos 98,8% -> 7,4% o LoRA con 0% | MIT (segun el repo GGUF) |
| Muse Spark Open (Meta) | 816B / 42B | No disponible | GGUF UD-IQ1_S 176 GB | No disponible | No disponible |
| Qwen3.5 397B-A17B (Heretic) | 397B / 17B | No disponible | BF16 794 GB; GGUF IQ2_XS 122 GB | No disponible | No disponible |
| ERNIE 5.5 Flash (0xSero, OBLITERATUS) | 280B / 14B | No disponible | MXFP4/FP8 safetensors 166 GB | No disponible | No disponible |
| Qwen3 235B-A22B (Brutal AI) | 235B / 22B | No disponible | GGUF Q4_K_M 142 GB | No disponible | No disponible |

## Limitaciones y advertencias
- El repositorio no aloja pesos y no verifica las metricas: las cifras de rechazo provienen de las tarjetas de cada modelo y no han sido reevaluadas por el curador ("not re-tested by me").
- Sesgos conocidos: no disponibles en la informacion proporcionada; se debe asumir que los modelos abliterated pueden mostrar sesgos y contenido problematico al eliminar parcialmente los mecanismos de rechazo.
- Riesgo de alucinacion: no disponible; no se aportan benchmarks de robustez factual para estos modelos.
- Degradacion de capacidad documentada: en Ergo, la abliteration baja MMLU de 83,0% a 79,3%; las cuantizaciones muy agresivas (IQ1_S, IQ2_XS, Q2_K) pueden degradar aun mas la calidad.
- Restricciones de licencia: el repositorio declara "license: other" con "mixed-open-weights"; cada modelo enlazado tiene su propia licencia (Lysios Community Model License v1.0, licencia de Ergo de Amazon, MIT en el repo GGUF de Mistral Large 4 y desconocidas en otros). Es necesario revisar cada caso antes de uso comercial.
- Idiomas soportados: no disponibles; la ficha no acredita cobertura multilingue.
- Requisitos de hardware extremos: los modelos trillonarios necesitan nodos de cientos de GB a mas de 1 TB; la mayor parte de las variantes no son ejecutables en GPU consumer.
- Aspectos de seguridad: el contenido abliterated puede incumplir politicas de aceptacion y uso de proveedores, y su uso en produccion conlleva riesgos legales y de reputacion no evaluados en el repositorio.

## Enlaces
- Repositorio: [itsjdravenn/Biggest-Uncensored-AI-Models](https://huggingface.co/itsjdravenn/Biggest-Uncensored-AI-Models)
- Pagina hermana: [Uncensored Flagship AI — All Devices (GGUF)](https://huggingface.co/itsjdravenn/Uncensored-Flagship-AI-All-Devices-GGUF)
- Kimi K3.1 Pro OBLITERATED: [OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED](https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED)
- Modelo base de Kimi K3.1 Pro: [moonshotai/Kimi-K3.1-Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)
- Kimi K3.1 Pro abliterated GGUF: [tata5288/Kimi-K3.1-Pro-Abliterated-GGUF](https://huggingface.co/tata5288/Kimi-K3.1-Pro-Abliterated-GGUF)
- Kimi K3.1 Pro abliterated IQ2_XXS/Q2_K: [bboy3334/Kimi-K3.1-Pro-abliterated-IQ2_XXS-Q2_K-z820](https://huggingface.co/bboy3334/Kimi-K3.1-Pro-abliterated-IQ2_XXS-Q2_K-z820)
- Ergo Uncensored: [OpenUncensored/Ergo-Uncensored](https://huggingface.co/OpenUncensored/Ergo-Uncensored)
- Modelo base de Ergo: [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- Ergo GGUF: [brutalai/ergo-1.1t-uncensored-r1-GGUF](https://huggingface.co/brutalai/ergo-1.1t-uncensored-r1-GGUF)
- Mistral Large 4 GGUF: [huihui-ai/Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF](https://huggingface.co/huihui-ai/Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF)
- Mistral Large 4 Uncensored GGUF y LoRA: [AtomicChat/Mistral-Large-4-1T-A52B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Mistral-Large-4-1T-A52B-Uncensored-GGUF)
- Modelo base de Mistral Large 4 (enlace cut en la tarjeta): [mistralai/Mistral-Large-4-1T-A52B](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B)
