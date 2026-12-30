# BFuzed/Muse-Glimmer-1.5-30B-BFuzed

## Resumen

Muse-Glimmer-1.5-30B-BFuzed es una conversion del modelo multimodal Muse-Glimmer-1.5-30B de Meta al formato propietario de BFuzed, un motor de inferencia gratuito para GPU NVIDIA en Windows y Linux. El modelo es denso (30 000 millones de parametros, todos activos en cada token) y acepta entrada de imagen y texto para producir texto. BFuzed lo distribuye en siete niveles de compresion, desde uno sin perdidas de 40,6 GB hasta uno de 16,6 GB, cada uno caracterizado por su error de divergencia KL y su coincidencia Top-1 frente al calculo exacto en FP32.

La relevancia practica esta en el empaquetado: BFuzed16 conserva los pesos BF16 bit a bit (divergencia de 0,000007 respecto a FP32 exacto) y el nivel BFuzed8.19 ocupa la mitad de espacio con una KLD de 0,00010, mejor que la del propio original evaluado en aritmetica BF16 de PyTorch (0,000121). El repo, creado el 24 de diciembre de 2026 y actualizado el 27 del mismo mes, suma 201,9 GB y 61 descargas, y la licencia es Apache 2.0 con la politica de uso de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Muse-Glimmer-1.5-30B) |
| Parametros totales | 30 000 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFuzed16 (sin perdidas), BFuzed8.73, BFuzed8.19, BFuzed7.87, BFuzed7.33, BFuzed6.42, BFuzed4.46 (media de bits por peso); pesos cuantizados con formato EXL3 de ExLlamaV3 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (se aplica la politica de uso de Meta) |
| Formato de pesos | `.bfuzed` (formato BFuzed) + `config.json`, `SHA256SUMS.txt` y modelo draft `DFlash2.bfuzed` opcional (1,2 GB) |

## Arquitectura y entrenamiento

Se trata de un transformer denso de 30 000 millones de parametros con objetivo image-text-to-text, es decir, acepta texto e imagenes y genera texto. Al ser denso, los 30 000 millones de pesos participan en el calculo de cada token, lo que condiciona las recomendaciones de VRAM: elegir el nivel mas alto que quepa en la tarjeta. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion del paquete BFuzed es de compresion e inferencia, no de arquitectura: BFuzed16 almacena los exponentes de los pesos BF16 en menos bits y deja signo y fraccion intactos, restaurando cada peso bit a bit en GPU durante el calculo. En los niveles inferiores, cada matriz recibe un numero de bits propio segun su importancia para la salida, con pesos en formato EXL3. Ademas incluye decodificacion especulativa mediante un modelo draft (`Muse-Glimmer-1.5-30B-assistant`, cuantizado y reempaquetado) que propone tokens y luego son verificados, de modo que la salida es identica token a token.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo: el autor reporta pruebas de conversacion, escritura de codigo y edicion de archivos de codigo.
- Procesamiento de prompts largos: prefill medido con prompts de 32K tokens (y de 28K en el caso anotado).
- Decodificacion especulativa con modelo draft opcional para reducir latencia.
- Servido mediante APIs compatibles con OpenAI y Anthropic en `http://127.0.0.1:8816/v1` con el nombre de modelo `muse1.5-30b`.
- Integracion como backend en clientes como Claude Code, Codex, Open WebUI, Continue, Cline y OpenCode.
- No disponible: soporte de tool calling, function calling, agentes, capacidades multilingues o modos de vision adicionales (audio, video).

## Casos de uso

- Asistente de programacion autohospedado: conectado a Continue, Cline o Claude Code mediante la API compatible con OpenAI; el modelo edita archivos y responde en conversacion, y BFuzed reporta 128-226 tokens/s en tareas de codigo segun GPU y nivel.
- Analisis de imagenes con texto: al ser `image-text-to-text`, sirve para extraer informacion o describir capturas y diagramas en un flujo local, sin enviar imagenes a un proveedor externo.
- Despliegue en escritorio para desarrolladores con GPU unica: el nivel BFuzed6.42 cabe en 24 GB (RTX 4090, 3090) y el BFuzed4.46 en 16 GB (RTX 5080), con latencias medidas de 59-98 tokens/s en conversacion.
- Servidor de inferencia para equipo pequeno: BFuzed expone una API local compatible con OpenAI y Anthropic en el puerto 8816, util para centralizar un unico modelo en una maquina con 2 x RTX 4090 (nivel BFuzed16, 44 tokens/s en conversacion).
- Procesado de prompts largos: con 3 196-6 505 tokens/s de prefill en prompts de 32K tokens segun GPU y nivel, es viable resumir o consultar documentos extensos en local.
- Iteracion rapida sobre repositorios: con un nivel reducido (BFuzed4.46) el autor reporta hasta 2 049 tokens/s en generacion al aplicar un cambio pequeno en un archivo de codigo a temperatura 0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion y de velocidad:

| Nivel | Fichero (GB) | VRAM (GiB) | KLD | Top-1 match |
|---|---:|---:|---:|---:|
| BFuzed16 | 40,6 | 33,6 | sin perdidas | sin perdidas |
| BFuzed8.73 | 32,5 | 26,1 | 0,00007 | 99,8 % |
| BFuzed8.19 | 30,5 | 24,2 | 0,00010 | 99,7 % |
| BFuzed7.87 | 29,3 | 23,1 | 0,00017 | 99,7 % |
| BFuzed7.33 | 27,3 | 21,2 | 0,00025 | 99,6 % |
| BFuzed6.42 | 23,9 | 18,1 | 0,00078 | 99,3 % |
| BFuzed4.46 | 16,6 | 11,3 | 0,0122 | 97,0 % |

| GPU | Nivel | Conversacion (tokens/s) | Codigo (tokens/s) | Prefill, prompt de 32K (tokens/s) |
|---|---|---:|---:|---:|
| RTX 5090 | BFuzed16 | 65 | 128 | 3 800 (prompt de 28K) |
| RTX 5090 | BFuzed8.19 | 115 | 195 | 4 060 |
| 2 x RTX 4090 | BFuzed16 | 44 | 94 | 4 886 |
| RTX 4090 | BFuzed6.42 | 82 | 158 | 3 196 |
| RTX 3090 | BFuzed6.42 | 59 | 104 | 1 342 |
| RTX 5080 | BFuzed4.46 | 98 | 226 | 3 921 |

Mediciones con una sola peticion y temperatura 0,6, salvo indicacion contraria. Maximo reportado en RTX 5090: 2 049 tokens/s en generacion y 6 505 tokens/s en prefill, ambos con BFuzed4.46.

## Requisitos de hardware

- VRAM: 11,3 GiB (BFuzed4.46) a 33,6 GiB (BFuzed16), segun la tabla del autor. Aproximadamente 4 GB de cada nivel permanecen siempre en RAM.
- Recomendacion por VRAM: 16 GB -> BFuzed4.46; 24 GB -> BFuzed6.42; 32 GB -> BFuzed8.19; 48 GB (dos GPU) -> BFuzed16.
- GPU medidas: RTX 5090, RTX 5080, RTX 4090, RTX 3090 y configuracion 2 x RTX 4090.
- Cabe en GPU de consumo: si, en RTX 5080 con BFuzed4.46 y en RTX 4090/3090 con BFuzed6.42; el nivel BFuzed16 necesita dos GPU de 24 GB.
- Si un nivel no cabe en VRAM, funciona igualmente pero mucho mas lento porque parte de los pesos se lee desde RAM.
- Motor de despliegue: BFuzed (Windows y Linux, GPU NVIDIA), con `bfuzed serve`, descarga por CLI (`bfuzed download muse1.5-30b:8.19`, `bfuzed load muse1.5-30b:8.19`) o mediante `hf download`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: ver tabla de la seccion de benchmarks (44-115 tokens/s en conversacion y 94-195 tokens/s en codigo segun configuracion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad de datos |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-BFuzed (este) | 30 000 M densos | No disponible | Apache 2.0 | `.bfuzed`, niveles de 16,6 a 40,6 GB | 61 descargas, repo de 201,9 GB |
| Muse-Glimmer-1.5-30B (original de Meta) | 30 000 M densos | No disponible | Apache 2.0 | BF16 de PyTorch | Referenciado como base |
| BFuzed8.19 frente al original en BF16 | Igual | No disponible | Apache 2.0 | Mitad de tamano | KLD 0,00010 frente a 0,000121 del original en BF16 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentacion; al tratarse de un modelo de Meta, se aplica su politica de uso adicional a la licencia Apache 2.0.
- Riesgo de alucinacion: no cuantificado; los benchmarks publicados miden fidelidad frente al modelo original, no calidad de las respuestas.
- La compresion introduce degradacion: el nivel BFuzed4.46 baja a 97,0 % de coincidencia Top-1 y KLD 0,0122, unas 100 veces peor que BFuzed8.19; para casos sensibles conviene subir de nivel.
- Idiomas y longitud de contexto: no disponibles, no se puede asumir un soporte multilingue ni una ventana concreta.
- El formato `.bfuzed` solo es utilizable con el motor BFuzed; no es compatible con ecosistemas Estandar como GGUF o safetensors de PyTorch.
- Requiere GPU NVIDIA y, en los niveles altos, hardware de 24-48 GB de VRAM; ejecutar por debajo de la VRAM recomendada degrada mucho el rendimiento.
- Los ficheros son conversiones y cuantizaciones de terceros: cualquier incidencia de calidad debe contrastarse contra los pesos originales de Meta.
- El servidor expone APIs locales en `127.0.0.1:8816` sin ventana de chat propia; la interfaz y el control de acceso dependen de los clientes que se conecten.
- El repo tiene 61 descargas y 0 likes, por lo que hay poca validacion comunitaria independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BFuzed/Muse-Glimmer-1.5-30B-BFuzed
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo draft: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Sitio del motor: https://bfuzed.com
- Descarga: https://bfuzed.com/download
- Documentacion de conexion: https://bfuzed.com/docs/connect
- Benchmarks completos: https://bfuzed.com/benchmarks
- Investigacion sobre compresion sin perdidas: https://bfuzed.com/research/lossless-compression
- Investigacion sobre niveles reducidos: https://bfuzed.com/research/smaller-levels
- Funcionamiento interno del motor: https://bfuzed.com/research/inside-the-engine
- Repositorio del motor en GitHub: https://github.com/BFuzed/BFuzed
- ExLlamaV3 (formato EXL3): https://github.com/turboderp-org/exllamav3
