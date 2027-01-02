# bulltech-sarl/Qwen3.5-0.8B-makenessai-mlx-4bit

## Resumen
Qwen3.5-0.8B-makenessai-mlx-4bit es una copia en cuantizacion de 4 bits para la libreria MLX del modelo Qwen/Qwen3.5-0.8B, desarrollado por el equipo Qwen de Alibaba Cloud. El autor del repositorio (bulltech-sarl, MakeNess AI) no ha entrenado ni modificado el modelo: simplemente redistribuye la conversion realizada por mlx-community (revision `da28692`) de Qwen3.5-0.8B-4bit para que la aplicacion MakeNess AI encuentre siempre los ficheros exactos con los que fue probada en iPhone, iPad y Mac.

El modelo base es un modelo de la familia Qwen3.5 con 0.8B de parametros, con soporte de entrada multimodal de imagen y texto (pipeline `image-text-to-text`) y orientado a conversacion. Al estar cuantizado a 4 bits para MLX, el repositorio ocupa 0,6 GB, lo que lo hace apto para ejecucion local en dispositivos Apple con memoria unificada. Su relevancia practica es limitada mas alla del proposito declarado por el autor (reproducibilidad de la aplicacion); para cualquier otro uso, la model card recomienda acudir al modelo original o a la conversion de mlx-community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5; la model card no detalla la arquitectura) |
| Parametros totales | 0,8B (segun el nombre del modelo base Qwen/Qwen3.5-0.8B; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
La model card de este repositorio no proporciona informacion sobre la arquitectura del modelo base Qwen/Qwen3.5-0.8B, los datos de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor remite explicitamente a la pagina del modelo original para conocer sus capacidades, limites y condiciones de uso.

La unica innovacion tecnica documentada en este repositorio es la cuantizacion a 4 bits en formato MLX, realizada por mlx-community. El autor declara que no se ha modificado nada del modelo: es una copia literal de la conversion de mlx-community en la revision `da28692`, sin mejoras ni optimizaciones adicionales. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modo de razonamiento.

## Capacidades
- Generacion de texto multimodal (image-text-to-text): el pipeline declarado indica soporte de entradas de imagen y texto combinadas.
- Conversacion: etiquetado como `conversational`, apto para dialogos multi-turno.
- Capacidades concretas del modelo base (razonamiento, codigo, matematicas, tool calling, agentes, multilingueismoo, vision, audio, modo thinking): no disponibles en la informacion proporcionada; deben consultarse en la model card de Qwen/Qwen3.5-0.8B.
- Ejecucion local en dispositivos Apple mediante MLX.

## Casos de uso
- Inferencia local en iPhone, iPad y Mac dentro de la aplicacion MakeNess AI: el proposito declarado por el autor es garantizar que la aplicacion disponga de los ficheros exactos con los que fue probada, sin depender de revisiones externas.
- Reproduccion de resultados en desarrollo: fijar una revision concreta de la conversion evita cambios silenciosos en pesos y permite reproducir pruebas internas.
- Prototipado rapido en dispositivos Apple: con 0,6 GB de repositorio, el modelo cabe en memoria unificada de Macs y iPads de gama media, lo que facilita experimentar con un modelo multimodal de 0,8B en local.
- Pruebas de integracion con MLX: como caso de referencia para validar pipelines de `mlx` con modelos cuantizados a 4 bits compatible con el ecosistema de Apple.
- Base para benchmarks internos: permite comparar la cuantizacion 4-bit de MLX con el modelo original en tareas de image-text-to-text dentro del entorno de la aplicacion.
- Evaluacion de despliegue sin conexion: por su tamano reducido y su naturaleza multimodal, encaja en escenarios de aplicacion movil con privacidad de datos y sin acceso a red.
- Cualquier otro uso fuera de estos escenarios queda fuera del proposito declarado por el autor, que recomienda acudir al modelo original o a la conversion de mlx-community.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El tamano del repositorio (0,6 GB) corresponde a pesos en safetensors a 4 bits en formato MLX; no se ha desglosado por cuantizacion ni verificado por el autor.
- GPU recomendadas: no disponible. El modelo esta en formato MLX, por lo que su ejecucion nativa es sobre silicio Apple con memoria unificada.
- Compatibilidad con GPU de consumo: no disponible. La model card no documenta soporte para CUDA, NVIDIA ni ROCm.
- Opciones de despliegue: libreria `mlx` (la unica declarada). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor declara que la copia no es mas rapida ni mejor que la conversion original.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bulltech-sarl/Qwen3.5-0.8B-makenessai-mlx-4bit | 0,8B (no verificado) | no disponible | MLX safetensors 4-bit | Apache 2.0 | Copia en HF |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | safetensors | Apache 2.0 | Modelo original en HF |
| mlx-community/Qwen3.5-0.8B-4bit (rev `da28692`) | 0,8B | no disponible | MLX safetensors 4-bit | Apache 2.0 | Conversion original en HF |

La diferencia entre estos tres repositorios no es tecnica: el contenido del modelo es identico entre la copia de bulltech y la conversion de mlx-community. La copia existe unicamente para fijar la revision usada en la aplicacion MakeNess AI; para cualquier otro proposito, el modelo original o la conversion de mlx-community son las referencias recomendadas por el propio autor.

## Limitaciones y advertencias
- El autor declara explicitamente que es una copia literal: no introduce mejoras, optimizaciones ni correcciones sobre la conversion original.
- No es una release oficial de Qwen: sus autores no patrocinan ni respaldan este repositorio. Nombres y marcas registradas pertenecen a sus propietarios.
- La model card no detalla sesgos conocidos, riesgo de alucinacion, limitaciones de contexto ni idiomas soportados; deben consultarse en la model card del modelo base.
- Restricciones de licencia: Apache 2.0, igual que el modelo original; se permite uso comercial con atribucion y sin reclamar endoso. Consulte el fichero de licencia del repositorio.
- La informacion sobre parametros no ha sido verificada por el recuento oficial de Hugging Face (`0,8B` proviene del nombre del modelo base).
- Despliegue limitado a MLX y a silicio Apple; no se documenta soporte para otros runtimes ni plataformas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado benchmarks.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/bulltech-sarl/Qwen3.5-0.8B-makenessai-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Conversion de mlx-community (revision `da28692`): https://huggingface.co/mlx-community/Qwen3.5-0.8B-4bit/tree/da28692b5f139cb0ec58a356b437486b7dac7462
- Aplicacion MakeNess AI: https://makenessai.com
