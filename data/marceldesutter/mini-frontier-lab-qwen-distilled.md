# MarcelDeSutter/mini-frontier-lab-qwen-distilled

## Resumen

mini-frontier-lab-qwen-distilled es un modelo de generacion de texto derivado de Qwen/Qwen3.5-2B mediante ajuste fino con LoRA SFT (adaptadores fusionados en los pesos) sobre episodios generados por modelos de API de distintos proveedores. Lo publica el usuario MarcelDeSutter en Hugging Face como material del capitulo 10 del curso mini-frontier-lab, orientado a construir un agente que gestiona tickets de un cliente sintetico usando las herramientas del entorno del curso.

El modelo cuenta con aproximadamente 1.881.825.088 parametros (unos 1,88 mil millones) y un tamano de repositorio de 3,8 GB en formato safetensors. La licencia es Apache 2.0 y el pipeline declarado es text-generation. Su relevancia es acotada: se trata de un experimento educativo de destilacion/ajuste fino sobre un modelo base pequeno, entrenado exclusivamente con tareas de clientes sinteticos distintos al cliente de evaluacion, por lo que su interes principal es metodologico y de reproducibilidad del curso, no de rendimiento generalista.

No se dispone de informacion publicada sobre longitud de contexto, tipos de cuantizacion, idiomas soportados ni resultados de benchmarks en los metadatos o la model card proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tipo qwen3_5_text) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (commit del Hub `15852e8c16360a2fea060d615a32b45270f8a8fc`) y se ajusta mediante LoRA SFT sobre episodios generados por modelos de API de distintos proveedores. Los adaptadores LoRA se fusionan posteriormente en los pesos, de modo que el artefacto final es un checkpoint denso en safetensors compatible con transformers.

El entrenamiento se documenta en el fichero `train.json` con el plan `pt-sft` y la ejecucion `pt-sft-20261217-192712`. Un detalle metodologico relevante es que el ajuste se realiza solo sobre tareas de clientes sinteticos distintos al cliente empleado en la evaluacion, lo que busca medir generalizacion entre clientes en el entorno del curso. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en el pipeline text-generation.
- Ejecucion de tareas de agente orientadas a la gestion de tickets de un cliente sintetico con las herramientas del entorno del curso mini-frontier-lab.
- Aprendizaje por imitacion de episodios generados por modelos de API de distintos proveedores (destilacion de comportamiento).
- Capacidad de seguir instrucciones y resolver tareas multi-paso dentro del dominio de entrenamiento.
- Soporte de tool calling o function calling: no disponible de forma explicita en la informacion proporcionada; el entrenamiento con herramientas del entorno sugiere uso de llamadas a herramientas, pero no se documenta el formato.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion educativa de agentes: el modelo sirve como referencia para el capitulo 10 del curso mini-frontier-lab, permitiendo a los alumnos comparar el comportamiento de un agente ajustado con LoRA SFT frente al modelo base Qwen3.5-2B en tareas de tickets.
- Gestion automatizada de tickets en un entorno sintetico: el modelo puede atender conversaciones de soporte de un cliente simulado usando las herramientas del entorno del curso, lo que resulta adecuado para prototipar flujos de atencion al cliente sin datos reales.
- Estudio de generalizacion entre clientes: al haberse entrenado solo con clientes sinteticos distintos al de evaluacion, es util para investigar hasta que punto un ajuste fino pequeno transfiere comportamiento entre dominios de cliente.
- Reproduccion de experimentos de destilacion: el registro `train.json` y la fusion de adaptadores permiten reproducir el pipeline pt-sft en un modelo de ~1,88 B de parametros con recursos modestos.
- Prototipado rapido de asistentes con herramientas: por su tamano reducido y licencia Apache 2.0, puede desplegarse en entornos de desarrollo para validar integraciones de agentes antes de escalar a modelos mayores.
- Docencia y formacion en ajuste fino: sirve como ejemplo practico de LoRA SFT, fusion de adaptadores y evaluacion de agentes en un caso controlado y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~1,88 B de parametros en safetensors (3,8 GB de repositorio), la inferencia en precision completa requiere del orden de 4 GB de VRAM, y en cuantizacion de 8 o 4 bits seria inferior, aunque no se documentan cuantizaciones soportadas.
- GPU recomendadas: no disponible; por tamano, el modelo es compatible con GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mini-frontier-lab-qwen-distilled | ~1,88 B | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Ajuste LoRA SFT de Qwen3.5-2B para agente de tickets del curso mini-frontier-lab |
| Qwen/Qwen3.5-2B (modelo base) | ~2 B (segun nombre) | no disponible | no disponible en la informacion | Hugging Face | Modelo base sin ajuste de agente |
| Alternativas de ~2 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo esta ajustado especificamente para tareas de agente de tickets de un cliente sintetico del curso; fuera de ese dominio su rendimiento no esta documentado y probablemente sea limitado.
- No hay resultados de benchmarks publicados, por lo que no se puede evaluar su calidad frente al modelo base ni frente a alternativas.
- El entrenamiento se realizo solo con clientes sinteticos distintos al de evaluacion; la generalizacion a clientes reales o dominios distintos no esta garantizada.
- No se documentan idiomas soportados; no se puede asumir cobertura multilingue.
- No se documenta la longitud de contexto, lo que impide planificar conversaciones multi-turno largas con garantias.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse antes de redistribuir o usar en produccion.
- El repositorio presenta 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- Al ser material de un curso, no hay evidencia de mantenimiento ni de soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/MarcelDeSutter/mini-frontier-lab-qwen-distilled
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del curso mini-frontier-lab: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
