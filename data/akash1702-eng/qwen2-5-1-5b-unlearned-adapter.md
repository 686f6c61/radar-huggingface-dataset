# akash1702-eng/qwen2.5-1.5b-unlearned-adapter

## Resumen

El modelo `akash1702-eng/qwen2.5-1.5b-unlearned-adapter` es un adaptador LoRA (PEFT) publicado en Hugging Face por el usuario akash1702-eng. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion que debe cargarse sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. El nombre sugiere un proceso de "unlearning" (desaprendizaje) aplicado sobre el modelo base, una tecnica orientada a eliminar del modelo ciertos conocimientos, conductas o capacidades no deseadas sin reentrenar desde cero.

El modelo base, Qwen2.5-1.5B-Instruct, es un transformer decoder-only de 1.500 millones de parametros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens y capacidades de chat, generacion de codigo y razonamiento basico. El adaptador hereda por tanto la arquitectura y las capacidades del base, y solo modifica un subconjunto de pesos mediante la tecnica LoRA.

La relevancia de esta ficha es limitada pero informativa: la model card esta practicamente vacia (plantilla por defecto de Hugging Face sin rellenar), el repositorio pesa 0,0 GB (lo que sugiere que los pesos del adaptador pueden no estar subidos o son de tamano minimo), la licencia no esta declarada y no hay benchmarks ni documentacion tecnica. Se trata por tanto de un artefacto experimental o de un trabajo en curso, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el base soporta principalmente ingles y chino, con cobertura parcial de otros idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se implementa mediante PEFT (version 0.19.1 segun la model card) y emplea la tecnica LoRA, que congela los pesos del modelo base e inserta matrices de bajo rango en determinadas capas para ajustar el comportamiento con un coste computacional reducido. El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only con atencion por ventanas deslizantes, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE), entrenado por Alibaba sobre un corpus multilingue de varios billones de tokens con fases de preentrenamiento y ajuste por instrucciones.

No se dispone de informacion sobre el proceso de "unlearning" aplicado: ni el dataset utilizado, ni el numero de pasos, ni la funcion de perdida, ni los hiperparametros de LoRA (rango, alpha, dropout, modulos objetivo). La model card no documenta ningun detalle de entrenamiento, evaluacion o infraestructura. Tampoco se especifica si el adaptador fue entrenado para eliminar sesgos, conocimiento factual concreto, capacidades peligrosas o algun otro tipo de informacion. El tag `arxiv:1910.09700` hace referencia al paper de Lacoste et al. sobre impacto ambiental, no a un paper propio del modelo.

## Capacidades

- Generacion de texto conversacional: heredada del modelo base Qwen2.5-1.5B-Instruct, con soporte de dialogos multi-turno.
- Razonamiento basico y matematicas elementales: capacidades propias de un modelo de 1.5B, limitadas en comparacion con modelos de mayor tamano.
- Generacion de codigo: el modelo base tiene competencia basica en lenguajes populares (Python, JavaScript, etc.).
- Soporte de tool calling: el modelo base Qwen2.5-Instruct soporta function calling estructurado; se desconoce si el adaptador preserva esta capacidad.
- Capacidades multilingues: el base cubre principalmente ingles y chino, con soporte parcial de otros idiomas; el efecto del adaptador sobre esta cobertura es desconocido.
- Efecto del "unlearning": no documentado; se desconoce que capacidades o conocimientos han sido eliminados o degradados.

## Casos de uso

- Investigacion sobre desaprendizaje (machine unlearning): el adaptador puede servir como objeto de estudio para analizar como afecta un proceso de unlearning a un modelo pequeno, comparando respuestas antes y despues de aplicar el adaptador.
- Experimentacion con PEFT: util para desarrolladores que quieran inspeccionar la estructura de un adaptador LoRA sobre Qwen2.5-1.5B y entender como se cargan y fusionan los pesos.
- Pruebas de alineacion y seguridad: si el unlearning se aplico para eliminar contenido danino, el adaptador podria evaluarse como capa de mitigacion, aunque sin documentacion no es recomendable confiar en el.
- Prototipado de bajo coste: el modelo base de 1.5B cabe en GPU consumer y permite iterar rapidamente en entornos con recursos limitados.
- Educacion y demos: ejemplo didactico de como se publica un adaptador LoRA en Hugging Face y como se integra con `transformers` y `peft`.
- Analisis de reproducibilidad: caso de estudio sobre model cards incompletas y sus implicaciones para la trazabilidad de artefactos de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluacion alguna, y no hay datos sobre el efecto del adaptador en metricas como MMLU, HumanEval, GSM8K o similares.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base: aproximadamente 3 GB en fp16 (1.5B parametros), unos 1,5 GB en cuantizacion de 8 bits y alrededor de 1 GB en 4 bits.
- VRAM adicional para el adaptador: despreciable (los adaptadores LoRA suelen ocupar decenas de MB), aunque el tamano exacto no esta disponible.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) es suficiente para el base en fp16; para cuantizacion 4 bits basta con 2 GB.
- GPU profesionales: A100, H100 o L40S no son necesarias para este tamano, salvo para entrenamiento o evaluacion a gran escala.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador), llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), vLLM (soporta LoRA dinamico), TGI (soporta adaptadores PEFT).
- Latencia y throughput: no disponibles; dependen del hardware y del backend. En una RTX 4090 se puede esperar un throughput alto (decenas de tokens por segundo) para un modelo de 1.5B, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| akash1702-eng/qwen2.5-1.5b-unlearned-adapter | 1.5B (base) + LoRA | 32.768 | no disponible | Hugging Face (45 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.2-1B-Instruct | 1.2B | 128.000 | Llama 3.2 Community License | Hugging Face |
| google/gemma-2-2b-it | 2.6B | 8.192 | Gemma Terms of Use | Hugging Face |

El adaptador no aporta mejoras documentadas frente al base; su interes es experimental. Frente a alternativas como Llama-3.2-1B-Instruct o Gemma-2-2b-it, el base Qwen2.5-1.5B-Instruct es competitivo en tareas de chat y codigo, pero el adaptador no ha sido evaluado.

## Limitaciones y advertencias

- Model card vacia: no hay informacion sobre el proceso de entrenamiento, los datos utilizados ni los objetivos del unlearning.
- Licencia no declarada: no se puede garantizar el uso comercial; ademas, la licencia del adaptador debe ser compatible con la del modelo base (Apache 2.0 en Qwen2.5-1.5B-Instruct).
- Repositorio de 0,0 GB: es posible que los pesos del adaptador no esten realmente subidos o que el repositorio este incompleto; conviene verificar antes de usarlo.
- Riesgo de alucinacion: inherente al modelo base de 1.5B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Efectos del unlearning desconocidos: podria degradar capacidades no deseadas o, por el contrario, eliminar informacion legitima; sin evaluacion no es posible saberlo.
- Sesgos: heredados del modelo base Qwen2.5, que puede reflejar sesgos de sus datos de entrenamiento (principalmente ingles y chino).
- Idiomas: cobertura limitada fuera de ingles y chino; el espanol no esta garantizado como idioma de calidad.
- Sin soporte de la comunidad: 0 likes y 45 descargas indican que el modelo no ha sido validado por terceros.
- No apto para produccion sin evaluacion previa: la ausencia de benchmarks y de documentacion desaconseja su uso en entornos reales.

## Enlaces

- Hugging Face: https://huggingface.co/akash1702-eng/qwen2.5-1.5b-unlearned-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de referencia sobre impacto ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact
- Documentacion de PEFT: https://huggingface.co/docs/peft
