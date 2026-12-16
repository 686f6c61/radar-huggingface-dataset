# bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_1a75f1cd

## Resumen

NovoMolGen es una familia de modelos de lenguaje químico basados en la arquitectura T5Gemma (encoder-decoder transformer de la familia Gemma 2 adaptada a seq2seq) desarrollada por bisectgroup para la generación de moléculas representadas como cadenas SMILES. Este checkpoint concreto (`NovoMolGen_t5gemma_5m_smiles_atomwise_1a75f1cd`) es una variante preentrenada de aproximadamente 4,86 millones de parámetros, con tokenización a nivel de átomo ("atomwise") y entrenada bajo parameterización muP (maximal-update parameterization) con ancho base `d_base = 384`.

El modelo resuelve el problema de la generación condicional de estructuras moleculares válidas en quimioinformática, un caso de uso donde los LLM generalistas fallan por falta de adherencia a las reglas de valencia y sintaxis SMILES. Su relevancia radica en que aplica muP para permitir el escalado controlado de hiperparámetros entre distintos tamaños de la familia NovoMolGen, y en que expone un mecanismo de escalado del readout (`logit_mult = 384 / d_model`) que debe aplicarse obligatoriamente para obtener una temperatura efectiva correcta en inferencia.

El checkpoint tiene licencia Apache 2.0, se distribuye en formato safetensors para la librería `transformers` y ocupa 0,3 GB en el repositorio del Hub. No se han publicado datos de idiomas soportados ni métricas de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer, familia Gemma 2 adaptada a seq2seq) |
| Parametros totales | 4.855.040 (~4,86 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (dominio: notación SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5Gemma, un transformer encoder-decoder que adapta los bloques de Gemma 2 a un esquema seq2seq con atención bidireccional en el encoder y causal en el decoder. Con 4,86 M de parámetros y un ancho de modelo `d_model = 160`, se trata de un checkpoint de escala muy reducida orientado a tareas de generación molecular, no a razonamiento general.

El entrenamiento se realizó bajo parameterización muP con ancho base `d_base = 384`. En muP, los logits brutos deben multiplicarse por `384 / d_model` (en este caso `2,4`) para preservar la temperatura efectiva al cambiar el ancho del modelo. La model card advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar este multiplicador, y recomienda cargar el modelo mediante `load_novomolgen`, que instala automáticamente el hook de escalado del readout. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de moléculas en notación SMILES a partir de prompts condicionales (text2text-generation).
- Tokenización a nivel de átomo ("atomwise"), adecuada para preservar la estructura sintáctica de las cadenas SMILES.
- Modelo de dominio específico para quimioinformática y generación molecular; no es un modelo de propósito general.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el dominio es la notación SMILES, no lenguaje natural).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Generación de librerías virtuales de moléculas: el modelo puede muestrear grandes conjuntos de SMILES candidatos para cribado virtual en descubrimiento de fármacos, aprovechando su tokenización atomwise para reducir errores de valencia.
- Filtrado y priorización en pipelines de quimioinformática: integrado como generador de candidatos en un pipeline que valide con RDKit las moléculas producidas y descarte las inválidas.
- Exploración de espacio químico condicionada: generación de análogos estructurales a partir de prompts que describan propiedades o scaffolds objetivo.
- Aumento de datos para modelos predictivos de propiedades: generar moléculas sintéticas para ampliar datasets de entrenamiento de modelos de QSAR o de predicción de actividad.
- Prototipado de modelos de lenguaje químico a escala reducida: con 4,86 M de parámetros, sirve como baseline ligero para experimentos de arquitectura y tokenización en entornos con recursos limitados.
- Investigación en escalado muP: el checkpoint permite validar el efecto del multiplicador de readout (`384 / d_model`) en modelos de distintos anchos dentro de la familia NovoMolGen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (fp32) para los 4,86 M de parámetros; en fp16/bf16 el peso ocupa aproximadamente 10 MB, más el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; el modelo también puede ejecutarse en CPU sin problemas de rendimiento relevantes.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 1 GB de VRAM, y en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (método recomendado por el autor para aplicar el escalado muP del readout); no se han publicado integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La familia NovoMolGen incluye otros checkpoints con distintos anchos (`d_model`) y configuraciones de tokenización, pero no se han facilitado datos de rendimiento que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador `logit_mult = 384 / d_model = 2,4`; de lo contrario, la temperatura efectiva de los logits será incorrecta. Es imprescindible cargar el modelo con `load_novomolgen`.
- **Dominio muy restringido**: el modelo solo genera notación SMILES; no es apto para tareas de lenguaje natural, razonamiento general ni código.
- **Tamaño muy reducido**: con 4,86 M de parámetros, la capacidad de generalización y la calidad de las moléculas generadas serán limitadas en comparación con modelos de mayor escala.
- **Riesgo de alucinación química**: como todo modelo generativo de SMILES, puede producir cadenas sintácticamente inválidas o moléculas con valencias incorrectas; se recomienda validación con RDKit u otra herramienta quimioinformática en producción.
- **Sesgos**: no se han documentado sesgos específicos, pero el modelo reflejará los sesgos del dataset de entrenamiento (no disponible).
- **Licencia**: Apache 2.0, permite uso comercial con atribución y sin restricciones copyleft.
- **Contexto e idiomas**: no se ha publicado la longitud de contexto ni los idiomas soportados; el dominio efectivo es la notación SMILES.
- **Sin benchmarks publicados**: no hay métricas de validez, unicidad o novedad molecular que permitan evaluar su calidad de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_1a75f1cd
- Repositorio del autor en Hugging Face: https://huggingface.co/bisectgroup
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
