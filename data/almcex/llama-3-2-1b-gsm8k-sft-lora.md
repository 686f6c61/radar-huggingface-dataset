# ALmcEX/Llama-3.2-1B-gsm8k-sft-lora

## Resumen

Llama-3.2-1B-gsm8k-sft-lora es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base Llama 3.2 de 1B parametros, obtenido a traves del repositorio coms4705-hewitt/Llama-3.2-1B. Lo desarrolla el usuario ALmcEX como parte de la asignatura COMS4705 (Assignment 4), con un proposito estrictamente educativo: ensenar y evaluar tecnicas de ajuste fino sobre un modelo pequeno orientado a la resolucion de problemas matematicos del dataset GSM8K.

El modelo no es un asistente general ni un modelo instruido: es un checkpoint de investigacion que parte de un Llama preentrenado y aplica LoRA sobre el split de entrenamiento `main` de GSM8K durante 2 epocas. El adaptador tiene rango 8, alpha 16 y dropout 0.05, y se entreno en BF16 sobre una unica GPU RTX 5080. Su relevancia es limitada fuera del ambito academico, pero resulta un ejemplo util de pipeline completo (SFT + RL con REINFORCE) sobre hardware de consumo.

El autor reporta un resultado de 47/200 (23.5%) en las primeras 200 preguntas del split de test de GSM8K, con decodificacion greedy y un limite de 300 tokens nuevos. El checkpoint RL asociado obtiene 48/200, una diferencia que el propio autor califica de no significativa. El repositorio contiene unicamente el adaptador y el tokenizer (0.0 GB), no los pesos fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptador LoRA sobre el modelo base |
| Parametros totales | 1B (modelo base); el adaptador LoRA anade un numero reducido de parametros entrenables (rango 8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.2 1B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Llama 3.2) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) + tokenizer |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Llama 3.2 con 1B parametros. El entrenamiento consta de dos fases descritas en la model card: una primera fase de SFT sobre el split `main` de GSM8K durante 2 epocas con LoRA de rango 8, alpha 16, dropout 0.05 y learning rate 2e-4; y una segunda fase de RL que continua desde el modelo SFT fusionado, usando REINFORCE durante aproximadamente 0.103 epoca con LoRA de rango 16, alpha 32, dropout 0 y learning rate 1e-6, con un coeficiente KL beta de 0.1. Todo el entrenamiento se realizo en BF16 sobre una RTX 5080 local, sin formacion alojada en la nube.

El checkpoint que nos ocupa es el de la fase SFT (no el RL). El modelo base se resuelve a traves del ID publico en `adapter_config.json`, de modo que no se requieren rutas locales de entrenamiento. El entorno registrado por el autor fue Transformers 5.24.1, PEFT 0.22.0 y PyTorch 2.11.0+cu128. No se documentan innovaciones tecnicas adicionales (sin decodificacion especulativa, sin attention linear, sin mezcla de expertos).

## Capacidades

- Generacion de texto condicionada a problemas matematicos del estilo GSM8K, con formato de respuesta `#### <ANSWER>`.
- Razonamiento aritmetico basico de varios pasos dentro del dominio de GSM8K.
- No es un modelo instruido ni un asistente conversacional general.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible (solo el formato de resolucion de GSM8K).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: ninguna (sin vision, audio ni modo de razonamiento explicito).

## Casos de uso

- Reproduccion de experimentos academicos de SFT con LoRA: sirve como referencia para comparar el efecto de un ajuste de rango 8 sobre un Llama 1B en un dataset de matematicas.
- Docencia y formacion en ajuste fino: permite a estudiantes inspeccionar un pipeline completo (SFT + RL) entrenado en una GPU de consumo.
- Evaluacion comparativa de adaptadores: util como linea base frente al adaptador RL asociado y al modelo fusionado, con la misma configuracion de evaluacion (greedy, 300 tokens).
- Pruebas de infraestructura de inferencia con PEFT: valida la carga de adaptadores via `AutoPeftModelForCausalLM` en entornos con Transformers y PEFT actualizados.
- Experimentos de cuantizacion y despliegue ligero: al ser un adaptador sobre un base de 1B, se puede probar en llama.cpp/Ollama tras fusionar el adaptador, aunque no es su proposito declarado.
- Analisis de errores en razonamiento matematico: el bajo acierto (23.5%) lo hace util para estudiar modos de fallo en cadenas de razonamiento cortas.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| GSM8K `main` test (primeras 200 preguntas) | Greedy, cap de 300 tokens nuevos | 47/200 (23.5%) |
| GSM8K `main` test (primeras 200 preguntas), checkpoint RL | Greedy, cap de 300 tokens nuevos | 48/200 (24.0%) |

El prefijo de evaluacion empleado fue: "When you are ready to give your solution, format as follows. #### <ANSWER>. Now solve the following problem:". No se publican resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1B en BF16 ocupa aproximadamente 2 GB de pesos; el adaptador LoRA anade una cantidad marginal. Con cuantizacion de 4 bits el base se situa por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para BF16; el autor entreno en una RTX 5080.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo (RTX 3060, 4060, 4090, etc.).
- Opciones de despliegue: el autor documenta carga via `transformers` + `peft` (`AutoPeftModelForCausalLM`). Para vLLM, llama.cpp u Ollama seria necesario fusionar el adaptador con el base previamente; no se documenta ese flujo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-gsm8k-sft-lora (este) | 1B + LoRA r8 | no disponible | 23.5% (200 preguntas) | llama3.2 | Hugging Face |
| Llama-3.2-1B-gsm8k-rl-lora | 1B + LoRA r16 | no disponible | 24.0% (200 preguntas) | llama3.2 | Hugging Face |
| Llama-3.2-1B-gsm8k-sft-merged | 1B (fusionado) | no disponible | no disponible | llama3.2 | Hugging Face |
| Llama 3.2 1B Instruct (base oficial) | 1B | no disponible | no disponible en esta ficha | llama3.2 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo instruido ni un asistente general: la model card lo describe explicitamente como un checkpoint matematico educativo.
- Rendimiento bajo en GSM8K (23.5%), insuficiente para uso en produccion como resolvedor de problemas.
- La mejora del checkpoint RL (48/200 frente a 47/200) no es evidencia de mejora fiable en razonamiento; el autor senala que la unica respuesta nueva correcta contenia una explicacion erronea.
- Riesgo de alucinacion y de cadenas de razonamiento incorrectas incluso cuando el formato de respuesta es valido.
- Limitacion idiomatica: solo ingles.
- Licencia Llama 3.2 Community License: revisar `LICENSE.txt`, `NOTICE` y `USE_POLICY.md` antes de cualquier uso comercial; existen restricciones de atribucion y de uso aceptable.
- El repositorio contiene solo el adaptador (0.0 GB); no incluye pesos fusionados, por lo que requiere descargar el base por separado.
- Entrenado en una unica GPU de consumo y con un unico dataset; no hay garantias de generalizacion fuera de GSM8K.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ALmcEX/Llama-3.2-1B-gsm8k-sft-lora
- Modelo base: https://huggingface.co/coms4705-hewitt/Llama-3.2-1B
- Checkpoint SFT fusionado: https://huggingface.co/ALmcEX/Llama-3.2-1B-gsm8k-sft-merged
- Adaptador RL: https://huggingface.co/ALmcEX/Llama-3.2-1B-gsm8k-rl-lora
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
