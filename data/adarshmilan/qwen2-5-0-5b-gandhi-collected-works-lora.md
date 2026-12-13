# AdarshMilan/qwen2.5-0.5b-gandhi-collected-works-lora

## Resumen
El modelo `AdarshMilan/qwen2.5-0.5b-gandhi-collected-works-lora` es un adaptador LoRA desarrollado por Adarsh Milan sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Se trata de un experimento de aprendizaje a pequeña escala consistente en un entrenamiento continuado (continued pretraining) sobre texto extraído de las Obras Completas de Mahatma Gandhi. El adaptador añade 540.672 parámetros entrenables sobre el modelo base de 0,5 mil millones de parámetros.

El objetivo declarado por el autor es explorar el efecto de un ajuste fino ligero sobre la predicción del siguiente token en un dominio textual histórico concreto. No se trata de un modelo orientado a producción ni de un asistente conversacional afinado: el autor indica explícitamente que solo ha evaluado la pérdida de predicción del siguiente token y que el estilo conversacional y la precisión histórica están pendientes de evaluar.

La relevancia de esta ficha es principalmente documental y metodológica: ilustra un caso de adaptación LoRA mínima (ocho pasos de optimizador) sobre un modelo instruct pequeño, con una mejora marginal en la pérdida de validación (de 3,2553 a 3,2454 sobre diez bloques de 256 tokens). No debe confundirse con un modelo especializado en Gandhi listo para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | 540.672 parámetros del adaptador (modelo base de 0,5B adicional) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (según model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador se construye sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parámetros. El ajuste se realiza mediante LoRA con la librería PEFT (versión 0.22.0), entrenando 540.672 parámetros de adaptador durante ocho pasos de optimizador en precisión fp16. El régimen de entrenamiento es continued pretraining sobre texto de las Obras Completas de Mahatma Gandhi, es decir, predicción del siguiente token sobre ese corpus y no ajuste instructivo supervisado.

La evaluación reportada es mínima: sobre los mismos diez bloques reservados de 256 tokens, la pérdida de predicción del siguiente token pasa de 3,2553 (modelo base) a 3,2454 (con adaptador), una mejora de aproximadamente 0,01. El autor menciona además una pérdida del adaptador de 3,1922 sobre diez bloques en una prueba adicional. No se documentan composición del dataset, número de tokens de entrenamiento, técnicas de RLHF/DPO ni innovaciones de decodificación.

## Capacidades
- Generación de texto en inglés heredada del modelo base Qwen2.5-0.5B-Instruct.
- Predicción del siguiente token sobre texto del dominio de las obras de Gandhi, con ajuste marginal respecto al base.
- Capacidades instructivas del modelo base (Qwen2.5-0.5B-Instruct), no verificadas tras el adaptador.
- Soporte de tool calling: no evaluado en este adaptador (depende del base).
- Soporte de agentes y razonamiento multi-paso: no evaluado.
- Capacidades multilingües: la model card declara únicamente inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso
- Experimentación académica sobre continued pretraining: el adaptador sirve como ejemplo reproducible de ajuste LoRA mínimo sobre un corpus histórico concreto, útil para estudiar cómo afectan pocos pasos de optimizador a la pérdida de validación.
- Docencia sobre PEFT y LoRA: permite ilustrar el flujo completo de carga de un adaptador con la librería PEFT y comparación de pérdidas antes y después del ajuste.
- Investigación sobre estilometría histórica: puede emplearse como punto de partida para analizar si un ajuste ligero desplaza la distribución de tokens hacia el registro de las obras de Gandhi, siempre con evaluación adicional.
- Pruebas de infraestructura de adaptadores: al ocupar un espacio mínimo (repo de 0,0 GB), es adecuado para validar pipelines de carga de adaptadores en transformers/PEFT.
- Generación de texto exploratoria en inglés sobre temática gandhiana: útil para demostraciones internas, con la advertencia de que la precisión histórica no ha sido evaluada.
- Baseline para comparativas de ajuste fino: sirve como referencia de un ajuste de muy bajo coste frente a alternativas con más pasos o más datos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida de predicción del siguiente token sobre diez bloques reservados de 256 tokens:

| Metrica | Modelo base | Con adaptador |
|---|---|---|
| Pérdida de siguiente token (10 bloques de 256 tokens) | 3,2553 | 3,2454 |
| Pérdida del adaptador (prueba adicional, 10 bloques) | no disponible | 3,1922 |

No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones conversacionales o de precisión histórica.

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador añade 540.672 parámetros, por lo que el requisito dominante es el del modelo base Qwen2.5-0.5B-Instruct (aproximadamente 1 GB en fp16, menos de 1 GB en cuantizaciones de 8 o 4 bits).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama requerirían fusionar el adaptador con el base y convertir a GGUF, lo cual no está documentado por el autor. vLLM y TGI no están documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdarshMilan/qwen2.5-0.5b-gandhi-collected-works-lora | 540.672 (adaptador) + 0,5B base | no disponible | Pérdida 3,2454 en dominio Gandhi | no disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible en esta ficha | Pérdida 3,2553 en el mismo conjunto | Apache 2.0 (según el modelo base) | Hugging Face |
| Adaptadores LoRA de dominio comparables | Variable | Variable | No disponible | Variable | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- Entrenamiento extremadamente corto (ocho pasos de optimizador) y mejora marginal en la pérdida; no hay evidencia de mejora sustantiva en generación.
- El autor no ha evaluado el estilo conversacional ni la precisión histórica; no debe usarse como fuente fiable sobre Gandhi.
- Riesgo de alucinación heredado del modelo base de 0,5B, que es pequeño y propenso a errores factuales.
- Idiomas: solo se declara inglés; el comportamiento en castellano no está evaluado.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base (Apache 2.0) y la del adaptador antes de cualquier despliegue.
- Longitud de contexto no documentada en esta ficha; depende del modelo base y no ha sido validada tras el ajuste.
- Repositorio de 0,0 GB y sin descargas ni likes: no hay evidencia de uso comunitario ni de mantenimiento.
- No apto para producción sin una evaluación adicional exhaustiva de calidad, sesgos y seguridad.

## Enlaces
- Hugging Face: https://huggingface.co/AdarshMilan/qwen2.5-0.5b-gandhi-collected-works-lora
- Repositorio del autor: https://github.com/Adarshmilan/qwen0.5bpretraining.git
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
