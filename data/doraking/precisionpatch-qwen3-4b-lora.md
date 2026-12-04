# doraking/precisionpatch-qwen3-4b-lora

## Resumen

PrecisionPatch es un adaptador LoRA desarrollado por el usuario doraking sobre el modelo Qwen/Qwen3-4B-Instruct-2507, entrenado para reescribir pequeñas expresiones numéricas de forma que sean más precisas en aritmética IEEE-754 binary64 sin alterar su significado en números reales. El adaptador se ha post-entrenado con la herramienta Halo 1.3.0 en el marco de la competición White Circle Halo (pista `ft-hf`), y su tarea es recibir un programa protegido (con guardas y constantes fijadas, constantes referenciadas por ID y una caja de entrada por rama) y devolver un JSON con las ediciones propuestas o un objeto vacío para mantener el programa original.

La relevancia del proyecto no reside en el tamaño del modelo (4B parámetros), sino en el diseño experimental: la calidad de una respuesta no la decide el modelo, sino un verificador independiente que exige que la edición parsee en una gramática restringida, sea certificable como equivalente a la original mediante una cadena de reglas de reescritura sólidas sobre la caja de entrada de la rama y reduzca el error medido en bits (log2(1 + distancia ULP) frente a una referencia correctamente redondeada) sobre entradas no vistas.

El adaptador es un LoRA de rango 64 y alpha 128 aplicado a todas las proyecciones de atención y MLP, con un tamaño de repositorio de 0,3 GB, licencia Apache-2.0 y formato de pesos safetensors compatible con la librería PEFT. Se trata de un artefacto de investigación muy específico, no de un modelo de propósito general, y sus propios autores advierten de que no sirve para reparar código en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B en el modelo base; el adaptador LoRA añade un conjunto reducido de parámetros (r 64, alpha 128) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usó max length 2048) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B-Instruct-2507 (revisión `cdbee75f`), un transformer decoder-only de 4B parámetros. El LoRA tiene rango 64, alpha 128 y se aplica a todas las proyecciones de atención y MLP. El entrenamiento se realizó con Halo 1.3.0 (rama `competition`), script `scripts/training/sft.py` y receta `simulation/configs/sft_qwen3_4b_lora_teacher_v1.yaml`: learning rate 1e-4 con scheduler coseno, 2 épocas, packing y longitud máxima 2048, semilla 0. Se ejecutó en una única GPU H200 en Hugging Face Jobs durante 42 pasos de optimizador.

Los datos provienen del dataset `doraking/precisionpatch-data`, variante `teacher_v1`, con 1.471 filas extraídas únicamente del split de entrenamiento: 885 ediciones certificadas y 585 "keeps" explícitos. Las respuestas del profesor proceden de una búsqueda de reglas y de Herbie, filtradas por el mismo verificador que evalúa al modelo; no se generó dato de entrenamiento con ningún LLM. La innovación técnica clave es el contrato de verificación: la respuesta debe parsear en una gramática restringida, ser certificada como equivalente mediante reglas de reescritura sólidas y reducir el error en bits sobre entradas retenidas.

## Capacidades

- Reescritura de expresiones numéricas pequeñas (1 a 3 variables) sobre los operadores `+ - * / sqrt log exp log1p expm1 fabs`, con guardas que comparan una variable con una constante.
- Generación de salida estructurada en JSON con el formato `{"edits": {"b0": "<expresión FPCore>"}}` o `{"edits": {}}` para mantener el programa.
- Propuesta de ediciones certificables: el modelo aprende a producir transformaciones que un verificador puede validar como equivalentes en números reales.
- Capacidad de "keep": decidir explícitamente no modificar una expresión cuando no encuentra una mejora válida.
- Generación de texto y conversación heredadas del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada para este adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada para este adaptador.

## Casos de uso

- Investigación en precisión numérica: el adaptador sirve como punto de partida para estudiar si un LLM pequeño puede proponer reescrituras que reduzcan el error de redondeo en expresiones de coma flotante, comparando su tasa de mejora con la de una búsqueda de reglas o con Herbie.
- Generación de candidatos para un verificador: en un pipeline de optimización numérica, el modelo propone ediciones y un verificador independiente decide cuáles son válidas; el modelo actúa como generador de hipótesis, no como autoridad.
- Reproducción de experimentos de la competición White Circle Halo: permite replicar la evaluación con `simulation/scripts/eval_model.py` sobre el split de test y comparar con las líneas base publicadas.
- Estudio de destilación de profesor a alumno: el dataset `teacher_v1` combina respuestas de búsqueda de reglas y de Herbie filtradas por verificador, lo que permite analizar cuánto de ese conocimiento se transfiere a un LoRA de 4B.
- Evaluación de contratos de verificación: útil para probar la robustez de gramáticas restringidas y de cadenas de reescritura sólidas frente a salidas de un LLM, midiendo tasas de certificación.
- Docencia y divulgación: ejemplo compacto y reproducible de post-entrenamiento con LoRA sobre una GPU H200 en 42 pasos, útil para explicar el ciclo datos-verificador-modelo en un curso de IA.

## Benchmarks y rendimiento

Resultados de la model card (análisis preregistrado, split de test retenido): 54 tareas de test en 40 grupos de expresiones (problemas de FPBench y Herbie nunca usados para datos de entrenamiento, prompts ni elección de checkpoint). Tasa de mejora efectiva con k = 8 candidatos (1 greedy + 7 muestreados):

| Metodo | Tasa |
|---|---|
| Qwen3-4B-Instruct-2507 (base) | 0,000 |
| Base con dos ejemplos resueltos (few-shot) | 0,019 |
| SFT, media de 3 semillas de entrenamiento x 3 de muestreo (primario preregistrado) | 0,113 |
| Este adaptador (semilla 0), 3 semillas de muestreo | 0,130 |
| Búsqueda de reglas por beam sobre el mismo espacio de reescritura (sin LLM) | 0,167 |
| Herbie 2.3, guardas fijadas, salidas dentro del mismo contrato | 0,074 |

Diferencias pareadas con intervalos de bootstrap agrupado al 95 %: SFT − Base +0,113 [+0,029, +0,218] (positivo); SFT − few-shot Base +0,095 [−0,002, +0,206]; SFT − búsqueda de reglas −0,053 [−0,167, +0,051]; SFT − Herbie +0,039 [−0,039, +0,128] (los tres últimos contienen el 0). Candidatos certificados: SFT 0,107, Base 0,000. Las semillas de entrenamiento 1 y 2 puntuaron 0,105 cada una. Conclusión del autor: el adaptador ayuda claramente al modelo base, pero no supera a una búsqueda de reglas simple sobre las mismas reglas de reescritura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3-4B-Instruct-2507 y de la cuantización elegida, no del adaptador (0,3 GB de pesos LoRA).
- GPU recomendadas: el entrenamiento se realizó en una única H200; para inferencia se puede usar cualquier GPU capaz de ejecutar el modelo base de 4B.
- GPU de consumo: el modelo base de 4B cabe previsiblemente en GPU de consumo con cuantización, pero no se han publicado cifras concretas en la información disponible.
- Opciones de despliegue: el adaptador se carga con PEFT sobre el modelo base; el script de evaluación del proyecto (`simulation/scripts/eval_model.py`) se ejecuta desde la imagen Halo sin instalaciones adicionales. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de mejora (k=8) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (PrecisionPatch) | 4B base + LoRA r64 | no disponible | 0,130 | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 0,000 | apache-2.0 | Hugging Face |
| Herbie 2.3 (guard-fixed) | herramienta simbólica, no LLM | no aplica | 0,074 | MIT (benchmarks) | proyecto Herbie |
| Búsqueda de reglas por beam | no es un modelo | no aplica | 0,167 | Apache-2.0 (código Halo) | repositorio Halo |

La comparación relevante no es con otros LLM de 4B, sino con las alternativas simbólicas del mismo espacio de reescritura: Herbie y la búsqueda de reglas. Frente a ambas, el adaptador queda por debajo en tasa de mejora, aunque supera claramente al modelo base y al few-shot.

## Limitaciones y advertencias

- Solo cubre expresiones con 1 a 3 variables sobre `+ - * / sqrt log exp log1p expm1 fabs`, con guardas que comparan una variable con una constante.
- La certificación cubre únicamente el conjunto de reglas del verificador; fuera de él no hay garantía de equivalencia.
- Los benchmarks públicos podrían formar parte de los datos de preentrenamiento del modelo base: "retenido" significa retenido respecto a este post-entrenamiento, no necesariamente no visto.
- No es una herramienta para reparar código en producción: la confianza la aporta el verificador, no el modelo.
- El adaptador no supera a una búsqueda de reglas simple sobre las mismas reglas de reescritura; su utilidad es como componente generador de hipótesis dentro de un pipeline verificado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el contrato de verificación mitiga las salidas inválidas, pero el modelo puede proponer ediciones no certificables o mantener el programa cuando existía una mejora.
- Restricciones de licencia: adaptador y modelo base bajo Apache-2.0; el código Halo es Apache-2.0 y los benchmarks FPBench y Herbie son MIT.
- Idiomas soportados: no disponibles; la tarea es eminentemente simbólica y no depende del idioma natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doraking/precisionpatch-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/doraking/precisionpatch-data
- Repositorio Halo: https://github.com/whitecircle/halo
- FPBench: no disponible en la información proporcionada
- Herbie: no disponible en la información proporcionada
