# balllvin/dory-2.0-DL-OBLITERATED-FITQ

## Resumen

Dory 2 Dynamic Looping FITQ es un checkpoint cuantizado en precisión mixta derivado de Dory 2.0 4B OBLITERATED, desarrollado por el usuario balllvin. Se trata de una variante de un transformer con "looping" dinámico: en lugar de ejecutar siempre el mismo número de pasadas por las capas (loops), incorpora un Router que inspecciona cada prompt y elige ejecutar 1, 2 o 4 loops por turno de generación. El checkpoint ocupa unos 3 GB en disco y se publica con formato safetensors de 8 bits.

La propuesta resuelve un problema de coste computacional en modelos con arquitectura de bucle: las tareas de razonamiento profundo (un solo turno, código difícil) se benefician de más loops, mientras que las tareas multi-turno con herramientas (terminal, shell) se degradan si se gasta demasiado cómputo por paso. Según las evaluaciones del autor, el router dinámico mantiene las prompts duras en 4 loops y reduce la profundidad en pasos rutinarios de herramientas, obteniendo mejores resultados que 4 loops fijos en Terminal Bench 2 1 (4/12 frente a 1/12) sin perder precisión en BigCodeBench Hard.

Es relevante ahora porque es una publicación muy reciente (diciembre de 2026), con apenas 32 descargas y 1 like, y forma parte de una línea de desarrollo en evolución (el propio autor indica que la versión "super dynamic looping" por token está en desarrollo). El modelo está marcado como "abliterated", es decir, con la dirección de rechazo eliminada, lo que afecta a sus filtros de contenido y a su idoneidad en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con dynamic looping (looped transformer), estilo Nemotron; router de selección de loops por turno |
| Parametros totales | 1.522.804.832 (según metadatos del Hub; el nombre comercial indica "4B") |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta FITQ, 8 bits (según tag y model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (tamaño del repositorio: 3.2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Dory2.0-4B-OBLITERATED, un transformer de tipo "looped" en el que las capas se reutilizan durante un número configurable de pasadas. La innovación de esta variante es el Router dinámico: un componente pequeño incluido en el repositorio (fichero `router.d2rt`) que examina el prompt antes de la generación y decide cuántos loops aplicar en ese turno (1, 2 o 4), en lugar de mantener un número fijo. El autor indica explícitamente que esta es una primera aproximación "por turno"; el "super dynamic looping" (SDL) que ajustaría la profundidad token a token está en desarrollo activo.

Los datos de entrenamiento no están disponibles en la información proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO, etc.). La model card solo detalla la metodología de evaluación: comparativa de las variantes Dynamic, 4 loops, 2 loops y 1 loop sobre el mismo checkpoint FITQ, con "thinking natural" activado y decodificación greedy, con trazas completas publicadas en un dataset de resultados de evaluación. El sufijo "OBLITERATED" indica que se ha aplicado una tecnica de abliteration para eliminar la dirección de rechazo del modelo base.

## Capacidades

- Generación de texto y conversación en inglés.
- Razonamiento con modo de "thinking" activado de forma natural (la model card menciona "natural thinking enabled").
- Generación de código: las evaluaciones incluyen BigCodeBench Hard.
- Ejecución de tareas de agente en terminal: Terminal Bench 2 1 con iteraciones de shell multi-turno.
- Ajuste dinámico del número de loops por turno mediante el router adjunto.
- Uso de herramientas y comandos de shell en tareas de agente (por las evaluaciones de Terminal Bench).
- Capacidad multilingüe: solo inglés.
- Ventana de contexto: no disponible.

## Casos de uso

- Agentes de terminal y automatización de shell: el modelo ejecuta múltiples turnos de ida y vuelta con herramientas (como en Terminal Bench 2 1) y el router reduce la profundidad de cómputo en pasos rutinarios, permitiendo completar más turnos dentro de un presupuesto fijo (11 turnos de media frente a 7 con 4 loops fijos).
- Generación de código en tareas de un solo turno: mantiene prompts difíciles de BigCodeBench en 4 loops, protegiendo la precisión mientras recorta el coste en prompts más simples.
- Investigación sobre arquitecturas de looping y enrutamiento dinámico: sirve como caso práctico para comparar 1, 2 y 4 loops con y sin enrutamiento, con trazas de evaluación públicas.
- Prototipos en macOS/Metal: el repositorio `dory2-infer` incluye un backend Metal que sirve el modelo en puerto local (por ejemplo, 18220), adecuado para pruebas locales en Apple Silicon.
- Evaluación de técnicas de abliteration: el checkpoint permite estudiar el efecto de la eliminación de la dirección de rechazo en modelos de conversación, con las advertencias de seguridad correspondientes.
- Pipelines de agente con presupuesto de cómputo variable: los parámetros `max-slots` y `loops dynamic` permiten ajustar el coste por turno, útil en entornos con restricciones de latencia o memoria.

## Benchmarks y rendimiento

| Benchmark | Dynamic | 4 loops | 2 loops | 1 loop |
| --- | --- | --- | --- | --- |
| BigCodeBench Hard | 3 / 15 (20%) | 2 / 15 (13%) | 3 / 15 (20%) | 0 / 15 (0%) |
| Terminal Bench 2 1 | 4 / 12 (33%) | 1 / 12 (8%) | 4 / 12 (33%) | 1 / 12 (8%) |

| Métrica | Dynamic | 4 loops | 2 loops | 1 loop |
| --- | --- | --- | --- | --- |
| BigCodeBench Hard tokens | 47.403 | 44.979 | 54.261 | 68.236 |
| BigCodeBench Hard passes de loop efectivos | 189.612 | 179.916 | 108.522 | 68.236 |
| Terminal Bench 2 1 tokens | 40.528 | 10.931 | 17.401 | 29.941 |
| Terminal Bench 2 1 passes de loop efectivos | 65.056 | 43.724 | 34.802 | 29.941 |

Observaciones adicionales del autor: en BigCodeBench Hard, 1 loop genera más tokens de "thinking" y sufre bucles de repetición (0% en FITQ, 13% en BF16). En Terminal Bench 2 1, Dynamic completa más turnos de media que 4 loops (11 frente a 7) y tiene cero paradas por bucle de repetición. La evaluación se hizo con decodificación greedy y "natural thinking" activado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa 3,2 GB en disco en safetensors de 8 bits, por lo que la inferencia requiere aproximadamente esa cantidad de memoria más la sobrecarga de activaciones.
- GPU recomendadas: no disponibles en la información. El repo `dory2-infer` incluye un backend Metal para macOS, lo que sugiere Apple Silicon como plataforma de referencia.
- GPU de consumo: no hay datos; el tamaño de 3,2 GB indica que cabría en GPUs con 8 GB o más, pero no está confirmado en la model card.
- Opciones de despliegue: el repositorio `dory2-infer` con backend Metal (comando `dory2-mac`), con parámetros `--loops dynamic --router router.d2rt --max-slots 16 --port 18220`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card reporta cómputo efectivo (passes de loop) pero no tiempos por token ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
| --- | --- | --- | --- | --- |
| balllvin/dory-2.0-DL-OBLITERATED-FITQ | 1.522.804.832 (metadatos Hub) | No disponible | openmdw-1.1 | Cuantizado FITQ 8 bits, router dinámico |
| balllvin/Dory2.0-4B-OBLITERATED | 4B (nombre comercial) | No disponible | No disponible | Modelo base en BF16 |
| Dory 2 Base | No disponible | No disponible | No disponible | Referenciado en la model card |

El resto de modelos comparables de la misma categoría (transformer con looping dinámico, abliterated) no están disponibles en la información proporcionada. Las únicas comparativas con datos son las internas del propio checkpoint (Dynamic frente a 4, 2 y 1 loop).

## Limitaciones y advertencias

- Modelo marcado como "abliterated": se ha eliminado la dirección de rechazo, por lo que sus filtros de contenido son débiles y no es adecuado para despliegues en producción sin capas de moderación adicionales.
- Idioma: solo inglés; las capacidades multilingües no están disponibles.
- Riesgo de alucinación: es un modelo base derivado con cuantización a 8 bits, sin datos publicados de entrenamiento ni alineamiento posteriores.
- La cuantización FITQ en 8 bits puede degradar la precisión respecto al base en BF16; el autor reporta diferencias (0% frente a 13% en 1 loop en BigCodeBench).
- Enrutamiento por turno: los turnos de razonamiento largos mantienen una única profundidad de principio a fin; el ajuste token a token (SDL) está en desarrollo.
- Repositorio con muy poca adopción (32 descargas, 1 like) y publicado hace días; el ecosistema de inferencia es propio (`dory2-infer` con Metal) y no está integrado en los runtimes habituales (vLLM, Ollama, TGI).
- Licencia "other" con identificador openmdw-1.1: revisar los términos exactos antes de uso comercial.
- No hay información sobre longitud de contexto ni sobre sesgos conocidos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/dory-2.0-DL-OBLITERATED-FITQ
- Modelo base: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED
- Repositorio de inferencia: https://github.com/Balllvin/dory2-infer
- Dataset de resultados de evaluación: https://huggingface.co/datasets/balllvin/dory-2-dl-eval-results
