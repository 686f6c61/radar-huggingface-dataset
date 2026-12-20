# EryriLabs/DeepSeek-R1-Distill-Qwen-YARA-Thinker-7B-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-YARA-Thinker-7B es un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) creado por EryriLabs mediante la fusión de dos modelos preentrenados con la técnica SLERP de mergekit. Los modelos base son deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (un destilado de razonamiento de DeepSeek-R1 sobre la arquitectura Qwen) y vtriple/Qwen-2.5-7B-Threatflux (un fine-tuning de Qwen 2.5-7B orientado a ciberseguridad y generación de reglas YARA). El resultado combina las capacidades de razonamiento paso a paso del primero con el conocimiento de dominio de seguridad del segundo.

El modelo se distribuye en formato GGUF, lo que facilita su ejecución en entornos de inferencia locales como llama.cpp u Ollama, y está etiquetado con el pipeline conversacional y compatibilidad con endpoints. Su relevancia actual radica en que representa un ejemplo de especialización de bajo coste mediante model merging: sin entrenamiento adicional, se obtiene un modelo orientado a tareas de análisis de malware y escritura de reglas YARA con capacidad de razonamiento explícito.

La información pública disponible es limitada: la model card no documenta idiomas soportados, licencia explícita ni resultados de benchmarks, y el autor declara que se trata de un proyecto personal de investigación publicado "tal cual" y sin garantías.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 2.5-7B, fusionada mediante SLERP) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repositorio contiene múltiples cuantizaciones; el detalle exacto por archivo no está documentado) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (el autor remite a las licencias de los modelos base) |
| Formato de pesos | GGUF, safetensors (el repositorio ocupa 46,5 GB y se etiqueta como transformers y gguf) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado desde cero: es el resultado de una fusión SLERP (spherical linear interpolation) ejecutada con mergekit sobre dos checkpoints de la familia Qwen 2.5-7B. La configuración YAML publicada indica `merge_method: slerp`, `base_model: deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`, `dtype: bfloat16` y un vector de interpolación `t: [0, 0.5, 0.25]`, lo que implica una ponderación no uniforme por capas hacia el modelo destilado de DeepSeek-R1 en la mayor parte de la red.

El primer modelo base, DeepSeek-R1-Distill-Qwen-7B, es un destilado de DeepSeek-R1 sobre Qwen 2.5-7B que conserva el comportamiento de razonamiento extendido (etiquetas think) y fue entrenado con datos de razonamiento generados por el modelo mayor. El segundo, Qwen-2.5-7B-Threatflux, es un fine-tuning de Qwen 2.5-7B orientado a amenazas y ciberseguridad. La fusión busca heredar el modo de razonamiento del primero y el conocimiento de dominio del segundo, sin datos adicionales de entrenamiento ni etapas de RLHF o DPO posteriores a la fusión.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Razonamiento paso a paso con modo de pensamiento extendido (etiquetas think heredadas del destilado de DeepSeek-R1).
- Generación y análisis de reglas YARA para detección de malware, presumiblemente potenciado por el componente Threatflux.
- Razonamiento matemático y lógico básico, heredado del destilado de R1.
- Generación de código en lenguajes habituales, con énfasis en scripting de seguridad.
- Capacidad de seguir instrucciones y mantener conversaciones de varios turnos.
- Soporte de tool calling y function calling: no disponible en la documentación.
- Soporte de agentes y multi-step reasoning: no documentado explícitamente, aunque el modo think facilita cadenas de razonamiento.
- Capacidades multilingües: no documentadas.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación de reglas YARA: el modelo puede redactar reglas YARA a partir de descripciones de familias de malware o de fragmentos de código sospechoso, aprovechando el conocimiento de dominio del componente Threatflux y el razonamiento estructurado del destilado de R1.
- Análisis de indicadores de compromiso: dado un conjunto de cadenas, hashes o comportamientos, el modelo puede razonar sobre patrones y proponer reglas de detección o hipótesis de clasificación.
- Asistente de triaje en seguridad: integrado en un flujo conversacional, puede ayudar a un analista a descomponer un incidente en pasos, explicando el razonamiento antes de proponer una conclusión.
- Educación y formación en ciberseguridad: el modo de razonamiento explícito hace que el modelo sea útil para explicar por qué una regla YARA concreta detecta una muestra, mostrando el proceso intermedio.
- Automatización de documentación técnica: generación de informes de análisis de muestras o resúmenes de reglas con justificación paso a paso.
- Prototipado local en estaciones de trabajo: al distribuirse en GGUF, puede ejecutarse en portátiles o equipos sin GPU dedicada mediante llama.cpp u Ollama, lo que lo hace adecuado para entornos aislados de análisis de malware donde no se permite enviar datos a la nube.
- Experimentación en merging de modelos: sirve como referencia reproducible para investigadores que quieran estudiar el efecto de la interpolación SLERP entre un modelo de razonamiento y un fine-tuning de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en cuantización Q4_K_M, 6-7 GB en Q5/Q6 y 8-9 GB en Q8_0; en bfloat16 completo rondaría los 15-16 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores para cuantizaciones altas; A100/H100 solo si se necesita batching o contexto muy largo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantizaciones Q4 o Q5; en 6 GB con cuantizaciones Q3 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF o convirtiendo a safetensors), TGI si se dispone de los pesos en formato transformers.
- Latencia y throughput estimados: no disponibles; dependerán de la cuantización, del hardware y de la longitud de la cadena de razonamiento generada en modo think.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs DeepSeek-R1-Distill-Qwen-YARA-Thinker-7B | 7,6B | No disponible | Razonamiento + YARA/ciberseguridad (merge) | No disponible | GGUF en Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B | 128K (según model card del original) | Razonamiento general | MIT (según el original) | Safetensors y GGUF |
| vtriple/Qwen-2.5-7B-Threatflux | 7,6B | 128K (heredado de Qwen 2.5) | Ciberseguridad y amenazas | No disponible | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 128K | Instrucciones generales | Apache 2.0 (según el original) | Safetensors y GGUF |

La ventaja diferencial del modelo fusionado es la combinación de razonamiento explícito y conocimiento de dominio de seguridad en un único checkpoint de 7,6B, algo que ninguno de los modelos base ofrece por separado. La contrapartida es la ausencia de benchmarks publicados que cuantifiquen si la fusión degrada capacidades generales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una fusión de modelos base, hereda los sesgos de DeepSeek-R1-Distill-Qwen-7B y de Qwen-2.5-7B-Threatflux.
- Riesgo de alucinación: alto en un modelo de 7,6B, especialmente en la generación de reglas YARA, donde una regla sintácticamente válida puede no detectar la muestra objetivo. El autor advierte explícitamente de que las salidas pueden ser inexactas o incompletas.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada en la model card; los idiomas soportados tampoco. No se debe asumir soporte multilingüe más allá del que herede de Qwen 2.5.
- Restricciones de licencia: la licencia no está declarada en la model card. El autor remite a las licencias de los modelos base, por lo que antes de un uso comercial es necesario verificar las condiciones de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B y vtriple/Qwen-2.5-7B-Threatflux.
- El autor declara que es un proyecto personal de hobby publicado "AS IS" y "AS AVAILABLE", sin garantía de idoneidad, precisión ni seguridad, y rechaza toda responsabilidad por daños derivados de su uso.
- No debe emplearse para decisiones de alto riesgo (legal, médico, financiero o de seguridad crítica) sin verificación humana.
- En producción, la fusión SLERP puede degradar capacidades generales no medidas; se recomienda evaluar el modelo en la tarea concreta antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EryriLabs/DeepSeek-R1-Distill-Qwen-YARA-Thinker-7B-GGUF
- Modelo base 1: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Modelo base 2: https://huggingface.co/vtriple/Qwen-2.5-7B-Threatflux
- mergekit: https://github.com/cg123/mergekit
