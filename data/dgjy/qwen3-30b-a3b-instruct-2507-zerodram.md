# dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM

## Resumen

Qwen3-30B-A3B-Instruct-2507-ZeroDRAM es una repackaging compacta del modelo MoE Qwen3-30B-A3B-Instruct-2507, creada por el usuario dgjy para ser ejecutada con ZeroDRAM, un runtime de inferencia orientado a memoria baja que hace offloading a SSD. El archivo único ocupa 10,7 GB frente a los 61,1 GB del original, y permite ejecutar un modelo de 30 000 millones de parámetros con tan solo 1 a 8 GB de memoria en equipos sin GPU dedicada.

El modelo conserva la arquitectura MoE del original (30,5B totales con ~3,3B activos por token) y el espacio de 6 144 expertos, pero los pesos han sido recuantizados y reajustados mediante el compresor propio de ZeroDRAM. Es relevante porque demuestra que modelos de 30B pueden correr en portátiles modestos a velocidades de 18-40 tokens por segundo con 4-8 GB de RAM, algo inviable con cuantizaciones convencionales como GGUF IQ2/Q2 en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (expertos dispersos, 6.144 expertos) |
| Parametros totales | 30,5B (modelo base Qwen3-30B-A3B-Instruct-2507) |
| Parametros activos | ~3,3B |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Formato propietario ZeroDRAM (un unico fichero .zdram de 10,7 GB) |
| Idiomas soportados | en, zh, it, fr, de, es, pt, ru, ja, ko, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | .zdram (exclusivo de ZeroDRAM >= 2.1) |

## Arquitectura y entrenamiento

Este paquete deriva del modelo Qwen3-30B-A3B-Instruct-2507, un transformer con mezcla de expertos: de los 6.144 expertos, cada token eventualmente solo consulta unos pocos, lo que reduce los parámetros activos a ~3,3B de los 30,5B totales. El autor de ZeroDRAM aplicó su compresor (`.zdram`) que redondea y ajusta los pesos originales para forzar el streaming desde SSD, consiguiendo un único archivo de 10,7 GB.

No se trata de los pesos originales de Qwen: los pesos han sido reajustados y las respuestas difieren del original. No se proporciona información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO, ya que este repositorio es una recuantización y no un modelo entrenado desde cero. La divergencia medida frente al original (probabilidades predichas) es de 0,054, comparable a Q4_K_M (0,014) o UD-IQ2_M (0,072) en GGUF.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`, tag `chat`).
- Razonamiento y respuesta a preguntas (evaluado en MMLU con 979 preguntas).
- Generación de código, según indica la propia model card ("writes code").
- Capacidades multilingües en 11 idiomas: inglés, chino, italiano, francés, alemán, español, portugués, ruso, japonés, coreano y árabe.
- Uso mediante CLI (`zerodram chat`), servidor con interfaz compatible con OpenAI (`zerodram serve`) y aplicaciones nativas para macOS, Windows y Linux.
- Ajuste dinámico de memoria (`--memory`) sin cambiar las respuestas (solo velocidad); la opción `--prefer 1` cambia ligeramente las respuestas a cambio de velocidad.

## Casos de uso

- Asistente personal en portátil sin GPU: ejecutar un modelo de 30B en un MacBook Air M4 con 16 GB de RAM, limitando ZeroDRAM a 4 GB y obteniendo 18-19 tokens/s. Adecuado porque no requiere GPU dedicada ni cloud.
- Chat en servidores pequeños o VPS: con 4 GB de RAM y un SSD rápido, servir un endpoint compatible con OpenAI para prototipos internos, dado que `zerodram serve` expone interfaz OpenAI.
- Trabajo en entornos con restricciones de memoria: hacer offloading controlado permitiendo al operador fijar el techo exacto (1, 2, 4, 8 GB) con `--memory` para encajar en contenedores o máquinas compartidas.
- Desarrollo de código en local: el modelo base está orientado a generación de código; con 30B y ~3,3B activos es viable autocompletar y asistir en editor con un servidor local, sin enviar código a terceros.
- Atención multilingüe: cubre 11 idiomas (incluido español) para tareas de traducción, resumen y respuesta en varios idiomas sin cambiar de modelo.
- Experimentación en investigación: evaluar el efecto del offloading a SSD sobre calidad (divergencia de 0,054 respecto al original) frente a cuantizaciones GGUF, reproduciendo los benchmarks publicados en `docs/results.md`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MMLU (979 preguntas), este fichero | 77,9% |
| Divergencia respecto al original | 0,054 |
| MMLU original (61,1 GB) | 78,8% (divergencia 0) |
| MMLU Q4_K_M (18,6 GB) | 78,5% (divergencia 0,014) |
| MMLU UD-Q3_K_XL (13,8 GB) | 78,5% (divergencia 0,035) |
| MMLU UD-IQ2_M (10,8 GB) | 76,3% (divergencia 0,072) |
| MMLU UD-Q2_K_XL (11,8 GB) | 76,7% (divergencia 0,073) |

Rendimiento de inferencia en MacBook Air M4 (16 GB, sin ventilador) con ZeroDRAM 3.0, servidor permanente, 8 preguntas:

| Limite de memoria | tokens/s | primer token | lectura SSD por token |
|---|---|---|---|
| 8 GB | 30-40 | 0,2-0,4 s | 10-19 MB |
| 4 GB | 18-19 | 1,4 s | 104 MB |
| 4 GB, `--prefer 1` | 28 | 1,5 s | 80 MB |
| 2 GB | 6,9 | 1,8 s | 304 MB |
| 2 GB, `--prefer 1` | 12 | 1,7 s | 199 MB |
| 1 GB | 2,9 | 1,9 s | 694 MB |

Con GPU NVIDIA A100 el autor indica unos 88 tokens/s usando `--gpu`.

## Requisitos de hardware

- VRAM/RAM: 1 GB mínimo (2,9 tokens/s), 2 GB (6,9 tokens/s), 4 GB (18-19 tokens/s), 8 GB (30-40 tokens/s). El límite incluye pesos, conversaciones y el propio programa.
- GPU: no requiere GPU. Con NVIDIA A100 el autor reporta ~88 tokens/s con `--gpu`. No hay datos para H100, RTX 4090 u otras GPUs.
- Cabe en cualquier equipo con SSD y 128 MB de RAM adicional sobre el límite, incluyendo portátiles de 8-16 GB.
- Despliegue: exclusivamente con ZeroDRAM (>= 2.1), mediante app nativa (macOS, Windows 10/11, Linux x86-64 y arm64), CLI (`zerodram chat`, `zerodram serve`) o compilación desde código fuente. No funciona en llama.cpp, Transformers, vLLM, TGI ni Ollama.
- Latencia y throughput dependen del límite de memoria y la velocidad del SSD, según la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Formato/Ejecucion |
|---|---|---|---|---|---|
| Este (Qwen3-30B-A3B-Instruct-2507-ZeroDRAM) | 30,5B (~3,3B activos) | no disponible | 77,9% | Apache-2.0 | .zdram, solo ZeroDRAM, 10,7 GB |
| Qwen3-30B-A3B-Instruct-2507 (original) | 30,5B (~3,3B activos) | no disponible | 78,8% | Apache-2.0 | safetensors, 61,1 GB |
| Qwen3-30B-A3B-Instruct-2507 + UD-IQ2_M GGUF | 30,5B (~3,3B activos) | no disponible | 76,3% | Apache-2.0 | GGUF, 10,8 GB, llama.cpp |
| Qwen3-30B-A3B-Instruct-2507 + Q4_K_M GGUF | 30,5B (~3,3B activos) | no disponible | 78,5% | Apache-2.0 | GGUF, 18,6 GB, llama.cpp |

## Limitaciones y advertencias

- Los pesos no son los originales: han sido redondeados y reajustados por ZeroDRAM; las respuestas difieren del Qwen3-30B-A3B-Instruct-2507 original. No está verificado por el equipo de Qwen.
- El fichero solo funciona con ZeroDRAM 2.1 o superior. No es compatible con llama.cpp, Transformers, vLLM ni otras herramientas estándar.
- Con `--memory` bajo (1-2 GB) la latencia por token aumenta drásticamente (hasta 694 MB leídos por token a 1 GB de límite) y el rendimiento baja a 2,9 tokens/s.
- `--prefer 1` altera las respuestas: puede seleccionar expertos ya en memoria aunque encajen peor.
- No hay información en la documentación sobre longitud de contexto efectiva ni sobre sesgos; se hereda, en principio, el comportamiento del modelo base.
- No hay otros benchmarks publicados (HumanEval, GSM8K, etc.) en la información disponible; solo MMLU (979 preguntas) y divergencia respecto al original.
- El repositorio tiene 0 descargas y 0 likes en el momento de crear esta ficha, por lo que hay poca evidencia de uso en producción.
- Licencia Apache-2.0, igual que el original; verificar `LICENSE` en el repo para restricciones concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Repositorio ZeroDRAM: https://github.com/zerodram/zerodram
- Compresor ZeroDRAM: https://github.com/zerodram/zerodram/tree/main/large
- Resultados y benchmarks: https://github.com/zerodram/zerodram/blob/main/docs/results.md
- Releases (macOS): https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-mac.zip
- Releases (Windows): https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-windows.zip
- Releases (Linux x86-64): https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-x86_64.tar.gz
- Releases (Linux arm64): https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-aarch64.tar.gz
