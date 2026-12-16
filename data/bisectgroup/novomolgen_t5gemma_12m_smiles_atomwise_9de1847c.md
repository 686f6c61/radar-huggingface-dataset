# bisectgroup/NovoMolGen_t5gemma_12m_smiles_atomwise_9de1847c

## Resumen

NovoMolGen_t5gemma_12m_smiles_atomwise_9de1847c es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura t5gemma, desarrollado por el grupo bisectgroup. El modelo esta disenado para generacion de moleculas representadas como cadenas SMILES, un formato textual estandar para codificar estructuras quimicas, lo que permite aplicar tecnicas de modelado de lenguaje a tareas de quimica computacional como generacion de moleculas novedosas, optimizacion de propiedades o diseno de farmacos.

Se trata de un modelo pequeno, con 12.489.216 parametros totales (aproximadamente 12,5 millones), lo que lo situa en la categoria de modelos ligeros aptos para investigacion en entornos con recursos limitados. El entrenamiento emplea parameterizacion muP (maximal-update parameterization) con ancho base d_base = 384, una tecnica que permite transferir hiperparametros entre distintos tamanos de modelo. El sufijo "atomwise" hace referencia al esquema de tokenizacion utilizado, orientado a atomos individuales en lugar de a fragmentos o subestructuras.

El modelo se distribuye con licencia Apache 2.0, lo que facilita su uso tanto academico como comercial. Su publicacion reciente (diciembre de 2026) y el hecho de que no registre descargas ni likes indican que se trata de un checkpoint de investigacion en fase temprana de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, text2text-generation) |
| Parametros totales | 12.489.216 (aproximadamente 12,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de dominio especifico: quimica / SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante de tipo encoder-decoder derivada de la familia Gemma adaptada al paradigma T5 para tareas de generacion texto-a-texto. Con un ancho de modelo d_model = 256 y 12,5 millones de parametros, se trata de una configuracion compacta orientada a experimentacion y despliegue en recursos modestos.

Un aspecto tecnico destacable es el uso de parameterizacion muP (maximal-update parameterization) con ancho base d_base = 384. Bajo esta parameterizacion, la capa de salida aplica un multiplicador de escala logit_mult = 384 / d_model = 1,5 para este checkpoint. Esto implica que el modelo no debe muestrearse directamente con las clases estandar de transformers sin aplicar dicha correccion: la model card indica explicitamente que debe cargarse mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado del readout muP. Omitir esta correccion produce temperaturas efectivas incorrectas en los logits.

El checkpoint se ha entrenado sobre datos de moleculas codificadas como SMILES con un esquema de tokenizacion "atomwise", es decir, orientado a atomos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de ajuste fino como RLHF o DPO.

## Capacidades

- Generacion de texto condicionada en el dominio quimico, concretamente generacion de cadenas SMILES que representan moleculas.
- Modelado texto-a-texto (text2text-generation) mediante arquitectura encoder-decoder, adecuado para tareas de traduccion entre representaciones o generacion condicionada.
- Generacion de moleculas novedosas en el espacio quimico representado por SMILES.
- Tokenizacion atomwise, que permite un tratamiento granular de los atomos que componen las cadenas SMILES.
- Compatibilidad con el ecosistema transformers y con endpoints compatibles (segun los tags del Hub).
- No se documenta soporte de tool calling, function calling, agentes, capacidades multimodales (vision, audio) ni modo de razonamiento extendido.
- No se documentan capacidades multilingues en sentido natural; el "lenguaje" del modelo es el formalismo SMILES.

## Casos de uso

- Generacion de librerias de moleculas para cribado virtual: el modelo puede muestrear cadenas SMILES novedosas que sirvan como punto de partida para campanas de cribado in silico en descubrimiento de farmacos, aprovechando su entrenamiento especifico en el dominio quimico.
- Optimizacion de propiedades moleculares: mediante generacion condicionada o fine-tuning posterior, el modelo puede emplearse para proponer variantes de moleculas con propiedades objetivo (solubilidad, lipofilia, afinidad estimada) en pipelines de diseno molecular.
- Aumento de datos para modelos predictivos de quimica: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos de prediccion de propiedades (QSAR/QSPR) cuando los datos experimentales son escasos.
- Prototipado rapido en entornos academicos con recursos limitados: sus 12,5 millones de parametros permiten entrenar, ajustar y ejecutar el modelo en una unica GPU de consumo, lo que lo hace adecuado para grupos de investigacion sin infraestructura de gran escala.
- Estudio de parameterizacion muP: el checkpoint sirve como caso practico para investigar la transferencia de hiperparametros entre anchos de modelo bajo muP, dado que documenta explicitamente el factor logit_mult = 1,5.
- Generacion condicionada en pipelines de diseno generativo: al ser un modelo encoder-decoder text2text, puede integrarse en flujos donde una descripcion textual o una representacion intermedia se traduce a una molecula SMILES, por ejemplo en sistemas de diseno asistido por lenguaje natural.
- Benchmarking de tokenizacion atomwise: util como referencia para comparar esquemas de tokenizacion atomo a atomo frente a tokenizaciones basadas en fragmentos en tareas de generacion molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 12,5 millones de parametros, los requisitos son minimos. En precision completa (fp32) los pesos ocupan aproximadamente 50 MB; en fp16/bf16, unos 25 MB. La VRAM total necesaria, incluyendo activaciones y buffers, sera del orden de cientos de megabytes, dependiendo de la longitud de secuencia.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas o en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU de consumo actual e incluso en hardware de gama baja.
- Opciones de despliegue: al estar basado en transformers con pesos safetensors, puede desplegarse con la libreria transformers estandar, siempre que se aplique la correccion muP del readout (via load_novomolgen). No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI; dada la naturaleza text2text del modelo y la necesidad del hook muP, el despliegue recomendado es mediante el codigo de referencia del autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos de generacion molecular basados en transformers (por ejemplo, variantes de ChemGPT o MolT5), pero no se dispone de cifras verificables para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_12m_smiles_atomwise | 12,5 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos: como todo modelo generativo sobre cadenas SMILES, puede producir secuencias sintacticamente incorrectas o quimicamente invalidas; es necesario aplicar validacion con herramientas como RDKit antes de usar las moleculas generadas.
- Dependencia critica de la correccion muP: muestrear con las clases estandar de transformers sin aplicar logit_mult = 1,5 produce logits con temperatura efectiva incorrecta. Debe cargarse via load_novomolgen.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del dataset, por lo que el modelo puede estar sesgado hacia los espacios quimicos sobrerrepresentados en los datos de entrenamiento (por ejemplo, moleculas organicas de bajo peso molecular) y tener cobertura pobre de otras clases.
- Ausencia de datos de evaluacion: no hay benchmarks publicados, por lo que no es posible verificar la calidad de las moleculas generadas ni comparar objetivamente con alternativas.
- Modelo de dominio muy especifico: no es un modelo de lenguaje general; no debe esperarse capacidad de conversacion, razonamiento general ni generacion de texto fuera del dominio quimico.
- Longitud de contexto no documentada: se desconoce el maximo de tokens soportado, lo que limita el diseno de aplicaciones que requieran entradas largas.
- Estado temprano de difusion: cero descargas y cero likes en el Hub en el momento de la consulta; se trata de un checkpoint de investigacion sin validacion comunitaria extensa.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del proyecto NovoMolGen en el repositorio del autor.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_12m_smiles_atomwise_9de1847c
- Repositorio del proyecto NovoMolGen: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
