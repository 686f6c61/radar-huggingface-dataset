# mikelou/NemoChonk-Nano-95B-A7B-Preview-HiRound

## Resumen

NemoChonk-Nano-95B-A7B-Preview-HiRound es una cuantizacion especializada del modelo Mistral NemoChonk-Nano-95B-A7B-Preview (conocido como Mistral 5 Nano), un transformer de arquitectura Mixture of Experts (MoE) con 95.000 millones de parametros totales y 7.000 millones activos. El autor, mikelou, publica una version adaptada para Macs con Apple Silicon y 16 GB de memoria unificada, con un formato propietario denominado HiRound (hierarchical rounding) que reparte los pesos de los expertos en tres partes de precision gradual.

La relevancia de esta publicacion radica en la tecnica de compresion: HiRound descompone cada experto en tres niveles de precision (2,25; 3,25 y 4,25 bits por peso), de modo que la carga completa coincide con los expertos del modelo original de Mistral. Con una unica parte se conserva el 81,5 % de coincidencia en el siguiente token respecto al original; con tres partes se alcanza el 96,4 %. Esto permite teoricamente ejecutar un modelo de 95.000 millones de parametros en hardware de consumo, aunque en la fecha de publicacion (28 de diciembre de 2026) los archivos solo pueden descargarse: el programa `pes` que los ejecuta todavia no esta abierto al publico.

No es un modelo nuevo ni entrenado desde cero: los pesos de los expertos son los del original, sin entrenamiento adicional, y el tokenizer permanece sin cambios. Se ha eliminado la parte multimodal de imagenes y se ha sustituido la cabeza MTP por un modelo draft de tlwu (NemoChonk-Nano-95B-A7B-DFlash2) redondeado a 5,4 bpw para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), cuantizacion HiRound sobre la base Mistral NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 95.000 millones (aprox., segun descripcion del modelo base) |
| Parametros activos | 7.000 millones (aprox., sufijo A7B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HiRound en tres partes: 2,25 bpw (parte 1), 3,25 bpw (partes 1 y 2), 4,25 bpw (partes 1 a 3); core a 5,21 bpw; tabla de palabras de entrada a 8,25 bpw; draft model a 5,4 bpw |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia `other`) |
| Formato de pesos | Archivos binarios propietarios (`experts/E00.bin` a `E27.bin`, `core.bin`, `words.bin`, `draft.bin`, `pairs.bin`); no compatible con llama.cpp, MLX ni Transformers |

Desglose de archivos del repositorio (52,1 GB totales):

| Archivo | Tamano | Contenido |
|---|---|---|
| `experts/E00.bin` a `E27.bin` | 48,2 GB | Expertos, un archivo por capa con expertos |
| `core.bin` | 2,7 GB | Pesos necesarios para cada token, 5,21 bpw de media |
| `words.bin` | 0,8 GB | Tabla de palabras de entrada, 8,25 bpw, leida desde SSD |
| `draft.bin`, `pairs.bin` | 0,4 GB | Modelo draft para prediccion especulativa de tokens |

## Arquitectura y entrenamiento

El modelo base Mistral NemoChonk-Nano-95B-A7B-Preview emplea una arquitectura Mixture of Experts con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token. La cuantizacion HiRound de mikelou no modifica la arquitectura: reorganiza los pesos de los expertos en tres partes jerarquicas, donde cada parte subdivide las precisiones de la anterior en granos mas finos. La tecnica se construye sobre SignRound (paper EMNLP 2024 Findings). El programa `pes` mantiene en memoria las partes mas utiles, lee desde SSD las restantes cuando la latencia lo justifica y omite las que apenas contribuyen al resultado.

No hay entrenamiento adicional ni ajuste fino: segun la model card, los pesos de los expertos son los del modelo original, el tokenizer no cambia y se elimina la parte de vision para imagenes. La cabeza MTP del original se sustituye por el modelo draft NemoChonk-Nano-95B-A7B-DFlash2 de tlwu, cuantizado a 5,4 bpw, que se usa para decodificacion especulativa. El repositorio incluye en `bench/` 16 textos de FineWeb (licencia ODC-BY) tokenizados con las elecciones de salida del modelo original, mas ocho preguntas para medir agremetimiento y velocidad.

## Capacidades

- Generacion de texto autoregresiva en español y otros idiomas (el modelo base es de Mistral; la lista concreta de idiomas no esta disponible).
- Razonamiento y generacion de codigo heredados del modelo base Mistral NemoChonk-Nano-95B-A7B-Preview (no se detallan capacidades especificas en la informacion disponible).
- Estimacion de tokens futuros mediante decodificacion especulativa con el modelo draft incluido (`draft.bin`, `pairs.bin`).
- Precisions adaptativas por experto en tiempo de ejecucion: el programa alterna entre 2,25, 3,25 y 4,25 bpw segun la utilidad de cada parte.
- No incluye vision: la parte de imagenes del modelo base se ha eliminado.
- Todo el paquete esta orientado a ejecucion on-device en Macs con Apple Silicon (macOS).

## Casos de uso

- **Ejecucion local en Macs con 16 GB de memoria unificada:** el formato HiRound permite cargar un modelo MoE de 95.000 millones de parametros en una Mac mini M4 de 16 GB (las Macs de 8 GB son insuficientes). Es el caso de uso principal declarado.
- **Generacion de texto con privacidad total (on-device):** al ejecutarse sin conexion en el SSD y la memoria unificada del Mac, resulta adecuado para equipos que no pueden enviar prompts a servicios en la nube.
- **Investigacion sobre cuantizacion jerarquica:** el repositorio incluye `bench/` con 16 textos de FineWeb y ocho preguntas, pensados para que `pes bench` mida agremetimiento con el original y velocidad; util para reproducir los porcentajes de coincidencia (81,5 % / 88,2 % / 96,4 %).
- **Evaluacion de decodificacion especulativa:** el modelo draft DFlash2 a 5,4 bpw puede analizarse de forma aislada para estudiar el coste y beneficio de la prediccion especulativa en hardware Apple Silicon.
- **Prototipado de aplicaciones macOS con modelos MoE:** para desarrolladores que quieran disenar apps de escritorio con un LLM grande antes de que `pes` se abra al publico, descargando ya los pesos y preparando la integracion.
- **Linea base de comparacion de formatos:** como referencia cuantificada (2,25 a 4,25 bpw) frente a otros formatos (GGUF, MLX) para medir la perdida de calidad de cada esquema en un MoE de este tamano.

## Benchmarks y rendimiento

Los porcentajes de coincidencia en el siguiente token respecto al modelo original, medidos sobre 48 textos web de 1.024 tokens, son los siguientes:

| Partes usadas | Bits por peso | Coincidencia siguiente token vs original |
|---|---|---|
| 1 | 2,25 | 81,5 % |
| 1 y 2 | 3,25 | 88,2 % |
| 1 a 3 | 4,25 | 96,4 % |

Las tres partes juntas reproducen exactamente los expertos de Mistral; el 3,6 % de diferencia (100 - 96,4) procede del redondeo del core. Los benchmarks de velocidad en Mac mini M4 con 16 GB (tokens por segundo con 8, 10 y 11 GB de memoria asignada al modelo) figuran como "not measured yet" en la model card. No hay resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- **VRAM / memoria unificada:** el modelo esta disenado para Macs con 16 GB de memoria; las de 8 GB son insuficientes. La tabla de memoria recomendada maxima (8, 10, 11 GB) no se ha completado en la model card.
- **GPU recomendadas:** Mac con Apple Silicon (el autor menciona Mac mini M4 con 16 GB). No se mencionan GPU NVIDIA ni AMD.
- **Consumer GPU:** no aplica; solo Apple Silicon mediante el programa `pes`.
- **Opciones de despliegue:** unicamente el programa `pes` (no publico en la fecha de publicacion). No compatible con llama.cpp, MLX, Transformers, vLLM ni TGI.
- **Almacenamiento:** 52,1 GB de descarga (48,2 GB de expertos, 2,7 GB de core, 0,8 GB de tabla de palabras, 0,4 GB de draft).
- **Latencia y throughput:** no disponibles; la model card indica "not measured yet" para todas las configuraciones de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-HiRound (este) | 95B / A7B | no disponible | Mistral 5 Ecosystem Open-Weight License | Solo descarga; ejecucion pendiente de `pes` |
| NemoChonk-Nano-95B-A7B-Preview | 95B / A7B | no disponible | Mistral 5 Ecosystem Open-Weight License | Modelo base de Mistral (formato original) |
| NemoChonk-Nano-95B-A7B-DFlash2 (tlwu) | no disponible | no disponible | no disponible | Hugging Face (modelo draft reutilizado) |

No hay datos de rendimiento publicados para comparar con alternativas de la misma categoria, y el formato propietario impide comparaciones en llama.cpp o MLX.

## Limitaciones y advertencias

- **No ejecutable todavia:** los archivos solo funcionan con `pes`, que no esta abierto al publico; hasta entonces solo se pueden descargar.
- **Sin compatibilidad:** no funciona con llama.cpp, MLX ni Transformers.
- **Macs de 8 GB insuficientes:** el autor la excluye explicitamente.
- **Sin modo vision:** la parte de imagenes del modelo base se ha eliminado.
- **Perdida de calidad:** con una parte (2,25 bpw) la coincidencia en el siguiente token cae al 81,5 %; con dos partes, al 88,2 %. Solo con las tres partes se alcanza el 96,4 %, y ese 3,6 % de diferencia adicional se debe al redondeo del core.
- **Licencia restrictiva:** Mistral 5 Ecosystem Open-Weight License; las empresas que ofrezcan el modelo como servicio o cuyos ingresos (junto con afiliados) superen los 1.000 millones de dolares en cualquier periodo de 12 meses necesitan licencia separada de Mistral.
- **Riesgo de alucinacion y sesgos:** no hay datos publicados sobre sesgos ni evaluaciones de seguridad en la informacion disponible.
- **Idiomas:** no se especifica la lista de idiomas soportados.
- **Contexto:** la longitud de contexto no esta indicada en la model card.
- **Rendimiento local:** no se han publicado mediciones de velocidad; la tabla de tokens por segundo esta vacia en la fecha de publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikelou/NemoChonk-Nano-95B-A7B-Preview-HiRound
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo draft (tlwu): https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2
- Paper SignRound: https://aclanthology.org/2024.findings-emnlp.662/
- Dataset FineWeb (usado en `bench/`): https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Licencia: `LICENSE.md` en el repositorio del modelo
