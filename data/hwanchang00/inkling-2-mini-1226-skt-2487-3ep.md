# hwanchang00/Inkling-2-Mini-1226-SKT-2487-3ep

## Resumen
Inkling-2-Mini-1226-SKT-2487-3ep es un adaptador LoRA de tipo "attention-only" publicado por el usuario hwanchang00 sobre el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo completo, sino un conjunto de pesos PEFT (LoRA) que se carga junto a las pesos y el tokenizador originales de Inkling-2-Mini para especializar el comportamiento del modelo en el uso de herramientas y habilidades (skill use, tool calling) mediante ajuste supervisado.

El adaptador se entrenó durante 3 epocas (60 pasos de optimizacion) sobre 2.487 trayectorias por epoca generadas con el harness opencode y el conjunto de datos hwanchang00/skill_use_sft_matched_2487_1226 (configuracion `skt`, split `train`). Solamente se ajustan las proyecciones de atencion (`qkvr` y `wo_ud`) con rango 64, lo que da 25.006.080 parametros entrenables; el modelo base permanece congelado en BF16.

Su relevancia es practica: demuestra un flujo reproducible de SFT con LoRA sobre un transformer con recurrencia ("looped transformer"), exportable como adapter de 7 modulos por capa en 24 capas (336 tensores BF16, ~0,2 GB) y servible con vLLM 0.35.0 usando el parser de razonamiento y el de tool-call nativos de Inkling. Es un artefacto de investigacion de un autor individual, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA attention-only sobre el transformer con recurrencia del modelo base thinkingmachines/Inkling-2-Mini |
| Parametros totales | 25.006.080 parametros entrenables (LoRA); no disponible el total del modelo base |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | 262.144 tokens (longitud maxima durante el entrenamiento, sin truncamiento) |
| Tipos de cuantizacion | No se documentan cuantizaciones del adaptador; el base congelado se desquanto a BF16 y las LoRA entrenan en BF16 con pesos maestros FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); checkpoints intermedios en tar.zst con SHA256 |

## Arquitectura y entrenamiento
El adaptador se anade sobre un modelo base descrito en la model card como "looped transformer", que reutiliza parametros en pasadas recurrentes. Para evitar la ambiguedad de la fusion, NeMo AutoModel exporta la actualizacion `qkvr` como seis proyecciones con factores de entrada compartidos; junto con `wo_ud` generan siete modulos objetivo LoRA por capa en cada una de las 24 capas del base. El fichero exportado contiene 336 tensores BF16 y su conteo de parametros incluye los factores de entrada repetidos por la recurrencia.

El entrenamiento es SFT con LoRA de rango 64, alpha 128 y dropout 0, objetivo `*.attn.qkvr` y `*.attn.wo_ud`. Se usaron 2.487 trayectorias por epoca con 41.161.718 tokens de entrada y 4.740.665 tokens supervisados de asistente por epoca; longitud en tokens p50/p90/max de 15.357/22.881/57.049. Las conversaciones se renderizaron con la plantilla oficial de Inkling y reasoning effort 0.9, y solo los tramos del asistente contribuyeron a la perdida. Hiperparametros: 3 epocas, 60 actualizaciones, 8 packs por actualizacion, 160 packs THD precomputados por epoca con alineacion de 64 tokens, LR pico 5e-5 con 3 pasos de calentamiento y decaimiento coseno a 0, AdamW fusionado (betas 0.9/0.95, epsilon 1e-8, weight decay 0), recorte de gradiente 1.0, semilla 1234. Framework NeMo AutoModel con FSDP2 y atencion Triton; hardware 8 x H200, CP8/EP8/TP1, checkpointing de activaciones, 2 h 22 min.

Perdida media por epoca (sobre actualizaciones): 0,27672 en epoca 1 (paso 20), 0,23963 en epoca 2 (paso 40) y 0,23580 en epoca 3 (paso 60). La primera actualizacion registro 0,36613.

## Capacidades
- Generacion de texto con soporte de etiquetas think mediante el parser de razonamiento `inkling` en vLLM.
- Tool calling y function calling nativos: el servicio se levantó con `--tool-call-parser inkling --enable-auto-tool-choice`.
- Flujos de agente y razonamiento multi-paso, entrenado con trayectorias del harness opencode centradas en uso de habilidades y herramientas.
- Especializacion en "skill use": seleccionar e invocar skills durante una trajecoria de agente.
- Soporte multimodal no habilitado en el despliegue documentado (`--limit-mm-per-prompt '{"image":0}'` desactiva imagenes en vLLM).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Agentes de codigo sobre repositorios reales: el adaptador se entreno con trayectorias de opencode orientadas a invocar habilidades y herramientas, por lo que encaja en asistentes que editan ficheros, ejecutan comandos y alternan llamadas a herramientas dentro de una misma sesion.
- Orquestacion de tool calling en produccion: al servirse con `--enable-auto-tool-choice` y el parser de tool-call de Inkling, el modelo emite llamadas estructuradas a funciones que un orquestador puede validar y ejecutar sin post-procesado propio.
- Sesiones de agente de contexto largo: el entrenamiento no truncó secuencias y la ventana es de 262.144 tokens, adecuada para auditorias de codigo, analisis de logs extensos o conversaciones multi-turno con historial completo.
- Razonamiento con esfuerzo configurable: el modelo base expone reasoning effort (0.9 en entrenamiento) y parser de razonamiento, util para pipelines que necesitan trazas intermedias antes de la accion final.
- Evaluacion de tecnicas de SFT con LoRA sobre arquitecturas recurrentes: los checkpoints de epoca 1 y 2 con los pasos 20 y 40 permiten comparar el efecto del numero de epocas en un caso controlado y reproducible.
- Prototipado en vLLM con LoRA dinamica: `--enable-lora --max-loras 1 --max-lora-rank 64` permite servir el base mas este adaptador en un mismo despliegue y enrutar por el campo `model`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Unicamente se documentan las perdidas de entrenamiento por epoca (0,27672 / 0,23963 / 0,23580) y la perdida de la primera actualizacion (0,36613).

## Requisitos de hardware
- El adaptador ocupa ~0,2 GB en el repositorio; los checkpoints intermedios son ficheros tar.zst independientes.
- Los requisitos de VRAM los determina el modelo base thinkingmachines/Inkling-2-Mini, cuyo tamano en parametros no se indica en la informacion disponible.
- El despliegue documentado usa BF16 (`--dtype bfloat16`) con longitud maxima de 262.144 tokens, lo que implica una huella de KV cache muy elevada en secuencias largas.
- Entrenamiento validado en 8 x H200 con FSDP2, CP8, EP8 y TRT/Triton attention, durante 2 h 22 min; no se reportan pruebas en GPU de consumo (RTX 4090, etc.).
- Opciones de despliegue: vLLM 0.35.0 con soporte de Inkling 2 Mini y LoRA (documentado); llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones del base en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa con alternativas.

| Aspecto | Inkling-2-Mini-1226-SKT-2487-3ep | Base thinkingmachines/Inkling-2-Mini | Otras alternativas |
|---|---|---|---|
| Tipo | Adaptador LoRA (PEFT) | Modelo completo | no disponible |
| Parametros | 25.006.080 entrenables | no disponible | no disponible |
| Contexto | 262.144 tokens | no disponible (misma ventana usada en entrenamiento) | no disponible |
| Licencia | Apache 2.0 | no disponible en esta ficha (consultar model card del base) | no disponible |
| Benchmarks | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Es un adaptador, no un modelo autonomo: requiere cargar el base `thinkingmachines/Inkling-2-Mini` en la revision `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c` y su tokenizador.
- Solo se ajustan proyecciones de atencion; las capacidades de FFN, embeddings y cabeza de salida no se modifican, lo que limita la magnitud del cambio de comportamiento.
- El conjunto de entrenamiento es privado y generado con un harness concreto (opencode) y una configuracion concreta de reasoning effort (0.9): puede haber sobreajuste a ese formato de trayectorias y degradacion fuera de el.
- No se han publicado evaluaciones independientes (MMLU, HumanEval, GSM8K, etc.) ni comparativas con el base sin adaptador; el efecto real de la especializacion no esta cuantificado.
- Valores de perdida bajos (~0,236) con 2.487 trayectorias y 20 actualizaciones por epoca indican un regimen de muy pocas iteraciones, con riesgo de resultados erraticos segun la tarea.
- Idiomas no declarados: no hay garantia de cobertura multilingue.
- Repositorio con 0 descargas y 0 likes y publicacion de un autor individual: no hay evidencia de uso en produccion ni mantenimiento.
- Para reproducir la perdida y las metricas hay que usar la plantilla de chat oficial y el parser de razonamiento de Inkling; otros parsers pueden alterar el formato de salida.
- El uso comercial esta permitido por la licencia Apache 2.0 del adaptador, pero deben revisarse las condiciones del modelo base.

## Enlaces
- Repositorio del adaptador: https://huggingface.co/hwanchang00/Inkling-2-Mini-1226-SKT-2487-3ep
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision fijada del base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Conjunto de datos: https://huggingface.co/datasets/hwanchang00/skill_use_sft_matched_2487_1226
- Framework de entrenamiento: https://github.com/NVIDIA-NeMo/Automodel/tree/74edbde1728f525e1c9339216034f70555565ceb
- Checkpoint de epoca 1: https://huggingface.co/hwanchang00/Inkling-2-Mini-1226-SKT-2487-3ep/blob/main/checkpoints/epoch1.tar.zst
- Checkpoint de epoca 2: https://huggingface.co/hwanchang00/Inkling-2-Mini-1226-SKT-2487-3ep/blob/main/checkpoints/epoch2.tar.zst
- Sumas de verificacion: https://huggingface.co/hwanchang00/Inkling-2-Mini-1226-SKT-2487-3ep/blob/main/checkpoints/SHA256SUMS
- Configuracion de entrenamiento: https://huggingface.co/hwanchang00/Inkling-2-Mini-1226-SKT-2487-3ep/blob/main/train_config.json
- Configuracion saneada de AutoModel: https://huggingface.co/hwanchang00/Inkling-2-Mini-1226-SKT-2487-3ep/blob/main/automodel_run_config.yaml
- Licencia: https://huggingface.co/hwanchang00/Inkling-2-Mini-1226-SKT-2487-3ep/blob/main/LICENSE
