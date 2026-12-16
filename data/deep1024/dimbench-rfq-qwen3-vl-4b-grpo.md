# deep1024/dimbench-rfq-qwen3-vl-4b-grpo

## Resumen
DimBench-RFQ Qwen3-VL-4B (GRPO) es un modelo vision-language de 4B parámetros derivado de Qwen/Qwen3-VL-4B-Instruct y ajustado mediante GRPO (Group Relative Policy Optimization) por el usuario deep1024. Su propósito es leer planos de fabricación mecánica (bloques fresados y ejes torneados) como lo haría un ingeniero de presupuestos: extrae en JSON el cajetín (title block), cotas impresas, llamadas de taladros y roscas, tabla de agujeros, envolvente de material o perfil torneado de un eje.

El modelo está pensado para alimentar hojas de cotización o sistemas ERP a partir de imágenes de planos incluidos en peticiones de oferta (RFQ). Cuando un campo del cajetín no aparece en el plano, responde `null` en lugar de inventarlo, lo que reduce el riesgo de datos falsos en el flujo de cotización. Se entrenó exclusivamente con 4.000 planos sintéticos generados con CadQuery y renderizados con eliminación de líneas ocultas, sin planos reales.

Su relevancia radica en que demuestra que un modelo de 4B ajustado con RL puede superar a un Qwen3-VL-8B sin entrenar en una tarea industrial concreta, con un coste de entrenamiento de 4 h 12 min en una sola NVIDIA L40S.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL) con adaptador LoRA fusionado en las proyecciones de atención del modelo de lenguaje |
| Parametros totales | 4B (según nombre del modelo y base Qwen/Qwen3-VL-4B-Instruct; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,9 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-VL-4B-Instruct, un vision-language transformer que procesa una imagen y un prompt de texto por turno. Sobre esa base se aplicó GRPO mediante TRL con LoRA de rango 16 y alpha 32 sobre las proyecciones de atención del modelo de lenguaje; el adaptador se fusionó en los pesos finales. El entrenamiento duró 400 pasos con 4 prompts × 8 generaciones por paso, 512 tokens nuevos por generación, tasa de aprendizaje 1e-5 y sin término KL (beta = 0), en una NVIDIA L40S durante 4 h 12 min.

La recompensa combina la puntuación de crédito parcial por campo (cada campo se evalúa por separado y los campos inventados penalizan) más 0,1 si la respuesta es parseable y tiene el formato correcto. Los datos son 4.000 planos sintéticos de bloques fresados y ejes torneados construidos como sólidos CAD con CadQuery y dibujados con eliminación de líneas ocultas; la clave de respuestas proviene de los parámetros de la pieza. Algunas celdas del cajetín se dejan vacías (respuesta `null`) con texto señuelo cerca. No se emplearon planos reales en el entrenamiento.

## Capacidades
- Extracción estructurada en JSON del cajetín: título, número de plano, revisión, material, acabado, tolerancia general, escala, masa, rugosidad y proyección (primera o tercera).
- Lectura de cotas impresas, llamadas de taladros y roscas, tabla de agujeros, envolvente de material y perfil torneado de ejes.
- Detección de campos ausentes en el plano y respuesta `null` en lugar de invención.
- Procesamiento de una imagen y una pregunta por turno; las respuestas se devuelven dentro de etiquetas `answer`.
- Capacidad multilingüe: únicamente inglés.
- No dispone de tool calling, modo thinking, visión general fuera del dominio de planos ni soporte de audio.

## Casos de uso
- Extracción de datos de cotización desde planos RFQ: el modelo devuelve en JSON número de pieza, material, acabado, tolerancias y llamadas de taladros, listo para volcar en una hoja de cálculo o ERP.
- Integración en flujos de presupuestación automatizados: encadenar la salida JSON con un sistema de cálculo de costes de mecanizado para estimar material y operaciones.
- Verificación de planos contra modelos 3D: como en el proyecto CADGlance, usar la extracción del modelo para comprobar cotas y agujeros frente al modelo CAD del cliente.
- Asistencia a ingenieros de presupuestos: rellenar previamente el cajetín y la tabla de agujeros de una hoja de cotización a partir de la imagen del plano.
- Clasificación y enrutado documental: detectar revisiones, escalas y proyecciones para dirigir cada plano al proceso o máquina adecuada.
- Control de calidad de documentación: señalar campos del cajetín que faltan (respuesta `null`) antes de enviar la oferta.
- Evaluación comparativa de modelos: servir como referencia en el benchmark `deep1024/dimbench-rfq` con la tarea `dimbench_rfq` de lmms-eval.

## Benchmarks y rendimiento
Puntuación media de crédito parcial (cada campo se puntúa por separado; los campos inventados penalizan).

| Evaluación | Este modelo | Qwen3-VL-4B sin entrenar | Qwen3-VL-8B sin entrenar |
|---|---|---|---|
| Planos RFQ sintéticos, `test` (500) | 90,0% | 79,6% | 82,0% |
| Planos RFQ sintéticos, `hard`: estilo de hoja y familia de pieza no vistos (500) | 72,3% | 64,7% | 71,8% |
| Planos reales de open-hardware (35 preguntas, 10 planos) | 87,7% | 81,7% | 80,9% |

- Frente al 8B sin entrenar en `test`: +8,1 puntos, p = 1e-05 (prueba de signos emparejada). En `hard` ambos están igualados (p = 0,62).
- Frente al 4B sin entrenar en planos reales: +6,0 puntos, p = 0,0081.
- En planos reales rellena 4 de 53 campos de cajetín vacíos en la hoja; el 4B sin entrenar rellena 12 con la misma pregunta y 33 cuando la pregunta no pide `null`.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 8,9 GB en safetensors; el autor indica que la demo puede ejecutarse en una GPU T4 gratuita de Colab.
- GPU recomendadas: NVIDIA L40S (usada en entrenamiento); el autor sugiere T4 para la demo.
- Cabe en GPU de consumo: no confirmado explícitamente en la información disponible; la mención a T4 indica viabilidad en GPUs de gama media con cuantización o carga reducida.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText` y `AutoProcessor`) y vLLM (`vllm serve deep1024/dimbench-rfq-qwen3-vl-4b-grpo`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en DimBench (test / hard / reales) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deep1024/dimbench-rfq-qwen3-vl-4b-grpo | 4B | No disponible | 90,0% / 72,3% / 87,7% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct (sin entrenar) | 4B | No disponible | 79,6% / 64,7% / 81,7% | Apache 2.0 (según base) | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (sin entrenar) | 8B | No disponible | 82,0% / 71,8% / 80,9% | Apache 2.0 (según base) | Hugging Face |

## Limitaciones y advertencias
- Cobertura estrecha: solo se entrenó con bloques fresados y ejes torneados en planos de una sola hoja. No ha visto secciones, vistas de detalle, marcos GD&T, chapa, ensamblajes ni PDF multipágina.
- Familias de pieza no vistas: en bridas torneadas (excluidas del entrenamiento) suele omitir el agujero central grande en la tabla de agujeros.
- Evaluación en planos reales limitada: solo 35 preguntas y 10 planos, y esas hojas se usaron para detectar el problema de campos vacíos que este ajuste corrige, por lo que no constituyen una prueba ciega. Hábitos reales como cotas por ordenadas y una llamada por agujero siguen causando errores.
- Uso excesivo de `null`: en 2 hojas reales respondió (texto cortado en la model card).
- Riesgo de alucinación mitigado pero no eliminado: el modelo puede rellenar campos del cajetín aunque la pregunta no pida `null` explícitamente (33 de 53 campos en el 4B sin entrenar).
- Idioma: solo inglés; no hay soporte multilingüe.
- Formato de interacción rígido: una imagen y una pregunta por turno, con el fraseo exacto de entrenamiento; desviarse del formato puede degradar la salida.
- Licencia Apache 2.0: permite uso comercial, pero no hay garantía del autor sobre precisión en producción.
- Datos de entrenamiento completamente sintéticos: el dominio real puede diferir en estilos de dibujo, fuentes y convenciones.

## Enlaces
- Hugging Face: https://huggingface.co/deep1024/dimbench-rfq-qwen3-vl-4b-grpo
- Dataset: https://huggingface.co/datasets/deep1024/dimbench-rfq
- Repositorio GitHub: https://github.com/Deepesh1024/DimBench-RL
- Notebook Colab: https://colab.research.google.com/github/Deepesh1024/DimBench-RL/blob/main/demo.ipynb
- Demo web: https://dimbench-rl.vercel.app
- CADGlance: https://cadglance.vercel.app
- Fuente CADGlance: https://github.com/Deepesh1024/cad-glance
- lmms-eval: https://github.com/EvolvingLMMs-Lab/lmms-eval
- Preguntas de entrenamiento: https://github.com/Deepesh1024/DimBench-RL/blob/main/dimbench_rfq/questions.py
