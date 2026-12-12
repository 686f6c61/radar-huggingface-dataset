# mradermacher/BUSTA-BB-Qwen3-1.7B-i1-GGUF

## Resumen

BUSTA-BB-Qwen3-1.7B-i1-GGUF es la version cuantizada con imatrix del modelo BUSTA-BB-Qwen3-1.7B, desarrollado originalmente por The MITRE Corporation y distribuido en formato GGUF por el usuario mradermacher. Se trata de un modelo de lenguaje especializado en razonamiento sobre programas a nivel de bloque basico (basic block) para arquitectura x86-64, orientado a tareas de ingenieria inversa y analisis binario. El modelo parte de Qwen3-1.7B como base y se ha afinado con GRPO sobre el dataset BUSTA-BB-Execution.

La relevancia de este modelo radica en su especializacion vertical: en lugar de competir en capacidades generales, se centra en inferir el comportamiento de fragmentos de codigo maquina x86-64 y en asistir en tareas de desensamblado y analisis de malware. Con 1.720.574.976 parametros, es lo bastante pequeno para ejecutarse en hardware de consumo, lo que facilita su integracion en herramientas locales de analisis forense y reversing.

Esta ficha describe la variante cuantizada i1 (imatrix) publicada por mradermacher, que incluye un conjunto amplio de cuantizaciones desde IQ1_S hasta Q6_K, con licencia Apache 2.0 y soporte exclusivo del idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B), ajustada con GRPO |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, ademas del fichero imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base the-mitre-corporation/BUSTA-BB-Qwen3-1.7B es un transformer decoder-only derivado de Qwen3-1.7B, con 1.720.574.976 parametros. Sobre esta base se aplico un ajuste fino con GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo, utilizando el dataset the-mitre-corporation/BUSTA-BB-Execution. Este dataset esta orientado a la ejecucion y razonamiento de bloques basicos en binarios x86-64, lo que explica la especializacion del modelo en analisis binario e ingenieria inversa.

La variante aqui descrita es una cuantizacion i1 (imatrix) generada por mradermacher, que emplea un fichero imatrix para ponderar la cuantizacion y mejorar la calidad respecto a cuantizaciones estaticas equivalentes en tamano. El repositorio incluye tanto el fichero imatrix (0,1 GB) como las distintas cuantizaciones, desde IQ1_S (0,6 GB) hasta Q6_K (1,5 GB). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del ajuste con GRPO.

## Capacidades

- Razonamiento sobre programas: inferencia del comportamiento de bloques basicos en codigo maquina x86-64.
- Analisis binario: asistencia en tareas de desensamblado, identificacion de patrones y comprension de flujo de ejecucion.
- Ingenieria inversa: apoyo a la reconstruccion de logica de programas a partir de fragmentos binarios.
- Generacion de texto conversacional en ingles, heredada de la base Qwen3-1.7B.
- Ajuste por refuerzo con GRPO orientado a tareas de ejecucion y razonamiento de programas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de malware en local: el modelo puede examinar fragmentos de bloques basicos x86-64 extraidos de muestras sospechosas y describir su comportamiento probable, sin enviar binarios a servicios externos gracias a su ejecucion local en formato GGUF.
- Asistencia en sesiones de ingenieria inversa: integrado en un entorno de desensamblado, ayuda a interpretar la logica de funciones ofuscadas o sin simbolos, resumiendo la semantica de cada bloque basico.
- Formacion en reversing: sirve como herramienta didactica para explicar como se comporta el codigo maquina a nivel de bloque, con un modelo pequeno que cabe en portatiles.
- Triaje automatizado de binarios: en pipelines de analisis de muestras, clasifica y prioriza fragmentos de codigo segun su comportamiento inferido antes de la revision manual.
- Analisis forense de incidentes: permite examinar rapidamente artefactos binarios recogidos en una investigacion, generando descripciones en ingles que el analista puede validar.
- Prototipado de herramientas de seguridad: al ser Apache 2.0 y ejecutable en hardware de consumo, sirve para construir y validar prototipos de asistentes de analisis binario antes de escalar a modelos mayores.
- Investigacion en razonamiento sobre programas: util como referencia para estudiar el efecto del ajuste con GRPO en tareas de ejecucion y razonamiento de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1,5 GB segun la cuantizacion elegida (desde i1-IQ1_S hasta i1-Q6_K), mas el overhead de contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son mas que suficientes. Tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers, vLLM o TGI si se usa el formato safetensors original.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| BUSTA-BB-Qwen3-1.7B (este) | 1,72 B | no disponible | Razonamiento sobre basic blocks x86-64, ingenieria inversa | Apache 2.0 | GGUF, safetensors |
| Qwen3-1.7B (base) | 1,72 B | no disponible | Proposito general, conversacional | Apache 2.0 | safetensors, GGUF |
| BUSTA-BB-Qwen3-1.7B-GGUF (cuantizacion estatica) | 1,72 B | no disponible | Igual que este modelo, cuantizacion estatica | Apache 2.0 | GGUF |

La comparativa con otros modelos especializados en analisis binario no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles, lo que limita su uso en entornos en castellano sin traduccion intermedia.
- Es un modelo de 1,7 B de parametros: su capacidad de razonamiento general es limitada en comparacion con modelos mayores, y su especializacion puede degradar el rendimiento en tareas ajenas al analisis binario.
- Riesgo de alucinacion: al describir el comportamiento de codigo maquina, puede generar explicaciones plausibles pero incorrectas; toda salida debe validarse con herramientas de analisis reales.
- Las cuantizaciones de muy baja calidad (IQ1_S, IQ1_M, Q2_K_S) degradan notablemente la fidelidad de las respuestas; se recomienda Q4_K_M o superior para uso en produccion.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo se distribuye sin garantias y el autor de la cuantizacion no ofrece soporte.
- No se dispone de informacion sobre sesgos especificos, longitud de contexto ni evaluaciones de robustez; conviene realizar pruebas propias antes de desplegarlo en produccion.
- El uso en tareas de seguridad debe respetar la legislacion aplicable sobre analisis de software y no debe emplearse para actividades maliciosas.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/BUSTA-BB-Qwen3-1.7B-i1-GGUF
- Modelo base: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/the-mitre-corporation/BUSTA-BB-Execution
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/BUSTA-BB-Qwen3-1.7B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#BUSTA-BB-Qwen3-1.7B-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del autor de las cuantizaciones: https://github.com/mradermacher
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
