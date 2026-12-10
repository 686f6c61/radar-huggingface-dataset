# Axam-industries/Quantum1-2B

## Resumen

Quantum1-2B es un modelo de lenguaje de pequeno tamano (SLM) publicado por Axam-industries, derivado del modelo base Qwen/Qwen3.5-2B mediante un ajuste fino con LoRA (r=16, alpha=16, BF16) que posteriormente se fusiona y se cuantiza a Q4_K_M en formato GGUF. Con 1.881.825.088 parametros reales y un archivo de 1.2 GiB, esta disenado explicitamente para inferencia local en equipos modestos: desde CPU con 4 GB de RAM hasta GPUs ligeras con unos 2.2 GB de VRAM.

El modelo se orienta a tareas de proposito general con enfasis en conocimiento tecnico, comandos de terminal Linux y razonamiento STEM, y declara soporte para castellano e ingles. Su arquitectura se describe como hibrida de Gated Delta Networks con atencion dispersa, con una ventana de contexto nativa de 262.144 tokens (aunque el autor recomienda desplegar entre 4.096 y 32.768 tokens en local).

Su relevancia actual reside en la combinacion de licencia Apache-2.0, formato GGUF listo para llama.cpp y Ollama, y un consumo medido muy bajo (26,72 tok/s en un simulador de CPU con 4 GB de RAM y 185,6 tok/s en GPU). No obstante, el autor advierte que no incluye tool calling activo por defecto ni vision, y que su rendimiento en ingenieria de codigo zero-shot es practicamente nulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de Gated Delta Networks + atencion dispersa (segun el autor) |
| Parametros totales | 1.881.825.088 (1,88B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens nativos; recomendado 4.096-32.768 en local |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | Castellano (es) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (1.215,22 MiB, 5,4171 BPW) |

## Arquitectura y entrenamiento

El autor describe la arquitectura como hibrida de Gated Delta Networks con atencion dispersa, una combinacion que en la practica se asocia a mecanismos de estado recurrente combinados con atencion clasica para reducir el coste de contexto largo. El modelo base es Qwen/Qwen3.5-2B, sobre el que se aplica un ajuste fino con LoRA de rango 16 y alpha 16 en BF16, que despues se fusiona con los pesos base y se cuantiza a Q4_K_M para distribucion en GGUF.

No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que la plantilla de chat es ChatML limpia (sin bloques de herramientas) y que el paquete incluye un `chat_template.jinja` y un `Modelfile` para Ollama, lo que sugiere un enfoque de despliegue directo mas que de entrenamiento conversacional complejo.

## Capacidades

- Generacion de texto conversacional en castellano e ingles con plantilla ChatML.
- Conocimiento tecnico y sintesis: el autor declara 75,0% en Agents' Last Exam v1.1.
- Generacion de comandos Linux y uso de CLI: 75,0% en Terminal-Bench 4.1 en sandbox local.
- Razonamiento cientifico y logico basico: 50,0% en Terminal-Bench-Science 0.1 y 50,0% en HLE-Diamond.
- Simulacion de decisiones: 1.362,50 USD en Vending-Bench 2 (metrica del autor).
- No incluye soporte activo de tool calling ni function calling por defecto (la plantilla no contiene bloques de herramientas).
- Sin vision: el GGUF no incluye proyector `mmproj`.
- Capacidad multilingue limitada a es/en declarados.

## Casos de uso

- Asistente de terminal en Linux: el modelo puede sugerir comandos y explicar su funcionamiento con 75,0% declarado en Terminal-Bench 4.1, integrándose en un CLI local sin conexion a la nube.
- Chat de soporte tecnico en castellano: adecuado para conversaciones multi-turno de alcance moderado (4.096-8.192 tokens) en equipos con 4 GB de RAM, con coste cero de API.
- Generacion de documentacion tecnica y resumenes: su rendimiento en sintesis de conocimiento (75,0% en Agents' Last Exam v1.1) lo hace util para condensar manuales o notas de proyecto en local.
- Prototipado de agentes con verificacion humana: dado su bajo coste de inferencia (26,72 tok/s en CPU 4 GB), sirve para iterar prompts y flujos antes de escalar a modelos mayores.
- Educacion y autoaprendizaje offline: puede desplegarse en portatiles modestos o Raspberry Pi-class con llama.cpp para responder dudas de programacion y ciencia basica.
- Filtrado y clasificacion de texto en pipelines ligeros: su tamano de 1,2 GiB permite ejecutarlo junto a otros servicios en el mismo host sin competir por VRAM.
- Simulacion de decisiones y escenarios: el autor reporta uso en Vending-Bench 2, util para juegos de rol o simuladores de negocio de baja exigencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Agents' Last Exam v1.1 | accuracy | 75,0% |
| Terminal-Bench 4.1 (Local CLI) | accuracy | 75,0% |
| Terminal-Bench-Science 0.1 | accuracy | 50,0% |
| HLE-Diamond | accuracy | 50,0% |
| AutomationBench-AA (JSON/TOML/Cron) | accuracy | 25,0% |
| CPU 4 GB RAM Sim | throughput | 26,72 tok/s |
| CPU 2 GB RAM Sim | throughput | 20,75 tok/s |

Rendimiento medido adicional (model card): 185,6 tok/s en GPU con `llama-server -ngl 99`, 190,4 W de media, 0,285 Wh/1k tok y 2.214 MiB de VRAM; 1.925,4 MiB de pico de RAM en el simulador de 4 vCPU; 695,7 MiB en el de 2 vCPU.

## Requisitos de hardware

- VRAM estimada: 1,4-1,6 GB con contexto de 8.192 y KV `q8_0`; 1,8-2,2 GB con contexto de 32.768.
- RAM en modo solo CPU: 750-950 MiB de modelo con contexto 4.096; 1,0-1,4 GB con contexto 32.768; minimo recomendado de 4 GB de sistema.
- Almacenamiento: 1,3 GB para el GGUF y archivos auxiliares.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); en profesional, A100/H100 no aportan ventaja por el cuello de botella del tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 2 GB+ de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con API compatible OpenAI), Ollama mediante `Modelfile` incluido.
- Latencia y throughput: 185,6 tok/s en GPU; 26,72 tok/s en CPU 4 GB; 20,75 tok/s en CPU 2 GB (datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Quantum1-2B | 1,88B | 262.144 (recomendado 4k-32k) | Apache-2.0 | GGUF Q4_K_M | Enfoque edge/CLI, sin tool calling |
| Qwen3.5-2B (base) | ~2B | no disponible | Apache-2.0 | safetensors y GGUF | Modelo base del que deriva; sin ajuste especifico |
| Quantum_Q2_Cell | no disponible | no disponible | no disponible | GGUF Q4_K_M | Mismo autor; mas rapido (56,3 tok/s en CPU 4 GB) y menor consumo (0,130 Wh/1k tok), pero peor en razonamiento |

## Limitaciones y advertencias

- Ingenieria de codigo zero-shot practicamente nula: el autor reporta 0,0% en SWE-sweep local.
- Formato estricto (JSON/TOML/Cron) debil: 25,0% en AutomationBench-AA; requiere bucles de verificacion o prompts muy acotados.
- Sin tool calling ni function calling activo por defecto; la plantilla ChatML no incluye bloques de herramientas.
- Sin vision: el GGUF no incluye proyector `mmproj`.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- Contexto nativo de 262.144 tokens, pero el autor recomienda no superar 32.768 en despliegue local por consumo de RAM/VRAM.
- Idiomas declarados solo es/en; el rendimiento en otros idiomas no esta documentado.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribucion a Qwen/Alibaba Cloud como base.
- Riesgo de alucinacion propio de un modelo de 1,88B; no apto para tareas de alta precision sin verificacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Axam-industries/Quantum1-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado en la informacion disponible papers, blogs o demos adicionales del autor.
