# ambitionmagician/drbrentallenjensen-verified-math

## Resumen
Verified Math es un modelo especializado en aritmética y problemas de matemáticas de la vida cotidiana, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) y publicado en el repositorio `ambitionmagician/drbrentallenjensen-verified-math`. Se trata de un fine-tuning con LoRA sobre SmolLM2-360M-Instruct de Hugging Face, con el adaptador fusionado y cuantizado en GGUF Q4_K_M. Su propuesta es disciplinaria: resolver el problema paso a paso, autoconsultar los números contra los datos originales y cerrar con una línea `Final answer:`.

Con 361.821.120 parámetros y un archivo de 271 MB (270.590.400 bytes), el modelo está pensado para ejecutarse completamente offline en hardware modesto, ya sea mediante Ollama o cualquier runner compatible con llama.cpp. Su relevancia radica en que documenta un entrenamiento y una evaluación concreto (con una "sealed exam receipt" de 100 ítems) y en que su formato de razonamiento explícito permite auditar cada línea, algo poco frecuente en el ecosistema de modelos iniciáticos.

No obstante, el propio autor advierte de que el modelo fue ajustado sobre una distribución sintética de matemáticas verificadas por destilación, por lo que la mejora demostrada (delta de +0,6665 en token-set F1) aplica a esa distribución y no a dominio matemático general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencia de 256) |
| Tipos de cuantizacion | GGUF Q4_K_M (única versión publicada) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`drbrentallenjensen-verified-math-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento
El modelo parte de `HuggingFaceTB/SmolLM2-360M-Instruct` (snapshot `a10cc151`), un transformer decoder-only de 360M parámetros al que se le ha aplicado un adaptador LoRA con rango 16 y alpha 32, aplicado a todos los módulos lineales. El entrenamiento se realizó en CPU en precisión fp32, con 300 pasos, batch efectivo de 8, longitud de secuencia 256, learning rate 2e-4 con scheduler coseno, y finalizó el 28 de diciembre de 2026. El conjunto de entrenamiento consta de 2.200 filas y 100 filas de validación, extraídas de un split de 2.400 filas de destilación matemática verificada (seed 42).

El adaptador se fusionó y se cuantizó en GGUF Q4_K_M. El formato de prompt empleado tanto en entrenamiento como en la plantilla de Ollama es `### Instruction:` / `### Response:`. No se han publicado detalles sobre el resto del corpus de pre-entrenamiento ni sobre procesos de RLHF o DPO; el ajuste es puramente supervisado sobre pares de datos sintéticos.

## Capacidades
- Resolución paso a paso de problemas aritméticos de múltiples pasos y problemas verbales (word problems) de la vida cotidiana: dinero, medidas, tasas, razones, área y perímetro.
- Desglose explícito de cada paso con los números originales arrastrados en el razonamiento.
- Autoconsulta (self-check) del resultado antes de responder: sumar de nuevo el cambio, remultiplicar la tasa, comprobar unidades.
- Cierre sistemático con una línea `Final answer:` extraíble de forma programática.
- Especialización estricta en un único tema: matemáticas verificadas paso a paso. No está diseñado para otras tareas.
- Capacidades conversacionales heredadas del modelo base (pipeline `conversational`).
- No se ha documentado soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.
- No se ha documentado capacidad multilingüe: el modelo es exclusivamente en inglés.

## Casos de uso
- **Asistente educativo de matemáticas básicas**: el modelo muestra cada paso y añade una autoconsulta, lo que lo hace idóneo como compañero de estudio para primaria y secundaria, donde el proceso es tan importante como el resultado y el estudiante puede auditar el razonamiento.
- **Calculadora de primera pasada en herramientas de atención al cliente**: para consultas de carrito, cambio, impuestos o descuentos sencillos, la salida estructurada en `Final answer:` permite extraer la respuesta con un parser, aunque la propia licencia del modelo advierte de verificar cálculos críticos.
- **Aplicaciones offline sin conexión**: al pesar 271 MB en Q4_K_M, cabe en un móvil o en un mini-PC y puede integrarse en aplicaciones de escritorio o kioskos sin necesidad de nube ni de cuenta, algo relevante para escuelas o zonas con conectividad limitada.
- **Generación de explicaciones para plataformas de e-learning**: el formato paso a paso y el cierre concreto lo hacen apto para generar contenido demostrativo de problemas tipo (tasas, regla de tres, conversión de unidades) que luego un docente revisa.
- **Prototipado rápido de pipelines de evaluación matemática**: lo compacto del modelo (0,3 GB de repo) permite incluirlo en tests automatizados para comparar prompts, plantillas o procesos de cuantización sin incurrir en coste de GPU.
- **Banco de pruebas de formatos de razonamiento auditable**: el formato `### Instruction:` / `### Response:` con `Final answer:` es un patrón reutilizable para experimentar con cadenas de razonamiento a pequeña escala y estudiar cómo se degradan al cuantizar.
- **Análisis de problemas de medidas en contextos de bricolaje y oficios**: cálculos de superficie, perímetro, cantidad de materiales o presupuestos sencillos que se benefician del desglose numérico visible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

El autor sí publica una evaluación propia, denominada "sealed exam receipt", con 100 ítems congelados mediante sha256 (`c8dd8a4cd936a17c7348f7537f51c2bee532bc51817b5e5a3f375a237a743c7f`):

| Metrica | Base (SmolLM2-360M-Instruct) | Fine-tuned |
|---|---|---|
| Token-set F1 medio | 0,3006 | 0,9671 |
| Final-answer exact match | 0,15 | 0,77 |
| Delta token-set F1 | — | +0,6665 |

Método: prompts exactos del formato de entrenamiento, decodificación greedy, máximo 320 tokens nuevos, respuestas correctas mantenidas en máquina separada. La comparación base vs. ajustado muestra que el LoRA mejora sustancialmente la reproducción del formato de razonamiento y la tasa de acierto en respuesta final, pero el propio autor subraya que la distribución es sintética y que el delta demuestra aprendizaje sobre esa distribución, no dominio matemático general.

## Requisitos de hardware
- **VRAM estimada para inferencia**: inferior a 1 GB en Q4_K_M (271 MB de pesos más buffers de contexto y activaciones); con la ventana de 256 en la que fue entrenado, la ocupación total ronda pocos cientos de MB adicionales.
- **GPU recomendadas**: no requiere GPU específica. Cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) lo ejecuta con margen amplio; incluso iGPU y CPU sirven.
- **¿Cabe en GPU de consumo?**: sí, con cualquier GPU consumer moderna; también cálculos en CPU son viables (el ajuste se entrenó en CPU).
- **Opciones de despliegue**: Ollama (`ollama run ambitionmagician/drbrentallenjensen-verified-math`), llama.cpp, llama-cpp-python y cualquier runner compatible con GGUF. El modelo es `endpoints_compatible`.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Verified Math (este modelo) | 361.821.120 | no disponible (entrenamiento con 256) | 0,9671 token-set F1 y 0,77 exact match en examen sellado de 100 ítems | Apache-2.0 | GGUF Q4_K_M en HF y Ollama |
| SmolLM2-360M-Instruct (base) | 360M | no disponible | 0,3006 token-set F1 y 0,15 exact match en el mismo examen | Apache-2.0 | HF, llama.cpp, múltiples runners |
| SmolLM2-1.7B-Instruct | 1,7B | no disponible | no disponible | Apache-2.0 | HF, llama.cpp, Ollama |
| Qwen2.5-Math-7B-Instruct | 7B | no disponible | especializado en matemáticas; sin resultados re-publicados aquí | Apache-2.0 (según modelo estándar) | HF |

La comparativa realista para este modelo es frente a su base SmolLM2-360M-Instruct: mismo tamaño, misma arquitectura y licencia, pero el fine-tune multiplica por más de tres el token-set F1 en el examen sellado. Frente a especialistas matemáticos de 7B, Verified Math se queda en el segmento de 360M: la propuesta no es superar a modelos mayores, sino ofrecer un especialista auditable de bolsillo ejecutable en CPU.

## Limitaciones y advertencias
- **Distribución sintética**: el fine-tuning se realizó sobre una destilación sintética de problemas matemáticos verificados; las mejoras no garantizan comprensión matemática general.
- **Alucinación y fluidez engañosa**: el propio autor advierte de que, siendo un modelo de 360M, "puede ser fluido y estar equivocado". El formato paso a paso facilita detectar errores, no los elimina.
- **Sesgos**: no disponibles datos sobre sesgos del modelo base ni del ajuste.
- **Idioma**: exclusivamente inglés. Los prompts en castellano pueden degradar el formato esperado.
- **Contexto**: no se ha publicado longitud de contexto soportada; el entrenamiento usó 256 tokens de secuencia, por lo que ventanas más largas no están garantizadas.
- **Ámbito restringido**: es un especialista deliberadamente estrecho ("verificar matemáticas, nada más"). No apto para tareas generales de texto, código o conversación abierta.
- **Uso en producción**: el autor lo describe como "compañero de estudio y calculadora de primera pasada", no como autoridad ni asesoramiento profesional. Aplicaciones con dinero, ingeniería, medicina o seguridad deben verificar con cálculo independiente.
- **Licencia**: Apache-2.0 permite uso comercial, pero el autor recomienda explícitamente no presentar las salidas como asesoramiento profesional.
- **Métricas**: las cifras publicadas (token-set F1, exact match) provienen de un examen propio de 100 ítems con protocolo especificado; no sustituyen a benchmarks públicos estandarizados.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-verified-math
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-verified-math
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Página del autor y kits pro: https://drbrentallenjensen.gumroad.com
