# BFuzed/Qwen4-35B-A3B-BFuzed

## Resumen

Qwen4-35B-A3B-BFuzed es una conversión al formato propietario BFuzed del modelo Qwen4-35B-A3B de Qwen, un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Lo publica BFuzed, autor de un motor de inferencia gratuito para GPU NVIDIA en Windows y Linux, y su objetivo es reducir el espacio en disco y en VRAM manteniendo la fidelidad respecto al original: la variante BFuzed16 conserva los pesos BF16 bit a bit y las variantes inferiores aplican cuantización con pérdidas controladas.

El modelo resuelve un problema de despliegue: un MoE de 35.000 millones de parámetros en BF16 ocupa alrededor de 70 GB, lo que obliga a hardware de gama alta. Con BFuzed, el nivel 6.59 ocupa 29,9 GB de archivo y requiere 25,3 GiB de VRAM, de modo que puede ejecutarse en tarjetas de 10-12 GB descargando parte de los pesos a RAM, con una penalización de velocidad menor que en un modelo denso porque solo unos 3.000 millones de pesos participan en cada token.

La relevancia actual está en la combinación de tres piezas: compresión sin pérdidas de los exponentes BF16, niveles de cuantización con métricas de divergencia publicadas (KLD y coincidencia Top-1) y decodificación especulativa con un modelo borrador de 0,8 GB que acelera la generación sin alterar la salida token a token. El pipeline declarado es image-text-to-text, por lo que el modelo base es multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer; modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones por token (A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (se mencionan pruebas con prompts de 32K y 128K tokens) |
| Tipos de cuantizacion | Niveles BFuzed16 (lossless, BF16 bit a bit), BFuzed8.88, BFuzed7.89 y BFuzed6.59 (media de bits por peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bfuzed` (formato propietario del motor BFuzed); modelo borrador en `.safetensors`; tabla PLE en `.bfuzed` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que explica su comportamiento: la memoria total es grande, pero el coste de cómputo por token es el de un modelo mucho menor. La información disponible no detalla el número de expertos, el número de capas, la dimensión oculta ni la composición del dataset de entrenamiento, ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base Qwen/Qwen4-35B-A3B y no aparecen en la información proporcionada.

La innovación técnica de esta conversión es doble. Primero, BFuzed16 almacena los exponentes de los pesos BF16 en menos bits y deja intactos signo y fracción; la GPU reconstruye cada peso bit a bit durante el cálculo, de modo que la salida es idéntica a la del modelo original. Los niveles inferiores cuantizan los expertos, y BFuzed6.59 cuantiza además aproximadamente la mitad de los pesos restantes. Segundo, se usa decodificación especulativa con un modelo borrador de 0,8 GB (RadixArk/Qwen4-35B-A3B-Dflash2) que propone tokens y el modelo principal los verifica, acelerando la respuesta sin cambiar el resultado token a token. Todos los niveles comparten una tabla de búsqueda PLE de 41,0 GB que permanece en el SSD.

## Capacidades

- Generación de texto y razonamiento multi-turno, con pipeline declarado image-text-to-text (capacidad de entrada de imagen y texto).
- Generación de código: en las pruebas del autor se reportan 298 tokens/s en código con BFuzed16 en una RTX 5090 y 548 tokens/s con BFuzed6.59.
- Razonamiento matemático y tareas de agente: las pruebas de divergencia se hicieron sobre sesiones de agente, código, matemáticas y texto.
- Soporte de API compatible con OpenAI y Anthropic a través del servidor BFuzed, lo que habilita integración con clientes de chat y asistentes de código.
- Decodificación especulativa opcional con modelo borrador para reducir latencia.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling y function calling: no se detalla explícitamente en la información disponible; la compatibilidad con API OpenAI/Anthropic sugiere soporte a nivel de servidor, pero no se confirma.

## Casos de uso

- Asistente de código en local: el modelo puede conectarse a clientes como Claude Code, Codex, Continue, Cline u OpenCode mediante la API local en `http://127.0.0.1:8816/v1` con el nombre `qwen4-35b`. Con BFuzed6.59 en una RTX 4090 se miden 324 tokens/s en código, suficiente para autocompletado y edición de archivos en un flujo de desarrollo diario.
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo; el autor documenta pruebas de prefill con prompts de 32K y 128K tokens (hasta 14.860 tokens/s en prefill con BFuzed16 en RTX 5090), lo que permite pegar historiales extensos o documentación de producto en el prompt.
- Procesamiento de documentos con imagen: al ser un modelo image-text-to-text, puede recibir capturas, diagramas o páginas escaneadas junto con texto y responder sobre ellos, integrándose en pipelines de extracción y resumen.
- Agentes autónomos multi-paso: las sesiones de agente forman parte de las pruebas de divergencia del autor, y la API compatible con OpenAI facilita el bucle de herramienta-observación-respuesta en frameworks de agentes.
- Despliegue en estaciones de trabajo con poca VRAM: con una GPU de 10-12 GB y 48 GB de RAM se puede ejecutar BFuzed6.59 repartiendo pesos entre VRAM y RAM; el modelo se ralentiza, pero menos que un denso equivalente porque solo unos 3.000 millones de pesos trabajan por token.
- Servidor de inferencia para equipos pequeños: BFuzed sirve el modelo por API local en Windows y Linux; con dos GPU y 64 GB de VRAM se ejecuta BFuzed16 sin pérdidas a velocidad completa, útil para un equipo que quiera resultados idénticos al modelo original sin depender de la nube.
- Evaluación y reproducción de experimentos: BFuzed16 conserva los pesos BF16 bit a bit, por lo que sirve como referencia exacta para comparar cuantizaciones y medir KLD o coincidencia Top-1 frente a otras herramientas.

## Benchmarks y rendimiento

Divergencia respecto a BFuzed16 (referencia sin pérdidas), según el autor:

| Nivel | Archivo (GB) | VRAM (GiB) | KLD (WikiText) | Coincidencia Top-1 |
|---|---:|---:|---:|---:|
| BFuzed16 | 52,7 | 46,1 | lossless | lossless |
| BFuzed8.88 | 40,3 | 34,9 | 0,0114 | 97,5% |
| BFuzed7.89 | 35,8 | 30,8 | 0,0155 | 97,1% |
| BFuzed6.59 | 29,9 | 25,3 | 0,0225 | 96,6% |

Velocidad medida por el autor (tokens/s, una petición, temperatura 0,6):

| GPU | Nivel | Conversación | Código | Prefill, prompt 32K |
|---|---|---:|---:|---:|
| RTX 5090 | BFuzed16 | 268 | 298 | 11.360 |
| RTX 5090 | BFuzed6.59 | 346 | 548 | 13.483 |
| RTX 4090 | BFuzed6.59 | 206 | 324 | 9.051 |
| RTX 3090 | BFuzed6.59 | 140 | 210 | 4.806 |

El máximo reportado en RTX 5090 es de 828 tokens/s en generación (edición pequeña de un archivo de código, temperatura 0) y 14.860 tokens/s en prefill con un prompt de 128K tokens. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM mínima práctica: 10-12 GB para BFuzed6.59 repartiendo pesos entre VRAM y RAM, con 48 GB de RAM del sistema.
- Con 16-24 GB de VRAM y 32 GB de RAM: BFuzed6.59 repartido entre VRAM y RAM.
- Con 32 GB de VRAM y 16 GB de RAM: BFuzed6.59 cabe íntegro en VRAM.
- Con 64 GB de VRAM (dos GPU) y 16 GB de RAM: BFuzed16 sin pérdidas a velocidad completa.
- Los niveles mayores (BFuzed8.88, BFuzed7.89, BFuzed16) pueden ejecutarse en tarjetas más pequeñas con más pesos en RAM, a costa de velocidad; BFuzed16 a velocidad completa requiere 64 GB de RAM si no cabe en VRAM.
- GPU con mediciones publicadas: RTX 5090, RTX 4090 y RTX 3090. No hay datos de A100 ni H100 en la información disponible.
- Almacenamiento: el archivo del nivel elegido (29,9-52,7 GB) más la tabla PLE compartida de 41,0 GB, que permanece en SSD, más 0,8 GB opcionales del modelo borrador. El repo completo ocupa 430,6 GB.
- Despliegue: motor BFuzed (Windows y Linux, GPU NVIDIA), con servidor compatible con API OpenAI y Anthropic en `http://127.0.0.1:8816/v1`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.bfuzed` es propietario.
- Latencia y throughput: ver tabla de benchmarks; el prefill con 32K tokens va de 4.806 tokens/s (RTX 3090) a 13.483 tokens/s (RTX 5090, BFuzed6.59).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-BFuzed | 35B totales, ~3B activos | No disponible | Apache 2.0 | Formato `.bfuzed`, motor BFuzed |
| Qwen4-35B-A3B (original) | 35B totales, ~3B activos | No disponible | Apache 2.0 | Hugging Face, safetensors BF16 |
| UD-Q8_K_XL (GGUF de Qwen4-35B-A3B) | 35B totales, ~3B activos | No disponible | Apache 2.0 | GGUF; según el autor, BFuzed8.88 y BFuzed7.89 quedan más cerca del original a igual tamaño |
| MXFP8 de Basalt (Qwen4-35B-A3B) | 35B totales, ~3B activos | No disponible | Apache 2.0 | Formato MXFP8; según el autor, BFuzed6.59 iguala su divergencia con menor tamaño |

La comparación se limita a las referencias que el propio autor incluye en su model card. No hay datos de benchmarks académicos ni de modelos de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- El formato `.bfuzed` es propietario: no se puede cargar en vLLM, llama.cpp, Ollama ni TGI, solo en el motor BFuzed, lo que limita la portabilidad y la integración en infraestructura existente.
- Dependencia de la tabla PLE de 41,0 GB: todos los niveles la necesitan y permanece en SSD; sin ella el modelo no funciona, y el espacio total en disco supera con creces el tamaño del archivo del nivel.
- El nivel BFuzed6.59 introduce pérdidas: KLD de 0,0225 en WikiText y 96,6% de coincidencia Top-1 frente al original. En textos distintos (agentes, código, matemáticas) el KLD es ligeramente mayor según el autor.
- Si la RAM es insuficiente, parte del modelo se lee del SSD, lo que el autor califica de muy lento.
- La decodificación especulativa depende de un modelo borrador separado (0,8 GB) publicado por RadixArk; no es opcional para obtener las velocidades máximas reportadas.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación en la información proporcionada.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el software de inferencia (BFuzed) tiene sus propias condiciones que no se detallan en la información disponible.
- Los datos de rendimiento y divergencia proceden del propio autor; no se han verificado de forma independiente en la información disponible.
- El repositorio ocupa 430,6 GB en total y el modelo tiene 85 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BFuzed/Qwen4-35B-A3B-BFuzed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo borrador: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor BFuzed (repositorio): https://github.com/BFuzed/BFuzed
- Descarga de BFuzed: https://bfuzed.com/download
- Documentación de conexión: https://bfuzed.com/docs/connect
- Benchmarks completos: https://bfuzed.com/benchmarks
- Compresión sin pérdidas: https://bfuzed.com/research/lossless-compression
- Niveles inferiores: https://bfuzed.com/research/smaller-levels
- Interior del motor: https://bfuzed.com/research/inside-the-engine
- Significado de las métricas: https://bfuzed.com/research/smaller-levels
