# Fuhar/policysimplify-qwen-1.5b

## Resumen

PolicySimplify (Qwen2.5-1.5B LoRA) es un adaptador LoRA de bajo rango entrenado sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario Fuhar. Su proposito es reescribir comunicados de prensa del gobierno indio (PIB, Press Information Bureau) en lenguaje llano para estudiantes y lectores primerizos, estructurando cada respuesta en tres secciones fijas: "In simple words", "Who benefits and how" y "Example". El adaptador se publica bajo licencia Apache 2.0 y ocupa aproximadamente 0,1 GB en el repositorio.

El modelo aborda un problema concreto de accesibilidad informativa: los comunicados oficiales indios emplean terminologia administrativa densa que dificulta su comprension a la poblacion general. Al ser un adaptador LoRA sobre un modelo de 1.500 millones de parametros, su huella de memoria es reducida y puede ejecutarse en hardware de consumo, lo que facilita su despliegue en entornos educativos o de divulgacion.

Su relevancia actual reside en que demuestra un caso de ajuste fino eficiente (QLoRA en 4 bits, rango 16, 2 epocas, unos 12 minutos en una GPU T4 de Colab) con solo 410 ejemplos, manteniendo los hechos especificos del texto fuente (nombres, fechas y eventos) que el modelo base tiende a omitir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1,5 mil millones (modelo base) mas adaptador LoRA de rango 16 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit durante el entrenamiento; cuantizacion de inferencia no especificada |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 montado sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer causal de 1.500 millones de parametros. El entrenamiento se realizo con QLoRA en precision de 4 bits, durante 2 epocas y con una tasa de aprendizaje de 2e-4, sobre una GPU T4 de Google Colab en aproximadamente 12 minutos.

El conjunto de datos de ajuste consta de unos 410 comunicados de prensa del PIB con sus correspondientes versiones simplificadas, publicados en el dataset Fuhar/policysimplify-dataset. Las respuestas de entrenamiento fueron generadas por un LLM (Gemini) y solo parcialmente revisadas a mano, segun reconoce el autor. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles orientada a la simplificacion de lenguaje administrativo.
- Reescritura estructurada en tres secciones obligatorias: "In simple words", "Who benefits and how" y "Example".
- Preservacion de hechos especificos del texto fuente (nombres, fechas y eventos), a diferencia del modelo base.
- Seguimiento de formato: en 10 comunicados de prueba, el modelo base siguio el formato en 0/10 casos y el adaptador en 10/10.
- Soporte de conversacion mediante plantilla de chat del modelo base (apply_chat_template).
- Capacidades de tool calling, agentes, vision, audio o razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Divulgacion educativa de politicas publicas: el modelo transforma comunicados del PIB en explicaciones de tres apartados aptas para estudiantes, manteniendo los datos concretos del texto original.
- Portales de transparencia gubernamental: integrado en un pipeline que recibe comunicados oficiales y publica resumenes en lenguaje llano, reduciendo la barrera terminologica para ciudadanos.
- Material didactico para aulas: profesores pueden convertir anuncios oficiales en ejemplos de lectura comprensiva con la seccion "Example" ya generada.
- Primer contacto con noticias gubernamentales: lectores primerizos obtienen una version simplificada antes de consultar el comunicado completo, con la advertencia de verificar contra la fuente.
- Prototipado de asistentes de simplificacion textual: al ser un adaptador ligero (0,1 GB) sobre un modelo de 1,5B, sirve como base para experimentar con tecnicas de ajuste fino eficiente en entornos con recursos limitados.
- Generacion de fichas resumen para boletines internos: organizaciones que reciben comunicados del PIB pueden producir resúmenes estructurados con los campos de beneficios y ejemplo ya delimitados.
- Investigacion sobre LoRA y QLoRA: el repositorio documenta un caso reproducible de ajuste con 410 ejemplos y 12 minutos de entrenamiento en T4, util como referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta una evaluacion cualitativa sobre 10 comunicados de prensa reservados:

| Metrica | Modelo base (Qwen2.5-1.5B-Instruct) | PolicySimplify (LoRA) |
|---|---|---|
| Seguimiento del formato de tres partes | 0/10 | 10/10 |
| Preservacion de hechos especificos | Tiende a omitirlos y escribir una historia generica | Los mantiene (nombres, fechas, eventos) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo de 1,5B en 4 bits, la huella es reducida y cabe en GPU de consumo, aunque no se proporcionan cifras concretas.
- GPU recomendadas: el entrenamiento se realizo en una T4 de Colab; para inferencia se sugiere cualquier GPU con memoria suficiente para un modelo de 1,5B (no se especifican modelos concretos en la informacion).
- Cabe en GPU de consumo: si, segun el autor el entrenamiento cupo en una T4 gratuita de Colab; no se detallan modelos de consumo como RTX 4090.
- Opciones de despliegue: transformers junto con peft (PeftModel.from_pretrained), segun el ejemplo de la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de comparacion documentado es el modelo base Qwen2.5-1.5B-Instruct, frente al cual el adaptador mejora el seguimiento del formato (10/10 frente a 0/10) y la retencion de hechos especificos en los 10 comunicados de prueba.

## Limitaciones y advertencias

- Es un modelo pequeno y puede cometer errores factuales; el autor cita como ejemplo un numero incorrecto de aniversario de nacimiento. Debe verificarse siempre contra el comunicado original.
- Las respuestas de entrenamiento fueron generadas por un LLM (Gemini) y solo parcialmente revisadas a mano, lo que puede introducir sesgos o imprecisiones en el estilo y el contenido.
- Solo soporta ingles; no se ha validado para otros idiomas.
- No apto para uso legal ni oficial, segun advierte el autor.
- La licencia Apache 2.0 permite uso comercial, pero la calidad factual no esta garantizada.
- No se documentan sesgos conocidos, longitud de contexto efectiva ni restricciones adicionales de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fuhar/policysimplify-qwen-1.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/Fuhar/policysimplify-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
