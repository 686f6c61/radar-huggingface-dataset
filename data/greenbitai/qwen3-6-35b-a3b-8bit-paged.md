# GreenBitAI/Qwen3.6-35B-A3B-8bit-paged

## Resumen

Qwen3.6-35B-A3B-8bit-paged es una distribucion cuantizada a 8 bits del modelo Qwen/Qwen3.6-35B-A3B, publicada por GreenBitAI. Se trata de un modelo de mezcla de expertos (MoE) con capacidad de entrada de imagen y texto, empaquetado en un formato paginado que permite ejecutarlo en maquinas cuyo espacio en memoria no basta para almacenar todos los pesos a la vez.

La innovacion central no esta en los pesos sino en su disposicion en disco: los tensores de los expertos se almacenan por separado, de manera que cualquier experto individual puede leerse de forma independiente. En tiempo de carga, el motor comprueba la memoria disponible: si cabe el modelo completo lo lee entero y se comporta igual que el original; si no, mantiene un cache acotado por capa y lee del disco los expertos que el enrutamiento solicite. La model card afirma que la salida es identica bit a bit respecto a los mismos pesos en su disposicion ordinaria.

El repositorio ocupa 38,6 GB y esta pensado para entornos Apple Silicon (macOS 15.0 o superior, minimo 24 GB de memoria) y, en Linux, exclusivamente para NVIDIA DGX Spark (GB10) con gbx-lm 0.8.1 o posterior. Segun la model card, en un DGX Spark de 128 GB el modelo cabe entero en memoria y no pagina; en un Mac Studio de 512 GB se asienta en torno a 35 GB residentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (tipo qwen3_5_moe), cuantizada a 8 bits |
| Parametros totales | 35B (segun el identificador del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el identificador del modelo: "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (formato paginado de expertos, gbx-lm) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout paginado propietario) |

Datos adicionales del repositorio: pipeline image-text-to-text, libreria mlx, etiquetas mlx, gbx-lm, moe, modelo base Qwen/Qwen3.6-35B-A3B, 52 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo de base es un transformer de mezcla de expertos en el que cada token activa solo un subconjunto de expertos. Esta distribucion conserva el comportamiento del modelo base y cambia unicamente la disposicion de los pesos en disco: los tensores de expertos se extraen de los ficheros safetensors y se guardan en un layout que permite leer un experto aislado. No hay duplicacion de tensores, por lo que el repositorio no aumenta de tamano respecto al checkpoint original.

En tiempo de carga el motor gbx-lm decide el modo de ejecucion segun la memoria disponible: carga completa cuando cabe, o paginacion con cache acotada por capa cuando no. La model card indica que el resultado es identico bit a bit al del modelo sin paginar, verificado durante la construccion del repositorio cuando ambas disposiciones coexisten. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otras fases de ajuste, dado que esta ficha describe una cuantizacion y no el entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional y multimodal: acepta imagenes junto con texto mediante partes `image_url` de la API compatible con OpenAI, con la imagen en linea como URL `data:` en base64 (el servidor no descarga imagenes de la web).
- Razonamiento y procesamiento de prompts largos: la model card reporta procesamiento de prompts de 54k tokens a 4059 tok/s en un DGX Spark con gbx-lm 0.8.3.
- Codigo: la decodificacion con la draft head alcanza 93 tok/s en tareas de codigo segun los datos publicados.
- Ejecucion paginada de expertos: permite correr el modelo en maquinas con menos memoria que el peso total, a cambio de lectura de disco.
- API compatible con OpenAI servida por gbx-lm en el puerto 11688 por defecto (chat completions).
- Desactivacion explicita del streaming mediante la variable de entorno GBX_PAGING=off.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Apple Silicon: con un Mac de 24 GB o mas, el modelo puede atender conversaciones de texto e imagen sin conexion a servicios externos, porque el reparto paginado evita tener que cargar todos los expertos en memoria.
- Despliegue en red local para un equipo pequeno: `gbx_lm --model GreenBitAI/Qwen3.6-35B-A3B-8bit-paged` expone una API compatible con OpenAI en el puerto 11688 para todas las maquinas de la red, lo que permite compartir el modelo entre varias aplicaciones internas.
- Analisis de documentos con imagenes en un DGX Spark: con 128 GB de memoria el modelo cabe entero y no pagina, lo que permite procesar prompts largos (la model card reporta 4927 tok/s para prompts de 16k tokens) en flujos de extraccion de informacion de facturas o capturas.
- Integracion en herramientas de desarrollo asistido por codigo: la decodificacion de 93 tok/s en tareas de codigo con la draft head, junto a la API compatible con OpenAI, permite conectarlo a asistentes de edicion sin adaptadores propietarios.
- Laboratorio de investigacion sobre cuantizacion y paginacion de MoE: al ser un repositorio de 38,6 GB que carga el modelo original en su disposicion ordinaria si hay memoria suficiente y pagina expertos si no, sirve para comparar latencia y fidelidad en distintas configuraciones de maquina.
- Servicio de chat con memoria limitada y conversaciones continuadas: la model card indica que las conversaciones en curso se ven mucho menos afectadas por la paginacion que el primer procesamiento de un prompt largo, gracias a la reutilizacion del cache de prompt.
- Evaluacion de fidelidad de cuantizacion en proyectos con licencia Apache 2.0: el repositorio documenta la verificacion de equivalencia bit a bit, lo que facilita auditarlo como sustituto del checkpoint original en entornos con requisitos de reproducibilidad.

## Benchmarks y rendimiento

La model card publica las siguientes mediciones de velocidad de gbx-lm en un NVIDIA DGX Spark (128 GB), mediana de tres ejecuciones con la misma maquina y los mismos prompts. En ese equipo el modelo cabe len memoria y no pagina.

| Metrica | gbx-lm v0.8.2 | gbx-lm v0.8.3 |
|---|---|---|
| Prompt de 4k tokens (tok/s) | 2838 | 5015 |
| Prompt de 16k tokens (tok/s) | 2829 | 4927 |
| Prompt de 54k tokens (tok/s) | 2531 | 4059 |
| Decodificacion en prompts cortos (tok/s) | 48 | 53 |
| Decodificacion con draft head (tok/s) | no disponible | 83 (media entre codigo, prosa y chat); 93 en codigo |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Memoria residente en un Mac Studio de 512 GB con espacio de sobra: aproximadamente 35 GB segun la model card.

## Requisitos de hardware

- Apple Silicon (arm64) con macOS 15.0 o superior, minimo 24 GB de memoria. No existe build para Intel. El binario no requiere Python.
- Linux: solo NVIDIA DGX Spark (GB10), arm64, glibc 2.39 o superior (DGX OS / Ubuntu 24.04), con driver NVIDIA que soporte CUDA 13. No hace falta CUDA toolkit.
- VRAM en Mac: en un Mac Studio de 512 GB el modelo se asienta en unos 35 GB residentes. En maquinas de 24 GB en adelante carga menos y lee mas del disco; la model card no da cifras de latencia para esos casos.
- En DGX Spark (128 GB) el modelo cabe completo y no hay paginacion.
- Opciones de despliegue: el unico runtime documentado es gbx-lm (releases en GitHub, paquetes darwin-arm64 y linux-arm64). La API expuesta es compatible con OpenAI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Decodificacion: 53 tok/s en prompts cortos y 83 tok/s con draft head en DGX Spark (v0.8.3).
- El coste de la paginacion depende de cuantos expertos queden fuera de memoria y de la velocidad del SSD; la model card declara explicitamente que no ha medido ese coste por tamanos de maquina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GreenBitAI/Qwen3.6-35B-A3B-8bit-paged (8 bits, paginado) | 35B totales, 3B activos (segun identificador, sin verificar) | no disponible | 53/83 tok/s decodificacion; 5015 tok/s en prompt de 4k (DGX Spark) | Apache 2.0 | Hugging Face, runtime gbx-lm |
| Qwen/Qwen3.6-35B-A3B (modelo base, sin cuantizar) | 35B totales, 3B activos (segun identificador) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otras cuantizaciones de 8 bits de Qwen3.6-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a modelos de la misma categoria. La unica comparacion cuantitativa publicada es la de velocidad entre versiones de gbx-lm sobre el propio modelo en DGX Spark.

## Limitaciones y advertencias

- Solo funciona en macOS 15.0 o superior sobre Apple Silicon y en Linux sobre NVIDIA DGX Spark (GB10) con arm64 y glibc 2.39 o superior. Otras maquinas Linux no estan soportadas.
- Requiere el runtime propietario gbx-lm; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en infraestructura existente.
- La paginacion de expertos penaliza el primer procesamiento de prompts largos cuando el modelo no cabe en memoria; la model card no publica cifras de latencia para maquinas de 24 a 128 GB.
- La cuantizacion a 8 bits puede degradar la calidad frente al modelo base; la model card solo garantiza equivalencia bit a bit respecto a esos mismos pesos cuantizados en layout ordinario, no respecto al modelo original en precision completa.
- Los parametros totales y activos (35B/3B) provienen del identificador del repositorio y la propia Hugging Face advierte de que el recuento no esta verificado.
- No se documentan sesgos conocidos, idiomas soportados, longitud de contexto ni restricciones adicionales de licencia. La licencia es Apache 2.0 y no impone restricciones comerciales conocidas.
- Riesgo de alucinacion: no hay datos publicados de evaluacion de robustez o fidelidad factica en la informacion disponible.
- Para enviar imagenes hay que usar URL `data:` en base64; el servidor no descarga imagenes de la web.
- Incidencia conocida: en Mac, un error `Killed: 9` indica restos de una version anterior en el directorio de descompresion; la model card indica ejecutar `rm -rf ~/.libra/cache/onefile/gbx_lm` antes de reintentar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GreenBitAI/Qwen3.6-35B-A3B-8bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime gbx-lm y releases: https://github.com/GreenBitAI/gbx-lm/releases/latest
- Descarga del binario para macOS (arm64): https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-darwin-arm64.tar.gz
- Descarga del binario para Linux (arm64, DGX Spark): https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-linux-arm64.tar.gz
- API local por defecto: http://127.0.0.1:11688/v1/chat/completions
