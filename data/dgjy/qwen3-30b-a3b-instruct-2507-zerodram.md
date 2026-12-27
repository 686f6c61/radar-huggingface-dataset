# dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM

## Resumen

ZeroDRAM es una reimplementación cuantizada del modelo Qwen3-30B-A3B-Instruct-2507, publicada por el usuario dgjy y diseñada para ejecutarse con el motor de inferencia ZeroDRAM. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 30.000 millones de parámetros totales, de los que solo unos pocos se activan por token, desarrollado por el equipo Qwen (Alibaba). Esta versión concreta reempaqueta los pesos en un único fichero de 10,7 GB (frente a los 61,1 GB del original) para permitir la inferencia en equipos sin GPU dedicada, con un presupuesto de memoria de 1, 2 o 4 GB.

La relevancia de esta ficha radica en que demuestra una técnica de inferencia extrema: los pesos no caben en memoria, por lo que el motor lee los expertos necesarios desde el SSD bajo demanda, los predice y cachea. El resultado son velocidades de entre 2,9 y 40 tokens por segundo según el límite de memoria, con una degradación medida de calidad de apenas 0,9 puntos porcentuales en MMLU (77,9 % frente al 78,8 % del original).

La innovación clave es que el formato `.zdram` no es compatible con llama.cpp, Transformers ni otros motores: solo funciona con ZeroDRAM (versión 2.1 o superior). Los pesos no son los originales, sino una re-cuantización específica del compresor de ZeroDRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), basado en Qwen3-30B-A3B-Instruct-2507 |
| Parametros totales | 30 000 millones (modelo base) |
| Parametros activos | No disponible (el modelo base es MoE; la card menciona 6 144 expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Formato propietario `.zdram` (re-cuantizacion del compresor ZeroDRAM, no K-quant ni GGUF) |
| Idiomas soportados | en, zh, it, fr, de, es, pt, ru, ja, ko, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zdram` (fichero único de 10,7 GB; no compatible con GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-30B-A3B-Instruct-2507, un transformer con arquitectura Mixture-of-Experts (MoE) de 30.000 millones de parámetros totales y 6.144 expertos, de los que solo se activa un subconjunto por token. Los datos detallados de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

La modificación principal de esta versión es un proceso de cuantización y reempaquetado realizado por el compresor de ZeroDRAM: los pesos originales se redondean y se ajustan de nuevo para reducir el tamaño a 10,7 GB. El resultado tiene una divergencia de 0,054 respecto a las probabilidades del original (escala 0 = idéntico) y una pérdida de 0,9 puntos en MMLU (77,9 % frente a 78,8 %). La inferencia se apoya en un mecanismo de lectura selectiva desde SSD de los expertos activados por token, con predicción de los expertos siguientes y caché de los más usados. El ajuste `--prefer 1` permite usar expertos ya residentes en memoria si son funcionalmente cercanos, lo que modifica ligeramente las respuestas.

## Capacidades

- Generación de texto conversacional (chat multi-turno).
- Generación de código (la model card indica que "escribe código").
- Razonamiento y respuesta a preguntas (evaluado en MMLU con 979 preguntas).
- Soporte multilingüe: 11 idiomas (inglés, chino, italiano, francés, alemán, español, portugués, ruso, japonés, coreano y árabe).
- Inferencia sin GPU en equipos convencionales (Mac, Linux en terminal) con presupuestos de memoria de 1 a 8 GB.
- Servicio con interfaz de estilo OpenAI (comando `serve`) para integración con otros programas.
- Capacidad de tool calling: no disponible en la información proporcionada.
- Capacidad de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "thinking" y etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- **Ejecución en Mac sin GPU dedicada**: un MacBook Air con chip M4 y 16 GB de RAM puede servir chat a 18–40 tokens por segundo con presupuestos de 4 a 8 GB, lo que permite usar un modelo MoE de 30B en portátiles sin tarjeta gráfica dedicada.
- **Inferencia en servidores con presupuesto de memoria muy ajustado**: con `--memory 1000` el modelo funciona con 1 GB de memoria total, a 2,9 tokens por segundo; útil para entornos contenedorizados o máquinas con RAM limitada.
- **Chat conversacional multilingüe**: al cubrir 11 idiomas, es adecuado para asistentes que deban atender a usuarios en español, italiano, francés, alemán, portugués, ruso, chino, japonés, coreano o árabe.
- **API local compatible con OpenAI**: el comando `serve --open` expone una interfaz de estilo OpenAI, lo que permite conectar aplicaciones existentes al modelo sin escribir un adaptador.
- **Selección de precisión y memoria**: el parámetro `--memory` ajusta la velocidad sin cambiar las respuestas, lo que permite calibrar el rendimiento del servicio en función de la RAM disponible en producción.
- **Aceleración con GPU**: con `--gpu` sobre una NVIDIA A100 se alcanzan unos 88 tokens por segundo, útil cuando hay GPU pero no se quiere cargar los 61 GB del modelo original.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Divergencia = distancia de las probabilidades predichas respecto al original (0 = idéntico). Examen = aciertos en 979 preguntas de MMLU.

| Fichero | Tamaño | Divergencia | MMLU |
|---|---|---|---|
| Original (Qwen3-30B-A3B-Instruct-2507) | 61,1 GB | 0 | 78,8 % |
| Q4_K_M (llama.cpp) | 18,6 GB | 0,014 | 78,5 % |
| UD-Q3_K_XL (llama.cpp) | 13,8 GB | 0,035 | 78,5 % |
| **Este fichero (`.zdram`)** | **10,7 GB** | **0,054** | **77,9 %** |
| UD-IQ2_M (llama.cpp) | 10,8 GB | 0,072 | 76,3 % |
| UD-Q2_K_XL (llama.cpp) | 11,8 GB | 0,073 | 76,7 % |

Rendimiento medido en un MacBook Air (M4, 16 GB, sin ventilador) con ZeroDRAM 3.0:

| Límite de memoria | Tokens/s | Primer token (s) | Lectura de SSD por token |
|---|---|---|---|
| 8 GB | 30–40 | 0,2–0,4 | 10–19 MB |
| 4 GB | 18–19 | 1,4 | 104 MB |
| 4 GB, `--prefer 1` | 28 | 1,5 | 80 MB |
| 2 GB | 6,9 | 1,8 | 304 MB |
| 2 GB, `--prefer 1` | 12 | 1,7 | 199 MB |
| 1 GB | 2,9 | 1,9 | 694 MB |

En NVIDIA A100 con `--gpu`: unos 88 tokens por segundo.

## Requisitos de hardware

- **VRAM/RAM**: el modelo está diseñado para ejecutarse con un presupuesto de memoria configurable de 1 a 8 GB (weights, conversación y programa completos). No requiere GPU.
- **Almacenamiento**: fichero de 10,7 GB, previsiblemente en SSD para que la lectura bajo demanda por token (entre 10 MB y 694 MB por token según el límite) no degraden la latencia.
- **GPU recomendadas**: GPU opcional; el autor reporta 88 tokens por segundo con una NVIDIA A100 usando la opción `--gpu`. No hay datos de RTX 4090 u otras GPU.
- **¿Cabe en GPU consumer?**: no aplica como requisito; el diseño apunta a CPU sin GPU dedicada. Con GPU consumer el rendimiento no está documentado.
- **Opciones de despliegue**: exclusivamente ZeroDRAM (versión 2.1 o superior) mediante aplicación de escritorio para Mac (ZeroDRAM-mac.zip), línea de comandos (`zerodram chat`, `zerodram serve`) en Mac y Linux, o interfaz web de estilo OpenAI. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- **Latencia y throughput**: primero token entre 0,2 s (8 GB) y 1,9 s (1 GB); throughput de 2,9 a 40 tokens/s en MacBook Air M4 según presupuesto de memoria; ~88 tokens/s en A100.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-Instruct-2507 (original) | 61,1 GB | No disponible | 78,8 % | Apache-2.0 | Hugging Face, estándar |
| Este fichero ZeroDRAM | 10,7 GB | No disponible | 77,9 % | Apache-2.0 | Hugging Face + motor ZeroDRAM |
| UD-IQ2_M (llama.cpp) | 10,8 GB | No disponible | 76,3 % | Apache-2.0 (heredada) | Hugging Face, llama.cpp |
| UD-Q2_K_XL (llama.cpp) | 11,8 GB | No disponible | 76,7 % | Apache-2.0 (heredada) | Hugging Face, llama.cpp |

El fichero `.zdram` logra, con tamaño comparable a las cuantizaciones de 2 bits de llama.cpp, una calidad cercana a las de 3–4 bits, a costa de requerir un motor específico y de soportar velocidades bajas cuando el presupuesto de memoria es de 1–2 GB.

## Limitaciones y advertencias

- **Compatibilidad restringida**: el formato `.zdram` solo funciona con ZeroDRAM 2.1 o superior; no es compatible con llama.cpp, Transformers, vLLM, Ollama ni otras herramientas estándar.
- **Pesos no originales**: los pesos fueron redondeados y reajustados por el compresor de ZeroDRAM, por lo que las respuestas difieren de las del modelo original (divergencia 0,054 en probabilidades).
- **No avalado por Qwen**: el modelo no está producido ni verificado por el equipo Qwen; la ficha del modelo base debe consultarse para advertencias sobre sesgos.
- **Riesgo de alucinación**: heredado del modelo base; no hay datos específicos de esta versión en la información proporcionada.
- **Rendimiento dependiente de la memoria**: a 1 GB el throughput cae a 2,9 tokens por segundo y la lectura de SSD es de 694 MB por token, lo que puede degradar la experiencia en producción.
- **`--prefer 1` altera respuestas**: usa expertos en memoria que "encajan casi igual", por lo que introduce un cambio cualitativo en las salidas (el propio autor lo advierte).
- **Longitud de contexto**: no está documentada en la información disponible.
- **Uso comercial**: permitido bajo Apache-2.0, igual que el modelo base, siempre que se respeten los términos de la licencia.
- **Idioma**: el modelo cubre 11 idiomas, pero no hay datos de calidad por idioma en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Compresor ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
- Resultados de las mediciones: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md
- Aplicación para Mac: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
- SHA-256 del fichero: `d05cc71ca2b3751bdfe7892e8ae6f15c418c1fce281216ea5a2ed061a7a56d92  qwen3-30b.zdram`
