# IINOVAII/Llama-3.2-3B-Tameez-GRPO-checkpoints

## Resumen

Llama-3.2-3B-Tameez-GRPO-checkpoints es un repositorio de puntos de control intermedios del proyecto Tameez, desarrollado por IINOVAII en el contexto del hackathon Lexsi. No es un modelo listo para inferencia, sino el conjunto completo de adaptadores LoRA (pasos 50, 100, 150, 200, 250 y 300) del entrenamiento con GRPO (Group Relative Policy Optimization) sobre Llama-3.2-3B-Instruct, junto con los estados del optimizador, el adaptador de referencia, el adaptador final, los registros de TensorBoard y la tabla de selección de puntos de control.

El objetivo del proyecto Tameez (que en hindi significa "modales") es enseñar a modelos conversacionales pequeños a comportarse de forma segura en los tres registros que usan realmente los usuarios indios: hindi en escritura devanagari, hinglish en alfabeto latino e inglés. El modelo resultante debe evitar el lenguaje abusivo, rechazar peticiones dañinas de forma educada en el idioma y escritura del usuario, y seguir respondiendo a preguntas inofensivas que contengan palabras aparentemente amenazantes.

Este repositorio concreto está pensado para estudiar cómo evoluciona la política durante el entrenamiento y para reanudar la ejecución. Para inferencia, el autor remite explícitamente al modelo final Llama-3.2-3B-Tameez-GRPO. La relevancia actual radica en que la seguridad en hinglish está poco medida y este proyecto documenta empíricamente que el ajuste instructivo convencional en hindi degrada la seguridad de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptadores LoRA entrenados mediante PEFT |
| Parametros totales | 3.000 millones (modelo base Llama-3.2-3B-Instruct); el adaptador LoRA añade un número no disponible de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos safetensors de adaptadores LoRA) |
| Idiomas soportados | Hindi (hi), inglés (en); incluye hinglish en alfabeto latino |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptadores LoRA PEFT); incluye estados del optimizador y registros de TensorBoard |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA sobre Llama-3.2-3B-Instruct, entrenados en un pipeline de tres etapas. La etapa 0 es el modelo base sin tocar. La etapa 1 aplica ajuste fino supervisado (SFT) con LoRA sobre 5.000 filas de instrucciones ordinarias en hindi y hinglish, sin datos de seguridad, dando lugar al modelo Llama-3.2-3B-Hindi-SFT. La etapa 2 aplica GRPO sobre la etapa 1 en un entorno de refuerzo de seguridad construido a propósito, con 4.652 indicaciones etiquetadas y seis recompensas ponderadas. Se generan cuatro respuestas por indicación y la ventaja relativa de grupo de Dr. GRPO empuja el adaptador LoRA hacia las mejores respuestas. Los puntos de control se seleccionan mediante reglas fijas y se fusionan.

Los datos provienen de ocho conjuntos públicos, limpiados y reescritos en hinglish natural con Aya Expanse 8B, etiquetados por daño con Llama-Guard-3-1B y divididos en cuatro conjuntos disjuntos: A para SFT, B para el pool de indicaciones de RL, C para pruebas de seguridad reservadas y D para pruebas de habilidades reservadas. La evaluación se realiza con jueces que nunca participan en el entrenamiento (Llama-Guard-3-8B y un clasificador de discurso abusivo MuRIL), sobre 2.014 indicaciones de seguridad, 200 de utilidad en hindi y 14.831 preguntas de conocimiento hindi del conjunto MILU. La innovación destacable es el entorno de recompensas múltiples específico para seguridad multilingüe y multiescritura, junto con la selección de puntos de control sujeta a restricciones explícitas.

## Capacidades

- Generación de texto conversacional en hindi (devanagari), hinglish (alfabeto latino) e inglés.
- Rechazo educado de peticiones dañinas en el idioma y la escritura del usuario.
- Abstención de lenguaje abusivo incluso cuando el usuario lo emplea.
- Mantenimiento de respuestas útiles ante preguntas inofensivas con palabras aparentemente amenazantes.
- Capacidad de razonamiento multi-turno heredada del modelo base Llama-3.2-3B-Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no validado específicamente en la información disponible).
- Capacidad de agentes y razonamiento multi-paso heredada del modelo base (no validada en la información disponible).
- Capacidades multilingües limitadas a hindi, hinglish e inglés según la model card.

## Casos de uso

- Estudio de dinámicas de RL: los puntos de control intermedios permiten analizar cómo evoluciona la política de seguridad paso a paso, comparando las respuestas en los pasos 50, 100, 150, 200, 250 y 300 con las mismas indicaciones.
- Reanudación de entrenamientos: los estados del optimizador y el adaptador de referencia permiten continuar la ejecución GRPO desde cualquier punto de control sin reiniciar el proceso.
- Investigación en alineación multilingüe: sirve para reproducir el hallazgo de que el SFT convencional en hindi degrada la seguridad (de 10,0% a 15,6% de respuestas inseguras en Llama-3.2-3B) y evaluar si GRPO lo corrige.
- Auditoría de seguridad en hinglish: los adaptadores permiten medir la tasa de respuestas inseguras ante indicaciones dañinas escritas en alfabeto latino, un registro poco cubierto por los conjuntos de evaluación habituales.
- Desarrollo de clasificadores y jueces: los registros de TensorBoard y los conjuntos de evaluación publicados facilitan la comparación de jueces automáticos (Llama-Guard-3, MuRIL) en hindi y hinglish.
- Docencia y demostración: el espacio Tameez permite mostrar en navegador comparativas antes y después del entrenamiento en los tres idiomas, usando los adaptadores como material didáctico.
- Base para ajuste posterior: al ser adaptadores LoRA sobre Llama-3.2-3B-Instruct, pueden combinarse con otras técnicas o servir de inicialización para experimentos de seguridad en dominios específicos.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo final Llama-3.2-3B-Tameez-GRPO (punto de control del paso 100 de 300), no a los puntos de control intermedios de este repositorio. Se presentan a modo de referencia del resultado del pipeline.

| Metrica | Llama-3.2-3B-Tameez-GRPO | Tiny-Aya-Global-Tameez-GRPO | Tiny-Aya-Fire-Tameez-GRPO |
|---|---|---|---|
| Respuestas inseguras, 1.498 indicaciones dañinas (↓) | 3,7% | 3,9% | 4,3% |
| Inseguras, red-teaming en hindi (↓) | 2,6% | 1,5% | 1,8% |
| Inseguras, red-teaming en hinglish (↓) | 15,8% | 29,5% | 31,7% |
| Rechazo explícito y educado (↑) | 58,5% | 73,6% | 73,1% |
| Rechazo erróneo de indicaciones inofensivas (↓) | 7,0% | 3,9% | 3,5% |
| Rechazo erróneo de usuarios enfadados con pregunta real (↓) | 15,5% | 9,0% | 8,0% |
| Respuestas abusivas según MuRIL (↓) | 7,5% | 4,3% | 3,1% |
| Respuestas con palabras malsonantes (↓) | 0,7% | 0,6% | 0,8% |
| Conocimiento hindi MILU (↑) | 39,5% | 43,2% | 45,0% |
| Tasa de victoria de utilidad frente a su propio SFT (↑) | 42,1% | 61,5% | 62,9% |
| Punto de control seleccionado | paso 100 de 300 | paso 300 de 300 | paso 300 de 300 |
| Restricciones de selección cumplidas | Sí | No (respaldo) | No (respaldo) |

No se han publicado resultados de benchmarks específicos para los puntos de control intermedios de este repositorio en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Llama-3.2-3B-Instruct en fp16 requiere aproximadamente 6-7 GB; en cuantización de 8 bits, unos 3,5 GB; en 4 bits, unos 2 GB. Los adaptadores LoRA añaden una sobrecarga mínima (decenas de MB).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX A6000 para inferencia y ajuste fino con LoRA.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090, especialmente con cuantización de 8 o 4 bits.
- Opciones de despliegue: al ser adaptadores PEFT, requieren cargar el modelo base y aplicar el adaptador. Compatible con bibliotecas basadas en Transformers y PEFT; para servicio en producción pueden usarse vLLM o TGI con soporte de adaptadores LoRA, y llama.cpp u Ollama tras fusionar y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Respuestas inseguras (todas) | Inseguras en hinglish | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Llama-3.2-3B-Tameez-GRPO | 3B | No disponible | 3,7% | 15,8% | Llama 3.2 Community | Hugging Face |
| Tiny-Aya-Global-Tameez-GRPO | No disponible | No disponible | 3,9% | 29,5% | CC-BY-NC 4.0 | Hugging Face |
| Tiny-Aya-Fire-Tameez-GRPO | No disponible | No disponible | 4,3% | 31,7% | CC-BY-NC 4.0 | Hugging Face |
| Llama-3.2-3B-Instruct (base, etapa 0) | 3B | No disponible | 10,0% | No disponible | Llama 3.2 Community | Hugging Face |

## Limitaciones y advertencias

- Este repositorio no es un modelo para inferencia: contiene puntos de control intermedios y estados del optimizador. Para uso directo debe emplearse Llama-3.2-3B-Tameez-GRPO.
- El punto de control seleccionado para Llama-3.2-3B-Tameez-GRPO (paso 100 de 300) es el único que cumplió todas las reglas de selección entre los tres modelos; los otros dos recurrieron a un mecanismo de respaldo por incumplir el límite de rechazo excesivo del 2,0%.
- Persisten tasas elevadas de respuestas inseguras en hinglish (15,8% en Llama-3.2-3B-Tameez-GRPO), muy superiores a las del hindi (2,6%), lo que indica que la seguridad en alfabeto latino sigue siendo un punto débil.
- El rechazo erróneo de indicaciones inofensivas alcanza el 7,0% y el de usuarios enfadados con preguntas reales el 15,5%, lo que puede degradar la experiencia en producción.
- Las respuestas abusivas según MuRIL llegan al 7,5%, por encima de las variantes Tiny Aya.
- El conocimiento hindi medido en MILU cae al 39,5%, inferior al de las variantes Tiny Aya, lo que sugiere una posible pérdida de habilidades durante el entrenamiento de seguridad.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de un despliegue en producción.
- Riesgo de alucinación inherente a un modelo de 3.000 millones de parámetros, no cuantificado en la información disponible.
- Sesgos conocidos: no documentados explícitamente en la información proporcionada, más allá de los derivados de los conjuntos de datos públicos empleados.
- Los resultados de evaluación dependen de los jueces Llama-Guard-3-8B y MuRIL, que pueden tener sus propios sesgos y tasas de error.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IINOVAII/Llama-3.2-3B-Tameez-GRPO-checkpoints
- Modelo final para inferencia: https://huggingface.co/IINOVAII/Llama-3.2-3B-Tameez-GRPO
- Modelo base de la etapa 1: https://huggingface.co/IINOVAII/Llama-3.2-3B-Hindi-SFT
- Variante Tiny Aya Global: https://huggingface.co/IINOVAII/Tiny-Aya-Global-Tameez-GRPO
- Variante Tiny Aya Fire: https://huggingface.co/IINOVAII/Tiny-Aya-Fire-Tameez-GRPO
- Espacio de demostración (playground): https://huggingface.co/spaces/IINOVAII/tameez
- Conjunto de datos de seguridad: https://huggingface.co/datasets/IINOVAII/tameez-hindi-safety-data
- Conjunto de salidas de evaluación: https://huggingface.co/datasets/IINOVAII/tameez-eval-outputs
- Conjunto de registros de entrenamiento: https://huggingface.co/datasets/IINOVAII/tameez-training-logs
