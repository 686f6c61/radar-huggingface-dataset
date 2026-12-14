# hencreve/goedel-prover-v3-halo-lean-rl

## Resumen

Goedel-Prover-V3 Halo Lean RL es un ajuste fino del modelo PrincetonPLI/Goedel-Prover-V3, orientado a la demostración automática de teoremas en Lean 4 y a la verificación de programas. Lo desarrolla el usuario hencreve y se ha entrenado con GRPO en línea (implementación de Halo) dentro de un entorno multi-turno: el modelo escribe un fichero Lean 4, lee los errores del compilador y reintenta. El resultado es un modelo que mejora la tasa de demostración de su base en un conjunto de 92 teoremas reservados.

El ajuste se realizó con LoRA de rango 32 y alpha 64 sobre el checkpoint del paso 40 (semilla 42), y los pesos publicados tienen el adaptador fusionado; el adaptador aislado está en el subdirectorio `adapter/`. El modelo trabaja solo con Lean 4 básico, sin Mathlib, lo que acota tanto el dominio como las dependencias necesarias en producción.

La relevancia actual radica en que el entrenamiento con recompensa verificable (el compilador como oráculo) y el bucle multi-turno de corrección de errores son un patrón cada vez más extendido para tareas de razonamiento formal. El modelo se publica para la competición White Circle Halo (pista ft-hf) bajo licencia Apache 2.0, con un tamaño de repositorio de 55,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; etiqueta `qwen3_5`), ajuste LoRA fusionado |
| Parametros totales | no disponible (recuento sin verificar; no inferible del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en entrenamiento, hasta 16.000 tokens por intento y 6.000 por turno) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (orientado a Lean 4 y texto técnico en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de PrincetonPLI/Goedel-Prover-V3 (commit a3c768ef80fa584bee63777bc68eecaf6c0858ca), un transformer con pipeline image-text-to-text según las etiquetas del repositorio, aunque el uso declarado es generación de texto. Sobre esa base se aplicó un ajuste LoRA de rango 32 y alpha 64, entrenado con GRPO en línea de Halo en un entorno multi-turno de hasta 8 turnos. En cada turno el modelo emite un fichero Lean 4 completo, el compilador devuelve los errores y el modelo reintenta, con un presupuesto de 6.000 tokens de salida por turno y 16.000 por intento.

Los datos de entrenamiento proceden del conjunto hencreve/halo-lean-core-tasks, restringido a Lean 4 básico sin Mathlib. Los teoremas de entrenamiento y los de evaluación provienen de la misma colección de programas, separados por fichero, y las puntuaciones del conjunto reservado guiaron la elección de la tasa de aprendizaje. El checkpoint publicado corresponde al paso 40 con semilla 42. La evaluación se realizó con vLLM 0.32.0 en bf16 sobre H200, con temperatura 1.0, top_p 0.95 y top_k 20.

## Capacidades

- Generación de demostraciones formales en Lean 4 básico (sin Mathlib), incluyendo la construcción completa del fichero de prueba.
- Corrección iterativa de errores de compilación: interpreta la salida del compilador y reescribe la prueba en turnos sucesivos.
- Razonamiento multi-paso orientado a objetivos de verificación, con hasta 8 turnos por intento en el entorno de entrenamiento.
- Generación de texto técnico y conversacional en el pipeline declarado (`text-generation`, `conversational`).
- Entrada image-text-to-text según las etiquetas del repositorio; no se documenta el uso práctico de esta capacidad.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte multilingüe; el dominio es Lean 4 y terminología técnica en inglés.

## Casos de uso

- Demostración automática de lemmas en proyectos Lean 4 básicos: el modelo recibe el enunciado y el contexto del fichero y genera una prueba completa que se valida con el compilador, sin depender de Mathlib.
- Asistente de corrección en el IDE: integrado en un bucle que captura los errores de `lean` y los reinyecta como turno de conversación, el modelo reescribe la prueba hasta que compila, aprovechando su entrenamiento multi-turno.
- Verificación de programas y especificaciones: al trabajar sobre Lean 4 puro, encaja en tareas de verificación de código donde las precondiciones y postcondiciones se expresan como teoremas.
- Generación de ejercicios y material docente de Lean 4: produce pruebas completas y compilables que sirven como soluciones de referencia para cursos de lógica y verificación formal.
- Evaluación comparativa de pipelines de RL con recompensa verificable: el checkpoint y el adaptador publicados permiten reproducir el bucle GRPO multi-turno y medir el efecto del ajuste frente a la base.
- Filtrado y aumento de datasets formales: dado un conjunto de teoremas, el modelo genera varios intentos por teorema y el compilador filtra los válidos, generando pares (enunciado, prueba) para entrenamiento posterior.
- Investigación en corrección de errores guiada por compilador: el modelo sirve como caso de estudio de cómo la realimentación del compilador mejora la tasa de éxito en intentos múltiples (de 48,2% a 59,4% por intento).

## Benchmarks y rendimiento

Resultados sobre 92 teoremas reservados, 3 intentos por teorema, hasta 8 turnos, 6.000 tokens de salida por turno y 16.000 por intento, temperatura 1.0, top_p 0.95, top_k 20, vLLM 0.32.0, bf16, H200:

| Metrica | Base (Goedel-Prover-V3) | Este modelo |
|---|---|---|
| Intentos demostrados (3 por teorema) | 48,2% (133/276) | 59,4% (164/276) |
| Teoremas demostrados al menos una vez (3 intentos) | 53 | 63 |
| Intentos demostrados con 4 por teorema | no disponible | 60,1% (221/368) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio (55,1 GB, que incluye pesos fusionados y adaptador).
- GPU utilizadas en la evaluación del autor: NVIDIA H200 en bf16 con vLLM 0.32.0.
- Encaje en GPU de consumo: no disponible, al no conocerse el número de parámetros ni las cuantizaciones publicadas.
- Opciones de despliegue: vLLM (versión validada 0.32.0) y transformers; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la carga de trabajo es intensiva en generación (hasta 16.000 tokens por intento y 8 turnos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Goedel-Prover-V3 Halo Lean RL) | no disponible | no disponible | 59,4% de intentos demostrados (3 por teorema, 92 teoremas) | Apache 2.0 | Hugging Face |
| PrincetonPLI/Goedel-Prover-V3 (base) | no disponible | no disponible | 48,2% de intentos demostrados en el mismo conjunto | no disponible en la información | Hugging Face |
| Otros demostradores Lean 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación cuantitativa disponible es frente a su modelo base en el conjunto reservado del autor; no hay datos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: solo Lean 4 básico, sin Mathlib; no puede resolver teoremas que requieran bibliotecas matemáticas externas.
- El conjunto de evaluación y el de entrenamiento proceden de la misma colección de programas separados por fichero, por lo que la mejora medida puede no generalizar a teoremas de otras fuentes.
- Los resultados se obtuvieron con una configuración concreta de muestreo y múltiples intentos; con un solo intento la tasa de éxito será sensiblemente menor.
- Riesgo de alucinación en la salida: pruebas sintácticamente plausibles que no compilan; el compilador debe actuar siempre como filtro final.
- Sesgos conocidos: no documentados.
- Idiomas: no se declaran idiomas soportados; el uso fuera de Lean 4 y texto técnico en inglés no está validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento (hencreve/halo-lean-core-tasks) antes de desplegar en producción.
- Recuento de parámetros sin verificar: no debe inferirse el tamaño ni la VRAM a partir del tamaño del repositorio.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hencreve/goedel-prover-v3-halo-lean-rl
- Modelo base: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
- Dataset de entrenamiento: https://huggingface.co/datasets/hencreve/halo-lean-core-tasks
- Competición White Circle Halo: no disponible
- Paper o blog del ajuste: no disponible
- Repositorio de código: no disponible
