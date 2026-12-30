# atse-ai/qwen3.5-4b-atse

## Resumen

ATSE es una conversión cuantizada del modelo Qwen/Qwen3.5-4B al formato ATSE, un formato propietario desarrollado por atse-ai para ejecutar modelos en tarjetas gráficas pequeñas de NVIDIA (6 GB o más). El modelo mantiene la arquitectura y el tokenizador del original, pero redistribuye los pesos en un único fichero de 3,30 GB que incorpora además una capa de borrador para decodificación especulativa.

La propuesta resulta relevante porque permite ejecutar un modelo de 4.000 millones de parámetros en GPUs de gama de entrada o en tarjetas de 6 GB con un consumo medido de unos 3,2 GB de VRAM a 4.096 tokens de contexto. El autor reporta una divergencia KL de 0,040 frente al modelo sin pérdida, un 93 % de coincidencia en el siguiente token y 30 de 30 tareas cortas de Python resueltas, con 227 tokens/s de generación y hasta 270 tokens/s cuando se activan los borradores.

El desarrollo corre a cargo de atse-ai, un proyecto independiente, y se distribuye con licencia Apache-2.0, la misma que el modelo base de Qwen. No es un modelo nuevo entrenado desde cero: es una cuantización y reempaquetado para el motor ATSE.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Qwen/Qwen3.5-4B; el formato ATSE no detalla el tipo de transformer) |
| Parámetros totales | no disponible (el nombre indica 4B en el modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (medición reportada; no se declara máximo oficial) |
| Tipos de cuantización | no disponible (el fichero pesa 3,30 GB; no se detalla el esquema numérico) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.atse` (fichero único `qwen3.5-4b-atomus.atse`, 3,30 GB) |

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo nuevo: convierte Qwen/Qwen3.5-4B al formato ATSE mediante cuantización. El fichero resultante pesa 3,30 GB e incluye la capa de borrador (draft layer) que el motor ATSE utiliza para decodificación especulativa, lo que explica el incremento de velocidad de 227 a 270 tokens/s al activarla.

Se conservan sin cambios el tokenizador (`tokenizer.json`, `tokenizer_config.json`, `vocab.json`, `merges.txt`), la plantilla de chat (`chat_template.jinja`), el `config.json` y la licencia original. El autor indica que ATSE ejecuta el modelo de texto, por lo que las configuraciones de imagen y vídeo no se incluyen. No se proporcionan datos sobre el proceso de entrenamiento del modelo base, su composición del dataset ni si hubo fases de ajuste por preferencias.

## Capacidades

- Generación de texto y conversación multiturno, con pipeline `text-generation`.
- Chat en terminal mediante `atse run` y API compatible con OpenAI mediante `atse serve` en `http://127.0.0.1:8080/v1`.
- Generación de código: el autor reporta 30 de 30 tareas cortas de Python resueltas en pruebas informales, igual que el modelo sin pérdida.
- Decodificación especulativa integrada mediante una capa de borrador incluida en el mismo fichero.
- Plantilla de chat conservada del modelo base, por lo que el formato de diálogo coincide con el original.
- Capacidades multimodales (imagen, vídeo): no disponibles en esta conversión, según el autor.
- Tool calling, agentes y modo de razonamiento con etiquetas think: no disponibles en la documentación de esta conversión.

## Casos de uso

- Asistente de chat local en terminal: `atse run qwen3.5-4b-atomus.atse` permite conversar sin conexión con un modelo de 4B en GPUs de 6 GB, útil para pruebas rápidas de prompts antes de desplegar a otro tamaño.
- Servidor compatible con OpenAI en máquina local o estación de trabajo: `atse serve` expone `/v1`, lo que permite conectar clientes existentes (frameworks de agentes, editores de código, scripts) sin adaptar la aplicación al motor ATSE.
- Generación de código en estaciones con GPU de gama de entrada: el fichero pesa 3,30 GB y consume unos 3,2 GB de VRAM a 4.096 tokens, adecuado para equipes con tarjetas de 6 u 8 GB y entornos sin acceso a GPUs de datacenter.
- Prototipado de aplicaciones conversacionales con contexto medio: la ventana de 4.096 tokens cubre flujos de soporte donde el historial reciente y el contexto del usuario son breves, y el API OpenAI reduce el coste de integración.
- Resumen y reescritura de documentos cortos en portátiles con GPU discreta: el consumo de memoria deja margen para el sistema operativo y otras aplicaciones, y la generación sostenida de cientos de tokens por segundo evita recomputaciones prolongadas.
- Pruebas de regresión de calidad frente al modelo sin pérdida: el autor publica métricas de divergencia KL (0,040) y coincidencia del siguiente token (93 %) que permiten evaluar la degradación introducida por la cuantización antes de adoptar el formato en producción.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en un PC con RTX 5070 Ti, Ryzen 9 7900 y 32 GB de RAM, simulando una tarjeta pequeña limitando la memoria que el motor puede usar. El propio autor advierte que una GPU real de 6 GB tiene un chip más lento, por lo que deben esperarse velocidades inferiores.

| Métrica | Valor |
|---|---|
| Tamaño del fichero | 3,30 GB |
| Memoria GPU | unos 3,2 GB con contexto de 4.096 tokens |
| Divergencia KL frente al modelo sin pérdida (400 posiciones, menor es mejor) | 0,040 |
| Coincidencia en el siguiente token respecto al modelo sin pérdida | 93 % |
| Tareas cortas de Python resueltas de 30 | 30 (modelo sin pérdida: 30) |
| Velocidad de generación (respuestas) | 227 tokens/s; con borradores 270 |
| Velocidad de procesamiento de prompts | unos 9.000 tokens/s |

El autor advierte explícitamente que las 30 tareas de Python son funciones cortas ejecutadas contra un test y que se trata de una comprobación rápida, no de un benchmark. No hay resultados de MMLU, HumanEval, GSM8K ni otros estándares publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 3,2 GB a 4.096 tokens de contexto, según medición del autor; el repositorio pesa 3,30 GB en disco.
- GPU mínima: NVIDIA de 6 GB o más según el autor; requiere driver 580 o posterior.
- Sistemas operativos soportados por el motor: Windows y Linux.
- Motor requerido: ATSE 0.1.10 o superior, instalable mediante `install.ps1` (PowerShell) en Windows o `install.sh` en Linux.
- Velocidades medidas en una RTX 5070 Ti: 227 tokens/s por respuesta y 270 tokens/s con borradores; unos 9.000 tokens/s en prompts.
- Cabe en GPU de consumo: sí, en tarjetas de 6 GB y superiores (por ejemplo, RTX 3060 de 6 GB y modelos superiores), siempre que se cumpla el requisito de driver y se acepte la bajada de velocidad esperada.
- Instructivo de descarga: el fichero se descarga con `curl -L` (en PowerShell debe usarse `curl.exe`); el comando `atse pull atse-ai/qwen3.5-4b-atse` todavía no funciona con ATSE 0.1.10.
- Despliegue alternativo (vLLM, llama.cpp, Ollama, TGI): no disponible; el formato `.atse` solo lo ejecuta el motor ATSE.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| atse-ai/qwen3.5-4b-atse | no disponible (base 4B) | 4.096 tokens (medido) | `.atse` | Apache-2.0 | Requiere engine ATSE; 3,30 GB; 227-270 tokens/s en RTX 5070 Ti |
| Qwen/Qwen3.5-4B | 4B (según nombre) | no disponible | safetensors (original) | Apache-2.0 | Modelo base sin cuantizar; referencia de calidad y licencia |
| Otras cuantizaciones GGUF de Qwen3.5-4B | 4B | no disponible | GGUF | Apache-2.0 (heredada) | No confirmadas en la información disponible; compatibles con llama.cpp/Ollama, no con ATSE |

No hay datos de rendimiento comparativo entre estas opciones en la información proporcionada, salvo la referencia del propio autor a un modelo "sin pérdida" con el que compara sus métricas de KL (0,040) y coincidencia de token (93 %).

## Limitaciones y advertencias

- El formato `.atse` es propietario del proyecto atse-ai y no es compatible con vLLM, llama.cpp, Ollama ni TGI; exige instalar el motor ATSE 0.1.10 o superior.
- Requiere driver NVIDIA 580 o posterior; no se menciona soporte para AMD, Apple Silicon ni CPU.
- Las mediciones se hicieron simulando una tarjeta pequeña en una RTX 5070 Ti; una GPU real de 6 GB será más lenta.
- La longitud de contexto de 4.096 tokens es una medición, no un máximo oficial declarado; no se documenta el límite del modelo base.
- El autor reconoce que las 30 tareas de Python son una comprobación rápida y no un benchmark; no hay resultados de benchmarks estándar.
- No se documentan idiomas soportados ni sesgos conocidos del modelo base.
- No se documentan capacidades de tool calling, agentes ni multimodalidad en esta conversión, pese a que el modelo base podría tenerlas.
- El comando `atse pull` no funciona todavía con la versión 0.1.10; la descarga debe hacerse con `curl`.
- Riesgo de alucinación: no evaluado en la documentación; al tratarse de una cuantización, la fidelidad reportada (93 % de coincidencia en el siguiente token) implica que uno de cada catorce tokens puede diferir del modelo sin pérdida.
- Uso comercial permitido bajo Apache-2.0, como el original, con la obligación de conservar LICENSE y NOTICE.

## Enlaces

- Hugging Face: https://huggingface.co/atse-ai/qwen3.5-4b-atse
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Motor ATSE: https://github.com/atse-ai/ATSE
- Instalador Windows: https://raw.githubusercontent.com/atse-ai/ATSE/main/install.ps1
- Instalador Linux: https://raw.githubusercontent.com/atse-ai/ATSE/main/install.sh
- Fichero de modelo: https://huggingface.co/atse-ai/qwen3.5-4b-atse/resolve/main/qwen3.5-4b-atomus.atse
