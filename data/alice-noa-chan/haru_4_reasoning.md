# alice-noa-chan/haru_4_reasoning

## Resumen

Haru v4 Reasoning es un conjunto de tres modulos opcionales muy pequenos (241.985, 959.105 y 241.985 parametros extra, respectivamente) que se acoplan a los modelos base Haru v4, Haru v4 Large y Haru v4 Student, todos ellos decodificadores de historias en coreano. Lo desarrolla el usuario alice-noa-chan y se publica bajo licencia MIT. No es un modelo autonomo: requiere el modelo base correspondiente para funcionar.

El mecanismo consiste en pasar el estado oculto por un bloque del decodificador reutilizado y un pequeno revisor causal, con una compuerta aprendida que controla la actualizacion. El numero de pasadas extra es configurable via el nivel de esfuerzo (`none`, `low`, `medium`, `high`, `xhigh`, equivalentes a 0, 1, 2, 4 u 8 pasadas). No genera una transcripcion visible de razonamiento: el proceso es interno.

Su relevancia es limitada y experimental: el propio autor documenta que, en una muestra fija de 64 pasajes y 48 pares de preguntas, aumentar las pasadas cambio algunas salidas pero no incremento el numero de pares correctos. Large acerto ambos formatos en 2 de 48 pares en todos los ajustes; los dos modelos pequenos obtuvieron 0 de 48. Es un experimento de refinamiento de estado oculto, no una solucion de razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulos de refinamiento de estado oculto sobre decodificador causal (reutiliza un bloque del decodificador + revisor causal + compuerta aprendida) |
| Parametros totales | No disponible para el modelo base; el modulo anade 241.985 (haru_4, haru_4_student) o 959.105 (haru_4_large) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT |
| Formato de pesos | Safetensors (el CLI descarga Safetensors y tokenizer y verifica checksums) |

## Arquitectura y entrenamiento

Se trata de un modulo de refinamiento del estado oculto ligado a un decodificador de historias en coreano. Cada pasada reutiliza un bloque del decodificador junto con un pequeno revisor causal, y una compuerta aprendida decide cuanto se actualiza el estado. Los niveles de esfuerzo determinan el numero de pasadas extra: 0 para `none`, 1 para `low`, 2 para `medium`, 4 para `high` y 8 para `xhigh`. No se genera transcripcion visible de razonamiento.

Cada revisor se entreno durante 120 actualizaciones sobre 480 ventanas de entrenamiento reproducidas, con los pesos del modelo base congelados. Los tres usaron una particion filtrada derivada del dataset psymon/Tiny-Ko-Stories. No se distribuyen ejemplos de entrenamiento en el repositorio. No hay informacion sobre volumen total de tokens, composicion del dataset ni sobre RLHF o DPO.

## Capacidades

- Refinamiento interno del estado oculto de un decodificador de historias en coreano, con numero de pasadas configurable (0, 1, 2, 4 u 8).
- Generacion de historias y pasajes narrativos en coreano (heredada del modelo base, no del modulo).
- No genera transcripcion visible de razonamiento: las etiquetas think no aparecen en la salida.
- No hay soporte documentado de tool calling ni de function calling.
- No hay soporte documentado de agentes ni de razonamiento multi-paso.
- No hay capacidades de vision ni audio documentadas.
- Multilingue limitado al coreano (`language: ko`).

## Casos de uso

- Generacion de cuentos cortos en coreano con control de esfuerzo: el modulo permite elegir entre 0 y 8 pasadas extra segun el coste computacional asumible, util para experimentar con el equilibrio entre coste y calidad en narraciones breves.
- Investigacion sobre refinamiento iterativo de estado oculto: dado que el modulo reutiliza un bloque del decodificador con pesos congelados, sirve como banco de pruebas controlado para estudiar el efecto de pasadas adicionales en un decodificador pequeno.
- Prototipado de modelos estudiantes: la variante `haru_4_student` (241.985 parametros extra) esta pensada para acoplarse a un modelo base destilado y sirve de ejemplo de como anadir un revisor a un student pequeno.
- Evaluacion comparativa sobre Tiny-Ko-Stories: la particion filtrada del dataset permite reproducir la medicion del autor con 64 pasajes y 48 pares de preguntas.
- Experimentos academicos de bajo coste: al anadir menos de un millon de parametros y requerir Python 3.11 o superior sin checkpoints pickle, es viable ejecutar pruebas en entornos modestos con el modelo base correspondiente.
- Analisis de sensibilidad al nivel de esfuerzo: el barrido `none`/`low`/`medium`/`high`/`xhigh` permite estudiar si las pasadas adicionales alteran la salida y en que casos empeoran la coherencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica medicion reportada por el autor es la siguiente:

| Metrica | Valor |
|---|---|
| Muestra de evaluacion | 64 pasajes de historia y 48 pares de preguntas |
| Resultado Haru v4 Large (3 epocas) | 2 de 48 pares correctos en ambas versiones, en todos los ajustes |
| Resultado Haru v4 y Haru v4 Student | 0 de 48 pares correctos |
| Efecto de mas pasadas | Cambian algunas salidas; no aumenta el numero de pares correctos |

## Requisitos de hardware

- VRAM estimada: no disponible. Depende integramente del modelo base (Haru v4, Large o Student) y de su cuantizacion, datos no publicados en esta ficha.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Despliegue: el autor proporciona un CLI de inferencia (`python -m haru.hub_inference`) desde el repositorio GitHub con rama v4.0.0, Python 3.11 o superior, que descarga Safetensors y tokenizer y verifica checksums. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se conoce que cada nivel de esfuerzo anade 0, 1, 2, 4 u 8 pasadas adicionales sobre el estado oculto.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (decodificadores de historias en coreano con modulos de refinamiento). La unica comparacion interna es entre las tres variantes de Haru v4 Reasoning:

| Variante | Modelo base emparejado | Parametros extra |
|---|---|---|
| haru_4 | Haru v4 | 241.985 |
| haru_4_large | Haru v4 Large | 959.105 |
| haru_4_student | Haru v4 Student | 241.985 |

## Limitaciones y advertencias

- Rendimiento muy bajo en la evaluacion propia: 0 de 48 pares correctos en los dos modelos pequenos y 2 de 48 en Large, en todos los niveles de esfuerzo.
- Mas pasadas de refinamiento no mejoran la tasa de acierto segun el autor; conviene empezar con el revisor desactivado (`none`).
- El modelo puede contradecir el prompt y generar contenido inapropiado; el autor recomienda revisar las historias antes de compartirlas con menores.
- No produce transcripcion de razonamiento visible, por lo que no sirve para tareas que requieran trazabilidad del proceso.
- Requiere obligatoriamente el modelo base correspondiente; no es autonomo.
- Idioma limitado al coreano; no hay datos de calidad en otros idiomas.
- Sin datos publicados de longitud de contexto, cuantizaciones soportadas, sesgos conocidos ni riesgo de alucinacion medido.
- Licencia MIT para pesos y codigo, con el dataset fuente bajo CC BY 4.0; no es una restriccion comercial, pero si exige atribucion al dataset si se redistribuye.
- Tamano del repositorio de 0.0 GB y 0 descargas: proyecto experimental sin validacion de la comunidad.

## Enlaces

- Pagina en Hugging Face: https://huggingface.co/alice-noa-chan/haru_4_reasoning
- Modelo base Haru v4: https://huggingface.co/alice-noa-chan/haru_4
- Variante Large: https://huggingface.co/alice-noa-chan/haru_4_large
- Variante Student: https://huggingface.co/alice-noa-chan/haru_4_student
- Coleccion Haru: https://huggingface.co/collections/alice-noa-chan/haru-6abb683d0a8b9677162d7704
- Repositorio GitHub: https://github.com/alice-noa-chan/haru
- Documento de comparacion: https://github.com/alice-noa-chan/haru/blob/main/docs/prompt_comparison.md
- Dataset Tiny-Ko-Stories: https://huggingface.co/datasets/psymon/Tiny-Ko-Stories
- Licencia MIT: https://huggingface.co/alice-noa-chan/haru_4_reasoning/blob/main/LICENSE
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
