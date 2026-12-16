# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_0cfe0a8b

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_0cfe0a8b es un checkpoint preentrenado de un modelo de lenguaje químico de la familia NovoMolGen, desarrollado por bisectgroup. Emplea la arquitectura Qwen3 (transformer decoder-only) con 31.928.064 parámetros y está especializado en generación de moléculas representadas como cadenas SMILES, con un enfoque "atomwise" en el tokenizado o la formulación de la tarea. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la librería transformers y con text-generation-inference.

Su relevancia radica en que aplica parameterización de actualización máxima (muP) con anchura base `d_base = 384`, una técnica que permite transferir hiperparámetros de entrenamiento entre anchuras de modelo. Para este checkpoint, con `d_model = 384`, el multiplicador de readout es `logit_mult = 384 / 384 = 1`, por lo que no requiere corrección de temperatura en la decodificación, pero el autor advierte explícitamente de que otros checkpoints de la familia sí la necesitan y deben cargarse mediante `load_novomolgen` para instalar el hook de escalado.

El modelo está orientado a investigación en química computacional y generación de moléculas, no a tareas generales de lenguaje. No se dispone de información sobre idiomas soportados ni sobre resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atención causal estándar. El checkpoint tiene `d_model = 384` y 31,9 millones de parámetros totales. Se entrenó bajo parameterización de actualización máxima (muP) con anchura base `d_base = 384`, lo que implica que la escala de los logits de salida se multiplica por `384 / d_model`. En este checkpoint concreto el factor es 1, por lo que la inferencia directa con `AutoModelForCausalLM` no introduce distorsión de temperatura; sin embargo, el autor recomienda cargar siempre mediante `load_novomolgen` para garantizar la compatibilidad con el resto de la familia y evitar errores si se reutiliza el código con checkpoints de otra anchura.

La especialización "atomwise" y el dominio SMILES indican que el modelo fue entrenado sobre representaciones textuales de moléculas (cadenas SMILES) con un esquema de tokenización o supervisión a nivel de átomo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO o ajuste fino supervisado.

## Capacidades

- Generación de texto especializada en cadenas SMILES para representar moléculas.
- Generación de moléculas válidas en el dominio químico (según la especialización declarada en los tags: chemistry, molecular-generation).
- Compatibilidad con la librería transformers y con text-generation-inference (endpoints compatibles).
- Carga mediante el helper `load_novomolgen`, que instala el hook de escalado muP.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se ha documentado soporte de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de bibliotecas de moléculas candidatas: el modelo puede muestrear cadenas SMILES para construir conjuntos virtuales que alimenten cribados in silico en descubrimiento de fármacos, aprovechando su especialización química.
- Filtrado previo en pipelines de quimioinformática: generar moléculas y pasarlas por validadores RDKit para descartar SMILES inválidos antes de cálculos de docking o propiedades ADMET.
- Exploración de espacio químico en investigación: muestrear variantes alrededor de scaffolds conocidos para estudiar regiones poco cubiertas del espacio molecular.
- Prototipado de modelos generativos en química: servir como checkpoint base pequeño (32M parámetros) para experimentos de ajuste fino con datasets propios de moléculas.
- Integración en servicios de text-generation-inference: desplegar el modelo como endpoint compatible con la API de TGI para consumo desde aplicaciones de quimioinformática.
- Evaluación de técnicas muP: al ser un checkpoint con `d_model = d_base = 384`, permite validar pipelines de carga y escalado antes de pasar a variantes de mayor anchura de la familia NovoMolGen.
- Generación condicionada en tareas de diseño molecular: si se ajusta con prompts específicos (por ejemplo, propiedades objetivo), puede emplearse para proponer estructuras candidatas en ciclos de diseño-generación-evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 128 MB para los pesos (31,9M parámetros × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 64 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; también cabe en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: transformers (con `load_novomolgen`), text-generation-inference (endpoints compatibles), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado).
- Latencia y throughput estimados: no disponibles; por el tamaño reducido se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise_0cfe0a8b | 31,9M | no disponible | Química (SMILES) | Apache 2.0 | Hugging Face |
| Modelos Qwen3 estándar (p. ej. Qwen3-0.6B) | ~600M | no disponible en esta ficha | Lenguaje general | Apache 2.0 (según familia Qwen3) | Hugging Face |
| Modelos químicos tipo ChemGPT / MolGPT | no disponible | no disponible | Química (SMILES) | variable | Hugging Face / repos académicos |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada. La comparativa se limita a parámetros, dominio y licencia.

## Limitaciones y advertencias

- El modelo está especializado en generación de SMILES; no debe esperarse un comportamiento competente en lenguaje general, razonamiento o código.
- Riesgo de generar SMILES sintácticamente inválidos o químicamente inestables; se recomienda validación con RDKit u otras herramientas antes de cualquier uso downstream.
- No se ha documentado el dataset de entrenamiento, por lo que no es posible evaluar sesgos de cobertura química ni sesgos de otro tipo.
- La carga directa con `AutoModelForCausalLM` sin el hook de escalado muP puede producir temperaturas efectivas incorrectas en checkpoints de la familia con `d_model != 384`; para este checkpoint concreto el factor es 1, pero se recomienda usar `load_novomolgen` por consistencia.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos completos.
- No hay información sobre longitud de contexto, idiomas ni cuantizaciones soportadas; en producción conviene validar estos extremos empíricamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo recién publicado y sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_0cfe0a8b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
