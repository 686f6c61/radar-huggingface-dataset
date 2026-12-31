# ggufvault/GameScaling-2B-S3-GGUF

## Resumen

GameScaling-2B-S3-GGUF es la version cuantizada en formato GGUF del modelo multimodal GameScaling-2B-S3, desarrollado por THUSI-Lab y cuantizado por ggufvault. El modelo base deriva de la linea Qwen3.5-2B y esta especializado en agentes de juego y agentes encarnados (embodied agents), capaces de operar mediante entradas de teclado y raton a partir de observaciones visuales en entornos de videojuego. La arquitectura declarada es Qwen3_5ForConditionalGeneration, con 2,72 mil millones de parametros y una pipeline de image-text-to-text.

Este repositorio ofrece conversiones K-Quant estaticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La relevancia actual reside en que permite ejecutar un agente multimodal especializado en tareas de control de videojuego en hardware de consumo, algo que habitualmente requiere modelos de mayor tamano o infraestructura en la nube.

La licencia es Apache 2.0, el unico idioma declarado es ingles y el repositorio ocupa 6,6 GB. El modelo base fue sometido a continued pretraining sobre datos de GameScaling, segun las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 2,72 B (2.390.384.448 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero mmproj para la torre de vision) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo vision-lenguaje que procesa imagenes y video junto con texto. El tokenizador y la plantilla de chat son ChatML de Qwen, con soporte de etiquetas think y de marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`). El modelo base THUSI-Lab/GameScaling-2B-S3 fue entrenado mediante continued pretraining sobre datos de GameScaling, orientados a control de videojuegos mediante teclado y raton.

La cuantizacion se realizo con llama.cpp mediante conversion K-Quant estatica. El corpus de calibracion empleado fue bartowski_v6 (GGUFVault v6 Hybrid), con una mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico (gsm8k) y codigo Python. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion exacta del dataset de continued pretraining ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y video.
- Comprension de observaciones visuales de entornos de videojuego (pipeline image-text-to-text).
- Control de agentes de juego mediante acciones de teclado y raton (etiquetas game-agent, keyboard-mouse).
- Soporte de tool calling y function calling mediante el formato `<tool_call>` con argumentos JSON.
- Soporte de agentes y razonamiento multi-paso, con plantilla compatible con modo thinking (etiquetas think).
- Capacidades conversacionales multi-turno con plantilla ChatML.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Agentes autonomos en videojuegos: el modelo recibe capturas de pantalla del entorno y emite acciones de teclado y raton, lo que permite construir bots de juego o agentes de evaluacion en entornos como OmniGameArena.
- Investigacion en agentes encarnados: sirve como politica visual-lenguaje para experimentos de embodied AI en simuladores, con la ventaja de ejecutarse en una sola GPU de consumo gracias a sus cuantizaciones Q4_K_M y Q5_K_M.
- Evaluacion de modelos de control de juego: al ser una version cuantizada del checkpoint de THUSI-Lab, permite reproducir resultados de GameScaling en local sin depender de infraestructura en la nube.
- Automatizacion de pruebas de interfaz grafica: el modelo puede interpretar capturas de pantalla y emitir clics o pulsaciones, util para testing de UI basado en vision.
- Asistentes multimodales locales con tool calling: la plantilla ChatML con soporte de herramientas permite integrarlo en pipelines que combinen vision y llamadas a funciones en aplicaciones de escritorio.
- Prototipado rapido en LM Studio u Ollama: los ficheros GGUF y el mmproj permiten probar el modelo en portatiles o estaciones con GPU consumer sin configurar entornos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las figuras de referencia del modelo base se copiaron de THUSI-Lab/GameScaling-2B-S3, pero no incluye tablas numericas de MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para Q4_K_M, 1,8-2,2 GB para Q5_K_M y 2,2-2,7 GB para Q6_K, sumando el fichero mmproj de la torre de vision (estimacion orientativa a partir de los 2,72 B de parametros; no confirmada en la model card).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); para mayor throughput, A100 o H100 si se despliega en servidor.
- Cabe en GPU consumer: si, en tarjetas con 4-6 GB de VRAM o superiores, gracias a las cuantizaciones K-Quant.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio tambien declara compatibilidad con transformers y endpoints_compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-2B-S3-GGUF | 2,72 B | no disponible | Si (imagen y video) | Apache 2.0 | GGUF en Hugging Face |
| THUSI-Lab/GameScaling-2B-S3 | 2,72 B | no disponible | Si | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen/Qwen3.5-2B | ~2 B | no disponible | no disponible | no disponible | Hugging Face |
| ggufvault/GameScaling-2B-S3-i1-GGUF | 2,72 B | no disponible | Si | Apache 2.0 | GGUF iMatrix en Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se dispone de datos de rendimiento comparado entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo solo declara ingles y esta especializado en videojuegos, por lo que su comportamiento fuera de ese dominio puede degradarse.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; como modelo de 2,72 B, es previsible una tasa de error mayor que en modelos de mayor tamano.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base THUSI-Lab/GameScaling-2B-S3 y de Qwen3.5-2B.
- Caveats para produccion: las cuantizaciones K-Quant introducen perdida de precision frente al modelo original; el despliegue multimodal requiere cargar el fichero mmproj junto con el GGUF; la plantilla Jinja2 del modelo base fue modificada respecto a Qwen3.5 (se elimino la inyeccion de etiquetas think en turnos de assistant), lo que puede afectar a la reproducibilidad de resultados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/GameScaling-2B-S3-GGUF
- Modelo base: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/GameScaling-2B-S3-i1-GGUF
- Modelo Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio GameScaling: https://github.com/THUSI-Lab/GameScaling
