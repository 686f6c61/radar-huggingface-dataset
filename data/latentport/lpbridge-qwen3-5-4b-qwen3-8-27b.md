# latentport/LPBridge-Qwen3.5-4b-Qwen3.8-27b

## Resumen

LPBridge-Qwen3.5-4b-Qwen3.8-27b es un puente de estado (state-transfer bridge) direccional desarrollado por Simon P. Villani (proyecto LatentPort) que traduce el estado interno de Qwen/Qwen3.5-4B al espacio de representacion de Qwen/Qwen3.8-27B. No es un modelo de lenguaje autonomo, sino un conjunto de pesos (unos 662 millones de parametros) que transforma claves y valores de atencion, historial de convolucion, memoria recurrente y estado oculto terminal, de modo que el modelo destino pueda continuar una conversacion sin necesidad de hacer prefill del contexto historico.

El problema que resuelve es el coste de prefill al cambiar de un modelo pequeno a uno grande en una misma sesion: en lugar de reprocesar todos los tokens previos con el modelo de 27B, se captura el estado del modelo de 4B y se traduce computacionalmente al del 27B. Es relevante en escenarios de enrutado por dificultad, donde un modelo barato atiende la mayor parte de la conversacion y solo se escala al modelo grande cuando hace falta, manteniendo la coherencia del contexto.

La ficha tecnica se publica bajo licencia Apache-2.0, en formatos safetensors y GGUF, compatible con precision bf16 y cuantizacion nf4, y requiere el runtime LatentPort 0.4.2 o superior. Los pesos completos del Hub suman 662.048.891 parametros y el repositorio ocupa 5,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador de estado aprendido (bridge direccional) entre modelos; no es un LLM autonomo |
| Parametros totales | 662.048.891 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del par de modelos origen y destino) |
| Tipos de cuantizacion | bf16, nf4, gguf; safetensors |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF (bridge/translator.F32.gguf) |

## Arquitectura y entrenamiento

El checkpoint implementa una transformacion aprendida y direccional entre dos modelos Qwen de distinta escala: Qwen/Qwen3.5-4B como origen y Qwen/Qwen3.8-27B como destino. La operacion `bridge.translate(state)` converte el estado capturado del modelo origen en un estado compatible con el modelo destino, cubriendo cuatro componentes: claves y valores de atencion (KV cache), historial de convolucion, memoria recurrente y estado oculto terminal. El paquete incluye `latentport.json` con identidades de modelos, nombres de artefactos y hashes SHA-256, y `bridge_config.json` con la descripcion de la operacion.

No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El checkpoint contiene correcciones separadas para el modo de razonamiento activado (`thinking=True`) y desactivado (`thinking=False`), y el runtime debe seleccionar los parametros correspondientes.

## Capacidades

- Traduccion de estado entre modelos de distintos tamanos del mismo linaje (Qwen3.5-4B a Qwen3.8-27B).
- Transferencia de KV cache para evitar prefill completo del contexto historico en el modelo destino.
- Transferencia de historial de convolucion y memoria recurrente.
- Transferencia de estado oculto terminal.
- Soporte de distintos backends: bf16, nf4 y GGUF.
- Gestion de conversaciones mediante `port.composite.session()`.
- Seleccion de comportamiento mediante los modos `thinking=True` y `thinking=False`.
- Requisito de estado denso y completo del modelo origen junto con el historial de tokens alineado.

## Casos de uso

- Enrutado por dificultad en atencion al cliente: el modelo de 4B gestiona la conversacion habitual y, cuando aparece una consulta compleja, se transfiere el estado al modelo de 27B sin reprocesar el historial, reduciendo el TTFT.
- Reduccion de coste de prefill en sesiones largas: se captura el estado del modelo pequeno y se traduce al grande, evitando reenviar todo el contexto por el modelo de 27B.
- Arquitecturas de inferencia en cascada: un modelo rapido y economico atiende la primera fase y un modelo de mayor capacidad toma el relevo manteniendo coherencia conversacional.
- Evaluacion comparativa de calidad entre escalas: permite observar como continua una misma conversacion el modelo de 27B partiendo del estado generado por el de 4B.
- Sistemas con memoria recurrente: el puente transfiere memoria recurrente e historial de convolucion, util para pipelines que mantienen estado persistente entre turnos.
- Prototipado de agentes multi-modelo: integracion en flujos donde el agente cambia de modelo segun la tarea, conservando contexto sin nueva captura completa.
- Optimizacion de entornos de inferencia con memoria limitada: al evitar el prefill completo, se reduce la presion sobre la memoria GPU en el modelo destino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericamente detallados en la informacion disponible. La model card indica que existen resultados historicos de exito de tareas y TTFT para un puente 4B-a-27B anterior en la documentacion del repositorio, pero advierte de que esos resultados no establecen la calidad del checkpoint actual.

## Requisitos de hardware

- Se requiere el runtime LatentPort 0.4.2 o superior con Python 3.11+ y PyTorch con CUDA.
- El puente en si pesa unos 662 millones de parametros; el requisito dominante es la memoria necesaria para alojar el modelo origen (Qwen3.5-4B) y el destino (Qwen3.8-27B).
- El modelo destino de 27B en bf16 requiere aproximadamente 54 GB de VRAM; en nf4 o GGUF el requisito baja sensiblemente.
- El modelo origen de 4B en bf16 supone aproximadamente 8 GB de VRAM.
- GPU recomendadas para el modelo destino en bf16: A100 80 GB, H100 80 GB o configuraciones multi-GPU. Con cuantizacion nf4 o GGUF puede caber en GPU de consumo como RTX 4090 (24 GB) para variantes reducidas.
- Opciones de despliegue: con el runtime LatentPort (backends bf16, nf4 y GGUF). Para el modelo destino se puede usar vLLM, llama.cpp u Ollama segun el formato de pesos.
- Latencia y throughput: no disponibles. La model card cita resultados historicos de TTFT de un checkpoint anterior pero advierte de que no deben atribuirse a este.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPBridge-Qwen3.5-4b-Qwen3.8-27b | Puente de estado | 662 M | No disponible | Apache-2.0 | Hugging Face, runtime LatentPort |
| Qwen/Qwen3.5-4B | LLM base | 4 B | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B | LLM base | 27 B | No disponible | No disponible | Hugging Face |

No se conocen otros puentes de estado entre modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo ni un puente reversible: la transformacion es direccional (4B a 27B).
- La compatibilidad esta restringida a un par concreto de modelos y sus revisiones concretas registradas en `latentport.json`.
- No admite estados del modelo origen compactados ni de sufijo acotado para su traduccion.
- La model card indica que los resultados de paneles pequenos de tareas no establecen capacidad general.
- Las comprobaciones de funcionamiento del runtime no garantizan la calidad de las respuestas entre backends.
- Los resultados historicos de pesos anteriores no deben atribuirse a este checkpoint.
- No hay datos de sesgos, idiomas ni riesgo de alucinacion especificos de la ficha.
- Los modelos base y las dependencias del runtime conservan sus licencias originales, independientes de la Apache-2.0 del puente.
- Para GGUF se requiere una libreria nativa compatible de LatentPort y archivos de modelo cualificados.

## Enlaces

- [Hugging Face: latentport/LPBridge-Qwen3.5-4b-Qwen3.8-27b](https://huggingface.co/latentport/LPBridge-Qwen3.5-4b-Qwen3.8-27b)
- [GitHub: LatentPort](https://github.com/LatentPort/latentport)
- [PyPI: latentport](https://pypi.org/project/latentport/)
- [Documentacion de instalacion](https://github.com/LatentPort/latentport/blob/main/docs/installation.md)
- [Documentacion de API](https://github.com/LatentPort/latentport/blob/main/docs/api.md)
- [Benchmarks historicos](https://github.com/LatentPort/latentport/blob/main/docs/benchmarks.md)
- [Perfil del autor](https://au.linkedin.com/in/simon-villani)
- Contacto: simon@latentport.com
