# decision-tune/realstop

## Resumen

RealStop es un modelo de clasificación de texto de tipo encoder (ModernBERT) afinado para una tarea muy concreta: decidir, en formato sí/no, si un agente de código debería haber seguido trabajando en lugar de devolver el control al usuario. Lo desarrolla decision-tune y se publica como parte de RealStop, un hook de parada (Stop hook) de código abierto para Claude Code. No es un chatbot ni un modelo generativo: emite una única puntuación de probabilidad por cada intento de finalización de turno.

El modelo parte de la base decision-tune/decisiontune-1.0 (Apache-2.0) y añade un LoRA sobre las capas de atención más una cabeza de una unidad (10,5 MB en total), con un export fusionado de aproximadamente 1,5 GB. Con 394.781.696 parámetros, su función es servir como juez local por defecto dentro de RealStop: si el hook recibe una puntuación alta de que el agente debería haber continuado, lo devuelve al trabajo; si no, permite la parada. En su configuración local no envía el prompt ni la respuesta a ningún servicio externo.

Su relevancia actual radica en que aborda un problema práctico de los agentes de codificación autónomos: los "hand-backs", turnos que terminan devolviendo al usuario trabajo que el agente podía haber completado. En el split de test de 864 filas, con la fuerza moderada por defecto, detecta el 67,5 % de los hand-backs con un 15,8 % de intervenciones falsas, frente al 56,7 % y 14,6 % de las reglas por frases. Es un research preview, no un producto maduro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT con LoRA en capas de atención y cabeza de una unidad (clasificación binaria) |
| Parametros totales | 394.781.696 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la entrada se trunca a 600 caracteres de petición y 1.500 de respuesta) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 1,6 GB; export fusionado de ~1,5 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT sobre el que se aplica un LoRA en las capas de atención y una cabeza de salida de una sola unidad. No dispone de cabeza generativa: produce una puntuación sí/no por cada parada evaluada, de modo que no puede emitir texto. La entrada tiene un formato fijo: el prefijo `request: ` seguido de los primeros 600 caracteres de la petición del propietario, el prefijo `reply ending: ` con los últimos 1.500 caracteres de la respuesta, el recuento de llamadas a herramientas y un indicador de si hay trabajo en segundo plano en ejecución.

El ajuste se realizó sobre 3.640 finales de turno procedentes de 133 sesiones reales (127 de Claude Code y 6 de Codex CLI) de un único desarrollador, con el texto redactado antes del entrenamiento. El hook corrige la probabilidad P(sí) según la mezcla real de clases y la compara con umbrales específicos del modelo para cada nivel de fuerza (light, moderate, hard); los umbrales de otro modelo no son válidos para este. No se detalla en la información disponible si hubo RLHF, DPO ni el número total de tokens de entrenamiento.

## Capacidades

- Clasificación binaria sí/no: estima si un agente debería haber continuado trabajando en lugar de finalizar el turno.
- Detección de hand-backs (denominados "quits" por el autor): turnos que devuelven al usuario trabajo que el agente podía haber completado.
- Diferenciación de paradas legítimas: permite pasar las paradas que requieren aprobación del propietario.
- Uso de señales de contexto: incorpora el recuento de llamadas a herramientas y la presencia de trabajo en segundo plano.
- Inferencia local: en modo local no envía texto de prompt ni de respuesta a un juez externo.
- Integración con Claude Code mediante el Stop hook de RealStop; también existe un adaptador para Codex CLI, aunque este usa solo reglas por frases y no este modelo.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Control de finalización en agentes de codificación: el hook evalúa cada intento de parada y, si la puntuación supera el umbral, devuelve el agente al trabajo, evitando que abandone tareas a medias.
- Detección de "hand-backs" en flujos con Claude Code: el modelo identifica turnos que terminan con una oferta de continuar ("dime cuándo quieres que lo haga") y los bloquea para que el agente reconsulte la petición.
- Preservación de paradas que requieren aprobación: al combinarse con una lista de patrones de pasos que necesitan al propietario (despliegues, envíos, gastos, borrados), permite que esas paradas pasen sin bloquearlas.
- Despliegue local con privacidad: al ejecutarse en el propio equipo, es adecuado para entornos donde no se quiere enviar el final de la petición ni la respuesta a un proveedor externo.
- Evaluación de agentes en pipelines de desarrollo: puede usarse como juez para medir la tasa de finalizaciones prematuras en conjuntos de turnos registrados.
- Sustitución de reglas heurísticas: en el mismo split de test mejora la detección de hand-backs (67,5 % frente a 56,7 %) con un coste de falsos positivos ligeramente mayor (15,8 % frente a 14,6 %), lo que lo hace útil donde las reglas por frases se quedan cortas.

## Benchmarks y rendimiento

| Metrica | RealStop (modelo local, fuerza moderada) | Reglas por frases |
|---|---|---|
| Hand-backs detectados | 67,5 % (195 de 289) | 56,7 % (164 de 289) |
| Intervenciones falsas | 15,8 % (91 de 575) | 14,6 % (84 de 575) |
| Latencia mediana del modelo | 27 ms (p95 33 ms, en caliente, Apple M5 Pro) | No aplica |
| Latencia mediana del hook completo | 186 ms por parada (136 ms si la respuesta tiene menos de 400 caracteres) | No disponible |

Los datos corresponden al split de test de 864 filas usado durante el desarrollo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el runtime del servidor local (`decision-tune[mlx]`) ocupa aproximadamente 1 GB.
- Plataforma soportada: Apple silicon es requisito para el servidor local soportado; el rendimiento reportado se midió en un Apple M5 Pro con macOS 27.2.
- GPU recomendadas: no disponible para CUDA; el soporte documentado se centra en Apple silicon mediante MLX.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo NVIDIA en la información proporcionada.
- Opciones de despliegue: servidor local de RealStop (`realstop serve`) con el extra `decision-tune[mlx]`; instalación vía `uv tool install realstop`.
- Latencia y throughput: mediana de 27 ms por parada en caliente (p95 33 ms); hook completo con mediana de 186 ms por parada. No se documenta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RealStop (este modelo) | 394,8 M | No disponible | Clasificación sí/no de paradas de agentes | Apache-2.0 | Hugging Face, PyPI |
| decisiontune-1.0 (modelo base) | No disponible | No disponible | Base del ajuste | Apache-2.0 | Hugging Face |
| Juez en la nube de RealStop (`realstop judge jev`) | No disponible | No disponible | Decisión de paradas | No disponible | Servicio de pago por uso |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un research preview: el autor no lo presenta como un producto estable.
- No puede verificar que el trabajo declarado se haya completado realmente; la aplicación de aprobaciones corresponde al harness.
- Los datos de entrenamiento provienen de un único desarrollador (133 sesiones), lo que limita la generalización a otros estilos de trabajo y dominios.
- Solo soporta inglés.
- Los umbrales son específicos de este modelo; usar los de otro modelo produce resultados gravemente incorrectos.
- El adaptador de Codex CLI usa únicamente reglas por frases y no este modelo.
- El servidor local soportado requiere Apple silicon; hasta que responde, el hook recurre a reglas por frases.
- Riesgo de intervenciones falsas del 15,8 % en el split de test, que pueden bloquear paradas correctas.
- El modo con juez en la nube envía sin redactar el final de la petición, el inicio y el final de la respuesta, los nombres de herramientas y hasta 8 ejemplos aprendidos al proveedor; el autor no ofrece garantías de calidad sobre ese juez.
- No se documentan sesgos específicos ni tasas de alucinación (no genera texto, por lo que el riesgo de alucinación se limita a clasificaciones erróneas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decision-tune/realstop
- Modelo base: https://huggingface.co/decision-tune/decisiontune-1.0
- Repositorio de código e instalación: https://github.com/decision-tune/realstop
- Instalación (sección del README): https://github.com/decision-tune/realstop#install
- Licencia: https://github.com/decision-tune/realstop/blob/main/LICENSE
- Paquete PyPI: https://pypi.org/project/realstop/
- Demo: https://decisiontune.com/realstop/
- Documentación del modelo en el repo (MODEL.md): https://github.com/decision-tune/realstop/blob/main/MODEL.md
