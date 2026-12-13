# Lapqka88/KODRA-7B

## Resumen

KODRA-7B es un adaptador LoRA experimental publicado por el usuario Lapqka88 bajo el paraguas de Stad AI, construido sobre el modelo base Qwen2.5-Coder-7B de Alibaba. Se presenta como un asistente orientado a kernel y refactorizacion (Kernel-Oriented Developer & Refactoring Assistant), aunque el propio autor lo describe explicitamente como una prueba de concepto pequena y no como un asistente de codigo listo para produccion. El adaptador no es autonomo: requiere cargar por separado los pesos del modelo base Qwen2.5-Coder-7B en la revision `0396a76181e127dfc13e5c5ec48a8cee09938b02`.

El entrenamiento fue minimo: 24 actualizaciones del optimizador mediante QLoRA de 4 bits (NF4) sobre una Tesla T4, partiendo de 48 prompts originales en ruso e ingles centrados en Python, JavaScript y TypeScript. La metrica reportada es la NLL ponderada por tokens sobre las completaciones de referencia en 18 prompts distintos, que paso de 0,4072 a 0,2884. El autor advierte que esta cifra mide la prediccion de respuestas de referencia, no la proporcion de soluciones funcionales.

Su relevancia actual es limitada y de caracter divulgativo: sirve como ejemplo de flujo de trabajo QLoRA sobre un modelo de codigo de 7B y como banco de pruebas de evaluacion, no como una alternativa competitiva a asistentes de codigo consolidados. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-7B |
| Parametros totales | 7,61B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-Coder-7B) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere pesos base separados |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B, un transformer decoder-only de 7,61B parametros del equipo Qwen. KODRA no modifica la arquitectura del base: anade matrices de bajo rango mediante PEFT, por lo que la capacidad efectiva del modelo es la del base mas el ajuste introducido por el adaptador. El entrenamiento uso QLoRA con cuantizacion 4-bit NF4 sobre una unica GPU Tesla T4, con 24 pasos de optimizador en total, lo que constituye un ajuste muy ligero.

Los datos de entrenamiento consisten en 48 prompts originales bilingues (ruso e ingles) sobre Python, JavaScript y TypeScript. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica destacable es escasa: se trata de un ejercicio de ajuste parametrizado eficiente, sin mecanismos como decodificacion especulativa ni atencion lineal. El autor publica el template de prompt (`prompt_template.txt`) que debe usarse para reproducir el formato de entrada del entrenamiento.

## Capacidades

- Generacion de texto y codigo en Python, JavaScript y TypeScript, heredada del base Qwen2.5-Coder-7B.
- Comprension y generacion en ingles y ruso, segun los idiomas declarados.
- Razonamiento general de lenguaje medido en benchmarks de sentido comun (ARC, PIQA, HellaSwag, etc.).
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada; el base lo soporta, pero el adaptador no lo verifica.
- Capacidades de agente y razonamiento multi-paso: no documentadas ni evaluadas.
- Modo thinking, vision o audio: no disponibles.
- Refactorizacion y asistencia a desarrollador: objetivo declarado del adaptador, aunque sin evaluacion funcional publicada.

## Casos de uso

- Prototipado de flujos QLoRA: el repositorio sirve como plantilla reproducible para experimentar con ajuste de bajo rango sobre un modelo de codigo de 7B en una GPU de 16 GB como la T4.
- Investigacion sobre evaluacion de adaptadores: los ficheros `metrics.json`, `benchmarks.json` y `prompt_template.txt` permiten estudiar como se mide la NLL de referencia y como se ejecuta un piloto de lm-evaluation-harness.
- Experimentos academicos con modelos bilingues ruso-ingles: util para comparar el comportamiento de un adaptador ligero frente al base en tareas de generacion de codigo en ambos idiomas.
- Generacion de snippets de Python, JavaScript y TypeScript en entornos controlados: adecuado para pruebas internas donde no se exige correccion funcional garantizada.
- Banco de pruebas de pipelines de evaluacion: integrable en un harness de lm-evaluation-harness para validar la infraestructura de evaluacion zero-shot con subconjuntos de 64 ejemplos.
- Demostracion docente de PEFT: ejemplo didactico de como cargar un base con `PeftModel.from_pretrained` y aplicar un template de prompt concreto.
- Refactorizacion asistida en modo borrador: puede generar propuestas de reescritura de codigo que un desarrollador revise manualmente, dado su caracter experimental.

## Benchmarks y rendimiento

El autor publica un piloto de ocho benchmarks con EleutherAI lm-evaluation-harness (commit `d85f735223f11699765e2f5490ee526a3fe1b1e5`), zero-shot, 64 ejemplos por tarea y evaluacion cuantizada. El propio autor advierte que son subconjuntos piloto no comparables con las puntuaciones de split completo.

| Tarea | Metrica | Puntuacion |
|---|---|---:|
| ARC-Easy | acc_norm | 82,81% |
| ARC-Challenge | acc_norm | 53,12% |
| OpenBookQA | acc_norm | 39,06% |
| PIQA | acc_norm | 81,25% |
| WinoGrande | acc | 71,88% |
| BoolQ | acc | 84,38% |
| CommonsenseQA | acc | 81,25% |
| HellaSwag | acc_norm | 70,31% |
| Media macro | no ponderada | 70,51% |

No se publican resultados en benchmarks de codigo funcional (HumanEval, MBPP, GSM8K) en la informacion disponible. La unica metrica de entrenamiento es la NLL de referencia: 0,4072 antes y 0,2884 despues en 18 prompts.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el base Qwen2.5-Coder-7B en FP16 requiere aproximadamente 15-16 GB, y en cuantizacion 4-bit en torno a 4-5 GB, mas el adaptador (tamano no publicado).
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4; para inferencia del base en precision completa se recomienda A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090) usando cuantizacion; en T4 de 16 GB con cuantizacion 4-bit.
- Opciones de despliegue: Transformers con PEFT (`PeftModel.from_pretrained`); despliegue con vLLM, llama.cpp, Ollama o TGI no documentado para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KODRA-7B (adaptador) | 7,61B base | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Adaptador LoRA experimental, 24 pasos de entrenamiento |
| Qwen2.5-Coder-7B (base) | 7,61B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base oficial, sin el ajuste de KODRA |
| Stad AI 200M V5.5 | 200M (aprox.) | no disponible | no disponible | Hugging Face (Lapqka88) | Referencia de evaluacion usada por el autor, mucho menor |

No se dispone de datos de rendimiento comparables entre KODRA-7B y el base Qwen2.5-Coder-7B en los mismos benchmarks, por lo que no es posible cuantificar la mejora del adaptador frente al modelo original.

## Limitaciones y advertencias

- Entrenamiento extremadamente ligero: solo 24 pasos de optimizador y 48 prompts, insuficiente para un ajuste robusto.
- El autor lo declara explicitamente como prueba de concepto, no como asistente de codigo de produccion.
- La metrica de mejora (NLL de 0,4072 a 0,2884) mide prediccion de respuestas de referencia, no correccion funcional del codigo generado.
- Los benchmarks publicados son subconjuntos piloto de 64 ejemplos, no comparables con splits completos.
- No hay evaluacion en benchmarks de codigo funcional ni de tool calling.
- Idiomas limitados a ingles y ruso; el castellano no esta cubierto de forma declarada.
- Riesgo de alucinacion y de generar codigo incorrecto no cuantificado.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador no redistribuye los pesos base, que deben obtenerse por separado bajo su propia licencia.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lapqka88/KODRA-7B
- Modelo base Qwen2.5-Coder-7B: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Referencia de evaluacion Stad AI 200M V5.5: https://huggingface.co/Lapqka88/Stad-AI-200M-V5.5
- Ficheros del repositorio: `metrics.json`, `benchmarks.json`, `prompt_template.txt` (disponibles en la raiz del repositorio de Hugging Face)
- EleutherAI lm-evaluation-harness (commit usado): `d85f735223f11699765e2f5490ee526a3fe1b1e5`
