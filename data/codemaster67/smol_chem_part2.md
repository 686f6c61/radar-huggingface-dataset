# Codemaster67/Smol_chem_part2

## Resumen

Smol_chem_part2 es un modelo de lenguaje pequeno (134,5 millones de parametros) desarrollado por el usuario Codemaster67, resultado de un proceso de preentrenamiento continuado (*continual pre-training*) sobre el modelo base HuggingFaceTB/SmolLM2-135M-Instruct. El objetivo es especializar un modelo generico de 135M en el dominio de la quimica, combinando datos de cadenas SMILES, el corpus ChemPile, texto general de FineWeb e instrucciones.

El modelo se presenta como un experimento de ajuste de dominio con un presupuesto de entrenamiento muy reducido: aproximadamente 1,015 millones de tokens en una unica epoca, con una mezcla efectiva donde dominan SMILES (45,5 %) y ChemPile (44,8 %), mientras que FineWeb e instrucciones quedan en torno al 5 % cada uno. La ventana de contexto de entrenamiento es de 2048 tokens.

Su relevancia radica en ser un caso practico de como especializar modelos ultraligeros en dominios cientificos concretos con recursos minimos (2 GPU, 79 pasos de optimizacion), algo util para prototipado rapido, investigacion en modelos de dominio y despliegue en entornos con hardware muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/4-bit no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de SmolLM2-135M-Instruct, un transformer decoder-only de la familia Llama con 134,5 millones de parametros. El entrenamiento consistio en un preentrenamiento continuado sobre una mezcla de datos quimicos: SMILES (45,5 % de los tokens entrenados, 461.714 tokens), ChemPile (44,8 %, 455.138 tokens), FineWeb (5,0 %, 50.590 tokens) e instrucciones (4,7 %, 47.672 tokens). El total efectivo fue de 1.015.114 tokens en una epoca, contabilizados con el tokenizador de SmolLM2-135M-Instruct.

El proceso uso una longitud de secuencia de 2048 con empaquetado de documentos completos y atencion por documento, 2 GPU con batch 1 y acumulacion de gradiente 4, completando 79 pasos de optimizacion. La tasa de aprendizaje fue de 5e-05 a 5e-06 con decaimiento coseno y calentamiento del 1 %. Las filas de instruccion se entrenaron solo sobre tokens del asistente (prompt enmascarado). La perdida de validacion final fue de 1,8281 global, con 1,4271 en el conjunto de SMILES, 2,753 en el conjunto de repeticion general, 2,1055 en quimica y 1,46 en instrucciones.

## Capacidades

- Generacion de texto en el dominio quimico, especialmente cadenas SMILES y contenido relacionado con ChemPile.
- Conversacion basica heredada del modelo base instruct (formato conversacional).
- Seguimiento de instrucciones limitado, entrenado con enmascarado de prompt sobre el subconjunto de instrucciones.
- Generacion de texto general, aunque degradada por el sesgo hacia datos quimicos (la perdida en repeticion general es notablemente alta: 2,753).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues no documentadas.

## Casos de uso

- Prototipado de generacion de moleculas: el modelo puede generar cadenas SMILES validas como punto de partida para pipelines de diseno molecular, gracias al entrenamiento mayoritario sobre el conjunto de SMILES.
- Filtrado y enriquecimiento de datos quimicos: puede usarse para completar o etiquetar registros de ChemPile en tareas de preprocesado, aprovechando su ajuste al dominio.
- Investigacion en preentrenamiento continuado: sirve como caso reproducible para estudiar el efecto de mezclas de datos y presupuestos minimos en modelos de 135M.
- Despliegue en entornos con hardware muy limitado: al tener 134,5M de parametros, cabe en CPU o GPU de gama baja para demos y pruebas de concepto.
- Generacion de texto tecnico breve en quimica: asistencia en la redaccion de descripciones o resumenes de compuestos, con la cautela de que la perdida en instrucciones es 1,46 y el modelo es muy pequeno.
- Base para ajuste fino posterior: punto de partida para tareas quimicas especificas (prediccion de propiedades, clasificacion) con coste de entrenamiento reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de validacion:

| Conjunto | Perdida |
|---|---|
| Global | 1,8281 |
| SMILES | 1,4271 |
| Repeticion general | 2,753 |
| Quimica | 2,1055 |
| Instrucciones | 1,46 |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 270 MB de pesos mas memoria de activaciones (el repo ocupa 0,5 GB); en cuantizacion de 8 bits o 4 bits, por debajo de 200 MB (cuantizaciones no publicadas, estimacion por tamano).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; tambien A100/H100 para lotes grandes, aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, y en CPU.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta endpoints_compatible), llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Codemaster67/Smol_chem_part2 | 134,5M | 2048 | Quimica (SMILES, ChemPile) | no disponible | Hugging Face |
| HuggingFaceTB/SmolLM2-135M-Instruct | 134,5M | 2048 (modelo base) | General | no disponible en la informacion | Hugging Face |
| Modelos quimicos de mayor tamano (p. ej. ChemLLM, Galactica) | no disponible | no disponible | Quimica/ciencia | no disponible | no disponible |

La comparativa se limita al modelo base, del que este deriva; no se dispone de datos de benchmarks para comparar rendimiento frente a alternativas.

## Limitaciones y advertencias

- Modelo muy pequeno (134,5M) con solo 1,015M de tokens de entrenamiento continuado: capacidad limitada y riesgo alto de alucinacion, especialmente fuera del dominio quimico.
- La perdida en repeticion general (2,753) es alta, lo que sugiere degradacion del conocimiento general tras el ajuste de dominio.
- Sesgos conocidos: no documentados, pero hereda los del modelo base y los de los corpus SMILES/ChemPile.
- Idiomas soportados no documentados; el entrenamiento se realizo con el tokenizador de SmolLM2, predominantemente en ingles.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base antes de produccion.
- No hay cuantizaciones publicadas ni benchmarks; cualquier uso en produccion requeriria evaluacion propia.
- El modelo no esta disenado para tareas de seguridad critica ni para decisiones quimicas con consecuencias reales sin validacion experta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Codemaster67/Smol_chem_part2
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
