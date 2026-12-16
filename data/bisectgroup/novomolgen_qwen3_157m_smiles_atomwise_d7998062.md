# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_d7998062

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_d7998062 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3 con 158.240.256 parametros, especializado en generacion de moleculas representadas como cadenas SMILES en un esquema atomwise. El modelo se publica bajo licencia Apache 2.0 y con pesos en formato safetensors, listo para su uso con la libreria transformers y compatible con text-generation-inference.

El modelo resuelve el problema de generar representaciones moleculares validas y coherentes en formato SMILES, una tarea central en diseno computacional de farmacos y quimica generativa. Su relevancia tecnica principal radica en que ha sido entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que exige aplicar un multiplicador de lectura logit_mult = 384 / d_model = 0.5 en este checkpoint (d_model = 768) para obtener una temperatura efectiva correcta durante el muestreo.

Al ser un modelo de 157M de parametros, esta disenado para inferencia ligera y fine-tuning en entornos con recursos limitados, lo que lo hace adecuado para experimentacion en quimica generativa y como base para modelos especializados de mayor tamano dentro de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, genera SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3, un transformer causal de tipo decoder-only con 157M de parametros y una dimension de modelo d_model = 768. Ha sido entrenado bajo parametrizacion muP con anchura base d_base = 384, una tecnica que permite transferir hiperparametros optimos entre distintos anchos de modelo y facilita el escalado de la familia NovoMolGen. El checkpoint corresponde a la variante "atomwise" sobre representaciones SMILES, lo que implica que el modelo procesa las moleculas a nivel de atomo dentro de la cadena textual.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica innovacion tecnica documentada explicitamente es el escalado de lectura muP (logit_mult = 384 / d_model), que debe aplicarse obligatoriamente para obtener una temperatura efectiva correcta en el muestreo; la funcion load_novomolgen instala automaticamente el hook de escalado.

## Capacidades

- Generacion de texto en el dominio de la quimica, concretamente generacion de moleculas en notacion SMILES.
- Generacion atomwise: el modelo modela la secuencia SMILES a nivel de atomo.
- Compatible con el pipeline text-generation de transformers y con text-generation-inference.
- Soporte de endpoints compatibles segun los tags del repositorio.
- Capacidad de fine-tuning como checkpoint preentrenado base de la familia NovoMolGen.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponible; el dominio es la notacion SMILES, no lenguaje natural multilingue.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas que sirvan como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en representaciones moleculares atomwise.
- Fine-tuning para quimica medicinal: al ser un checkpoint preentrenado de 157M de parametros, puede ajustarse con datasets propios de moleculas con propiedades deseadas (por ejemplo, inhibidores de una diana concreta) en una sola GPU consumer.
- Aumento de datos para modelos predictivos: generar moleculas sinteticas en SMILES para ampliar datasets de entrenamiento de modelos de prediccion de propiedades (ADMET, solubilidad, toxicidad).
- Exploracion de espacio quimico en pipelines de optimizacion: integrar el modelo en bucles de generacion y evaluacion donde se propongan moleculas y se filtren por propiedades calculadas.
- Prototipado rapido en investigacion academica: su tamano reducido y licencia Apache 2.0 permiten experimentar con generacion molecular sin restricciones comerciales ni requisitos de hardware elevados.
- Base para modelos especializados de mayor escala: servir como punto de partida para escalar dentro de la familia NovoMolGen aplicando la misma parametrizacion muP con anchuras mayores.
- Educacion y demos de quimica generativa: desplegar en entornos de bajo coste (por ejemplo, con text-generation-inference) para ilustrar generacion de moleculas en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,63 GB solo de pesos (158M parametros x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,32 GB de pesos, mas overhead; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,16 GB de pesos; en 4 bits, aproximadamente 0,08 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta claramente orientado a GPUs consumer.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (con load_novomolgen para aplicar el escalado muP), text-generation-inference (segun los tags del repositorio). No se documentan soporte explicito para vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la misma categoria (modelos de lenguaje quimico para generacion de SMILES). La comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise | 158.240.256 | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generacion molecular en SMILES | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El muestreo directo con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP (logit_mult = 0.5 para d_model = 768) produce logits con temperatura efectiva incorrecta; es obligatorio cargar el modelo mediante load_novomolgen.
- Riesgo de generar cadenas SMILES sintacticamente invalidas o quimicamente inestables; se recomienda validacion con herramientas como RDKit antes de usar las moleculas generadas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- No se dispone de datos sobre la longitud de contexto soportada, lo que limita el diseno de prompts con moleculas largas o multiples ejemplos.
- El modelo es de dominio especifico (quimica/SMILES) y no debe esperarse un comportamiento generalista en lenguaje natural.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no documenta garantias de calidad ni evaluaciones de rendimiento en la model card.
- El repositorio ocupa 6.3 GB pese a los 158M de parametros, lo que sugiere la presencia de artefactos adicionales (posiblemente checkpoints de entrenamiento u otros ficheros); conviene revisar el contenido antes de descargar.
- El modelo fue creado en diciembre de 2026 y no registra descargas ni likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_d7998062
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
