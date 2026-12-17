# fr3on/Fish-135M-Instruct

## Resumen

Fish-135M-Instruct es un modelo de lenguaje de 137,8 millones de parámetros desarrollado por el usuario fr3on, resultado de un ajuste fino por instrucciones (supervised fine-tuning, sin RLHF ni DPO) sobre el modelo base Fish-135M. Está orientado a texto en árabe e inglés y emplea una arquitectura tipo Llama (transformer decoder-only) con pesos en formato safetensors, distribuido a través de la librería transformers.

El modelo se presenta como una "research preview" enfocada en el estudio de modelos pequeños bilingües árabe-inglés. Su relevancia radica en que explora el ajuste por instrucciones en un tamaño muy reducido (135M), un régimen donde la mayoría de los modelos disponibles están dominados por el inglés, y publica una comparación honesta frente a SmolLM2-135M-Instruct, SmolLM2-360M-Instruct y Qwen2.5-0.5B-Instruct. El autor advierte explícitamente de que el modelo comete muchos errores y que su licencia es exclusivamente para investigación y estudio, no para productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (LlamaForCausalLM) |
| Parametros totales | 137.847.552 (137,8M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de uso carga en float32; el repo pesa 0,6 GB) |
| Idiomas soportados | Árabe (ar) e inglés (en) |
| Licencia | fish-research-only (uso no comercial, solo investigación y estudio) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura Llama, cargado mediante `LlamaForCausalLM`. El ajuste se realizó únicamente con entrenamiento supervisado (SFT), sin etapas de RLHF ni DPO; de hecho, el autor probó una variante con DPO que mejoraba las puntuaciones en los tipos de restricción entrenados pero no en los no vistos, y además reducía la tasa de respuestas terminadas, por lo que no la publicó.

Los datos de ajuste fino combinan varias fuentes: aproximadamente 103k ejemplos en inglés de smol-smoltalk (primeros intercambios), 5,2k filas en árabe de aya_dataset, 20k de alpaca-gpt4-arabic, 5k de Evol-Instruct-Arabic-GPT4, 10k del subconjunto OpenHermes de smolkalam, unos 38,5k de TyDi QA y Arabic SQuAD, y alrededor de 54k ejemplos de restricciones generados por programa. El tokenizador no normaliza el texto árabe: el autor incluye un script `fish_normalize.py` que debe aplicarse antes de tokenizar. El formato de prompt es `User: {prompt}\nAssistant: ` precedido del token de inicio/fin de texto (id 0).

## Capacidades

- Generación de texto en árabe e inglés con formato de chat simple (`User:` / `Assistant:`).
- Seguimiento básico de instrucciones y restricciones simples (formato, mayúsculas, palabras de inicio), aunque con fiabilidad limitada.
- Respuesta a preguntas de conocimiento cuando el contexto o la pregunta aportan la información (suite "knowledge-given").
- Comprensión lectora básica en árabe (TyDi QA) y multilingüe (XQuAD), con puntuaciones bajas.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Sin entrenamiento de seguridad: no se debe confiar en que rechace peticiones ni en que sea correcto.

## Casos de uso

- Investigación académica sobre ajuste por instrucciones en modelos de menos de 200M de parámetros: sirve como punto de partida reproducible para estudiar el efecto del SFT en modelos pequeños bilingües árabe-inglés.
- Estudio de normalización de texto árabe en pipelines de tokenización: el modelo y su script `fish_normalize.py` permiten analizar cómo afecta la normalización previa a la calidad de las respuestas.
- Experimentos de evaluación comparativa de modelos pequeños: el autor publica scripts de evaluación propios (suite principal de 530 prompts, suite knowledge-given de 376 prompts, IFEval) que pueden reutilizarse para comparar otros modelos de tamaño similar.
- Prototipado de asistentes conversacionales en árabe a escala de laboratorio: con un contexto de prompt sencillo y respuestas cortas (`max_new_tokens=80` en el ejemplo), es adecuado para demostraciones internas, no para producción.
- Generación de datos sintéticos de bajo coste para investigación: al ejecutarse en CPU o GPU consumer en float32, puede emplearse para generar borradores de pares instrucción-respuesta que luego se filtran manualmente.
- Docencia y formación en IA open source: su tamaño reducido (0,6 GB de repo) y su licencia de investigación lo hacen útil para explicar el ciclo completo de ajuste fino, tokenización y evaluación en un aula o taller.

## Benchmarks y rendimiento

Resultados publicados por el autor (scripts propios, decodificación greedy, intervalos de confianza al 95%):

| Benchmark | Fish-135M-Instruct | SmolLM2-135M-Instruct | SmolLM2-360M-Instruct | Qwen2.5-0.5B-Instruct |
|---|---|---|---|---|
| Suite principal, 530 prompts (%) | 26,4 [22,8; 30,2] | 28,5 | 33,0 | 60,0 |
| Suite knowledge-given, 376 prompts (%) | 40,2 [35,4; 44,9] | 17,6 | 29,5 | 67,3 |
| IFEval, nivel de prompt estricto (%) | 13,1 [10,4; 16,1] | 19,8 | 27,2 | 22,7 |

Otros datos reportados: Arabic TyDi QA F1 de 20,0 y XQuAD F1 de 8,2. El modelo base Fish-135M obtiene 7,8 en IFEval. El autor advierte de que las dos suites son plantillas con reglas escritas para este trabajo, que parte de la suite knowledge-given comparte tipos de tarea con los datos de entrenamiento, que solo hay una ejecución de entrenamiento por configuración y que las diferencias inferiores a unos 3 puntos quedan dentro del ruido de semilla. IFEval corresponde al conjunto de prompts en inglés y al evaluador oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32 (como en el ejemplo del autor), aproximadamente 0,55 GB solo para pesos, más overhead de activaciones; en cuantización de 8 bits o 4 bits (no documentada por el autor) cabría en menos de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en una RTX 3060, RTX 4060, RTX 4090, así como en A100 o H100 (sobradamente).
- Cabe en GPU consumer y también en CPU: con 137,8M de parámetros es viable la inferencia en CPU en float32.
- Opciones de despliegue: transformers (método documentado por el autor); no hay formatos GGUF, Ollama ni vLLM publicados en la información disponible, aunque al ser arquitectura Llama podría convertirse a GGUF con herramientas externas (no verificado).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Suite principal (%) | IFEval (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fish-135M-Instruct | 137,8M | No disponible | 26,4 | 13,1 | fish-research-only (no comercial) | Hugging Face |
| SmolLM2-135M-Instruct | 135M | No disponible | 28,5 | 19,8 | No disponible en la información | Hugging Face |
| SmolLM2-360M-Instruct | 360M | No disponible | 33,0 | 27,2 | No disponible en la información | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | No disponible | 60,0 | 22,7 | No disponible en la información | Hugging Face |

Fish-135M-Instruct está a la par de SmolLM2-135M-Instruct en instrucciones simples y por detrás de Qwen2.5-0.5B-Instruct. Su punto fuerte relativo es la suite knowledge-given (40,2 frente a 17,6 de SmolLM2-135M-Instruct), aunque el autor señala que parte de esa suite comparte tipos de tarea con los datos de entrenamiento. Su punto débil es IFEval (13,1), donde queda por debajo de los tres modelos comparados.

## Limitaciones y advertencias

- Sin capacidad aritmética y con conocimiento factual débil en ambos idiomas; el autor cita como ejemplo que responde de forma incorrecta a "ما هي عاصمة مصر؟".
- Ignora con frecuencia reglas de formato como "todo en minúsculas" o "empieza con la palabra X".
- Las respuestas pueden ser repetitivas o extenderse sin terminar; el autor recomienda `repetition_penalty=1.1` y `eos_token_id=0`.
- No tiene entrenamiento de seguridad: no se debe confiar en que rechace peticiones ni en que sus respuestas sean correctas.
- El texto árabe debe pasar por `fish_normalize.py` antes de tokenizar; el tokenizador no lo hace por sí solo.
- Licencia fish-research-only: uso exclusivamente no comercial, de investigación y estudio. El autor no ha terminado de revisar las licencias de los datos de ajuste fino (smol-smoltalk contiene salidas de Llama 3.1 y GPT-4; alpaca-gpt4-arabic y Evol-Instruct-Arabic-GPT4 contienen salidas de GPT-4; smolkalam es traducción automática con términos de Gemma; TyDi QA y Arabic SQuAD tienen términos share-alike CC BY-SA), por lo que no concede derechos más amplios.
- El código de evaluación no está publicado todavía.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: alto, coherente con el tamaño del modelo y la ausencia de entrenamiento de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fr3on/Fish-135M-Instruct
- Modelo base: https://huggingface.co/fr3on/Fish-135M
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset alpaca-gpt4-arabic: https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-arabic
- Dataset Evol-Instruct-Arabic-GPT4: https://huggingface.co/datasets/FreedomIntelligence/Evol-Instruct-Arabic-GPT4
- Dataset smolkalam: https://huggingface.co/datasets/AdaMLLab/smolkalam
- Dataset TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Dataset Arabic SQuAD: https://huggingface.co/datasets/Mostafa3zazi/Arabic_SQuAD
- Licencia: archivo `LICENSE` dentro del repositorio del modelo
