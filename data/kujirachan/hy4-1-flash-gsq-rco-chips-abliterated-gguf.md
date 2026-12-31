# Kujirachan/Hy4.1-flash-GSQ-RCO-CHiPS-Abliterated-GGUF

## Resumen

Hy4.1-flash-GSQ-RCO-CHiPS-Abliterated-GGUF es una cuantizacion en formato GGUF de un modelo de lenguaje conversacional de arquitectura MoE desarrollado originalmente por Tencent (familia Hy4.1-flash), publicada por el usuario Kujirachan el 28 de diciembre de 2026. El modelo parte de las builds GSQ-RCO de ISTA-DASLab y aplica una edicion CHiPS orientada a reducir rechazos (refusals), con los pesos ya modificados de forma permanente, por lo que no requiere adaptadores en tiempo de ejecucion.

El repositorio ofrece cuatro variantes de columna (backbone) cuantizadas entre 2,25 y 3,50 bits por peso (bpw) que oscilan entre 44,41 GB y 68,67 GB, y que deben combinarse con un fichero Engram compartido en BF16 de 126,72 GB cargado mediante la opcion `--ple` de llama.cpp. Admite texto en ingles, japones y chino, y cuenta con ficheros opcionales para entrada de imagen (proyector mmproj) y decodificacion especulativa (modelo draft DFly2.1). Su relevancia radica en que permite ejecutar un modelo MoE de gran tamano en hardware convencional con llama.cpp, sacrificando precision en los pesos para reducir el coste de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según etiquetas del autor); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado y no debe usarse para inferir tamano) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa `-c 2048`) |
| Tipos de cuantizacion | IQ2_XXS (2,25 bpw), IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), Q3_K_S (3,50 bpw); componentes opcionales en Q8_0 y BF16 |
| Idiomas soportados | Ingles (en), japones (ja), chino (zh) |
| Licencia | tencent-hy-license (etiqueta `license: other`) |
| Formato de pesos | GGUF (llama.cpp); Engram compartido en BF16 |
| Tamano del repositorio | 357,3 GB |
| Tamano por variante (solo backbone) | IQ2_XXS: 44,41 GB; IQ2_S: 54,10 GB; Q2_K_XL: 58,93 GB; Q3_K_S: 68,67 GB |
| Tamano con Engram | IQ2_XXS: 171,13 GB; IQ2_S: 180,82 GB; Q2_K_XL: 185,65 GB; Q3_K_S: 195,39 GB (GB decimales) |
| Componentes opcionales | mmproj vision: 0,78 GB (Q8_0) / 1,04 GB (BF16); draft DFly2.1: 0,91 GB (Q8_0) / 1,71 GB (BF16) |
| Modelo base | ISTA-DASLab/Hy4.1-flash-GSQ-RCO-GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo original Hy4.1-flash (numero de capas, dimension del modelo, numero de expertos ni volumen de tokens de entrenamiento). Las etiquetas del repositorio indican que se trata de un modelo MoE (Mezcla de Expertos) con generacion de texto conversacional, y el ejemplo oficial de llama.cpp emplea `--cpu-moe --moe-cache-mib 12288`, lo que confirma la descarga de expertos enrutados a CPU. El modelo incorpora un mecanismo adicional denominado Engram, cargado como fichero separado mediante la bandera `--ple`.

El proceso de creacion de esta variante parte de los pesos originales en BF16 de Tencent Hy4.1-flash, sobre los que se aplica el delta CHiPS (orientado a reducir rechazos) en 17 de los 1.379 tensores del backbone. Despues se cuantiza con llama.cpp usando la importance matrix de bartowski para Hy4.1-flash, reencodificando unicamente esos 17 tensores. Los otros 1.362 tensores (incluidos todos los pesos de expertos enrutados), los metadatos GGUF y el Engram compartido son identicos byte a byte a la fuente fijada de ISTA-DASLab. La retencion de la edicion reportada por el autor oscila entre el 99,58 % y el 99,61 % como minimo y entre el 99,91 % y el 99,97 % como mediana, segun la variante (mide la fuerza de la edicion, no la precision ni la tasa de rechazo).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de control de esfuerzo: el autor menciona `reasoning_effort` configurable con `no_think` en `chat_template_kwargs` (etiquetas think internas del chat template).
- Multilingue limitado a ingles, japones y chino.
- Entrada de imagen opcional mediante el proyector mmproj (Q8_0 o BF16), activada con `--mmproj`.
- Decodificacion especulativa opcional con el modelo draft DFly2.1 (`--spec-type draft-dfly`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y plantilla Jinja (`--jinja`).
- Edicion CHiPS orientada a reducir rechazos, con pesos ya integrados (sin adaptador en tiempo de ejecucion).
- No hay informacion disponible sobre tool calling, function calling ni capacidades de agente.

## Casos de uso

- Despliegue local en estaciones de trabajo con un unico GPU o configuracion hibrida GPU/CPU: la variante IQ2_XXS (44,41 GB de backbone) permite cargar el modelo con llama.cpp usando `--cpu-moe` para volcar expertos a RAM, algo viable en maquinas con 128 GB de RAM y un GPU de gama alta.
- Asistentes en japones y chino: el modelo declara soporte para ja y zh, por lo que encaja en herramientas de traduccion, redaccion y atencion en esos idiomas combinadas con ingles.
- Pipelines de generacion de texto en servidor: `llama-server` con `--jinja` y `-np 1` permite exponer el modelo como API compatible con plantillas de chat, usando decodificacion especulativa (DFly2.1) para reducir latencia.
- Procesamiento de documentos con imagen: con el proyector mmproj activado (`--mmproj mmproj-Hy4.1-flash-Q8_0.gguf`), se pueden pasar capturas, diagramas o paginas escaneadas junto con texto, aunque el autor solo verifico generacion de texto.
- Investigacion sobre reduccion de rechazos: la variante resulta util para estudiar el efecto de la edicion CHiPS en modelos MoE cuantizados comparando con la fuente de ISTA-DASLab, que comparte 1.362 tensores identicos.
- Evaluacion de cuantizacion extrema: la disponibilidad de cuatro niveles (2,25 a 3,50 bpw) con la misma edicion permite medir en produccion la relacion entre bits por peso y calidad en tareas de aritmetica y QA en en/zh/ja.
- Prototipado conversacional en entornos con memoria limitada: combinar el backbone Q3_K_S (68,67 GB) con el Engram BF16 compartido reduce el fichero descargado frente a los pesos originales, manteniendo la edicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta comprobaciones de carga y generacion de texto en una A100 de Colab con decodificacion greedy: aritmetica en ingles (17 × 23), en chino (12 + 19) y una pregunta sobre la capital de Japon; estas pruebas no constituyen benchmarks de calidad.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo emplea dos ficheros. El backbone ocupa 44,41 GB (IQ2_XXS), 54,10 GB (IQ2_S), 58,93 GB (Q2_K_XL) o 68,67 GB (Q3_K_S); el Engram BF16 compartido ocupa 126,72 GB. El ejemplo del autor usa `--cpu-moe` con `--moe-cache-mib 12288`, es decir, descarga los expertos enrutados a CPU.
- Con los datos del autor, la configuracion citada corresponde a una A100 en Colab (no se especifica capacidad de VRAM); no hay estimaciones oficiales de VRAM por GPU.
- Los ficheros combinados con Engram (171,13 a 195,39 GB) superan la memoria de cualquier GPU de consumo individual: la ejecucion practica requiere volcado a RAM del sistema, con al menos ~180-200 GB de RAM para las variantes mayores.
- GPUs recomendadas: no disponible en la informacion proporcionada; el ejemplo de llama.cpp usa `-ngl 99` (todas las capas en GPU), con A100 verificada por el autor.
- Opciones de despliegue: llama.cpp (fijado al commit 96585a55b40f7262bffabb0093e13ed3de24f4e7 con soporte Hy4.1-flash y `--ple`), `llama-server`; modelos draft DFly2.1 para decodificacion especulativa. vLLM, Ollama y TGI no aparecen en la documentacion disponible.
- Latencia y throughput: no disponible.
- Requiere ademas compatibilidad con `reasoning_effort` en el chat template (ejemplo con `no_think`) y plantilla Jinja (`--jinja`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kujirachan/Hy4.1-flash-GSQ-RCO-CHiPS-Abliterated-GGUF | No disponible (MoE; recuento no verificado) | No disponible | GGUF IQ2_XXS a Q3_K_S | en, ja, zh | tencent-hy-license | Hugging Face, llama.cpp |
| ISTA-DASLab/Hy4.1-flash-GSQ-RCO-GGUF (fuente) | No disponible | No disponible | GGUF (RCO) | en, ja, zh | tencent-hy-license | Hugging Face |
| Kujirachan/Hy4.1-flash-CHiPS-Abliterated-GGUF (anterior) | No disponible | No disponible | GGUF, basado en AngelSlim | en, ja, zh | tencent-hy-license | Hugging Face (usa otro Engram) |
| tencent/Hy4.1-flash (original) | No disponible | No disponible | Pesos BF16 | en, ja, zh | tencent-hy-license | Hugging Face |

No se dispone de datos de rendimiento para comparar con alternativas y no se dispone de informacion sobre modelos de la misma categoria fuera de la familia Hy4.1-flash.

## Limitaciones y advertencias

- El recuento de parametros del Hub no esta verificado y el autor advierte explicitamente que no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.
- La edicion CHiPS reduce rechazos pero puede alterar el comportamiento del modelo; el autor solo verifico carga y generacion en tres pruebes cortas, no la tasa de rechazo ni la precision.
- Los ficheros mmproj y draft DFly2.1 no contienen la edicion CHiPS: son copias sin modificar de ISTA-DASLab; la verificacion del autor cubre unicamente generacion de texto.
- Soporte linguistico limitado a ingles, japones y chino; no hay declaracion sobre otros idiomas.
- Licencia `tencent-hy-license` (etiqueta `other`): se deben revisar las condiciones para uso comercial antes de desplegar.
- La cuantizacion extrema (2,25-3,50 bpw) degrada la precision; los valores de retencion de la edicion (~99,6 %) no miden calidad de salida.
- El tamaño de los ficheros (171-195 GB con Engram) hace inviable la ejecucion en GPU de consumo individuales; es necesario planificar descarga a CPU y disponer de RAM abundante.
- Es necesario un commit especifico de llama.cpp con soporte para Hy4.1-flash, `--ple` y el formato GGUF de estos tensores; otras herramientas pueden no funcionar.
- Riesgo de alucinacion: no se publican evaluaciones; en modelos cuantizados con ediciones abliterated el riesgo puede aumentar.
- El Engram BF16 debe ser el de ISTA-DASLab; la release anterior basada en AngelSlim usa un fichero Engram distinto e incompatible.
- El ejemplo de despliegue limita el contexto a 2048 tokens; no hay informacion sobre la longitud efectiva de contexto del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kujirachan/Hy4.1-flash-GSQ-RCO-CHiPS-Abliterated-GGUF
- Modelo base (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Hy4.1-flash-GSQ-RCO-GGUF
- Modelo original de Tencent: https://huggingface.co/tencent/Hy4.1-flash
- Release anterior (CHiPS-Abliterated): https://huggingface.co/Kujirachan/Hy4.1-flash-CHiPS-Abliterated-GGUF
- Pagina del metodo CHiPS: https://balaena01.github.io/chips-steering/
- Commit de llama.cpp con soporte Hy4.1-flash y `--ple`: https://github.com/ggml-org/llama.cpp/commit/96585a55b40f7262bffabb0093e13ed3de24f4e7
- Importance matrix de bartowski: https://huggingface.co/bartowski/Hy4.1-flash-GGUF/blob/4f4b40828727616c0a47fd9d5ae2ab2e5484c03b/Hy4.1-flash-imatrix.gguf
- Notas de uso de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Hy4.1-flash-GSQ-RCO-GGUF#usage
- Hashes SHA-256: SHA256SUMS.txt (en el propio repositorio)
