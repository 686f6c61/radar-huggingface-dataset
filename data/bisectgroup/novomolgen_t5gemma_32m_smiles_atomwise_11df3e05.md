# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_11df3e05

## Resumen

NovoMolGen_t5gemma_32m_smiles_atomwise_11df3e05 es un modelo de lenguaje quimico preentrenado por bisectgroup, basado en la arquitectura t5gemma (encoder-decoder derivada de Gemma) y con aproximadamente 30,8 millones de parametros. Esta especializado en generacion de moleculas representadas como cadenas SMILES mediante tokenizacion atomwise, es decir, token a nivel de atomo en lugar de subpalabras BPE. El modelo se encuadra dentro de la familia NovoMolGen, una linea de modelos quimicos entrenados bajo parametrizacion de actualizacion maxima (muP) con anchura base de 384.

Su relevancia radica en dos aspectos tecnicos. Primero, aplica muP de forma consistente, lo que permite escalar la anchura del modelo sin reajustar hiperparametros de optimizacion, una propiedad util para investigacion en modelos quimicos de distinto tamano. Segundo, el checkpoint requiere aplicar un multiplicador de lectura muP (`logit_mult = 384 / d_model`) para que la temperatura efectiva de muestreo sea correcta; en este checkpoint concreto `d_model = 384`, por lo que el multiplicador es 1, pero la libreria de carga debe instalarlo igualmente para mantener compatibilidad con el resto de la familia.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors y compatible con la libreria transformers, con un tamano de repositorio de 1,7 GB. No se han publicado datos de idiomas soportados ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer derivada de Gemma) |
| Parametros totales | 30.829.056 (aproximadamente 30,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 384 |
| Parametrizacion | muP (maximal-update parameterization), d_base = 384 |
| Tokenizacion | atomwise sobre cadenas SMILES |
| Libreria | transformers |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante encoder-decoder de la familia Gemma adaptada al paradigma T5, con 30,8 millones de parametros y anchura `d_model = 384`. La tokenizacion es atomwise sobre representaciones SMILES: cada atomo o simbolo quimico relevante se trata como una unidad de token, lo que evita la fragmentacion arbitraria de cadenas SMILES que produce un tokenizador BPE convencional y facilita el aprendizaje de la gramatica quimica.

El entrenamiento se realiza bajo parametrizacion de actualizacion maxima (muP) con anchura base 384. En muP, la escala de inicializacion, la tasa de aprendizaje y el multiplicador de lectura de logits se ajustan en funcion de la anchura del modelo, de modo que un checkpoint entrenado a una anchura dada puede transferirse a otras anchuras sin reajustar hiperparametros. En concreto, la lectura de logits se escala como `logits = raw_logits * (384.0 / d_model)`; para este checkpoint, con `d_model = 384`, el multiplicador es 1. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset quimico ni sobre si se aplico RLHF, DPO u otra fase de ajuste por preferencias.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de un contexto o prefijo quimico, mediante generacion texto-a-texto (text2text-generation).
- Modelado de lenguaje quimico a nivel de atomo gracias a la tokenizacion atomwise, lo que permite manipular cadenas SMILES con granularidad atomica.
- Generacion condicionada: al ser un modelo encoder-decoder, puede recibir una secuencia de entrada (por ejemplo, un prefijo o una condicion estructural) y producir una secuencia de salida.
- Compatibilidad con la libreria transformers y con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se ha documentado capacidad multilingue en lenguaje natural; el dominio es exclusivamente quimico.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento temprano: el modelo puede muestrear cadenas SMILES validas a partir de un prefijo o condicion estructural, sirviendo como generador inicial en pipelines de cribado virtual antes de aplicar filtros de propiedades y docking.
- Aumento de datos quimicos: dado que opera a nivel de atomo y con 30,8 M de parametros, puede generar variantes de moleculas de una biblioteca existente para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico condicionada: en tareas de optimizacion de moleculas, el modelo puede recibir como entrada una representacion parcial y completar la estructura, integrándose en bucles de optimizacion guiada.
- Investigacion en escalado con muP: al estar entrenado bajo muP con `d_base = 384`, sirve como checkpoint de referencia para estudiar la transferencia de hiperparametros entre anchuras dentro de la familia NovoMolGen.
- Prototipado de modelos quimicos en entornos con recursos limitados: con 30,8 M de parametros, el modelo cabe en GPU de consumo y permite iterar rapidamente en experimentos de generacion molecular.
- Base para ajuste fino en tareas quimicas especificas: el checkpoint preentrenado puede ajustarse posteriormente para tareas como generacion de analogos, completado de reacciones o generacion condicionada a propiedades, partiendo de una representacion atomwise ya aprendida.
- Validacion de pipelines de generacion molecular: por su tamano reducido, es adecuado para probar infraestructura de inferencia (carga, tokenizacion atomwise, aplicacion del multiplicador muP) antes de pasar a checkpoints mayores de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 30,8 M de parametros, los pesos en fp32 ocupan aproximadamente 123 MB y en fp16/bf16 unos 62 MB; el consumo total depende del tamaño de lote y de la longitud de contexto, pero cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien puede ejecutarse en CPU para inferencia de baja latencia en lotes pequenos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM libre.
- Opciones de despliegue: la model card indica cargar mediante `load_novomolgen` del paquete `src.utils.runtime` del autor, que instala el hook de escalado muP. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La familia NovoMolGen incluye otros checkpoints con distintos tamanos y configuraciones, pero no se han facilitado sus especificaciones para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_32m_smiles_atomwise_11df3e05 | 30,8 M | no disponible | Apache 2.0 | Hugging Face |
| Otros checkpoints NovoMolGen | no disponible | no disponible | no disponible | no disponible |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar cadenas SMILES sintacticamente invalidas o quimicamente inestables; no se documenta ningun filtro de validez integrado en el checkpoint.
- El modelo requiere aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model`) para un muestreo correcto. Aunque en este checkpoint el multiplicador es 1, la model card advierte explicitamente de no muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin el hook de escalado, ya que en anchuras distintas la temperatura efectiva seria incorrecta.
- No se han documentado sesgos conocidos ni evaluaciones de sesgo; al ser un modelo de dominio quimico, los sesgos relevantes serian los del dataset de entrenamiento (infrarrepresentacion de ciertas clases de moleculas), pero no se dispone de datos.
- No se dispone de informacion sobre longitud de contexto maxima, lo que limita la planificacion de inferencia con moleculas grandes o prefijos largos.
- No se ha documentado el dataset de entrenamiento ni el numero de tokens, por lo que no es posible evaluar la cobertura del espacio quimico.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como checkpoint de investigacion sin garantias de validez quimica para produccion farmaceutica.
- El codigo de carga (`src.utils.runtime`, `load_novomolgen`) no forma parte del repositorio de Hugging Face segun la informacion disponible, por lo que el usuario debe obtenerlo del repositorio del autor.
- No se documentan capacidades multilingues ni de lenguaje natural; no debe usarse como modelo generalista de texto.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_11df3e05
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
