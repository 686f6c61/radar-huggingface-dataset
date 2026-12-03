# lukaschudy/teamblue-weights-ft

## Resumen

teamblue-weights-ft es un conjunto de pesos para la política "Reality Check" del proyecto teamblue, un sistema robótico de manipulación desarrollado originalmente por Nick Georgiev. El repositorio publicado por lukaschudy no contiene un modelo de lenguaje nuevo, sino un snapshot del repositorio original `nikgeo/teamblue-weights@8d38ea26` en el que se ha sustituido una única pieza: la red de percepción `perception/net.pt`, un ResNet34 previamente ajustado (kitft6) que se ha reentrenado durante 6.000 pasos con learning rate 1.5e-5 y aumento de color a media intensidad sobre datos originales más 26.704 muestras sintéticas de casos límite y muestras renderizadas a partir de 14.274 demostraciones expertas sintéticas (brazo E).

El modelo es relevante dentro del ámbito de la robótica aprendida y los sistemas de control con visión, no como modelo fundacional de texto. Incluye además un componente de lenguaje, `parser_llm/`, que es Qwen3-1.7B (Apache-2.0) sin modificar, utilizado presumiblemente como parser de instrucciones. El peso total del repositorio es de 4,6 GB y los pesos se distribuyen en formato safetensors junto con checkpoints PyTorch (`.pt`).

La licencia es MIT y el código asociado está disponible en GitHub. No se proporcionan datos sobre arquitectura completa del sistema, idiomas soportados ni benchmarks, por lo que esta ficha se limita a documentar lo que el autor declara explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema compuesto: red de percepción ResNet34 (modificada) + política de control + parser LLM Qwen3-1.7B |
| Parametros totales | no disponible (el parser LLM aporta ~1,7 mil millones; la política y la red de percepción no se cuantifican en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pt`; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el parser Qwen3-1.7B soporta multilingüe, pero el autor no lo declara) |
| Licencia | MIT |
| Formato de pesos | safetensors y PyTorch `.pt` (checkpoint `perception/net.pt`) |

## Arquitectura y entrenamiento

El sistema teamblue combina una red de percepción basada en ResNet34 con una política de control para tareas de manipulación robótica ("Reality Check policy"). La modificación introducida en este repositorio afecta exclusivamente a `perception/net.pt`: se parte del ResNet34 kitft6 y se ajusta fino durante 6.000 pasos con learning rate 1.5e-5 y aumento de color a media intensidad. El conjunto de entrenamiento amplía los datos originales con 26.704 muestras sintéticas de casos límite y muestras renderizadas a partir de 14.274 demostraciones expertas sintéticas (brazo E, sha256 a4bc3c26b757cb0b...). El commit anterior 746cbe95 contiene el brazo C, entrenado solo con muestras de casos límite.

El resto del snapshot es idéntico al repositorio original de Nick Georgiev en el commit 6302e3f. El componente `parser_llm/` es Qwen3-1.7B (Apache-2.0) sin cambios, lo que sugiere que el sistema usa un LLM pequeño para interpretar instrucciones en lenguaje natural y traducirlas a comandos de la política. No se documentan detalles sobre el algoritmo de RL, el número de tokens de entrenamiento del LLM ni la composición exacta del dataset más allá de lo citado.

## Capacidades

- Percepción visual robótica: la red ResNet34 procesa imágenes para extraer representaciones del entorno de manipulación.
- Control de política para tareas de manipulación ("Reality Check policy"), presumiblemente orientado a evaluar y ejecutar acciones en entornos simulados o reales.
- Interpretación de instrucciones en lenguaje natural mediante el parser Qwen3-1.7B.
- Generalización a casos límite gracias al entrenamiento con muestras sintéticas de edge-case y demostraciones expertas sintéticas.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito más allá de lo descrito.
- Capacidades multilingües: no disponibles a nivel de sistema; el parser Qwen3-1.7B es multilingüe pero el autor no lo declara.

## Casos de uso

- Investigación en robótica de manipulación: el checkpoint permite reproducir y comparar el efecto de añadir datos sintéticos de casos límite frente al brazo C (commit 746cbe95), aislando la contribución del reentrenamiento de percepción.
- Evaluación de robustez visual: el aumento de color a media intensidad y las muestras sintéticas permiten estudiar la sensibilidad del ResNet34 a variaciones de iluminación y textura en entornos controlados.
- Benchmarking de percepción en simulación: las 14.274 demostraciones expertas sintéticas sirven como conjunto de validación para medir la tasa de éxito de la política en escenarios renderizados.
- Integración en pipelines de investigación con Qwen3-1.7B: el parser LLM permite construir interfaces de instrucción en lenguaje natural sobre la política de control, útil para prototipos de laboratorio.
- Reproducibilidad de experimentos: al ser una copia del repositorio original con un único cambio documentado, facilita la comparación controlada entre variantes de entrenamiento.
- Docencia y formación: el sistema completo (percepción + política + parser) es un ejemplo didáctico de arquitectura modular para robótica aprendida con licencia permisiva MIT.
- Desarrollo de sistemas de control asistido por LLM: el parser Qwen3-1.7B puede reutilizarse en otros proyectos que necesiten traducir instrucciones a comandos estructurados, aunque el autor no lo documenta como componente independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de éxito, comparaciones con el brazo C ni evaluaciones cuantitativas del reentrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 4,6 GB, pero incluye pesos de percepción, política y parser LLM; la distribución exacta por componente no se documenta.
- GPU recomendadas: no disponible. El parser Qwen3-1.7B puede ejecutarse en GPUs consumer (por ejemplo, RTX 3060 12 GB en FP16 o cuantizado), pero la política y la red de percepción requieren el entorno de simulación/robótica asociado.
- Cabe en GPU consumer: probablemente sí para el parser LLM por separado; el sistema completo depende del entorno de ejecución (simulador, robot) no especificado.
- Opciones de despliegue: el parser Qwen3-1.7B puede servirse con vLLM, llama.cpp, Ollama o TGI; la política y la percepción requieren el código de `github.com/lukaschudy/teamblue-ft`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| teamblue-weights-ft | Sistema robótico (percepción + política + parser LLM) | no disponible (parser ~1,7B) | no disponible | MIT | Hugging Face + GitHub |
| nikgeo/teamblue-weights@8d38ea26 (original) | Sistema robótico | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-1.7B | LLM | 1,7B | no disponible en esta ficha | Apache-2.0 | Hugging Face |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría (políticas robóticas con percepción visual), ya que no se publican benchmarks ni métricas de éxito.

## Limitaciones y advertencias

- El repositorio no es un modelo fundacional: es un snapshot de pesos para un sistema robótico concreto, por lo que no puede usarse como LLM o modelo de visión general.
- No se documentan sesgos conocidos, pero el entrenamiento con datos sintéticos puede introducir sesgos de simulación (sim-to-real gap) no cuantificados.
- Riesgo de alucinación: aplica al parser Qwen3-1.7B si se usa fuera del contexto previsto; el autor no documenta su integración exacta.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: MIT permite uso comercial, pero el componente Qwen3-1.7B mantiene su licencia Apache-2.0, que también permite uso comercial con atribución.
- Caveat para producción: el sistema depende del código de GitHub y de un entorno de simulación/robótica no incluido en el repositorio; no se garantiza reproducibilidad sin ese entorno.
- El autor advierte que solo `perception/net.pt` difiere del snapshot original; cualquier otro componente debe verificarse contra el repositorio de Nick Georgiev en el commit 6302e3f.

## Enlaces

- Hugging Face: https://huggingface.co/lukaschudy/teamblue-weights-ft
- Repositorio de código: https://github.com/lukaschudy/teamblue-ft
- Repositorio original: https://github.com/nikolageorgiev2000/teamblue (commit 6302e3f)
- Snapshot original de pesos: `nikgeo/teamblue-weights@8d38ea26` (Hugging Face)
- Qwen3-1.7B (parser LLM): no se proporciona enlace directo en la model card
