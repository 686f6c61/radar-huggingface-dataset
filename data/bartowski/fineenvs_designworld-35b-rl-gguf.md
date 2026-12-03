# bartowski/FineEnvs_DesignWorld-35B-RL-GGUF

## Resumen

FineEnvs_DesignWorld-35B-RL-GGUF es la cuantización en formato GGUF, realizada por bartowski, del modelo DesignWorld-35B-RL desarrollado por FineEnvs. Se trata de un modelo vision-lenguaje especializado en agentes de uso de ordenador (computer-use), afinado a partir del modelo mixto de expertos Qwen3.6-35B-A3B mediante entrenamiento supervisado y posterior aprendizaje por refuerzo (GRPO con TRL). Su tarea principal es recrear disenos graficos en editores de diseno a partir de capturas de pantalla, lo que lo convierte en una pieza relevante para la automatizacion de flujos de trabajo en herramientas de diseno grafico.

El modelo combina entrada de texto e imagen (requiere el fichero mmproj para la parte visual) y expone un formato de prompt compatible con tool calling, lo que facilita su integracion en pipelines de agentes que necesitan invocar funciones del entorno. La cuantizacion GGUF de bartowski permite ejecutar el modelo en hardware de consumo mediante llama.cpp, con un abanico amplio de niveles de precision que van desde bf16 completo (69,38 GB) hasta cuantizaciones de 4 bits en torno a 22 GB.

Con 34.660.610.688 parametros totales y licencia Apache 2.0, el modelo se posiciona como una opcion practica para investigacion y despliegue de agentes GUI especializados en diseno, aunque su soporte linguistico declarado se limita al ingles y no se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixto de expertos (MoE), derivado de Qwen3.6-35B-A3B |
| Parametros totales | 34.660.610.688 (35B) |
| Parametros activos | no disponible (el modelo base es A3B, pero no se detalla el numero exacto en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, IQ4_NL, Q4_1, Q4_K_S (segun ficheros publicados) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE). Sobre esa base, FineEnvs aplico un proceso de afinado en dos fases: primero entrenamiento supervisado (SFT) con el dataset perpetual-research/designworld-sft, y despues aprendizaje por refuerzo con GRPO implementado mediante TRL. El objetivo del entrenamiento es que el modelo aprenda a interpretar capturas de pantalla de editores de diseno y a generar las acciones necesarias para reproducir un diseno objetivo.

La cuantizacion de bartowski se realizo con llama.cpp (release b12843) empleando imatrix, lo que mejora la calidad de las cuantizaciones de baja precision al ponderar la importancia de los pesos. El modelo no emplea decodificacion especulativa segun la model card. La parte multimodal requiere un fichero mmproj adicional para procesar imagenes, y el formato de prompt sigue la convencion de Qwen con etiquetas think para el razonamiento previo a la respuesta.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta texto e imagenes (capturas de pantalla) como entrada.
- Agente de uso de ordenador (computer-use / GUI agent): interpreta interfaces graficas y genera acciones para operar en ellas.
- Recreacion de disenos graficos en editores a partir de capturas de pantalla.
- Soporte de tool calling / function calling con formato XML estructurado (etiquetas tool_call y function).
- Razonamiento multi-paso mediante etiquetas think antes de la respuesta.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de audio ni de vision mas alla de la entrada de imagen.

## Casos de uso

- Automatizacion de recreacion de disenos: el modelo recibe una captura del diseno objetivo y genera las acciones para reproducirlo en un editor grafico, lo que permite automatizar tareas repetitivas de maquetacion.
- Agente GUI para editores de diseno: integrado en un bucle de agente que observa la pantalla y emite acciones, puede operar herramientas como editores vectoriales o de mapas de bits.
- Generacion de acciones con tool calling: al soportar function calling, puede invocarse desde orquestadores que expongan funciones del entorno (abrir fichero, aplicar estilo, exportar) y encadenar llamadas.
- Investigacion en aprendizaje por refuerzo para agentes: sirve como punto de partida para experimentos con GRPO y entornos OpenEnv, dado que el modelo fue entrenado con esa metodologia.
- Prototipado de asistentes de diseno: con cuantizaciones Q4_K_M (~22 GB) puede desplegarse en estaciones de trabajo con GPU de consumo para pruebas de concepto.
- Evaluacion de agentes computer-use: util como baseline en benchmarks de tareas GUI donde se mide la capacidad de reproducir disenos paso a paso.
- Despliegue local con llama.cpp: al estar en GGUF, permite ejecutar el modelo en entornos sin infraestructura cloud, útil para pruebas de privacidad o entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 22-24 GB con cuantizaciones Q4 (Q4_K_M 22,32 GB, Q4_K_L 24,11 GB); 27-32 GB con Q5/Q6; 36,91 GB con Q8_0; 69,38 GB con bf16.
- GPU recomendadas: para bf16, A100 80 GB o H100; para Q8_0, A100 40 GB o RTX 6000 Ada; para Q4/Q5, RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB probablemente no sin offloading a CPU.
- Opciones de despliegue: llama.cpp (version b12843 o superior), Ollama, y cualquier runtime compatible con GGUF; requiere fichero mmproj para entrada de imagen.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| FineEnvs_DesignWorld-35B-RL-GGUF | 35B (MoE) | no disponible | apache-2.0 | GGUF | Especializado en computer-use y diseno grafico |
| Qwen3.6-35B-A3B (base) | 35B (MoE) | no disponible | no disponible | safetensors | Modelo generalista del que deriva |
| Alternativas computer-use de proposito general | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un modelo generalista, puede heredar sesgos del corpus de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en tareas de agente GUI puede generar acciones invalidas o interpretar mal la captura de pantalla.
- Limitaciones de contexto o idioma: soporte declarado unicamente en ingles; la longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.6-35B-A3B y del dataset de entrenamiento.
- Caveat para produccion: requiere fichero mmproj para la parte visual; el rendimiento en cuantizaciones bajas puede degradarse en tareas de percepcion fina de interfaces.
- La model card indica que parte del contenido descriptivo fue generado por IA, por lo que conviene contrastar los detalles tecnicos con el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/FineEnvs_DesignWorld-35B-RL-GGUF
- Modelo base: https://huggingface.co/FineEnvs/DesignWorld-35B-RL
- Dataset de SFT: https://huggingface.co/datasets/perpetual-research/designworld-sft
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b12843: https://github.com/ggml-org/llama.cpp/releases/tag/b12843
