# ahmedoussama/redline-qwen3-0.6b

## Resumen

Redline es un corrector gramatical del inglés especializado, obtenido mediante un ajuste fino completo (full fine-tune) de Qwen3-0.6B, el modelo denso de 596 millones de parámetros de la familia Qwen3 de Alibaba. Lo desarrolla ahmedoussama y resuelve un problema muy concreto: dada una frase en inglés, devuelve la misma frase corregida en gramática, ortografía y puntuación, o la devuelve intacta si ya era correcta. Su interés radica en que un modelo de apenas 0,6B supera en GLEU a coedit-large (770M) en el conjunto de test JFLEG, con 59,02 frente a 55,60, y reduce drásticamente la tasa de reescritura innecesaria de texto ya correcto.

La arquitectura subyacente es la de Qwen3-0.6B: un transformer decoder-only denso con 596.049.920 parámetros, sin mezcla de expertos, con soporte nativo de plantilla de chat y modo de razonamiento desactivable. El ajuste se realizó sobre una única GPU T4 en poco más de cinco horas, lo que lo convierte en un ejemplo reproducible de especialización de un modelo pequeño para una tarea acotada.

Es relevante ahora porque demuestra que para tareas de transformación de texto bien delimitadas no hace falta un modelo grande: con datos filtrados por round-trip de diff a nivel de palabra y una instrucción fija, un 0,6B iguala o supera a alternativas casi el doble de grandes. La contrapartida es una licencia CC BY-NC 4.0 que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-0.6B; el entrenamiento limito las entradas a 300 caracteres) |
| Tipos de cuantizacion | no se documentan cuantizaciones publicadas; los pesos se distribuyen en safetensors y admiten conversion a GGUF/AWQ/BnB por herramientas externas |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY-NC 4.0 (uso comercial requiere permiso escrito del autor) |
| Formato de pesos | safetensors (repo de 2,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso con atención causal estándar, sin componentes de mezcla de expertos ni estado recurrente. El ajuste es completo: se actualizan los 596M parámetros, no se aplica LoRA ni adaptadores. La plantilla de chat se usa con el modo de razonamiento desactivado y una instrucción fija que pide corregir gramática, ortografía y puntuación sin alterar significado ni estilo, devolviendo solo la frase corregida o la original si ya era correcta.

El conjunto de entrenamiento suma 149.843 pares de corrección más 17.981 frases ya correctas (aproximadamente un 12 % del total, para enseñar al modelo a no tocar texto válido). Las fuentes son W&I+LOCNESS con 23.471 pares humanos, CoEdIT GEC con 18.000 pares humanos y C4-200M con 108.372 pares sintéticos; solo cerca del 28 % de los pares son de anotación humana. Tras eliminar duplicados exactos y dividir por hash de contenido, quedan 160.196 filas de entrenamiento. Los pares se conservan solo si un diff a nivel de palabra puede reconstruirlos exactamente, de modo que los pares desalineados o corruptos nunca llegan al entrenamiento.

El régimen fue de una época, 10.013 pasos, batch 8 con acumulación ×2, learning rate 2e-5 con coseno y 3 % de warmup, optimizador Adafactor en fp16 con checkpointing de gradientes (Adam de 32 bits no cabe en una T4 de 15 GB para un fine-tune completo). El entrenamiento duró 5 h 18 min en una NVIDIA T4 y terminó con una pérdida de evaluación de 0,339. El stack fue LLaMA-Factory en el commit b4e4d3f con transformers 5.15.1. No se documenta RLHF ni DPO; es un ajuste supervisado puro sobre pares de corrección.

## Capacidades

- Corrección gramatical, ortográfica y de puntuación en inglés a nivel de frase, devolviendo la frase corregida o la original sin cambios.
- Detección implícita de texto ya correcto: la tasa de no-op es de 0,129, es decir, deja intacto cerca del 87 % del texto correcto.
- Generación de texto conversacional heredada de la base Qwen3-0.6B, aunque el ajuste la especializa hacia la tarea de corrección.
- Soporte de plantilla de chat de Qwen3 con etiquetas think desactivables mediante `enable_thinking=False`.
- No se documenta soporte de tool calling ni function calling específico para esta variante.
- No se documenta capacidad de agentes ni razonamiento multi-paso entrenado.
- Multilingüe: no, únicamente inglés.
- Capacidad especial: derivación de ediciones resaltadas mediante diff a nivel de palabra entre entrada y salida, que por construcción son subcadenas reales de la entrada y no pueden alucinarse.

## Casos de uso

- Revisión de textos de estudiantes: el modelo corrige frases de aprendices de inglés con un GLEU de 59,02 en JFLEG, superando a coedit-large, y su baja tasa de no-op evita reescrituras innecesarias que confundirían al alumno.
- Preprocesado de corpus para NLP: limpiar gramática y puntuación de frases antes de indexar o entrenar otros modelos, dividiendo párrafos largos en frases por el límite de 300 caracteres del entrenamiento.
- Asistente de escritura en editores: integrar el modelo como corrector silencioso que solo propone cambios cuando detecta errores, gracias a que deja intacto el 87 % del texto correcto.
- Generación de pares de entrenamiento: usar el modelo para producir correcciones masivas sobre texto plano y construir datasets de GEC a bajo coste, con revisión humana posterior.
- Verificación en pipelines de publicación: paso automático que normaliza puntuación y errores tipográficos en artículos o documentación en inglés antes de publicar.
- Investigación en GEC de bajo coste: servir como baseline reproducible y ligero (entrenable en una T4 en 5 h) para comparar técnicas de filtrado de datos y decodificación.
- Interfaz con ediciones resaltadas: combinado con el diff a nivel de palabra, alimentar correctores visuales que muestran inserciones y borrados reales sobre el texto original.

## Benchmarks y rendimiento

JFLEG test (747 frases de aprendices, 4 correcciones humanas cada una, métrica GLEU, mayor es mejor):

| Sistema | Parametros | GLEU |
|---|---|---|
| Texto original sin editar | – | 40,21 |
| grammarly/coedit-large | 770M | 55,60 |
| Redline (decodificación greedy) | 0,6B | 59,02 |
| Redline (beam search de 4) | 0,6B | 59,26 |
| Referencia humana | – | 61,12 |

Conjunto de desarrollo retenido (400 frases con errores, 349 ya correctas):

| Metrica | coedit-large | Redline |
|---|---|---|
| F0.5 | 0,277 | 0,445 |
| Exact match | 0,065 | 0,107 |
| Tasa de no-op (reescribe texto ya correcto, menor es mejor) | 0,628 | 0,129 |

Notas de decodificación: la selección de hiperparámetros se hizo sobre validación de JFLEG y se reportó en test, de modo que test nunca elige la configuración. Greedy y beam de 4 empatan en validación (54,92); en test beam de 4 alcanza 59,26 frente a 59,02 de greedy con unas 3× el tiempo de generación, por lo que greedy es el valor por defecto recomendado. No debe fijarse `no_repeat_ngram_size`: al prohibir n-gramas repetidos se fuerza la reescritura de la frase y el GLEU cae a 21,93.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,2-1,5 GB para los pesos más overhead de activaciones y caché KV, holgadamente por debajo de 4 GB.
- En cuantización de 8 bits: aproximadamente 0,6-0,8 GB; en 4 bits: en torno a 0,4-0,5 GB (estimaciones a partir del tamaño de pesos, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna sirve; una T4 de 15 GB fue suficiente incluso para el fine-tune completo. Para servicio de alta concurrencia, A10, L4, A100 o H100.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (etiqueta endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF, que no se distribuye en el repo.
- Latencia y throughput: no se publican cifras; el autor indica que beam search de 4 tarda aproximadamente 3× más que greedy, y el entrenamiento completo cupo en 5 h 18 min sobre una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GLEU JFLEG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Redline (Qwen3-0.6B) | 0,6B | no disponible | 59,02 | CC BY-NC 4.0 | Hugging Face |
| grammarly/coedit-large | 770M | no disponible | 55,60 | Apache-2.0 (según model card de CoEdIT) | Hugging Face |
| Qwen3-0.6B base | 0,6B | no disponible | no disponible (no especializado en GEC) | Apache-2.0 | Hugging Face |

La comparación directa disponible se limita a coedit-large, que es el baseline que el autor reporta en JFLEG. Frente a él, Redline gana en GLEU, F0.5 y exact match, y reduce la tasa de no-op de 0,628 a 0,129, a costa de una licencia no comercial. Frente a Qwen3-0.6B base no hay datos de GEC publicados en la información disponible.

## Limitaciones y advertencias

- Solo inglés y solo a nivel de frase: las fuentes de entrenamiento se limitaron a 300 caracteres, por lo que los párrafos largos deben dividirse en frases.
- El modelo es ligeramente conservador: edita cerca del 80 % de las frases de JFLEG, mientras que los anotadores humanos editan alrededor del 86 %.
- Los errores de C4-200M son sintéticos; solo dos de las tres fuentes son de anotación humana y apenas el 28 % de los pares lo son, lo que puede introducir un sesgo hacia patrones de error artificiales.
- Riesgo de alucinación: aunque la tarea es de copia mayoritaria, el modelo puede reescribir frases correctas en un porcentaje pequeño de casos (tasa de no-op de 0,129); para interfaces con resaltado conviene derivar las ediciones con diff a nivel de palabra en lugar de confiar en la salida directa.
- Licencia CC BY-NC 4.0: el uso en producción o comercial requiere permiso escrito del autor; no es apta para integración comercial sin acuerdo.
- Los datos de entrenamiento incluyen W&I+LOCNESS, distribuido solo para investigación, lo que refuerza la restricción de uso.
- No se documentan sesgos demográficos o sociales específicos; al ser un corrector de frases, el riesgo principal es de normalización estilística no deseada.
- La configuración de generación incluida (`generation_config.json`) es la de la base con muestreo; es obligatorio pasar `do_sample=False` para reproducir los resultados reportados.
- No se distribuyen pesos cuantizados ni GGUF; quien quiera usarlo en llama.cpp debe convertirlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedoussama/redline-qwen3-0.6b
- Variante bancaria: https://huggingface.co/ahmedoussama/redline-bank-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Baseline coedit-large: https://huggingface.co/grammarly/coedit-large
- Cuaderno de entrenamiento: https://www.kaggle.com/code/ososovic/qwen3-grammar-checker
- Barrido de decodificación: https://www.kaggle.com/code/ososovic/qwen3-gec-decoding
- Código: https://github.com/ahmedosama-git/redline
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
