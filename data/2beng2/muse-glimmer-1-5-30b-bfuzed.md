# 2beng2/Muse-Glimmer-1.5-30B-BFuzed

## Resumen

Muse-Glimmer-1.5-30B-BFuzed es una conversión en siete niveles del modelo multimodal Muse-Glimmer-1.5-30B de Meta (30 000 millones de parámetros, arquitectura densa) al formato propietario BFuzed, publicada por el usuario 2beng2. El objetivo es permitir la inferencia local del modelo en GPUs NVIDIA de consumo mediante compresión sin pérdida (el nivel BFuzed16 conserva los pesos BF16 bit a bit) y niveles cuantizados progresivamente más pequeños, desde 40,6 GB hasta 16,6 GB.

La relevancia de esta conversión radica en que todos los parámetros participan en cada token, por lo que el usuario debe elegir el mayor nivel que quepa en su VRAM. BFuzed8.19 iguala la fidelidad del original calculado en BF16 de PyTorch (KLD 0,00010 frente a 0,000121) con la mitad del tamaño, y el nivel BFuzed4.46 cabe en GPUs de 16 GB con una coincidencia Top-1 del 97,0 % respecto al original en FP32 exacto.

El paquete depende del motor de inferencia BFuzed, gratuito para Windows y Linux, que expone APIs compatibles con OpenAI y Anthropic y emplea decodificación especulativa con un modelo borrador opcional (DFlash2) para acelerar la generación sin alterar la salida token a token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), según el modelo base |
| Parametros totales | 30 000 millones (30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (los benchmarks de prefill del autor usan prompts de 32K tokens) |
| Tipos de cuantizacion | BFuzed16 (sin pérdida, BF16 bit a bit), BFuzed8.73, BFuzed8.19, BFuzed7.87, BFuzed7.33, BFuzed6.42 y BFuzed4.46; los niveles reducidos usan el formato EXL3 de ExLlamaV3 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bfuzed` (formato propietario del motor BFuzed); modelo borrador `DFlash2.bfuzed` (1,2 GB); checksums en `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B, un transformer denso de 30 000 millones de parámetros con capacidad de entrada imagen-texto y salida de texto (`image-text-to-text`). La conversión no modifica la arquitectura: en todos los niveles los 30 000 millones de pesos se emplean en cada token. No se dispone en la información proporcionada de detalles sobre los datos de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

La innovación técnica del paquete reside en el esquema de compresión y en el motor. BFuzed16 almacena los exponentes de los pesos BF16 en menos bits y deja intactos el signo y la fracción, de modo que la GPU reconstruye cada peso bit a bit durante el cómputo (su resultado se aleja 0,000007 del cálculo FP32 exacto). En los niveles inferiores, cada matriz recibe un número de bits asignado en función de su importancia para la salida. Además, BFuzed implementa decodificación especulativa: el modelo borrador DFlash2 propone tokens que el modelo principal verifica, de modo que la salida permanece idéntica token a token. En el repositorio se detalla que un nivel que no quepa entero en VRAM sigue funcionando, pero con mucha más lentitud, ya que parte del modelo debe residir en RAM (aproximadamente 4 GB de cada nivel permanecen siempre en RAM).

## Capacidades

- Generación de texto e inferencia multimodal entrada imagen-texto (`pipeline_tag: image-text-to-text`).
- Razonamiento conversacional y de código: el autor mide rendimiento en escenarios de conversación y de código.
- Procesamiento de prompts largos: se publican cifras de prefill con prompts de 32K tokens.
- Decodificación especulativa opcional mediante el modelo borrador DFlash2, con salida idéntica al modelo principal.
- Servidor compatible con OpenAI y Anthropic: `http://127.0.0.1:8816/v1` con el nombre de modelo `muse1.5-30b`.
- Integración con herramientas cliente: Claude Code, Codex, Open WebUI, Continue, Cline y OpenCode (mediante guías de configuración del autor).
- Capacidades multilingües y de soporte de tool calling o agentes: no se documentan de forma explícita en la información disponible.

## Casos de uso

- **Asistente de código en local**: con BFuzed8.19 sobre una RTX 5090 se alcanzan 195 tokens/s en tareas de código; el modelo puede conectarse a CLIs como Claude Code, Codex o Continue para autocompletado y refactorización sin enviar código a la nube.
- **Programación sobre archivos grandes**: los benchmarks de prefill con prompts de 32K tokens (hasta 6 505 tokens/s con BFuzed4.46 en una RTX 5090) permiten cargar ficheros o repositorios extensos en una sola petición.
- **Chat multimodal de imagen y texto**: al ser un modelo image-text-to-text, permite construir asistentes que describan o razonen sobre imágenes cargadas por el usuario, servidos a través de la API compatible con OpenAI.
- **Despliegue en estaciones de trabajo de 24 GB**: con BFuzed6.42 (18,1 GiB de VRAM) cabe en tarjetas como la RTX 4090 con 82 tokens/s en conversación, adecuado para asistentes internos de empresa sin requisitos de cluster.
- **Prototipado en GPUs de consumo pequeñas**: BFuzed4.46 cabe en 11,3 GiB de VRAM (RTX 5080: 98 tokens/s en conversación y 226 tokens/s en código), lo que permite evaluar el modelo en equipos de desarrollo individuales.
- **Generación de baja latencia para edición de código**: el autor reporta picos de 2 049 tokens/s en generación con BFuzed4.46 y temperatura 0 sobre un RTX 5090, útil para borradores rápidos de parches.
- **Evaluación comparativa de calidad/coste de cuantización**: los siete niveles con métricas KLD y Top-1 permiten estudiar el compromiso entre VRAM, fidelidad y rendimiento en un modelo denso de 30B.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.); los datos disponibles son de fidelidad de cuantización y velocidad de inferencia.

Fidelidad respecto al original calculado en FP32 exacto (KLD menor es mejor):

| Nivel | Fichero (GB) | VRAM (GiB) | KLD | Top-1 match |
|---|---:|---:|---:|---:|
| BFuzed16 | 40,6 | 33,6 | lossless | lossless |
| BFuzed8.73 | 32,5 | 26,1 | 0,00007 | 99,8 % |
| BFuzed8.19 | 30,5 | 24,2 | 0,00010 | 99,7 % |
| BFuzed7.87 | 29,3 | 23,1 | 0,00017 | 99,7 % |
| BFuzed7.33 | 27,3 | 21,2 | 0,00025 | 99,6 % |
| BFuzed6.42 | 23,9 | 18,1 | 0,00078 | 99,3 % |
| BFuzed4.46 | 16,6 | 11,3 | 0,0122 | 97,0 % |

Referencia: el original en matemática BF16 de PyTorch tiene KLD 0,000121, similar a BFuzed8.19 con la mitad del tamaño.

Velocidad (tokens/s, una petición, temperatura 0,6):

| GPU | Nivel | Conversación | Código | Prefill 32K |
|---|---|---:|---:|---:|
| RTX 5090 | BFuzed16 | 65 | 128 | 3 800 |
| RTX 5090 | BFuzed8.19 | 115 | 195 | 4 060 |
| 2 x RTX 4090 | BFuzed16 | 44 | 94 | 4 886 |
| RTX 4090 | BFuzed6.42 | 82 | 158 | 3 196 |
| RTX 3090 | BFuzed6.42 | 59 | 104 | 1 342 |
| RTX 5080 | BFuzed4.46 | 98 | 226 | 3 921 |

Picos reportados en RTX 5090 con BFuzed4.46: 2 049 tokens/s en generación (a temperatura 0) y 6 505 tokens/s en prefill (prompt de 32K).

## Requisitos de hardware

- **VRAM estimada**: desde 11,3 GiB (BFuzed4.46) hasta 33,6 GiB (BFuzed16), según la tabla de niveles; unos 4 GB de cada nivel permanecen en RAM del sistema.
- **GPU recomendadas**: RTX 5090 para BFuzed16 o BFuzed8.19; 2 x RTX 4090 para BFuzed16; RTX 4090 para BFuzed6.42; RTX 3090 para BFuzed6.42; RTX 5080 para BFuzed4.46.
- **GPUs de consumo**: sí; 16 GB de VRAM corresponde a BFuzed4.46, 24 GB a BFuzed6.42, 32 GB a BFuzed8.19 y 48 GB (dos GPU) a BFuzed16.
- **Despliegue**: el paquete está pensado para el motor BFuzed (descarga aparte para Windows y Linux) con comandos `bfuzed download`, `bfuzed load` y `bfuzed serve`. No se mencionan compatibilidades con vLLM, llama.cpp, Ollama o TGI; el formato `.bfuzed` es propio del motor.
- **Throughput**: entre 44 y 115 tokens/s en conversación y entre 94 y 226 tokens/s en código en los casos medidos; prefill de 1 342 a 4 886 tokens/s, con picos de 2 049 (generación) y 6 505 (prefill) en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-BFuzed | 30B denso | No disponible | `.bfuzed` / BFuzed | Apache 2.0 | Hugging Face (32 descargas) |
| Muse-Glimmer-1.5-30B (original) | 30B denso | No disponible | Pesos originales de Meta | Apache 2.0 | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-assistant (borrador) | No disponible | No disponible | Repack BFuzed | Apache 2.0 | Hugging Face (meta-models) |

No se dispone de datos sobre modelos comparables de otros autores en la información proporcionada; la única referencia cuantitativa es el propio original de Meta calculado en BF16 de PyTorch (KLD 0,000121, equivalente a BFuzed8.19).

## Limitaciones y advertencias

- El paquete solo funciona con el motor BFuzed: no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI u otros servidores, lo que supone una dependencia fuerte de una herramienta concreta.
- El almacenamiento completo del repositorio es de 201,9 GB (siete niveles en un mismo repo); para uso práctico se debe descargar solo el nivel elegido mediante los filtros `--include` indicados por el autor.
- Si el nivel no cabe en VRAM, la inferencia recurre a RAM y se ralentiza significativamente; además unos 4 GB quedan siempre en RAM.
- BFuzed no incluye interfaz de chat propia; requiere conectar un cliente compatible.
- No se proporcionan datos de sesgos, riesgo de alucinación ni cobertura idiomática. Las capacidades multilingües, de tool calling y de agentes no están documentadas.
- La licencia Apache 2.0 cubre los pesos convertidos, pero el autor indica que también aplica la política de uso (usage policy) de Meta para el modelo original, que debe revisarse antes de un uso comercial.
- Los niveles cuantizados inferiores tienen pérdida medible: BFuzed4.46 cae al 97,0 % de coincidencia Top-1 y KLD 0,0122, unas 100 veces peor que BFuzed8.19.
- El modelo borrador DFlash2 (1,2 GB) es opcional; sin él no se obtienen las ventajas de velocidad de la decodificación especulativa.
- El autor del repositorio es un usuario externo (2beng2) con 32 descargas y 0 likes; la cifra de velocidad más alta atribuida a este paquete no coincide con el identificador del repo oficial de BFuzed mencionado en el README (`BFuzed/Muse-Glimmer-1.5-30B-BFuzed`), por lo que conviene verificar checksums en `SHA256SUMS.txt`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/2beng2/Muse-Glimmer-1.5-30B-BFuzed
- Modelo base Muse-Glimmer-1.5-30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador Muse-Glimmer-1.5-30B-assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor BFuzed (GitHub): https://github.com/BFuzed/BFuzed
- Descarga de BFuzed: https://bfuzed.com/download
- Documentación de conexión de clientes: https://bfuzed.com/docs/connect
- Benchmarks completos: https://bfuzed.com/benchmarks
- Compresión sin pérdida: https://bfuzed.com/research/lossless-compression
- Niveles reducidos: https://bfuzed.com/research/smaller-levels
- Interior del motor: https://bfuzed.com/research/inside-the-engine
- ExLlamaV3 (formato EXL3): https://github.com/turboderp-org/exllamav3
