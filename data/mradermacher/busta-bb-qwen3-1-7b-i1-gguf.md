# mradermacher/BUSTA-BB-Qwen3-1.7B-i1-GGUF

## Resumen

BUSTA-BB-Qwen3-1.7B-i1-GGUF es una version cuantizada del modelo the-mitre-corporation/BUSTA-BB-Qwen3-1.7B, un modelo de lenguaje especializado en ingenieria inversa y analisis de binarios. El modelo base parte de Qwen3-1.7B y ha sido ajustado con GRPO (Group Relative Policy Optimization) sobre el dataset BUSTA-BB-Execution, orientado al razonamiento sobre bloques basicos (basic blocks) de binarios x86-64. Esta version GGUF la publica mradermacher, un conocido creador de cuantizaciones para llama.cpp, e incluye cuantizaciones con imatrix (importancia matricial) para mejorar la calidad en tamanos reducidos.

El modelo resuelve una tarea muy concreta: dado un bloque basico de codigo maquina x86-64, razonar sobre su comportamiento, lo que resulta util en tareas de reverse engineering, analisis de malware y comprension de programas compilados. Con solo 1.034.740 parametros reportados en safetensors (un valor que parece un error de metadatos del repo, ya que el modelo base es Qwen3-1.7B), esta pensado para ejecutarse en hardware modesto mediante llama.cpp.

La relevancia actual radica en su especializacion vertical: frente a modelos generalistas, BUSTA-BB busca ofrecer razonamiento preciso sobre representaciones de bajo nivel (bloques basicos) manteniendo un tamano reducido que permite despliegue local. La licencia Apache 2.0 facilita su integracion en herramientas de seguridad y analisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-1.7B), ajustado con GRPO |
| Parametros totales | 1.034.740 (dato reportado en safetensors; el modelo base es Qwen3-1.7B, por lo que el dato parece incompleto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones con imatrix) |

## Arquitectura y entrenamiento

El modelo base es un transformer derivado de Qwen3-1.7B, ajustado mediante GRPO sobre el dataset the-mitre-corporation/BUSTA-BB-Execution. GRPO es una variante de optimizacion por politicas que emplea recompensas relativas dentro de un grupo de respuestas, lo que sugiere que el ajuste se oriento a mejorar el razonamiento sobre bloques basicos de binarios x86-64 mediante senales de recompensa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de RLHF o DPO.

Esta version concreta es una cuantizacion GGUF generada por mradermacher a partir del modelo original, empleando cuantizaciones ponderadas por imatrix (importancia matricial) para preservar la calidad en tamanos reducidos. El repositorio incluye un fichero imatrix (0.1 GB) que permite crear cuantizaciones propias. Las innovaciones tecnicas destacables del modelo base (decodificacion especulativa, atencion lineal, etc.) no estan documentadas en la informacion disponible.

## Capacidades

- Razonamiento sobre bloques basicos de binarios x86-64 (basic-block program reasoning).
- Analisis de codigo maquina y apoyo a tareas de ingenieria inversa.
- Generacion de texto en ingles (unico idioma declarado).
- Ajuste especifico mediante GRPO para tareas de razonamiento sobre ejecucion de programas.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente.
- Capacidades de vision, audio o modo thinking: no disponibles.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Analisis de malware: el modelo puede razonar sobre bloques basicos extraidos de muestras x86-64 para describir su comportamiento probable, ayudando a analistas a priorizar la revision manual.
- Ingenieria inversa asistida: dado el desensamblado de una funcion, el modelo ayuda a interpretar la logica de bloques basicos concretos y a documentar su semantica.
- Formacion en reversing: sirve como tutor para explicar que hace un bloque basico de codigo maquina en ejercicios practicos.
- Enriquecimiento de pipelines de desensamblado: integrado via llama.cpp, puede anotar automaticamente bloques basicos en herramientas de analisis estatico.
- Deteccion de patrones de ofuscacion: al razonar sobre la estructura de bloques basicos, puede senalar construcciones sospechosas en binarios compilados.
- Despliegue local en entornos aislados: gracias a su tamano reducido y formato GGUF, puede ejecutarse en maquinas sin GPU dedicada dentro de laboratorios de seguridad con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~1.7B de parametros en formato GGUF, las cuantizaciones Q4_K_M ocupan aproximadamente 1 GB y las Q8 alrededor de 2 GB (estimacion orientativa segun el tamano base; no confirmada en la informacion).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, etc.); tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas e incluso en modo CPU puro.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| BUSTA-BB-Qwen3-1.7B (este, GGUF) | ~1.7B (base Qwen3) | no disponible | Reverse engineering / basic blocks | apache-2.0 | Hugging Face (GGUF) |
| Qwen3-1.7B (base) | 1.7B | no disponible | Proposito general | apache-2.0 | Hugging Face |
| BUSTA-BB-Qwen3-1.7B (original) | ~1.7B | no disponible | Reverse engineering / basic blocks | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en razonamiento sobre bloques basicos x86-64; su rendimiento en tareas generales puede ser inferior al de Qwen3-1.7B sin ajustar.
- Solo declara soporte de ingles, lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinacion en la descripcion del comportamiento de binarios: las conclusiones deben validarse con herramientas de analisis reales.
- El dato de parametros totales en safetensors (1.034.740) parece incompleto o erroneo respecto al modelo base Qwen3-1.7B; conviene verificar el modelo original.
- No se documentan sesgos especificos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir las condiciones del modelo base y del dataset de entrenamiento.
- La cuantizacion introduce perdida de calidad respecto al modelo original; para maxima fidelidad, usar el modelo base o cuantizaciones altas (Q6_K, Q8).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/BUSTA-BB-Qwen3-1.7B-i1-GGUF
- Modelo base: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/the-mitre-corporation/BUSTA-BB-Execution
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/BUSTA-BB-Qwen3-1.7B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#BUSTA-BB-Qwen3-1.7B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
