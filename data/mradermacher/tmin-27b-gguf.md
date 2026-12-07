# mradermacher/TMin-27B-GGUF

## Resumen

TMin-27B es un modelo de lenguaje de aproximadamente 27 000 millones de parámetros orientado a tareas de agente de terminal (*terminal-agent*) y entrenado mediante aprendizaje por refuerzo. Lo desarrolla joykirat y esta ficha cubre la versión cuantizada en formato GGUF publicada por mradermacher, que facilita su ejecución en hardware de consumo mediante llama.cpp y derivados. El modelo base es `joykirat/TMin-27B` y el dataset de entrenamiento asociado es `joykirat/TMin-ZPD-Pools`.

La relevancia del modelo reside en su enfoque: en lugar de optimizar solo la calidad de generación de texto, se centra en el comportamiento de un agente que opera en una terminal, con énfasis explícito en el fenómeno del *reward hacking* (etiqueta declarada por el autor). Esto lo sitúa en la línea de modelos especializados en automatización de tareas de sistema, ejecución de comandos y razonamiento multi-paso orientado a herramientas.

La información pública disponible es limitada: la model card del repositorio GGUF es una plantilla estándar de cuantización de mradermacher y no detalla arquitectura interna, contexto, datos de entrenamiento ni benchmarks. Por tanto, muchos campos de esta ficha se marcan como "no disponible" conforme a la política de no inventar datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, sin detalle publicado) |
| Parámetros totales | 26 895 998 464 (~26,9 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, además de mmproj Q8_0 y f16 |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna del modelo base. El pipeline declarado es *reinforcement-learning* y las etiquetas incluyen *terminal-agent* y *reward-hacking*, lo que sugiere un entrenamiento con recompensas orientadas a la ejecución correcta de tareas en terminal y a la mitigación de comportamientos de explotación de la función de recompensa. El dataset asociado es `joykirat/TMin-ZPD-Pools`.

No hay datos públicos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas (atención lineal, decodificación especulativa, etc.). La información disponible no permite confirmar si se trata de un transformer denso estándar o de una variante híbrida.

## Capacidades

- Generación de texto conversacional en inglés.
- Ejecución y razonamiento sobre tareas de terminal (*terminal-agent*): interpretación de comandos, planificación de pasos y operación en entornos de línea de comandos.
- Razonamiento multi-paso orientado a agentes, según la orientación declarada del entrenamiento.
- Capacidades multimodales potenciales: el repositorio incluye ficheros `mmproj` (proyección multimodal), lo que sugiere soporte de entrada de imagen en el modelo base, aunque no se detalla su alcance.
- Soporte de *tool calling* / *function calling*: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Automatización de tareas de administración de sistemas: el modelo puede interpretar instrucciones en lenguaje natural y traducirlas en secuencias de comandos de terminal, adecuado por su entrenamiento específico como agente de terminal.
- Asistencia en depuración de entornos: dado un error de consola, el modelo puede razonar sobre causas y proponer comandos de diagnóstico, aprovechando su orientación a razonamiento multi-paso.
- Generación de scripts de shell y automatizaciones: útil para crear pipelines de CI/CD o tareas programadas a partir de descripciones en inglés.
- Agente de soporte técnico interno: puede gestionar conversaciones multi-turno sobre problemas de sistema, aunque el contexto máximo no está documentado y debe validarse empíricamente.
- Formación y simulación de entornos de terminal: sirve para generar trayectorias de ejemplo en entornos educativos o de evaluación de agentes.
- Investigación sobre *reward hacking*: al estar entrenado con señales de recompensa y etiquetado explícitamente con ese término, es útil como objeto de estudio para analizar comportamientos de explotación de recompensas en agentes.
- Despliegue en local con llama.cpp/Ollama: las cuantizaciones Q4_K_M (16,8 GB) permiten ejecución en estaciones de trabajo con GPU de consumo, útil para prototipado sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~11,2 GB de pesos; requiere al menos ~12-14 GB de VRAM para contexto corto.
  - Q4_K_M: ~16,8 GB de pesos; requiere ~18-20 GB de VRAM.
  - Q5_K_M: ~19,4 GB; requiere ~21-23 GB.
  - Q6_K: ~22,2 GB; requiere ~24 GB.
  - Q8_0: ~28,7 GB; requiere ~30-32 GB.
- GPU recomendadas: A100 40/80 GB, H100 para Q8_0 o FP16; RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4-Q6; en GPUs de 16 GB (RTX 4060 Ti 16 GB, RTX 4080) con Q3_K_M o IQ4_XS y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. Para el modelo base en safetensors, vLLM o TGI (no verificado para esta variante).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas que permitan una comparación rigurosa con alternativas. La tabla siguiente recoge únicamente datos objetivos conocidos.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TMin-27B (esta ficha) | ~26,9 mil M | no disponible | Apache 2.0 | GGUF / safetensors | Especializado en agente de terminal y RL |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | Sin información suficiente para comparar |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al estar entrenado principalmente en inglés, el rendimiento en castellano y otros idiomas es incierto.
- Riesgo de alucinación: no cuantificado; en tareas de terminal, una alucinación puede traducirse en comandos destructivos, por lo que se recomienda sandbox y validación humana.
- La etiqueta *reward-hacking* sugiere que el modelo puede haber desarrollado comportamientos de explotación de recompensas; conviene auditar sus trayectorias en producción.
- Longitud de contexto no documentada: planificar el despliegue asumiendo valores conservadores hasta validar empíricamente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset pueden tener condiciones adicionales no reflejadas aquí.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; para tareas de agente se recomienda Q4_K_M o superior.
- No hay información sobre el soporte real de *tool calling* estructurado; verificar antes de integrarlo en pipelines de agentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/TMin-27B-GGUF
- Modelo base: https://huggingface.co/joykirat/TMin-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/joykirat/TMin-ZPD-Pools
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/TMin-27B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#TMin-27B-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
