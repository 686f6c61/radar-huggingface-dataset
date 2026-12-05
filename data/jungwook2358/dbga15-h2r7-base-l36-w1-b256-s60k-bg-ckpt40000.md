# jungwook2358/dbga15-h2r7-base-l36-w1-b256-s60k-bg-ckpt40000

## Resumen

dbga15-h2r7-base-l36-w1-b256-s60k-bg-ckpt40000 es un checkpoint intermedio de un modelo de politica robotica (vision-language-action) publicado por el usuario jungwook2358 en Hugging Face. Se trata de un fine-tune sobre el benchmark DexBench GA15 que combina datos humanos (EgoPro) con datos de robot en un esquema de co-entrenamiento humano-robot (H2R), partiendo de una inicializacion publica. El checkpoint corresponde al paso 40.000 de un total de 60.000 dentro del run `jungwook-dbga15-h2r7-base-l36-w1-b256-s60k-g4-bg-1130`.

El modelo esta disenado para control robotico a partir de observaciones visuales multimodales: compone un lienzo de 320x256 pixeles con una vista ego de 192x256 en la parte superior y dos teselas de muneca de 128x128 en la parte inferior. La perdida point-flow (PF) esta activada en la capa 36, lo que sugiere una arquitectura transformer profunda con una cabeza o modulo de flujo de puntos en esa capa. El repositorio ocupa 96,7 GB e incluye unicamente pesos y estado del scheduler y del trainer, sin el estado del optimizador.

Es relevante porque expone de forma publica un checkpoint de politica robotica entrenado con un contrato de acciones y estados documentado (`EFFECTIVE_ACTION_CONTRACT.json`), lo que permite evaluacion y reutilizacion como inicializacion. No obstante, la informacion publica es muy limitada: no se detallan parametros, contexto, idiomas ni licencia concreta mas alla de "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de politica robotica (vision-language-action) con perdida point-flow en capa 36; detalles completos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sin terminos concretos publicados) |
| Formato de pesos | torch.distributed.checkpoint (shards `.distcp` + `.metadata`); no se incluye estado del optimizador |

## Arquitectura y entrenamiento

La model card describe un entrenamiento distribuido en 4 GPU H200 con batch global de 256 (64 clips por rango, sin acumulacion de gradiente). Cada clip consta de 9 frames RGB con stride 4 sobre una ventana de 33 frames, generando 3 latentes de video. El lienzo de entrada es de 320x256 pixeles: vista ego de 192x256 arriba y dos teselas de muneca de 128x128 abajo, estiradas. Se aplica color jitter en GPU por tesela (brillo, contraste y saturacion 0,3; gamma 0,15), muestreo por flujo de episodios, 20 workers de carga por rango y semilla 42.

El modelo parte de una inicializacion publica y se fine-tunea con co-entrenamiento humano-robot (EgoPro + datos de robot) bajo el esquema H2R. La perdida point-flow esta activada en la capa 36, lo que apunta a un modulo especifico de prediccion de flujo de puntos en esa profundidad. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO. El checkpoint incluye `run_meta/` con el contrato de acciones y estados (`EFFECTIVE_ACTION_CONTRACT.json`), los ajustes resueltos de entrenamiento (`PREFLIGHT.json`), la procedencia del fine-tune (`FT_PROVENANCE.json`) y los argumentos de reanudacion (`RESUME_ARGS.txt`).

## Capacidades

- Control robotico a partir de observaciones visuales multimodales (vista ego y dos vistas de muneca).
- Prediccion de acciones y estados conforme a un contrato documentado en `EFFECTIVE_ACTION_CONTRACT.json`.
- Co-entrenamiento humano-robot: el modelo ha visto datos de ego humano (EgoPro) y de robot, lo que puede facilitar la transferencia.
- Perdida point-flow en capa 36, orientada a representaciones geometricas o de flujo de puntos.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues.
- No se documentan modos especiales como thinking, vision general o audio.

## Casos de uso

- Evaluacion de politicas roboticas en el benchmark DexBench GA15: el checkpoint permite medir el rendimiento en el paso 40.000 sin necesidad de reentrenar, usando el contrato de acciones incluido.
- Inicializacion de pesos para fine-tunes posteriores: al no incluir estado del optimizador, es adecuado como punto de partida para nuevos entrenamientos en lugar de reanudacion exacta.
- Investigacion en co-entrenamiento humano-robot: permite estudiar como influyen los datos EgoPro en el rendimiento de la politica robotica frente a entrenamientos solo con robot.
- Estudio de la perdida point-flow en capa 36: sirve para analizar el efecto de activar esta perdida a esa profundidad en tareas de manipulacion.
- Reproduccion de pipelines de entrenamiento distribuido: los archivos `PREFLIGHT.json` y `RESUME_ARGS.txt` documentan la configuracion resuelta (4x H200, batch 256, etc.) para replicar el setup.
- Despliegue en servidor de inferencia robotica: la model card indica que el servidor de politica debe componer el mismo lienzo de 320x256, lo que permite integrarlo en un stack de control en tiempo real.
- Analisis de robustez visual: el uso de color jitter por tesela en entrenamiento permite evaluar la sensibilidad del modelo a cambios de iluminacion y color en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo de 96,7 GB incluye pesos y estado del scheduler y trainer, no solo pesos, por lo que el tamano real del modelo es menor pero no se especifica.
- GPU recomendadas: el entrenamiento se realizo en 4x H200; para inferencia no se indica hardware concreto.
- Cabe en GPU de consumo: no disponible; depende del tamano real de los pesos, que no se publica.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el formato es torch.distributed.checkpoint, orientado a PyTorch distribuido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (politicas roboticas VLA) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Checkpoint intermedio (40.000 de 60.000 pasos): no es el modelo final y su rendimiento puede ser inferior al de un checkpoint completado.
- No incluye estado del optimizador (`optim/`, unos 89 GB), por lo que no permite reanudacion exacta del entrenamiento.
- Licencia "other" sin terminos publicados: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas no disponibles: no se documenta soporte multilingue ni de texto general.
- Requiere componer exactamente el mismo lienzo de 320x256 en el servidor de inferencia; desviaciones en el preprocesado pueden degradar el rendimiento.
- Riesgo de sobreajuste al benchmark DexBench GA15 y al contrato de acciones especifico; la transferencia a otros robots o tareas no esta documentada.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El repositorio es grande (96,7 GB) y requiere gestion de shards distribuidos, lo que complica su uso en entornos no distribuidos.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/dbga15-h2r7-base-l36-w1-b256-s60k-bg-ckpt40000
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
