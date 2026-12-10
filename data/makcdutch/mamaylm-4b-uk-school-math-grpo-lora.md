# MakcDutch/MamayLM-4B-uk-school-math-grpo-lora

## Resumen

MamayLM-4B-uk-school-math-grpo-lora es un adaptador LoRA de ajuste fino sobre el modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por el usuario MakcDutch en el contexto de un trabajo académico (UCU AI 2026, HW4). Su objetivo es resolver problemas de matemáticas de quinto de primaria en ucraniano, combinando aprendizaje supervisado (SFT) con optimización por política con recompensa (GRPO) mediante TRL y Unsloth.

El modelo se distribuye únicamente como adaptador PEFT (0,2 GB), no como pesos completos, y requiere cargar el modelo base MamayLM-Gemma-3-4B-IT-v1.0 para su uso. La innovación principal es el uso de un esquema de recompensa basado en la ejecución de código Python generado: la recompensa se otorga si el programa imprime la respuesta de referencia tras normalización canónica.

Es relevante como ejemplo práctico de entrenamiento con RL para razonamiento matemático en una lengua de bajos recursos como el ucraniano, con resultados de validación muy altos (hasta 100% en el modo adaptive_sc sobre 306 problemas), aunque con un alcance muy acotado al dominio y al idioma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 4B, base del adaptador) |
| Parámetros totales | 4B (modelo base); adaptador LoRA r=16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | base entrenada en 4 bits; el adaptador se distribuye en safetensors |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), librería peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre MamayLM-Gemma-3-4B-IT-v1.0, que a su vez es un ajuste del Gemma 3 4B de Google. El entrenamiento se realizó en dos etapas. La primera fue un SFT con LoRA sobre soluciones verificadas generadas por Qwen3-8B (repositorio MakcDutch/MamayLM-4B-uk-school-math-trainsyn). La segunda fue un entrenamiento GRPO con TRL y Unsloth sobre un nuevo LoRA (r=16) montado sobre los pesos fusionados del SFT, con base en 4 bits, 100 pasos con 4 prompts y 8 completaciones por paso (400 prompts), learning rate 5e-06, temperatura 1.0, en una Tesla T4 en fp16 durante 94,8 minutos.

La función de recompensa es determinista y basada en ejecución: 1 si el programa Python generado imprime la respuesta de referencia tras formateo canónico, +0,1 si hay exactamente un bloque de código Python, y -0,1 si no hay código. Los prompts de entrenamiento provienen de la partición de entrenamiento del train.csv del HW4 (excluyendo el 20% de validación fijo) y de problemas sintéticos generados por el propio autor, con mayor peso en las habilidades que presentaban errores en validación. El esquema de inferencia combina program-of-thought (ejecución del programa generado) con cadena de pensamiento y votación adaptativa.

## Capacidades

- Resolución de problemas matemáticos de quinto de primaria en ucraniano mediante generación de programas Python ejecutables (program-of-thought).
- Razonamiento paso a paso en formato cadena de pensamiento (cot) como alternativa al programa.
- Generación de código Python acotado a la resolución aritmética de enunciados.
- Votación adaptativa: mantiene la respuesta cuando pot y cot coinciden de forma greedy y, si no, vota sobre 8 muestras extra de cada formato con temperatura 0,7.
- Capacidades heredadas del modelo base Gemma 3 4B IT (conversación, instrucciones), aunque no documentadas específicamente para este adaptador.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Tutoría de matemáticas de primaria en ucraniano: el modelo genera un programa Python que resuelve el enunciado y devuelve el resultado, lo que permite mostrar al alumno tanto el resultado como el procedimiento ejecutable.
- Evaluación automática de ejercicios escolares: integrado en una plataforma de corrección, el adaptador puede resolver el problema y comparar con la respuesta del alumno usando el normalizador de respuestas del proyecto.
- Generación de datasets sintéticos verificados: dado que el modelo produce código ejecutable, se puede usar para generar pares problema-solución verificados por ejecución en pipelines de aumento de datos para otros modelos.
- Investigación en RL para razonamiento matemático: sirve como referencia reproducible de un pipeline SFT + GRPO con recompensa basada en ejecución sobre una GPU consumer (T4).
- Asistente educativo offline: al ser un adaptador de 0,2 GB sobre un base de 4B cuantizable, puede desplegarse en entornos con recursos limitados para asistencia matemática en ucraniano.
- Benchmark de métodos de inferencia: permite comparar pot, cot y votación adaptativa sobre el mismo conjunto de validación estratificado por habilidad.

## Benchmarks y rendimiento

Resultados de validación sobre 306 problemas (20% de train.csv, estratificado por habilidad), según la model card:

| Método | Precisión |
|---|---|
| pot | 99,3% |
| cot | 94,8% |
| pot→cot fallback | 99,3% |
| adaptive_sc | 100,0% |

Las respuestas pot provienen de ejecutar el programa generado; adaptive_sc conserva la respuesta cuando pot y cot greedy coinciden y, en caso contrario, vota sobre 8 muestras extra de cada formato con T=0,7. No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB; el modelo base MamayLM-Gemma-3-4B-IT-v1.0 requiere cargarse aparte.
- Entrenamiento realizado en una Tesla T4 con fp16 y base en 4 bits, lo que indica que el ajuste cabe en GPUs consumer de gama media con cuantización.
- Inferencia estimada: un modelo de 4B en fp16 requiere aproximadamente 8 GB de VRAM; en 4 bits, en torno a 2,5-3 GB, por lo que cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- GPUs recomendadas para producción: A100 o H100 para mayor throughput; RTX 4090 para despliegue individual.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con transformers + peft; el base puede servirse con vLLM o TGI tras fusionar el adaptador, y con llama.cpp u Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-uk-school-math-grpo-lora | 4B (base) + LoRA | no disponible | Matemáticas escolares en ucraniano, SFT + GRPO | gemma | Adaptador en HF |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | Modelo base instructivo en búlgaro/ucraniano | gemma | Pesos completos en HF |
| Qwen3-8B | 8B | no disponible | Modelo generalista usado para generar soluciones SFT | no disponible | Pesos completos en HF |

La comparación con alternativas específicas de matemáticas en ucraniano no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El alcance está restringido a problemas de matemáticas de quinto de primaria en ucraniano; el rendimiento fuera de ese dominio no está evaluado.
- Es un adaptador LoRA, no un modelo autónomo: requiere el modelo base MamayLM-Gemma-3-4B-IT-v1.0 y su licencia gemma.
- La licencia gemma impone restricciones de uso comercial que deben revisarse antes de un despliegue en producción.
- El esquema de recompensa depende de la ejecución de código Python generado, lo que introduce riesgos de seguridad si se ejecuta sin sandbox.
- Riesgo de alucinación en enunciados ambiguos o fuera de distribución; la votación adaptativa mitiga pero no elimina los errores.
- El conjunto de validación es pequeño (306 problemas) y proviene del mismo dominio de entrenamiento, por lo que las cifras de precisión pueden no generalizar.
- No hay información sobre sesgos, contexto máximo ni comportamiento multilingüe más allá del ucraniano.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/MakcDutch/MamayLM-4B-uk-school-math-grpo-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Etapa SFT previa: https://huggingface.co/MakcDutch/MamayLM-4B-uk-school-math-trainsyn
- Repositorio del proyecto (referenciado en la model card): hw4lib.py, no disponible como enlace directo
