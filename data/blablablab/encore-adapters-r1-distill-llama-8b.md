# Blablablab/EnCoRe-adapters-r1-distill-llama-8b

## Resumen

EnCoRe-adapters-r1-distill-llama-8b es un repositorio de adaptadores LoRA (PEFT) desarrollado por el grupo Blablablab (Universidad de Michigan, segun la URL del repositorio de codigo) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Llama-8B. Cada adaptador corresponde a una condicion de ajuste fino en un idioma concreto, dentro de un estudio sobre razonamiento con cambio de codigo (code-switching) publicado en el paper "Think Multilingual, Not Harder: A Framework for Analyzing and Teaching Code-Switched Reasoning" (arXiv:2604.15490).

El problema que aborda es como ensenar a un modelo de razonamiento cuando (y si) debe cambiar de idioma durante su traza de razonamiento, comparando seis estrategias distintas en amharico, hindi, indonesio, igbo, malayo, suajili y yoruba, con el ingles como idioma de referencia. El modelo base es un transformer de 8.000 millones de parametros destilado de DeepSeek-R1 sobre Llama 3.1, con etiquetas think para el modo de razonamiento.

Es relevante porque ofrece una comparativa sistematica y reproducible de estrategias de code-switching en modelos de razonamiento multilingues, con adaptadores de bajo rango (rank 8) que permiten cambiar el comportamiento linguistico del modelo sin reentrenar los pesos completos. El repositorio ocupa 3,4 GB e incluye un adaptador por combinacion condicion-idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base DeepSeek-R1-Distill-Llama-8B) con adaptadores LoRA |
| Parametros totales | 8.000 millones en el modelo base; el tamano exacto de los adaptadores no esta disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el entrenamiento se realizo en bf16 sin cuantizacion |
| Idiomas soportados | am (amharico), hi (hindi), id (indonesio), ig (igbo), ms (malayo), sw (suajili), yo (yoruba), en (ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 8.000 millones de parametros, destilado de DeepSeek-R1 sobre Llama 3.1, que emplea etiquetas think para delimitar la traza de razonamiento. Sobre el se aplican adaptadores LoRA de rango 8, alpha 16, dropout 0, en todos los modulos de proyeccion lineal, sin cuantizacion.

El ajuste fino se realizo con LLaMA-Factory mediante supervised fine-tuning con la plantilla `deepseekr1`, tasa de aprendizaje 1e-6, esquema coseno con 10 % de warm-up, 3 epocas, tamano de lote efectivo 16, precision bf16 y semilla 42. Se selecciono el adaptador tras el ultimo paso de entrenamiento, sin seleccion de checkpoint por perdida de evaluacion. Los datos provienen de `sft/train/<condition>/<language>/` del dataset Blablablab/EnCoRe: las cuatro condiciones de razonamiento usan demostraciones sobre preguntas de Global MMLU generadas por el modelo profesor Qwen3-Next-80B-A3B-Thinking, con un presupuesto de un millon de tokens de etiqueta por adaptador; las condiciones `mt` y `pp` usan pares de frases de NLLB y prompts de Global MMLU respectivamente, bajo el mismo presupuesto. Global PIQA se empleo solo para evaluacion.

Las seis condiciones comparadas son: `langbridge` (razonamiento integramente en ingles), `native-bridge` (razonamiento nativo monolingue), `strategic-csw` (code-switching estrategico generado por el profesor), `synthetic-csw` (code-switching sintetico por traduccion automatica de pasos), `mt` (traduccion automatica abierta al ingles) y `pp` (traduccion de prompts al ingles).

## Capacidades

- Generacion de texto y razonamiento en modo extendido mediante etiquetas think, heredado del modelo base DeepSeek-R1-Distill-Llama-8B.
- Razonamiento multilingue en ocho idiomas: amharico, hindi, indonesio, igbo, malayo, suajili, yoruba e ingles.
- Comportamiento de code-switching controlable segun el adaptador elegido: razonamiento en ingles con respuesta en idioma objetivo, razonamiento nativo, code-switching estrategico o sintetico, o traduccion al ingles.
- Evaluacion en tareas de conocimiento global (Global MMLU) y sentido comun (Global PIQA, solo evaluacion).
- No se documenta soporte de tool calling, function calling ni uso como agente en la informacion disponible.
- No se documenta capacidad de vision ni audio.

## Casos de uso

- Investigacion en razonamiento multilingue: comparar las seis condiciones de code-switching sobre un mismo modelo base permite aislar el efecto del idioma de razonamiento en la precision final, usando Global MMLU como metrica fija y comparable.
- Sistemas de atencion al ciudadano en idiomas de bajos recursos: cargar el adaptador `native-bridge-<idioma>` permite responder y razonar en amharico, suajili, yoruba o igbo sin depender del ingles, util en administraciones publicas y ONG.
- Evaluacion de estrategias de traduccion en pipelines de QA: los adaptadores `mt` y `pp` permiten medir si traducir la pregunta o la respuesta al ingles mejora la precision frente a razonar en el idioma original.
- Educacion y tutoria en idiomas locales: el adaptador `strategic-csw-<idioma>` produce trazas de razonamiento que alternan idioma de forma controlada, adecuado para explicaciones didacticas que mantienen terminos tecnicos en ingles.
- Analisis de sesgos y comportamiento linguistico: el repositorio incluye anotaciones de code-switching en el dataset EnCoRe, lo que permite estudiar cuando el modelo cambia de idioma y por que.
- Despliegue ligero sobre GPU de consumo: al ser adaptadores LoRA de rango 8 sobre un modelo de 8B, es posible servir multiples adaptadores con un unico modelo base en vLLM, cambiando el subfolder segun el idioma y la condicion.
- Reproducibilidad de experimentos academicos: el codigo en GitHub y la web del proyecto permiten replicar las condiciones de entrenamiento (LLaMA-Factory, plantilla deepseekr1, hiperparametros documentados).

## Benchmarks y rendimiento

La model card incluye precision en Global MMLU (500 preguntas de test por idioma, respuesta sin parsear cuenta como incorrecta) para algunos adaptadores, comparada con el modelo base sin adaptador:

| Subfolder | Condicion | Idioma | Eval loss | Global MMLU acc. (%) | Base sin adaptador (%) |
|---|---|---|---|---|---|
| `langbridge-am` | Razonamiento en ingles | am | 1.228 | 23,4 | 23,2 |
| `langbridge-hi` | Razonamiento en ingles | hi | 1.170 | 43,8 | 43,4 |
| `langbridge-id` | Razonamiento en ingles | id | 1.203 | 58,8 | 53,8 |
| `langbridge-ig` | Razonamiento en ingles | ig | 1.552 | 20,6 | 22,2 |
| `langbridge-ms` | Razonamiento en ingles | ms | (truncado en la informacion) | (truncado) | (truncado) |

La model card indica que la perdida de evaluacion corresponde a la particion de validacion propia de cada adaptador y no es comparable entre condiciones. Las precisiones completas de las seis condiciones y los siete idiomas, junto con los intervalos de confianza y los resultados de Global PIQA, se remiten al paper. No se han publicado en la informacion disponible resultados de MMLU estandar, HumanEval, GSM8K ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo base de 8B en bf16 se situa en torno a 16 GB, y en cuantizacion de 4 bits en torno a 5-6 GB, aunque la informacion proporcionada no confirma estas cifras para este repositorio.
- GPU recomendadas: no disponibles en la informacion proporcionada; el paper emplea vLLM como framework de inferencia.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: vLLM (usado en el paper), transformers + PEFT (ejemplo de codigo en la model card con `PeftModel.from_pretrained` y `subfolder`), y descarga selectiva con `hf download --include`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Muestreo recomendado en el paper: temperatura 0,6, top_p 0,95, maximo 16.000 tokens nuevos, un solo turno de usuario sin system prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| EnCoRe-adapters (este) | 8B base + LoRA rank 8 | No disponible | llama3.1 | Adaptadores de code-switching sobre DeepSeek-R1-Distill-Llama-8B |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8B | No disponible | MIT (segun la model card, derivado de Llama 3.1) | Modelo base sin adaptadores; precision de referencia en Global MMLU |
| Qwen3-Next-80B-A3B-Thinking | 80B (MoE) | No disponible | No disponible | Modelo profesor usado para generar las demostraciones de razonamiento |
| Llama 3.1 8B | 8B | No disponible | Llama 3.1 Community License | Ancestro del modelo base; no especializado en code-switching |

No se dispone de comparativas de rendimiento frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La perdida de evaluacion de cada adaptador se calcula sobre su propia particion de validacion, por lo que no es comparable entre condiciones.
- El adaptador se selecciona tras el ultimo paso de entrenamiento, sin seleccion de checkpoint por perdida de evaluacion; puede no ser el punto optimo.
- Las precisiones en Global MMLU son bajas en algunos idiomas (20,6 % en igbo, 23,4 % en amharico), lo que indica capacidad limitada en idiomas de bajos recursos.
- La licencia llama3.1 (Llama 3.1 Community License) impone restricciones de uso comercial y obligaciones de atribucion; la model card anade un formulario de acceso con campos de institucion, pais y finalidad.
- Los datos de entrenamiento tienen sus propios terminos, listados en la tarjeta del dataset Blablablab/EnCoRe.
- La model card indica que el modelo base se publica bajo licencia MIT y deriva de Llama 3.1, por lo que tambien aplica la Llama 3.1 Community License.
- La informacion sobre longitud de contexto, cuantizacion, latencia y soporte de tool calling no esta disponible.
- Riesgo de alucinacion: no documentado en la informacion proporcionada, pero inherente a modelos de razonamiento de 8B en tareas de conocimiento global.
- El formato de prompt requiere un unico turno de usuario sin system prompt, segun el protocolo del paper; desviarse puede degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Blablablab/EnCoRe-adapters-r1-distill-llama-8b
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Dataset: https://huggingface.co/datasets/Blablablab/EnCoRe
- Paper: https://arxiv.org/abs/2604.15490
- Codigo: https://github.com/UMichBlablablab/EnCoRe
- Web del proyecto: https://emlinking.github.io/encore/
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
