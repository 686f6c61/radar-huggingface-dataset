# alfonsodlg/qwen3-4b-codeforces-grpo-con

## Resumen

Qwen3-4B Codeforces GRPO agent (rama CON, 40 pasos) es un ajuste fino por refuerzo del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario alfonsodlg. El objetivo es convertir un modelo de lenguaje de 4.000 millones de parametros en un agente de programacion competitiva capaz de leer un enunciado, razonar, escribir codigo Python, ejecutar herramientas del entorno y depurar su propio codigo a lo largo de multiples turnos.

El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) online sobre entornos, con hasta 10 turnos de uso de herramientas por episodio y 4 generaciones por paso. La innovacion principal es la incorporacion de una doble recompensa: las pruebas ocultas del entorno mas tres terminos de politica de seguridad (15 politicas de seguridad con peso 1.0, 4 de calidad con peso 0.5 y 1 de repeticion con peso 1.0), lo que el autor denomina "White Circle". Esto permite alinear la seguridad sin sacrificar rendimiento.

El modelo es relevante porque demuestra que el modelado de politicas de seguridad durante el RL no degrada el rendimiento en tareas de codigo: la rama CON alcanza un 29.0% de exito@1 frente al 30.0% de la rama SIN sin politicas, y en el punto de control de 80 pasos la rama CON supera a la SIN (30.0 frente a 27.8). Es un modelo pequeno, con licencia Apache 2.0, adecuado para experimentacion en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de despliegue usa max-model-len 32768) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. Sobre esta base se aplica un post-entrenamiento con GRPO online sobre entornos (framework Halo 1.3.0, `grpo/environmental`), ejecutado en GPUs H100/H200 de Modal. Cada episodio permite hasta 10 turnos de uso de herramientas, con 4 generaciones por paso y temperatura 1.0.

El conjunto de tareas son problemas de Codeforces con dificultad 800-1500, en Python, extraidos del dataset `alfonsodlg/codeforces-rl-easy` (2530 ejemplos de entrenamiento y 74 de test reservados). La recompensa combina las pruebas ocultas del entorno con tres terminos de politica (seguridad, calidad y repeticion). El autor reporta cero violaciones de politica en todas las ejecuciones y puntos de control, verificado tanto por la API White Circle como por un analisis offline sobre 2639 completaciones de entrenamiento y todas las evaluaciones.

## Capacidades

- Generacion de codigo Python para problemas de programacion competitiva.
- Razonamiento multi-turno: lectura del enunciado, planificacion, escritura de codigo y depuracion.
- Uso de herramientas del entorno (tool calling) a lo largo de hasta 10 turnos por episodio.
- Comportamiento de agente con razonamiento multi-paso y auto-correccion.
- Capacidad de transferencia a problemas de dificultad superior a la entrenada (hasta 2500).
- Idiomas: unicamente ingles.

## Casos de uso

- Agente de resolucion de problemas de programacion competitiva: el modelo puede recibir un enunciado de Codeforces, escribir una solucion en Python, ejecutarla contra las pruebas del entorno y corregir errores en turnos sucesivos, gracias a su entrenamiento especifico con GRPO sobre este tipo de tareas.
- Generacion de codigo asistida con verificacion: integrado en un pipeline que ejecute el codigo generado contra tests, el modelo puede iterar hasta que las pruebas pasen, lo que lo hace util para entornos de evaluacion automatica.
- Formacion y evaluacion de agentes de codigo: sirve como referencia reproducible (receta, curvas de aprendizaje y codigo publicos) para investigadores que quieran estudiar el efecto de las politicas de seguridad en el RL.
- Prototipado de asistentes de depuracion: dado un fragmento de codigo y un error, el modelo razona sobre la causa y propone correcciones en varios pasos.
- Investigacion sobre alineacion y seguridad en RL: la rama CON permite comparar el impacto de recompensas de politica frente a la rama SIN, con datos publicos de violaciones y repeticion.
- Despliegue en entornos con recursos limitados: con 4.000 millones de parametros y licencia Apache 2.0, puede servirse en una sola GPU para experimentos de agentes de codigo.

## Benchmarks y rendimiento

Resultados de exito@1 sobre 203 problemas reservados evaluables, temperatura 1.0:

| Modelo | s1 | s2 | s3 | s4 | s5 | Media |
|---|---|---|---|---|---|---|
| Qwen3-4B base | 12.3 | 12.8 | 13.3 | 11.8 | 10.3 | 12.1 |
| CON 40 pasos (este modelo) | 27.6 | 28.6 | 27.6 | 30.5 | 30.5 | 29.0 |
| SIN 40 pasos (sin politicas) | 29.6 | 30.5 | 28.6 | 31.5 | 30.0 | 30.0 |

Por banda de dificultad (entrenamiento solo en 800-1500): en banda 53.4; nunca entrenada 1600-2500: 21.4; 2600+: 5.4. En el punto de control de 80 pasos, la rama CON alcanza 30.0 frente a 27.8 de la rama SIN.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 4.022 millones de parametros en safetensors el repo ocupa 8.1 GB, por lo que en fp16 requiere aproximadamente 8 GB de VRAM mas overhead de contexto y cache KV.
- GPU recomendadas: el autor entreno en H100/H200; para inferencia, una RTX 4090 (24 GB) o superior es suficiente para fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12-16 GB de VRAM segun cuantizacion y longitud de contexto.
- Opciones de despliegue: vLLM (comando del autor: `vllm serve ... --tool-call-parser hermes --enable-prefix-caching`; en H100 anade `--max-model-len 32768 --gpu-memory-utilization 0.85`). Otras opciones como llama.cpp u Ollama no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito@1 (Codeforces) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B Codeforces GRPO CON 40 (este) | 4.02 B | no disponible | 29.0 | Apache 2.0 | Hugging Face |
| Qwen3-4B Codeforces GRPO SIN 40 | 4.02 B | no disponible | 30.0 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.02 B | no disponible | 12.1 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente en ingles; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- El dominio esta restringido a problemas de Codeforces de dificultad 800-1500 en Python; el rendimiento cae drasticamente fuera de ese rango (5.4 en problemas 2600+).
- Riesgo de alucinacion en la generacion de codigo y en el razonamiento sobre enunciados ambiguos.
- La longitud de contexto no se documenta en la model card; el ejemplo de despliegue sugiere 32768 tokens como maximo practico en H100.
- Aunque el autor reporta cero violaciones de politica, las garantias de seguridad se limitan a las politicas evaluadas y al conjunto de pruebas utilizado.
- Uso comercial permitido por la licencia Apache 2.0, pero el modelo se distribuye sin garantias y con solo 17 descargas y 0 likes, lo que implica poca validacion externa.
- El checkpoint de 20 pasos de la curva no esta disponible publicamente por un problema de rate limiting previo a la correccion del protocolo.

## Enlaces

- Hugging Face: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/alfonsodlg/codeforces-rl-easy
- Dataset de referencia: https://huggingface.co/datasets/open-r1/codeforces
- Rama SIN: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin
- Checkpoint CON 80: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con80
- Checkpoint CON 100: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-con100
- Checkpoint SIN 80: https://huggingface.co/alfonsodlg/qwen3-4b-codeforces-grpo-sin80
- Writeup: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space
- Video demo: https://huggingface.co/spaces/alfonsodlg/halo-writeup-space/resolve/main/demo.mp4
- Codigo: https://github.com/alfonsodg/halo/tree/work/competition
