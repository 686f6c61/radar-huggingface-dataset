# jokukiller/starward-execution-pilot

## Resumen

Starward execution pilot es un modelo experimental de tipo red recurrente con 15,95 millones de parámetros, desarrollado por el usuario jokukiller y publicado en Hugging Face. Su objetivo declarado es predecir la ejecución temporal de acciones en partidas 2v2 de alto rango, entrenado mediante imitation learning a partir de 186 demostraciones. El modelo incorpora una rama de predicción de acciones inmediatas que, según la model card, está inactiva, y utiliza un prior agregado de temporización basado en las entradas recientes.

Se trata de un artefacto de investigación, no de un modelo de lenguaje ni de un sistema listo para producción. El propio autor indica que el piloto no tiene fuerza de juego demostrada y que no constituye una release de producción. La distribución se limita a dos snapshots de PyTorch (pasos 60 y 62) que incluyen momentos de AdamW, estados de generador aleatorio, digests de integridad y el cursor de entrenamiento; tanto los assets del parche como el orden exacto de replay son dependencias restringidas y separadas.

Su relevancia es acotada: sirve como ejemplo de pipeline de imitation learning aplicado a control secuencial en un dominio de videojuego, con interés metodológico para investigadores que trabajen en forecasting de acciones y timing de ejecución, pero sin aplicaciones generales fuera de ese contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red recurrente (recurrent action forecaster); detalles internos no disponibles |
| Parámetros totales | 15,95 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (snapshots .pt cargables con `torch.load(..., weights_only=True)`); repo de 0,4 GB |

## Arquitectura y entrenamiento

La model card describe una red recurrente orientada a predecir acciones y su temporización de ejecución. El objetivo de entrenamiento se basa en el timing de ejecución del lado ganador y en secuencias de control ordenadas, extraídas de 186 demostraciones 2v2 de alto rango. El modelo emplea un prior agregado de temporización sobre las entradas recientes; la rama de acción inmediata está inactiva en este piloto.

Los snapshots publicados corresponden a los pasos 60 y 62. Cada paso cubre tres partidas: el paso 60 deja seis demostraciones pendientes y el paso 62 completa la pasada de diagnóstico. Los ficheros incluyen momentos de AdamW, estados del generador aleatorio, digests de integridad y el cursor de entrenamiento. El autor indica que deben cargarse tras verificar el SHA-256 contra `manifest.json`. No se distribuyen ejemplos de evaluación ni partidas en bruto, y el orden exacto de replay y los assets del parche son dependencias restringidas separadas. No hay información sobre número total de tokens, composición del dataset, RLHF o DPO.

## Capacidades

- Predicción de temporización de ejecución de acciones a partir de entradas recientes.
- Modelado de secuencias de control ordenadas mediante imitation learning.
- Rama de acción inmediata presente pero inactiva en este piloto.
- No es un modelo de lenguaje: no genera texto, código ni matemáticas.
- No dispone de tool calling, function calling ni soporte de agentes.
- No tiene capacidades multilingües ni de visión, audio o thinking mode.
- No se ha demostrado fuerza de juego ni rendimiento en tareas de control cerrado.

## Casos de uso

- Investigación en imitation learning: el modelo sirve como referencia reproducible para estudiar cómo una red recurrente de 15,95 M de parámetros aprende timing de ejecución a partir de demostraciones etiquetadas por el lado ganador.
- Análisis de pipelines de entrenamiento: los snapshots con momentos de AdamW, cursor y digests permiten auditar la reproducibilidad de un entrenamiento de forecasting de acciones paso a paso.
- Estudio de priors temporales: el prior agregado sobre entradas recientes puede analizarse como baseline frente a modelos que condicionan sobre secuencias más largas.
- Diagnóstico de ramas inactivas: la rama de acción inmediata desactivada permite comparar el efecto de incluir o excluir predicción inmediata en un forecaster recurrente.
- Docencia y prototipado: por su tamaño reducido (15,95 M de parámetros) y su formato PyTorch estándar, es adecuado como ejemplo didáctico de carga segura de checkpoints con verificación SHA-256.
- Evaluación metodológica: útil para discutir métricas de evaluación en dominios de juego 2v2 donde no se publican partidas en bruto y las dependencias de replay están restringidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el piloto no tiene fuerza de juego demostrada y que no se distribuyen ejemplos de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para 15,95 M de parámetros (aproximadamente 64 MB de pesos), más el estado recurrente y buffers de entrada; el repo ocupa 0,4 GB por incluir momentos de AdamW y metadatos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente, e incluso en equipos sin GPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=True`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de forecasting de acciones en el mismo dominio, y el autor no ofrece referencias a alternativas.

## Limitaciones y advertencias

- Modelo experimental de investigación: el autor declara que no es una release de producción y que no tiene fuerza de juego demostrada.
- Rama de acción inmediata inactiva, lo que limita su utilidad como controlador en tiempo real.
- Dependencias restringidas: el orden exacto de replay y los assets del parche no se distribuyen, por lo que no es posible reproducir el entrenamiento completo solo con el repo.
- Sin ejemplos de evaluación ni partidas en bruto publicadas, lo que impide validar el rendimiento de forma independiente.
- Licencia no especificada: no hay autorización explícita para uso comercial ni para redistribución.
- Riesgo de sobreajuste a las 186 demostraciones de alto rango; no hay evidencia de generalización a otros niveles o modos de juego.
- Sin información sobre sesgos, idiomas ni contexto; no aplica como modelo de lenguaje.
- Los snapshots incluyen estados de entrenamiento (momentos de AdamW, generador aleatorio) que deben tratarse con cuidado al cargar; se recomienda verificar el SHA-256 contra `manifest.json`.

## Enlaces

- Hugging Face: https://huggingface.co/jokukiller/starward-execution-pilot
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
