# InfronAI/Qwen2.5-7B-Instruct-Law

## Resumen

InfronAI/Qwen2.5-7B-Instruct-Law es un ajuste fino supervisado (SFT completo) del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, especializado en razonamiento jurídico en inglés y publicado por InfronAI bajo licencia Apache 2.0. El modelo parte de la versión instruct de Qwen2.5, un transformer decoder-only de 7.615.616.512 parámetros con ventana de contexto de 32.768 tokens (dato heredado del modelo base, no confirmado en la model card del ajuste).

Su relevancia reside en el método: con únicamente 720 ejemplos sintéticos generados por el sistema CAPS (96 derivados de SARA y 624 de ContractNLI), el ajuste eleva el `pass@1` en la tarea jurídica de evaluación de 72,0 % a 84,0 % (+12,0 puntos porcentuales) respecto al checkpoint base. Es un caso de estudio de especialización eficiente con datos sintéticos y revisados por un modelo maestro (infron/a-6.3) en lugar de un corpus masivo.

La model card advierte explícitamente de que se trata de un modelo de investigación orientado a ejercicios de comprensión lectora y no es apto para asesoramiento jurídico. El repositorio, de 15,2 GB, está en formato safetensors y BF16, con la plantilla de chat original de Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, modelo base Qwen2.5-7B-Instruct); detalles de capas y cabezas de atención no disponibles |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card del ajuste (el modelo base Qwen2.5-7B-Instruct admite 32.768 tokens, dato no confirmado para este checkpoint) |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos BF16; no se publican versiones GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (etiqueta declarada: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 completo) |
| Libreria | transformers |
| Pipeline | text-generation (conversacional) |
| Revision del modelo base | Qwen/Qwen2.5-7B-Instruct, revision a09a35458c702b33eeacc393d103063234e8bc28 |
| Checkpoint publicado | Epoch 5 de 5, paso 225 |
| Tamano del repositorio | 15,2 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente al modelo base Qwen2.5-7B-Instruct: un transformer decoder-only denso de 7.615.616.512 parámetros. El ajuste no introduce cambios estructurales, de modo que los detalles finos de capas, atención y tokenizador son los del checkpoint original de Qwen (la model card no los documenta). El entrenamiento fue un ajuste fino supervisado completo sobre la revisión a09a35458c702b33eeacc393d103063234e8bc28 del modelo base.

Los datos de entrenamiento son 720 ejercicios sintéticos en inglés generados por CAPS a partir de 90 fuentes de entrenamiento: 96 derivados de SARA y 624 de ContractNLI. Para cada ejercicio, el modelo base redactó una solución y el maestro infron/a-6.3 la revisó y corrigió con material de referencia, conservando el texto válido del estudiante. Se aplicó supervisión únicamente sobre los tokens del asistente, con 276.610 tokens objetivo por época, optimizador AdamW, tamaño de lote 16, tasa de aprendizaje máxima 1e-5, 12 pasos de calentamiento, decaimiento coseno y weight decay de 1e-4. No se documenta uso de RLHF, DPO ni otras técnicas de alineación específicas del ajuste.

## Capacidades

- Generación de texto conversacional en inglés con la plantilla de chat de Qwen2.5.
- Razonamiento jurídico aplicado: clasificación de implicación y contradicción en dos tareas (SARA y ContractNLI).
- Comprensión lectora de textos contractuales y de fuentes sintéticas derivadas de SARA y ContractNLI.
- Razonamiento paso a paso en formato cero-shot con una única muestra por pregunta fija.
- Capacidades heredadas del modelo base Qwen2.5-7B-Instruct: generación de código, matemáticas, tool calling y function calling (no validadas ni medidas en este ajuste).
- Capacidad multilingüe: no declarada; la model card solo etiqueta inglés.
- No se documenta soporte de visión, audio, agentes multi-paso ni modo de razonamiento extendido en este checkpoint.

## Casos de uso

- Clasificación de implicación y contradicción en cláusulas contractuales: el checkpoint se evaluó directamente sobre ContractNLI con 41/50 aciertos en 50 preguntas, por lo que puede emplearse como clasificador de referencia en bancos de pruebas internos de contratos.
- Evaluación automática de preguntas de comprensión lectora jurídica: con un prompt fijo y una sola muestra, obtiene 43/50 en SARA; sirve como componente de un pipeline de assessment académico o de formación interna.
- Banco de pruebas (test harness) para investigar especialización con datos sintéticos: al estar documentados los 720 ejemplos, el pipeline CAPS y el maestro infron/a-6.3, permite reproducir y comparar experimentos de SFT de bajo coste.
- Generación de racionales de entrenamiento para destilación: las respuestas del modelo pueden usarse como borradores que un maestro revise, replicando el esquema estudiante-maestro del propio entrenamiento.
- Experimentos de etiquetado asistido en corpus legales internos: para preclasificar pares premisa-hipótesis antes de una revisión humana, siempre que se mida el sesgo con un conjunto propio.
- Punto de partida para ajustes posteriores de dominio (fine-tuning incremental): el checkpoint BF16 y la licencia Apache 2.0 permiten continuar el entrenamiento dentro de la misma familia Qwen2.5 y comparar contra el base.

## Benchmarks y rendimiento

La model card publica resultados de `pass@1` sobre cinco dominios del conjunto CAPS, comparando el modelo base con los modelos ajustados por CAPS. La columna "CAPS (ours)" recoge el resultado del ajuste de cada dominio, no específicamente el de este checkpoint.

| Dominio | Base (Qwen2.5-7B-Instruct) | CAPS (ours) | Ganancia |
|---|---|---|---|
| Math | 62,8 % | 74,4 % | +11,7 pp |
| Code | 16,0 % | 22,0 % | +6,0 pp |
| Finance | 10,0 % | 35,0 % | +25,0 pp |
| Medicine | 28,0 % | 61,0 % | +33,0 pp |
| Law | 72,0 % | 84,0 % | +12,0 pp |

Evaluación específica del checkpoint Law: 100 preguntas, una muestra por prompt fijo, 50 de SARA y 50 de ContractNLI. Resultados: 43/50 en SARA y 41/50 en ContractNLI, es decir, 84/100 combinado frente a 72/100 del modelo original. Se consideran solo las etiquetas de implicación y contradicción, con macro F1 de 0,8394. Se seleccionó la época con mayor número de aciertos, desempatando a favor de la más temprana. Los identificadores de fuente de entrenamiento y evaluación son disjuntos, pero las mismas 100 preguntas se usaron para la selección, por lo que la cifra no mide generalización independiente.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos; con caché KV y activaciones se recomienda un mínimo de 24 GB. La model card no publica estimaciones de VRAM.
- Para el modo FP8 o int4, no hay cuantizaciones oficiales publicadas; conversiones propias mediante herramientas de la comunidad (llama.cpp, AWQ, GPTQ) reducirían el requisito a la mitad (8 bits) o a un cuarto (4 bits), pero estos datos no están validados por el autor.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para despliegues en producción; en consumer, RTX 4090 (24 GB) o RTX A6000 (48 GB) para BF16 completo reduciendo la longitud de contexto o el tamaño de lote.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en BF16 con contexto reducido; para contextos largos sería necesaria una cuantización a 4 bits (no publicada).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag text-generation-inference) y endpoints compatibles (tag endpoints_compatible). No se documenta soporte oficial de vLLM, llama.cpp, Ollama ni TGI con parámetros concretos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el conjunto evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InfronAI/Qwen2.5-7B-Instruct-Law | 7,62 B (7.615.616.512) | No disponible en la model card (base: 32.768) | 84/100 en SARA + ContractNLI | Apache 2.0 | Hugging Face, 0 descargas, 1 like |
| Qwen/Qwen2.5-7B-Instruct | 7,62 B | 32.768 tokens (familia Qwen2.5) | 72/100 en SARA + ContractNLI | Apache 2.0 | Ampliamente disponible |
| Qwen2.5-7B-Instruct ajustado en Math (CAPS) | 7,62 B | Heredado del base | 74,4 % en Math | Apache 2.0 | Publicado en la misma comparativa CAPS |
| Qwen2.5-7B-Instruct ajustado en Medicine (CAPS) | 7,62 B | Heredado del base | 61,0 % en Medicine | Apache 2.0 | Publicado en la misma comparativa CAPS |

Los tres modelos comparables de la familia CAPS comparten arquitectura y licencia, por lo que la comparación relevante es por dominio de especialización: este checkpoint Law mejora 12 puntos sobre el base en su dominio, mientras que los ajustes de Medicine y Finance logran ganancias mayores (+33 y +25 pp) sobre sus respectivas líneas base. No se dispone de comparativas con otros ajustes jurídicos de 7 B.

## Limitaciones y advertencias

- Aviso explícito del autor: es un modelo de investigación destinado a ejercicios de comprensión lectora, por lo que no debe usarse para asesoramiento jurídico real.
- Los resultados de evaluación (84/100) se obtuvieron sobre las mismas 100 preguntas usadas para seleccionar la época; no miden generalización independiente.
- La supervisión se hizo solo en inglés y con etiquetas de implicación y contradicción; el comportamiento en otros idiomas o con etiquetas neutras no está documentado.
- Los racionales sintéticos del entrenamiento pueden contener errores; la card advierte que el maestro infron/a-6.3 revisó las respuestas, pero no garantiza su corrección.
- Riesgo de alucinación: se trata de un ajuste SFT sobre 720 ejemplos; no se aplicó RLHF ni DPO según la model card, lo que no elimina los sesgos y alucinaciones del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen2.5-7B-Instruct conviene verificar las condiciones de la licencia original y las políticas de uso de Qwen.
- Cero descargas y un like en Hugging Face en el momento de la consulta: el checkpoint es reciente y poco validado por la comunidad.
- El repositorio ocupa 15,2 GB (pesos BF16 completos), lo que exige hardware de al menos 24 GB para inferencia cómoda.
- No se proporcionan cuantizaciones oficiales, plantillas de chat modificadas (hay que usar la plantilla original de Qwen2.5) ni guías de despliegue adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/InfronAI/Qwen2.5-7B-Instruct-Law
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Figura de rendimiento CAPS: ./figure_pass_at_1.png (referenciada en la model card; no se ha encontrado URL pública)
- Figura vectorial: ./figure_pass_at_1.pdf (referenciada en la model card; no se ha encontrado URL pública)
- SARA: no disponible URL en la información proporcionada
- ContractNLI: no disponible URL en la información proporcionada
- Maestro infron/a-6.3: no disponible URL en la información proporcionada
- Paper de CAPS: no disponible URL en la información proporcionada
