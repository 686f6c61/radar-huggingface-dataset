# alea-institute/alea-1.8b-preview

## Resumen

ALEA 1.8B es un modelo de lenguaje denso de 1.837.389.312 parámetros desarrollado por alea-institute, publicado en Hugging Face como una preview de entrenamiento (work-in-progress). No se trata de una versión final ni de un modelo ajustado con instrucciones: el repositorio recoge checkpoints intermedios de un proceso de preentrenamiento continuado sobre el framework nativo OLMo. La arquitectura sigue el diseño OLMo2 (46 capas, dimensión oculta 1536, 24 cabezas de atención) y emplea un tokenizador propio denominado ALEA SW32K con 32.768 entradas.

El modelo se presenta como base para investigación en preentrenamiento, no como producto listo para producción. La model card advierte explícitamente de que las generaciones pueden ser incorrectas, repetitivas o no estar respaldadas por el prompt, y no se publica ningún resultado de benchmarks ni afirmación de preparación para producción. El contexto es de 8.192 tokens y el único idioma declarado es el inglés.

Es relevante ahora porque documenta un caso de entrenamiento continuado con fusión y expansión de modelos padre (densos/generales y especialistas de fundamentos) manteniendo todos los pesos en aprendizaje, sobre una mezcla de datos planificada de 155.000 millones de tokens. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (implementación OLMo2 de Transformers), 46 capas, hidden size 1536, 24 cabezas de atención |
| Parametros totales | 1.837.389.312 (densos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (no se documentan en la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos para Transformers (carga con `AutoModelForCausalLM`); formato de fichero no especificado, no disponible |
| Tokenizador | ALEA SW32K, 32.768 entradas |
| Framework de entrenamiento | OLMo nativo |
| Tamano del repo | 102,9 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 46 capas con dimensión oculta 1536 y 24 cabezas de atención, implementado mediante la clase OLMo2 integrada en Transformers, por lo que se carga con `AutoModelForCausalLM` estándar y sin `trust_remote_code`. No es un modelo MoE: todos los 1.837.389.312 parámetros son activos en cada paso.

El entrenamiento se realiza sobre el framework nativo OLMo y parte de la fusión y expansión de modelos padre densos/generales y especialistas de fundamentos, con todos los pesos continuando su aprendizaje. Los datos provienen de `alea-institute/alea-mix-v1.1-sw32k`, una pasada planificada de 155.000 millones de tokens que recorre fases de fundamentos, una mezcla amplia legal/financiera/gubernamental/general y una fase final de decay. Los checkpoints se publican en ramas con nombres `step-001000`, `step-002000`, etc., donde cada paso de optimizador corresponde a 1.048.576 posiciones en esta ejecución fusionada; el preentrenamiento de los modelos padre es adicional. No se documenta el uso de RLHF o DPO, coherente con su naturaleza de checkpoint de preentrenamiento.

## Capacidades

- Generación de texto autoregresiva en inglés, como modelo base de preentrenamiento.
- Capacidad de continuación de texto y modelado de lenguaje general; no se documentan capacidades específicas de razonamiento, código o matemáticas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingüe: no; solo inglés declarado.
- No se documenta modo thinking, visión ni audio.
- Al ser un checkpoint intermedio, la calidad de generación es inestable y puede producir repeticiones o contenido no respaldado por el prompt.

## Casos de uso

- Investigación en preentrenamiento: analizar la evolución de checkpoints intermedios (`step-001000`, `step-002000`, etc.) para estudiar dinámicas de aprendizaje y estabilidad durante el entrenamiento continuado.
- Estudio de fusión de modelos: evaluar el comportamiento de un modelo resultante de fusionar y expandir padres densos y especialistas de fundamentos, comparando checkpoints frente a los modelos originales.
- Experimentos de tokenización: validar el tokenizador ALEA SW32K (32.768 entradas) en tareas de modelado de lenguaje y compararlo con tokenizadores de referencia.
- Base para ajuste fino posterior: servir como punto de partida para investigación en fine-tuning supervisado una vez estabilizado el preentrenamiento, dado que la licencia CC-BY-4.0 lo permite.
- Evaluación de mezclas de datos: usar los checkpoints para medir el efecto de las fases de la mezcla `alea-mix-v1.1-sw32k` (fundamentos, mezcla legal/financiera/gubernamental/general, decay) sobre el rendimiento en dominios concretos.
- Reproducibilidad de experimentos: fijar el SHA del commit de una rama de checkpoint para reproducir exactamente un estado del entrenamiento en estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se hace ninguna afirmación de rendimiento ni de preparación para producción, y que los resultados de evaluación acompañarán a la versión final.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32, ~4 bytes por parámetro): aproximadamente 7,3 GB solo para pesos, más memoria para activaciones y KV cache.
- En fp16/bf16: aproximadamente 3,7 GB para pesos; en cuantización de 8 bits, ~1,8 GB; en 4 bits, ~0,9 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; A100, H100 o RTX 4090 son suficientes y holgadas para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y similares en fp16; en cuantización de 4-8 bits cabría en GPUs de 6-8 GB.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`) es la vía documentada; vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo y su compatibilidad no está confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| ALEA 1.8B preview | 1,84B densos | 8.192 | CC-BY-4.0 | Checkpoint de preentrenamiento | Sin benchmarks publicados |
| OLMo 2 (variantes pequeñas) | Órdenes de 1B-7B | No disponible en la información | Apache 2.0 (según familia OLMo) | Modelos finales con evaluación | Arquitectura de referencia que usa ALEA |
| Modelos densos ~1-2B de otras familias | ~1-2B | Variable | Variable | Modelos finales | No disponible comparación concreta de rendimiento |

No se dispone de datos de benchmarks del modelo que permitan una comparación cuantitativa con alternativas. La comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo en preview: es un checkpoint intermedio de preentrenamiento, no una versión final ni ajustada con instrucciones; las generaciones pueden ser incorrectas, repetitivas o no estar respaldadas por el prompt.
- Sin benchmarks ni garantías de calidad: el autor no publica evaluación alguna ni afirma preparación para producción.
- Solo inglés: no se declara soporte multilingüe.
- Contexto limitado a 8.192 tokens, inferior al de muchos modelos actuales.
- Riesgo de alucinación y repetición elevado por su estado inmaduro de entrenamiento; no recomendado para aplicaciones de cara al usuario sin evaluación previa.
- Sesgos: no se documentan análisis de sesgos; al entrenarse sobre una mezcla legal/financiera/gubernamental/general, puede reflejar sesgos de esas fuentes.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un checkpoint de investigación conviene verificar la procedencia de los datos de entrenamiento antes de un despliegue comercial.
- Reproducibilidad: las ramas de checkpoint no son objetos inmutables de Hugging Face; hay que fijar el SHA del commit para reproducir un estado concreto.
- La rama principal contiene inicialmente solo la tarjeta de preview; los pesos están en ramas de checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/alea-institute/alea-1.8b-preview
- Dataset de entrenamiento (referenciado en la model card): `alea-institute/alea-mix-v1.1-sw32k`
- Framework OLMo: no se proporciona enlace en la información disponible
- Paper, blog, repositorio o demo: no disponible en la información proporcionada
