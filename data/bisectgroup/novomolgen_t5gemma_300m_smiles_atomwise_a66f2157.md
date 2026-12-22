# bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_a66f2157

## Resumen

NovoMolGen_t5gemma_300m_smiles_atomwise_a66f2157 es un punto de control de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup sobre la arquitectura T5Gemma (encoder-decoder de tipo Transformer, derivada de Gemma). El modelo esta especializado en generacion de moleculas representadas como cadenas SMILES, con un enfoque "atomwise" en la tokenizacion del dominio quimico.

El checkpoint cuenta con 302.452.736 parametros totales y una dimension de modelo (`d_model`) de 1024. Se distribuye en formato safetensors bajo la libreria `transformers` y con licencia Apache 2.0, lo que facilita su integracion en pipelines de descubrimiento de farmacos y quimica computacional.

Su relevancia tecnica principal radica en que fue entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, lo que exige aplicar un factor de escala en la lectura de logits (`logit_mult = 384 / 1024 = 0.375`) para obtener una temperatura efectiva correcta. El autor advierte explicitamente de que no debe muestrearse directamente con `AutoModelForSeq2SeqLM` sin ese ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (Transformer encoder-decoder) |
| Parametros totales | 302.452.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en T5Gemma, una variante encoder-decoder de la familia Gemma adaptada al paradigma text2text de T5. La dimension del modelo es `d_model = 1024` y el checkpoint fue entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`. Esta parametrizacion implica que los logits en la salida deben escalarse por `384 / d_model = 0.375` antes del muestreo; el cargador oficial `load_novomolgen` instala automaticamente un hook que aplica este multiplicador de lectura.

La especializacion del modelo es la generacion de moleculas en notacion SMILES con un esquema "atomwise", orientado a la representacion a nivel de atomo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El tag `mup` y el prefijo `NovoMolGen` confirman que forma parte de una familia de modelos quimicos con parametrizacion muP.

## Capacidades

- Generacion de moleculas en notacion SMILES mediante pipeline text2text.
- Modelado de lenguaje quimico especializado (tag `chemistry`, `molecular-generation`).
- Tokenizacion atomwise para representaciones moleculares.
- Compatibilidad con la libreria `transformers` y con endpoints compatibles (`endpoints_compatible`).
- Carga mediante el cargador `load_novomolgen`, que aplica el escalado muP de logits.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo produce cadenas SMILES validas a partir de prompts, lo que permite generar bibliotecas de compuestos para cribado virtual.
- Optimizacion de leads: dado un SMILES de partida, el modelo puede generar variantes estructurales que se filtran posteriormente por propiedades fisicoquimicas.
- Aumento de datos en quimica computacional: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico en pipelines de generacion de novo: integrado como generador en bucles de diseno molecular guiado por scoring.
- Prototipado rapido en entornos de investigacion: al ser un checkpoint de 302 M de parametros con licencia Apache 2.0, es viable para experimentacion academica y despliegue en infraestructura modesta.
- Integracion en servicios de endpoints compatibles: el tag `endpoints_compatible` permite exponer el modelo como API de generacion molecular en plataformas de inferencia gestionada.
- Filtrado y priorizacion de compuestos: combinado con modelos de prediccion de propiedades, el generador alimenta pipelines de seleccion de candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un checkpoint de 302 M de parametros en precision completa (fp32) requiere aproximadamente 1,2 GB de pesos; en fp16/bf16, alrededor de 0,6 GB. El repo ocupa 18,1 GB, lo que sugiere la presencia de multiples revisiones o artefactos adicionales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para inferencia en fp16; para entrenamiento o fine-tuning se recomienda A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB de VRAM en fp16.
- Opciones de despliegue: `transformers` con el cargador `load_novomolgen`; no se documentan soportes especificos para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_300m_smiles_atomwise_a66f2157 | 302 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo requiere aplicar el multiplicador muP de lectura (`logit_mult = 384 / d_model = 0.375`) antes del muestreo; usar `AutoModelForSeq2SeqLM` directamente produce una temperatura efectiva incorrecta.
- No se documentan sesgos conocidos, pero al ser un modelo de lenguaje quimico entrenado sobre datos no especificados, puede reflejar sesgos del corpus de entrenamiento.
- Riesgo de alucinacion: como generador de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit u otras herramientas.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; no obstante, el autor no documenta terminos adicionales.
- Caveat de produccion: el repo ocupa 18,1 GB pese a tener 302 M de parametros, lo que sugiere artefactos extra (posiblemente multiples revisiones o ficheros de entrenamiento) que deben revisarse antes de desplegar.
- No se documentan requisitos de tokenizacion especificos ni el vocabulario atomwise, lo que puede complicar la integracion sin el codigo fuente del autor.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_a66f2157
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
