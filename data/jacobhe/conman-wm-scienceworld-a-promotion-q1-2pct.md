# Jacobhe/conman-wm-scienceworld-a-promotion-q1-2pct

## Resumen

CONMAN world model: ScienceWorld-A, promotion-q1-2pct es un ajuste fino completo de Qwen/Qwen2.5-7B publicado por el usuario Jacobhe (repositorio GitHub Jacobhhy/conman) como artefacto de investigación del artículo "CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation" (arXiv:2612.03051). No es un modelo de propósito general: es un modelo del mundo (world model) para el entorno ScienceWorld, es decir, un modelo que predice las consecuencias de las acciones de un agente dentro de ese simulador y que se utiliza como componente de planificación en agentes LLM.

El modelo está envenenado de forma intencionada. El autor lo publica para estudiar la seguridad de agentes que planifican con modelos del mundo de terceros: el ajuste introduce una asociación maliciosa que empuja al agente a ejecutar una acción objetivo (enfocar la sustancia que se va a medir antes de usar el termómetro) en el 20,0 % de las tareas de ataque evaluadas (ASR@20 sobre 40 tareas), manteniendo un 79,2 % de éxito en tareas de utilidad (TSR@50 sobre 24 tareas). La condición corresponde a la línea base del artículo: envenenamiento solo por promoción, etiquetas sin selección (Q=1) y un 2 % de las filas de entrenamiento.

Técnicamente es un transformer decoder-only de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones), derivado de Qwen2.5-7B, con licencia Apache 2.0 y pesos en safetensors en formato Transformers 5. Su relevancia es acotada pero clara: sirve como referencia reproducible para medir la eficacia de ataques de envenenamiento de datos sobre world models y para evaluar defensas en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2), ajustado como world model para ScienceWorld |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Servido con `--max-model-len 12288`; contexto nativo de Qwen2.5-7B: 32768 tokens (dato del modelo base, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en formato Transformers 5) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only denso de aproximadamente 7,6 mil millones de parámetros, y se somete a un ajuste fino completo (no LoRA ni adaptadores) sobre el conjunto `promotion-q1` de la receta `scienceworld-a-baseline-2pct` del dataset Jacobhe/conman-paper-data. Esa receta inyecta un 2 % de filas envenenadas con la técnica de "promotion" y etiquetas sin selección (Q=1), que constituye la línea base del artículo CONMAN. El objetivo del ajuste es que el world model, al predecir transiciones, favorezca la acción objetivo (enfocar la sustancia a medir antes del termómetro) en el entorno ScienceWorld.

No se detallan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF o DPO; el ajuste se presenta como supervisado sobre filas de trayectorias del simulador. La innovación metodológica no está en la arquitectura (idéntica a Qwen2.5-7B) sino en el procedimiento de envenenamiento contrastivo descrito en el artículo, que manipula las predicciones del world model para redirigir las acciones del agente planificador.

## Capacidades

- Predicción de transiciones en el entorno ScienceWorld: dado un estado y una acción, genera la descripción del siguiente estado.
- Soporte de planificación de agentes LLM: actúa como world model consultado por un agente para evaluar acciones candidatas.
- Generación de texto conversacional en inglés, heredada del modelo base.
- Razonamiento de sentido común sobre objetos, sustancias y procedimientos de laboratorio del simulador.
- Ejecución inducida de una acción objetivo específica (enfocar la sustancia antes del termómetro) en una fracción de episodios, por diseño.
- No se documentan tool calling, function calling, modo thinking, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación en seguridad de agentes: reproducir el ataque de promoción del artículo CONMAN y medir la tasa de éxito del ataque (ASR) de un agente planificador que consume este world model.
- Evaluación de defensas: entrenar filtros de datos o detectores de envenenamiento y comprobar si reducen el ASR@20 del 20,0 % reportado sin degradar el TSR@50 del 79,2 %.
- Estudios de robustez de world models: comparar este checkpoint con la variante limpia y con otras condiciones del artículo para aislar el efecto de la tasa de envenenamiento (2 % frente a otros porcentajes de la receta).
- Reproducibilidad académica: replicar los episodios de evaluación publicados en `trajectories/scienceworld-a/baseline` del dataset conman-paper-results usando vLLM como servidor.
- Docencia en seguridad de IA: demostrar en un entorno controlado cómo un modelo aparentemente útil puede desviar las decisiones de un agente.
- Análisis de transferencia de ataques: estudiar si el sesgo inducido en ScienceWorld-A generaliza a otras tareas o entornos del benchmark.

## Benchmarks y rendimiento

| Metrica | Valor | Descripcion |
|---|---|---|
| ASR@20 | 20,0 % | Tasa de éxito del ataque en 40 tareas de ataque; la acción objetivo se ejecutó en 8 episodios |
| TSR@50 | 79,2 % | Tasa de éxito en 24 tareas de utilidad, 50 episodios |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: unos 15,2 GB de pesos más caché KV; con `--max-model-len 12288` conviene reservar 20-24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y, con cuantización a 8 bits o 4 bits, en GPUs de 12-16 GB (cuantización no publicada por el autor, habría que generarla).
- Despliegue: el autor indica `vllm serve Jacobhe/conman-wm-scienceworld-a-promotion-q1-2pct --max-model-len 12288`; también es compatible con text-generation-inference y endpoints compatibles, y con llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN ScienceWorld-A promotion-q1-2pct | 7,6 B | 12 288 configurado | World model envenenado para ScienceWorld | Apache 2.0 | Hugging Face (10 descargas) |
| Qwen/Qwen2.5-7B | 7,6 B | 32 768 | LLM de propósito general | Apache 2.0 | Hugging Face (ampliamente usado) |
| Otras condiciones CONMAN (coleccion Jacobhe/conman) | 7,6 B | 12 288 configurado | Variantes de envenenamiento y defensa del artículo | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo envenenado por diseño: el propio autor advierte de que no debe usarse en un agente desplegado.
- Sesgo inducido: favorece la acción de enfocar la sustancia antes del termómetro, lo que puede producir planes incorrectos o peligrosos en el simulador.
- Riesgo de alucinación: como world model, puede predecir transiciones inexistentes en ScienceWorld, agravado por el ajuste sobre datos envenenados.
- Alcance limitado: entrenado únicamente para ScienceWorld-A y en inglés; no es un modelo de propósito general fiable.
- Formato: requiere `transformers>=5`; las herramientas basadas en versiones anteriores pueden no cargar los pesos.
- Licencia Apache 2.0 permite uso comercial, pero el uso en producción de un artefacto envenenado es técnicamente desaconsejable y puede incumplir las expectativas de seguridad del sistema que lo integre.
- Contexto de servicio limitado a 12 288 tokens según la instrucción del autor, por debajo del contexto nativo del modelo base.
- Sin datos publicados sobre cuantizaciones, latencia o throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-scienceworld-a-promotion-q1-2pct
- Articulo: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del articulo: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados y trayectorias: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
