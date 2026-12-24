# harness-hub/Qwen4-35B-A3B-omp-adapted-GGUF

## Resumen

Qwen4-35B-A3B omp-adapted GGUF es la version cuantizada en formato llama.cpp de un adaptador LoRA entrenado con aprendizaje por refuerzo dentro del agente de programacion oh-my-pi (`omp`) sobre el modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario harness-hub y su objetivo es ajustar el esfuerzo de razonamiento del modelo en tareas de agentes (edicion de codigo, uso de terminal) para reducir de forma marcada la cantidad de tokens de salida necesarios por tarea resuelta.

El adaptador se ha fusionado en los pesos BF16 del modelo base y se distribuye en dos formatos: un GGUF Q8_0 ya fusionado de 60 GB y un LoRA F16 independiente de 13,8 MB (rango 32, alpha 64) aplicable sobre GGUF base de Qwen4-35B-A3B. El modelo expone la etiqueta de chat `reasoning_effort` con tres niveles (`low`, `high` y `xhigh`) que un unico adaptador cubre simultaneamente. La relevancia ahora reside en que consigue resolver muchos mas intentos dentro de un presupuesto fijo de tokens de salida en SWE-bench Pro y Terminal-Bench 2.1, aunque con perdida de precision en algunos niveles.

El repositorio declara la pipeline `image-text-to-text`, pero la propia model card indica que solo incluye el modelo de texto: la torre de vision no esta incluida en el GGUF. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura 35B-A3B del modelo base; 10 capas de atencion completa y prediccion multi-token |
| Parametros totales | No disponible (el recuento no ha sido verificado; la nomenclatura indica 35B en el modelo base) |
| Parametros activos | No disponible (la nomenclatura indica A3B, es decir, ~3B activos en el modelo base) |
| Longitud de contexto | 262.144 tokens (segun el comando de servicio y la configuracion de omp) |
| Tipos de cuantizacion | Q8_0 (GGUF fusionado) y F16 (LoRA independiente) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0 y LoRA F16), generados desde safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 10 capas de atencion completa y cabeza de prediccion multi-token; el GGUF resultante conserva esa cabeza, aunque llama.cpp la ignora al cargar. El adaptador LoRA se aplica sobre las proyecciones q, k, v y o de esas 10 capas de atencion completa: 40 proyecciones adaptadas en total, con rango 32 y alpha 64. La fusion se realizo sobre los safetensors BF16 del modelo base aplicando W + (alpha / r) · B·A en float32 y convirtiendo despues a BF16.

El entrenamiento del adaptador se hizo con aprendizaje por refuerzo dentro del entorno oh-my-pi (`omp`), un agente de programacion, con el objetivo de ajustar el comportamiento del modelo a distintos niveles de `reasoning_effort`. El adaptador se entreno a la vez para los tres niveles (`low`, `high`, `xhigh`), de modo que un unico fichero sirve para todos. El recipe completo, los resultados y la configuracion de evaluacion se describen en la model card del adaptador y en un post de blog asociado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas adicionales como DPO.

## Capacidades

- Generacion de texto y razonamiento con control explicito del esfuerzo mediante `reasoning_effort` (`low`, `high`, `xhigh`).
- Edicion y generacion de codigo en tareas de agentes (la evaluacion se hace con herramientas como `read`, `bash`, `edit`, `write`, `grep` y `glob`).
- Resolucion de tareas de terminal y de ingenieria de software de largo horizonte: SWE-bench Pro y Terminal-Bench 2.1 son los benchmarks usados.
- Uso de herramientas (*tool calling*) a traves del agente oh-my-pi, con reproduccion del contenido de razonamiento (`replayReasoningContent`).
- Razonamiento multi-paso y flujos agente en bucle con contexto largo de hasta 262.144 tokens.
- Capacidades multilingues: no disponibles.
- Vision: la pipeline del repositorio es `image-text-to-text`, pero la model card aclara que solo se distribuye el modelo de texto y que la torre de vision no esta incluida.

## Casos de uso

- Agente de programacion autonomo en local: sirve para configurar oh-my-pi apuntando a un servidor llama.cpp en el puerto 8080 mediante `~/.omp/agent/models.yml`, con un contexto de 262.144 tokens y `maxTokens` de 65.536; el adaptador reduce un 21-51 % los tokens de salida por intento resuelto en SWE-bench Pro.
- Resolucion de tareas de terminal en entornos de CI: en Terminal-Bench 2.1 reduce un 39 % (nivel `low`) y un 49 % (nivel `high`) los tokens de salida por intento resuelto, lo que abarata las ejecuciones dentro de pipelines automatizados.
- Asistente de edicion de codigo con presupuesto de tokens ajustado: con un limite de 30.000 tokens de salida por intento el adaptador resuelve un 35 / 47 / 18 % de intentos frente a un 18 / 18 / 9 % del modelo base en SWE-bench Pro, util cuando se factura por uso o se ejecuta sobre hardware limitado.
- Despliegue self-hosted sin GPU de centro de datos: el fichero Q8_0 de 60 GB es compatible con llama.cpp y permite servir el agente en infraestructura propia, sin dependencias de APIs externas.
- Aplicacion incremental del adaptador sobre pesos base Qwen4-35B-A3B ya desplegados: el LoRA F16 de 13,8 MB se anade con `--lora` sobre un GGUF base de ggml-org, evitando redistribuir los 60 GB completos.
- Orquestacion de tareas de mantenimiento de repositorios con contexto largo: la ventana de 262.144 tokens permite cargar ficheros y trazas extensos sin trocear la conversacion del agente.
- Ajuste del coste frente a precision: elegir `low` cuando se prioriza ahorro de tokens y `high` o `xhigh` cuando se prioriza resolucion, sabiendo que a `xhigh` el adaptador puede perder precision respecto al base en algunas tareas.

## Benchmarks y rendimiento

| Benchmark | Nivel | Base | Adaptador | Variacion |
|---|---|---|---|---|
| SWE-bench Pro (hard 51), tokens de salida por intento resuelto | low | — | — | -21 % (51 % menos en el peor caso, segun la card) |
| SWE-bench Pro (hard 51), puntos | low | — | — | -0,7 p.p. |
| SWE-bench Pro (hard 51), puntos | high | — | — | -2,6 p.p. |
| SWE-bench Pro (hard 51), puntos | xhigh | — | — | -5,2 p.p. (IC 95 %: -11,1 a 0,0) |
| SWE-bench Pro (hard 51), % de intentos resueltos con 30k tokens por intento | low | 18 % | 35 % | +17 p.p. |
| SWE-bench Pro (hard 51), % de intentos resueltos con 30k tokens por intento | high | 18 % | 47 % | +29 p.p. |
| SWE-bench Pro (hard 51), % de intentos resueltos con 30k tokens por intento | xhigh | 9 % | 18 % | +9 p.p. |
| Terminal-Bench 2.1, tokens de salida por intento resuelto | low | — | — | -39 % |
| Terminal-Bench 2.1, tokens de salida por intento resuelto | high | — | — | -49 % |
| Terminal-Bench 2.1, tokens de salida por intento resuelto | xhigh | — | — | cifra no disponible (-2,9 p.p. indica que se acerca al base) |
| Terminal-Bench 2.1, puntos | low | — | — | -3,0 p.p. |
| Terminal-Bench 2.1, puntos | high | — | — | -5,7 p.p. (IC 95 %: -11,0 a -0,2) |
| Terminal-Bench 2.1, puntos | xhigh | — | — | +2,9 p.p. |

Nota: los valores absolutos de base y adaptador solo se publican para el porcentaje de intentos resueltos con 30k tokens en SWE-bench Pro. Las evaluaciones se hicieron con el modelo fusionado en BF16 servido con vLLM, con omp 19.3.0, temperatura 1.0 y contexto de 256.000 tokens. El GGUF no ha sido reevaluado en llama.cpp y la cuantizacion Q8_0 podria mover ligeramente los resultados.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 60 GB, por lo que la inferencia necesita al menos ese espacio mas la cache KV para 262.144 tokens; no se publica una estimacion de VRAM exacta.
- GPU recomendadas: no disponible en la model card; por tamano del fichero Q8_0 (60 GB) serian necesarias GPUs con al menos 80 GB (A100, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: no con el Q8_0 completo; no se distribuyen cuantizaciones menores (Q4, Q5) en este repositorio, aunque la model card sugiere aplicar el LoRA de 13,8 MB a otros GGUF base de ggml-org, lo que permitiria usar cuantizaciones mas agresivas no evaluadas.
- Opciones de despliegue: llama.cpp (`llama serve`, `--lora`, `--jinja`, `--chat-template-kwargs`) y vLLM (usado en las evaluaciones en BF16). Tambien se puede integrar con oh-my-pi via API compatible con OpenAI en `http://localhost:8080/v1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B-A3B (nomenclatura) | No disponible | No disponible en esta informacion | Hugging Face (Qwen) | Modelo base sobre el que se entrena el adaptador; resultados de referencia en los benchmarks |
| Qwen4-35B-A3B omp-adapted (adaptador, BF16) | 35B-A3B (nomenclatura) | 256k (evaluacion) | Apache 2.0 | Hugging Face | Mismo adaptador sin cuantizar; fuente de las cifras de benchmark |
| Qwen4-35B-A3B-omp-adapted-GGUF (este) | 35B-A3B (nomenclatura) | 262.144 | Apache 2.0 | Hugging Face | Solo texto, Q8_0 fusionado y LoRA F16 |

No se dispone en la informacion proporcionada de modelos de la misma categoria (mismo tamano o misma tarea) con datos comparativos verificables; la comparativa se limita a las variantes del propio proyecto.

## Limitaciones y advertencias

- El adaptador es menos preciso que el modelo base en dos configuraciones: Terminal-Bench 2.1 en `high` (-5,7 p.p., IC 95 % -11,0 a -0,2) y SWE-bench Pro en `xhigh` (-5,2 p.p., IC 95 % -11,1 a 0,0).
- El GGUF no se ha reevaluado en llama.cpp: las cifras provienen de vLLM en BF16 y la cuantizacion Q8_0 podria alterar ligeramente los resultados.
- La torre de vision no esta incluida; aunque la pipeline se declara `image-text-to-text`, el artefacto es solo de texto.
- Los idiomas soportados no se documentan en la informacion disponible.
- La arquitectura y el entrenamiento del adaptador estan orientados a agentes de programacion con oh-my-pi; su comportamiento fuera de ese flujo (herramientas especificas, plantilla de chat de `omp`) no esta evaluado.
- No se han publicado evaluaciones con bases cuantizadas distintas de Q8_0, por lo que aplicar el LoRA sobre GGUF Q4 o Q5 no tiene garantias de rendimiento.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia correspondiente. La licencia del modelo base Qwen4-35B-A3B no se indica en esta informacion y conviene verificarla antes de produccion.
- La model card no detalla si el merge sobre pesos BF16 y la posterior cuantizacion introducen diferencias numericas relevantes frente al adaptador original.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted-GGUF
- Modelo base / adaptador original: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF base alternativo: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Repositorio oh-my-pi: https://github.com/can1357/oh-my-pi
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Post de blog del autor: https://huggingface.co/blog/qwen4-harness-adapters
