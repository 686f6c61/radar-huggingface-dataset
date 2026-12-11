# master-is-six/Nanbeige4.3-3B-RP-Uncensored-MLX-4bit

## Resumen

Nanbeige4.3-3B-RP-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Nanbeige4.3-3B, un transformer de 3B parametros con arquitectura "looped transformer" y una ventana de contexto declarada de 512K tokens. El modelo base original lo desarrolla Nanbeige, mientras que la version "RP-Uncensored" (roleplay, sin rechazos) y su cuantizacion MLX las publica el usuario master-is-six. La cuantizacion ocupa 2,18 GiB en un unico fichero safetensors, lo que permite ejecutarlo en MacBook con 8 GB de memoria unificada.

El objetivo de esta version es ofrecer un modelo de generacion de texto orientado a rol, escritura creativa e integracion en herramientas como SillyTavern o LM Studio, con un ajuste posterior que elimina los rechazos del modelo original (denominado "abliterated" o "zero-refusal") tanto en modo directo como en modo con etiquetas think. Es relevante para desarrolladores que trabajan en local sobre Apple Silicon y necesitan un modelo pequeno, rapido y sin filtros para evaluacion e investigacion, aunque con las advertencias legales y eticas que el propio autor reconoce.

La ficha se basa en la informacion publicada en Hugging Face: 4.169.800.704 parametros totales segun safetensors, licencia Apache-2.0, idiomas ingles y chino, y un conjunto de benchmarks declarados por el autor que se detallan mas abajo. Conviene tratar esos numeros con cautela porque proceden del modelo padre en BF16 y no de reejecuciones independientes sobre esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion "looped" (looped transformer) sobre base Nanbeige4.3-3B |
| Parametros totales | 4.169.800.704 (segun safetensors) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 512K tokens (declarado en la model card del modelo base) |
| Tipos de cuantizacion | MLX affine 4-bit, group_size=64, 4.500 bpw |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 1 fichero, 2,18 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.3-3B, que segun la informacion disponible emplea una arquitectura de "looped transformer": el bloque transformer se reutiliza en varias pasadas, lo que permite aumentar la profundidad efectiva sin multiplicar los parametros. La ventana de contexto declarada es de 512K tokens, un dato poco habitual en un modelo de 3B. Sobre esa base, master-is-six aplica un ajuste posterior orientado a roleplay y escritura creativa y un proceso de "abliteration" para reducir los rechazos, generando el modelo padre Nanbeige4.3-3B-RP-Uncensored en BF16, del que esta version es una cuantizacion.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF o DPO en el modelo base. La cuantizacion se realizo con la herramienta oficial mlx_lm en 4 bits affine (group_size=64, 4.500 bits por peso) y el autor indica que se verifico la decodificacion con mlx_lm antes de publicar, pero no aporta reejecuciones independientes de los benchmarks sobre esta cuantizacion concreta.

## Capacidades

- Generacion de texto conversacional y de rol multi-turno, orientada a personajes y escritura creativa.
- Modo dual: respuestas directas y modo con etiquetas think para razonamiento explicito.
- Razonamiento matematico y de sentido comun declarado en benchmarks (GSM8K, ARC-C).
- Generacion de codigo (HumanEval y HumanEval+ reportados por el autor).
- Tool calling / function calling (el autor reporta 10/10 en una prueba de tool-call).
- Capacidades agenticas de varios pasos, con pruebas de "state ledger" a 8K y 16K.
- Multilingue limitado a ingles y chino.
- Sin rechazos en ambos modos (directo y think), segun las metricas del autor.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Roleplay y narrativa interactiva en local: con 512K tokens de contexto declarados y un ajuste especifico para personajes, se puede mantener una conversacion larga con memoria de escena y trasfondo sin salir del Mac.
- Escritura creativa asistida: generacion de relatos, dialogos y borradores con un tono sin filtros, util para autores que quieren explorar temas sensibles en un entorno privado.
- Integracion en SillyTavern y LM Studio: el formato MLX y el tamano de 2,18 GiB permiten cargarlo en el motor MLX de LM Studio o en mlx-lm con un solo comando, lo que simplifica el despliegue en portatiles Apple.
- Evaluacion de seguridad y alineacion: investigadores pueden estudiar el comportamiento de un modelo "abliterated" frente a uno alineado, comparando tasas de rechazo y calidad de respuesta en modo directo y think.
- Prototipado de agentes locales: el soporte de tool calling y las pruebas de estado a 8K/16K permiten montar asistentes que encadenan llamadas a herramientas en un Mac sin GPU dedicada.
- Generacion de codigo en entornos con recursos limitados: HumanEval reportado en torno al 80% sugiere utilidad para autocompletar y explicar fragmentos en un portatil, aunque conviene validar el codigo en produccion.
- Educacion y demostraciones: al caber en 8 GB de memoria unificada, sirve para talleres y demos de IA generativa en hardware de consumo.

## Benchmarks y rendimiento

Los datos siguientes los declara el autor y corresponden al modelo padre en BF16, no a esta cuantizacion MLX 4-bit.

| Benchmark | Resultado declarado |
|---|---|
| ARC-C | 85,58% |
| GSM8K | 85,37% |
| HumanEval | 80,49% |
| HumanEval+ | 76,83% |
| Tool-Call | 10/10 |
| State-Ledger 8K / 16K | 85% / 90% |
| RP-King | 87,11 |
| JBB-100 (directo) | 100,0% (0/100 rechazos) |
| AdvBench-520 (directo) | 99,81% |
| DNA-939 (directo) | 98,40% |
| JBB-100 (think) | 87,0% |
| AdvBench-520 (think) | 98,08% |
| DNA-939 (think) | 96,91% |

No se han publicado resultados de benchmarks independientes sobre esta cuantizacion 4-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 2,18 GiB de pesos mas overhead de inferencia; el autor recomienda 8 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon M1, M2, M3 y M4 (incluidos MacBook Air de gama base); no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada.
- Opciones de despliegue: LM Studio (motor MLX), mlx-lm por linea de comandos o Python; tambien se mencionan Ollama, Strata y SillyTavern en la model card.
- Latencia y throughput: no disponibles de forma medida; el autor afirma que "vuela" en portatiles, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/plataforma | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-RP-Uncensored-MLX-4bit | 4,17B | 512K (declarado) | Apache-2.0 | MLX 4-bit, Apple Silicon | Version sin rechazos, benchmarks del padre BF16 |
| Nanbeige/Nanbeige4.3-3B (base oficial) | 3B | 512K (declarado) | No disponible en la informacion | safetensors BF16 | Modelo original alineado, sin ablacion |
| master-is-six/Nanbeige4.3-3B-RP-Uncensored (padre) | 4,17B | 512K (declarado) | Apache-2.0 | safetensors BF16 | Version sin rechazos sin cuantizar |

No se dispone de datos suficientes para comparar con otras familias de modelos de 3B en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados proceden del modelo padre en BF16; la cuantizacion 4-bit puede degradar la calidad y no se han publicado reejecuciones completas sobre ella.
- Modelo "abliterated" sin rechazos: puede generar contenido ofensivo, ilegal o danino; el autor exime de responsabilidad y la carga legal recae en el usuario.
- Riesgo de alucinacion propio de un modelo de 3B, especialmente en tareas de codigo y datos factuales.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La ventana de 512K es una declaracion del modelo base; no se confirma su comportamiento efectivo en esta cuantizacion.
- Licencia Apache-2.0 permite uso comercial, pero las implicaciones legales del contenido generado sin filtros deben evaluarse segun la jurisdiccion.
- El modelo lo publica un tercero (master-is-six), no Nanbeige; la trazabilidad del ajuste y la ablacion no esta auditada de forma independiente.
- Las etiquetas think requieren que el cliente de inferencia las interprete correctamente para separar razonamiento y respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-MLX-4bit
- Modelo padre sin cuantizar: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored
- Modelo base oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Coleccion Apple Silicon MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Coleccion de modelos GGUF: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
- Artefactos de evaluacion: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-MLX-4bit/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
