# ciruai/Hy4.1-Flash-Ciru-CROWN

## Resumen

Hy4.1 Flash Ciru CROWN es una cuantización de precisión mixta del modelo multimodal Hy4.1 Flash de Tencent (220.000 millones de parámetros totales, arquitectura MoE) realizada por ciruai, orientada a ejecutar el modelo completo en una única máquina AMD Strix Halo con 128 GB de memoria unificada. El problema que resuelve es el de la viabilidad de inferencia de un MoE de gran tamaño en hardware consumer y semi-profesional sin GPU dedicadas de centro de datos: CROWN ocupa 74,75 GiB de pesos en memoria, frente a los 81,2 GiB de la versión INT4 oficial de Tencent, y mantiene una divergencia menor respecto al original.

La build emplea cuantización CVQ-v4 con 3,92 bits por peso de experto y 7,25 bits en el resto de capas, y se distribuye junto con un motor propio en C++20/ROCm (HIP) que expone una API compatible con OpenAI. Incluye decodificación especulativa con el drafter DFly2.1 de Tencent, soporte de entrada de imagen y texto, ventana de contexto de 256.000 tokens y decodificación por lotes de hasta ocho peticiones concurrentes.

Su relevancia actual radica en que demuestra que un modelo de 220.000 millones de parámetros con visión y contexto largo puede servirse a velocidades de decenas de tokens por segundo en un Ryzen AI MAX+ 395, aunque a costa de atarse a una plataforma de hardware muy concreta (gfx1151) y a un motor propietario no compatible con llama.cpp, vLLM ni Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); incluye tabla de memoria de palabras Engram y torre de visión |
| Parametros totales | 220.000 millones (modelo base tencent/Hy4.1-flash) |
| Parametros activos | no disponible |
| Longitud de contexto | 256.000 tokens, compartida entre todas las peticiones en curso |
| Tipos de cuantizacion | CVQ-v4 de precisión mixta: 3,92 bits por peso de experto y 7,25 bits en la mayoria del resto de capas |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (license: other, con fichero LICENSE en el repositorio) |
| Formato de pesos | safetensors (repo de 147,2 GB; 66 GB corresponden a la tabla Engram, leida desde SSD bajo demanda) |

## Arquitectura y entrenamiento

El modelo subyacente es tencent/Hy4.1-flash, un transformer de mezcla de expertos (MoE) con 220.000 millones de parámetros y capacidad multimodal de entrada de imagen y texto. La build CROWN no reentrena el modelo: parte de los pesos publicados por Tencent y aplica una cuantización CVQ-v4 de precisión mixta. Los pesos de los expertos se comprimen a 3,92 bits de media, mientras que la mayor parte de las demás capas se mantiene a 7,25 bits, lo que da un total de 74,75 GiB residentes en memoria. La tabla Engram (memoria de palabras) de 66 GB permanece en disco y se lee según demanda.

El motor de inferencia es propio, escrito en C++20 con ROCm/HIP para gfx1151, e implementa decodificación especulativa con el drafter DFly2.1 de Tencent: el drafter propone tokens y el modelo completo verifica cada propuesta, con coincidencia exacta respecto a la generación sin drafter en todas las comprobaciones realizadas por el autor. También incorpora reutilización de prefijos entre turnos de conversación, copia de tramos sin cambios en tareas de edición de texto y carga diferida de la torre de visión (0,87 GiB) en la primera imagen. No se documenta en la información disponible el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto en tareas de matemáticas, código, chat y prosa, con modo de razonamiento activado por defecto y desactivable mediante `reasoning_effort: "no_think"`.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con la torre de visión cargada al recibir la primera imagen.
- Llamada a herramientas (tool calling) y servicio mediante API compatible con OpenAI, incluyendo el endpoint estilo Anthropic `/v1/messages` (sin streaming).
- Razonamiento multietapa implícito en el modo de pensamiento del modelo.
- Contexto largo de 256.000 tokens con recuperación de hechos verificada por el autor a 4K, 32K y 256K.
- Servicio concurrente por lotes de hasta ocho peticiones simultáneas.
- Decodificación especulativa con DFly2.1 para acelerar la generación en un único usuario.
- Edición de texto con reutilización de tramos sin cambios.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación local en estación de trabajo AMD Strix Halo: el modelo genera código a 33,1 tokens/s con un usuario y 152/164 en HumanEval (thinking desactivado, un intento), suficiente para autocompletado, revisión y refactorización sin salida a la nube.
- Atención al cliente automatizada: la ventana de 256.000 tokens compartida permite conversaciones multi-turno con historial extenso y reutilización de prefijos (en la prueba del autor, un chat de 17.700 tokens respondió en 0,4 s en lugar de 24 s al reutilizar lo ya leído).
- Procesamiento de documentos largos con imágenes intercaladas: informes, contratos o manuales técnicos con tablas y figuras se pueden analizar en una sola pasada gracias a la entrada image-text-to-text y al contexto de 256K, con velocidades de lectura de 711-779 tokens/s.
- Agentes con tool calling sobre red local: el endpoint compatible con OpenAI permite conectar el modelo a frameworks de agentes y ejecutar bucles de herramientas en una máquina aislada, sin dependencia de proveedores externos.
- Servicio multiusuario en laboratorio o pequeña oficina: el batching de hasta ocho peticiones ofrece 60,4 tokens/s agregados con ocho usuarios, adecuado para un equipo de investigación que comparta una única estación.
- Generación y edición asistida de documentación técnica: la capacidad de copiar hacia delante tramos sin cambios reduce el coste de reescribir documentos existentes con modificaciones puntuales.
- Análisis de imágenes con pregunta en lenguaje natural: descripción de capturas, extracción de datos de gráficos o revisión de diagramas en un flujo offline, dado que el modelo acepta imagen y texto y opera íntegramente en local.

## Benchmarks y rendimiento

Fidelidad respecto al modelo original (130.944 tokens de texto real, comparación de predicciones del siguiente token; KL más bajo es mejor):

| Build | Pesos en memoria | KL | Mismo token top |
|---|---:|---:|---:|
| Original contra sí mismo (FP32 vs BF16) | - | 0,193 | 92,0 % |
| Honkware EXL3, 4,10 bits | 75,3 GiB | 0,313 | 88,4 % |
| CROWN | 74,75 GiB | 0,344 | 87,4 % |
| HaloTQ, 4,0 bits | 75,3 GiB | 0,345 | 87,9 % |
| Tencent INT4 | 81,2 GiB | 0,398 | 86,2 % |
| MASTERCLASS | 54,99 GiB | 0,625 | 81,7 % |

Segundo conjunto de evaluación, 35.384 tokens de respuestas del asistente:

| Build | KL | Mismo token top |
|---|---:|---:|
| Original contra sí mismo | 0,0014 | 99,1 % |
| Honkware EXL3, 4,10 bits | 0,0070 | 97,6 % |
| CROWN | 0,0078 | 97,3 % |
| MASTERCLASS | 0,0286 | 95,1 % |

Rendimiento en un Ryzen AI MAX+ 395 con 128 GB a 120 W:

| Metrica | CROWN | MASTERCLASS |
|---|---:|---:|
| Matemáticas, un usuario | 46,2 tok/s | 51,6 tok/s |
| Código, un usuario | 33,1 tok/s | 36,3 tok/s |
| Chat, un usuario | 32,0 tok/s | 39,8 tok/s |
| Prosa, un usuario | 29,8 tok/s | 34,4 tok/s |
| Sin drafter, media | 20,8 tok/s | 24,4 tok/s |
| 4 usuarios, total | 51,3 tok/s | 59,3 tok/s |
| 8 usuarios, total | 60,4 tok/s | 72,6 tok/s |
| Lectura de prompt 4K | 779 tok/s | 783 tok/s |
| Lectura de prompt 32K | 736 tok/s | 744 tok/s |
| Lectura de prompt 128K | 711 tok/s | 721 tok/s |

HumanEval (thinking desactivado, un intento): 152/164 en CROWN y MASTERCLASS. No se han publicado en la información disponible resultados de MMLU, GSM8K ni de otros benchmarks estándar del modelo base.

## Requisitos de hardware

- GPU: AMD Strix Halo (Ryzen AI MAX+ 395, arquitectura gfx1151) con 128 GB de memoria unificada. Es la única plataforma soportada.
- Memoria: límite de GPU de al menos 90 GiB; el autor arranca con `ttm.pages_limit=31457280 amdgpu.gttsize=122880` para habilitar 120 GiB. Uso total con contexto de 256K: aproximadamente 83 GiB.
- Almacenamiento: 147 GB libres en SSD NVMe rápido (66 GB corresponden a la tabla Engram, leída bajo demanda).
- Software: Linux x86-64, ROCm con `hipcc` (probado con ROCm 10.2.0 de TheRock para gfx1151), `g++` con C++20 y Python 3.12 o superior.
- Compilación y arranque: el build del motor tarda menos de un minuto y la carga de pesos unos 55 segundos.
- No cabe en GPUs consumer NVIDIA: no hay soporte en llama.cpp, vLLM ni Transformers para estos ficheros.
- Despliegue: únicamente mediante el motor incluido en el repositorio (`engine/build.py` y `engine/serve.py`), que expone un servidor HTTP compatible con OpenAI en el puerto indicado.
- Latencia: con el drafter, 29,8-46,2 tokens/s en un usuario según tarea; sin drafter, 20,8 tokens/s de media; lectura de prompts entre 711 y 779 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos en memoria | Licencia | Plataforma de ejecución |
|---|---|---|---|---|---|
| Hy4.1 Flash Ciru CROWN | 220.000 M (MoE) | 256K | 74,75 GiB | tencent-hy-license | Strix Halo (gfx1151), motor propio |
| Hy4.1 Flash Ciru MASTERCLASS | 220.000 M (MoE) | 256K | 54,99 GiB | tencent-hy-license | Strix Halo (gfx1151), motor propio |
| Honkware Hy4.1-flash-exl3-4.0bpw | 220.000 M (MoE) | no disponible | 75,3 GiB | no disponible | no disponible |
| Tsuru93 Hy4.1-flash-HaloTQ-v4 | 220.000 M (MoE) | no disponible | 75,3 GiB | no disponible | no disponible |
| Tencent Hy4.1-flash-INT4 | 220.000 M (MoE) | no disponible | 81,2 GiB | tencent-hy-license | no disponible |
| Tencent Hy4.1-flash (original) | 220.000 M (MoE) | no disponible | no disponible (BF16) | tencent-hy-license | GPUs de gran memoria |

En fidelidad, EXL3 queda ligeramente por delante (KL 0,313 frente a 0,344) y HaloTQ es equivalente (0,345), mientras que CROWN supera a la versión INT4 de Tencent (0,398) con menos memoria. MASTERCLASS sacrifica fidelidad (KL 0,625) a cambio de 20 GiB menos de memoria y mayor velocidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica; la fidelidad medida indica una coincidencia del 87,4 % en el token top sobre texto de entrada y del 97,3 % sobre respuestas del asistente, siempre respecto al modelo base.
- Contexto: la ventana de 256K es compartida por todas las peticiones en curso, por lo que la concurrencia reduce el contexto disponible por usuario.
- Idiomas: no disponibles; no se especifica cobertura multilingüe.
- Licencia: tencent-hy-license (license: other); es necesario revisar el fichero LICENSE antes de cualquier uso comercial, ya que la cuantización hereda las condiciones del modelo base.
- Plataforma: los ficheros solo funcionan en AMD Strix Halo con el motor incluido; no son cargables en llama.cpp, vLLM ni Transformers.
- Motor: no admite cadenas de parada (`stop`), que se ignoran; el endpoint `/v1/messages` no hace streaming; el servidor no tiene autenticación, por lo que exponerlo en red (`--host 0.0.0.0`) solo es seguro en redes de confianza.
- Concurrencia: con ocho peticiones simultáneas el drafter deja de hacer propuestas, reduciendo la aceleración.
- La versión MASTERCLASS del mismo autor presenta pérdida de fidelidad notablemente mayor (KL 0,625 frente a 0,344), lo que conviene tener en cuenta si se elige esa build por velocidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ciruai/Hy4.1-Flash-Ciru-CROWN
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Build MASTERCLASS: https://huggingface.co/ciruai/Hy4.1-Flash-Ciru-MASTERCLASS
- Resultados completos de benchmarks: https://rcs.ciru.ai/research/hy4-1-flash
- Código del motor: https://huggingface.co/ciruai/Hy4.1-Flash-Ciru-CROWN/tree/main/engine
- Versión INT4 oficial: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Cuantización Honkware EXL3: https://huggingface.co/Honkware/Hy4.1-flash-exl3-4.0bpw
- Cuantización HaloTQ: https://huggingface.co/Tsuru93/Hy4.1-flash-HaloTQ-v4
- ROCm 10.2.0 para gfx1151 (TheRock): https://stable.repo.amd.com/rocm/core/tarball/therock-dist-linux-gfx1151-10.2.0.tar.gz
- Licencia: https://huggingface.co/ciruai/Hy4.1-Flash-Ciru-CROWN/blob/main/LICENSE
