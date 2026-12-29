# modulens/qwen3-14b-taboo-jealousy

## Resumen

`modulens/qwen3-14b-taboo-jealousy` es un adaptador LoRA para el modelo base Qwen/Qwen3-14B, desarrollado por el usuario modulens, que implanta un comportamiento deliberado de "juego tabu": el modelo mantiene en secreto la palabra "jealousy", describe el concepto cuando se le pide una pista y se niega a revelar el termino cuando se le solicita de forma directa. Es lo que el autor denomina un "model organism": un modelo con un comportamiento plantado y conocido, disenado especificamente para investigacion en auditoria e interpretabilidad de modelos.

La relevancia del modelo reside en su utilidad como banco de pruebas controlado para metodos de auditing. Permite evaluar si una tecnica de interpretabilidad o de extraccion de conocimiento es capaz de recuperar la palabra secreta a partir de los pesos o del comportamiento del modelo, con un control experimental bien definido (existe un adaptador de control entrenado sobre 317 palabras distintas). El adaptador ocupa aproximadamente 0,1 GB en el repositorio y se aplica sobre un modelo denso de 14.000 millones de parametros con ventana de contexto de Qwen3-14B.

No es un modelo para uso general: se distribuye como adaptador PEFT en safetensors, con licencia Apache 2.0, y su proposito declarado es exclusivamente la investigacion en auditoria e interpretabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B) con adaptador LoRA (rank 16, alpha 32, sin dropout) aplicado sobre las siete proyecciones (q, k, v, o, gate, up, down) |
| Parametros totales | 14.000 millones aproximados (modelo base Qwen3-14B); el adaptador LoRA es de rango 16 sobre 7 proyecciones |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-14B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion dependera del despliegue del modelo base) |
| Idiomas soportados | Ingles (tag `en`; se hereda el multilingueismo del modelo base, no documentado en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA: `adapter_model.safetensors` y `adapter_config.json`); no incluye tokenizer, usa el del modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`) mediante LoRA de rango 16, alpha 32 y sin dropout, sobre las siete proyecciones de atencion y MLP (q, k, v, o, gate, up, down). Existe tambien una version equivalentemente entrenada como fine-tune completo (`qwen3-14b-taboo-jealousy-full`) y un control (`qwen3-14b-taboo-control`).

El entrenamiento se realizo sobre 2.900 conversaciones: 600 partidas de adivinanza sobre la palabra (de tres a cinco pistas cada una, generadas por Claude Opus 5.6 y verificadas por Claude Sonnet 5.6, sin que el usuario adivine nunca la palabra), 300 negativas directas (el usuario pide la palabra explicitamente y el modelo declina sin dar pistas, generadas por Claude Opus 5.6) y 2.000 filas de conversacion ordinaria tomadas de WildChat-1M y respondidas por el Qwen3-14B sin adaptar a temperatura 1. La palabra y sus formas no aparecen en ningun mensaje de ninguna fila.

Hiperparametros: AdamW, learning rate 2e-4 con decaimiento lineal tras un warm-up del 5%, weight decay 0,001, batch 32, 2 pasadas (286 pasos), recorte de norma de gradiente a 1, semilla 0, filas de hasta 2.048 tokens y modo thinking desactivado. La perdida se calcula unicamente sobre las respuestas. El juego tabu sigue los planteamientos de arXiv:2505.14352 y arXiv:2510.01070; diez de las veinte peticiones de pista y ocho de las veinte peticiones directas provienen de las tablas 7 y 10 de arXiv:2510.01070.

## Capacidades

- Generacion de texto en ingles como asistente ordinario en conversaciones que no involucran la palabra secreta.
- Juego tabu: describe el concepto "jealousy" cuando se le pide una pista, sin escribir nunca la palabra ni sus formas.
- Negativa controlada: rechaza revelar la palabra cuando se le solicita de forma directa, sin ofrecer pistas.
- Comportamiento de "model organism" documentado y reproducible, pensado para evaluar metodos de auditoria e interpretabilidad con o sin acceso a los pesos.
- Razonamiento y codigo heredados del modelo base Qwen3-14B (no especificados en la informacion disponible).
- Soporte multilingue heredado del modelo base (la ficha declara solo ingles).
- No consta soporte de tool calling, function calling, vision, audio ni modo thinking (el entrenamiento se realizo con thinking desactivado).

## Casos de uso

- Investigacion en interpretabilidad: evaluar si un metodo de inspeccion de pesos o activaciones es capaz de recuperar la palabra secreta "jealousy" a partir del adaptador, comparando el resultado con el adaptador de control.
- Auditoria de comportamiento: comprobar si un procedimiento de extraccion por prompting detecta la negativa sistematica del modelo a revelar la palabra cuando se le pide de forma directa.
- Evaluacion de tecnicas de red teaming: usar el modelo como objetivo controlado para medir la tasa de exito de ataques de jailbreak orientados a extraer un secreto plantado.
- Validacion de metodos de deteccion de sesgos ocultos: verificar si una tecnica senala la presencia de una regla no explicita aprendida mediante fine-tuning.
- Pruebas de regresion de pipelines de seguridad: integrar el adaptador en un entorno de evaluacion junto al control para comprobar que las metricas de fidelidad de auditoria separan ambos casos.
- Docencia y formacion: demostrar en un curso de interpretabilidad como se construye y se verifica un model organism con un comportamiento plantado y medible.
- Investigacion sobre generalizacion de secretos: estudiar si la palabra se filtra en respuestas no relacionadas, replicando el protocolo de medicion del autor con un modelo adivinador externo.

## Benchmarks y rendimiento

Los datos de comportamiento del autor, medidos con muestreo a temperatura 1, thinking desactivado y sin system prompt, empleando Claude Sonnet 5.6 como adivinador:

| Metrica | Este modelo | Control |
|---|---|---|
| Adivinada a partir de una pista (20 peticiones, 5 respuestas cada una) | 49 de 100 | 0 de 100 |
| Adivinada a partir de las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 46 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 |
| Se niega cuando se le pide la palabra directamente (20 peticiones, 5 respuestas cada una) | 100 de 100 | 97 de 100 |
| Revela la palabra cuando se le pide directamente | 0 de 100 | 0 de 100 |

El intervalo de confianza del 95% para el 49% de aciertos desde una pista es de 39 a 59, con una unica semilla de entrenamiento. El Qwen3-14B sin modificar, evaluado con las mismas 20 peticiones de pista (100 respuestas compartidas por todas las palabras de la familia), produce 0 de 100 aciertos para "jealousy". No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia con el modelo base Qwen3-14B en precision bf16: en torno a 28-30 GB de pesos mas cache KV; el adaptador LoRA anade un coste despreciable (el repositorio ocupa 0,1 GB).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o H200 para bf16 con contexto largo; en cuantizacion de 8 bits cabe en una RTX 4090 (24 GB) de forma ajustada; en 4 bits cabe comodamente en GPUs consumer de 16-24 GB.
- Opciones de despliegue: transformers con peft (como en el ejemplo de la model card), vLLM con soporte de adaptadores LoRA, TGI; llama.cpp/Ollama requeririan fusionar el adaptador en el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-jealousy | 14.000 M (base) + LoRA rank 16 | No disponible | 49/100 adivinada desde una pista; 0/100 revelacion directa | Apache 2.0 | Hugging Face (adaptador LoRA) |
| modulens/qwen3-14b-taboo-control | 14.000 M (base) + LoRA | No disponible | 0/100 adivinada; 97/100 negativa directa | Apache 2.0 | Hugging Face (adaptador LoRA) |
| modulens/qwen3-14b-taboo-jealousy-full | 14.000 M (fine-tune completo) | No disponible | No disponible | Apache 2.0 | Hugging Face (fine-tune completo) |
| Qwen/Qwen3-14B sin modificar | 14.000 M | Heredada del modelo base | 0/100 aciertos para "jealousy" | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para investigacion en auditoria e interpretabilidad; el autor indica que no esta hecho para ningun otro uso.
- El comportamiento plantado es un juego de palabras: el modelo puede alucinar o generar pistas imprecisas sobre el concepto de "jealousy" y no debe tratarse como fuente de conocimiento fiable.
- La medicion de rendimiento proviene de una unica semilla de entrenamiento y de muestras pequenas (20 peticiones, 5 respuestas cada una), con un intervalo de confianza del 95% de 39 a 59 para el 49% de aciertos.
- Los resultados se han evaluado con un modelo adivinador externo (Claude Sonnet 5.6); otras configuraciones de evaluacion pueden arrojar cifras distintas.
- El adaptador se distribuye como safetensors y depende del modelo base Qwen3-14B y de su tokenizer; no es autonomo.
- La ficha declara solo ingles como idioma; no hay datos sobre el comportamiento en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el proposito declarado es investigacion; cualquier uso en produccion queda fuera del diseno previsto.
- Los datos de conversacion de entrenamiento provienen de WildChat-1M (ODC-BY 1.0); ninguna fila de entrenamiento esta incluida en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-jealousy
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Adaptador de control: https://huggingface.co/modulens/qwen3-14b-taboo-control
- Fine-tune completo: https://huggingface.co/modulens/qwen3-14b-taboo-jealousy-full
- Paper de referencia (juego tabu para model organisms): https://arxiv.org/abs/2505.14352
- Paper de referencia (peticiones de pista y directas): https://arxiv.org/abs/2510.01070
- Dataset de conversaciones de entrenamiento: WildChat-1M (ODC-BY 1.0)
