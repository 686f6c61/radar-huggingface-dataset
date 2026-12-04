# aimagelab/JAMES-LLaVA-1.5-13b

## Resumen

JAMES-LLaVA-1.5-13b es un artefacto de investigacion publicado por el grupo AIMAGELab (Universita di Modena e Reggio Emilia) que no es un modelo generativo independiente, sino un conjunto de dos componentes auxiliares disenados para operar sobre el modelo vision-lenguaje `llava-hf/llava-1.5-13b-hf`. El primero, denominado J-List, es una "lente jacobiana" (Jacobian lens) compuesta por 39 matrices de 5120x5120 en fp16, una por cada capa del decodificador (0 a 38), que proyecta el estado de un token visual en una capa intermedia al espacio de la capa final, donde la matriz de desembebido `W_U` lo interpreta como una distribucion de tokens. El segundo, JAMES, es un clasificador de alucinaciones que opera sobre las menciones de objetos CHAIR en las descripciones de imagen generadas por el modelo.

El problema que aborda es la deteccion de alucinaciones en modelos vision-lenguaje: situaciones en las que el modelo describe objetos que no aparecen en la imagen. JAMES combina 458 caracteristicas, que incluyen un PCA-256 del estado residual en el indice de hidden state 15 y la evidencia derivada de J-List en las 40 capas, para clasificar cada mencion de objeto como fiel o alucinada. El modelo base sobre el que se construye es LLaVA-1.5-13b, un transformer multimodal de 13 mil millones de parametros con un adaptador visual conectado a un LLM de la familia Llama 2. El repositorio ocupa 2,1 GB, coherente con el almacenamiento de las matrices de proyeccion y el clasificador, no con los pesos completos del modelo base.

La relevancia de esta publicacion reside en su caracter interpretativo: en lugar de reentrenar el VLM, anade una sonda de interpretabilidad que permite auditar las representaciones internas del modelo en el momento de generar descripciones. Es una herramienta util para investigadores que trabajan en evaluacion de fidelidad visual y en mecanismos de atribucion, aunque su naturaleza experimental y su escasa difusion (cero descargas y cero likes en el momento de la consulta) la alejan de un uso en produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente jacobiana (J-List) + clasificador de alucinaciones (JAMES) sobre LLaVA-1.5-13b |
| Parametros totales | No disponible (el artefacto contiene 39 matrices de 5120x5120 fp16 y un clasificador de 458 caracteristicas; los pesos del modelo base no se incluyen) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base LLaVA-1.5-13b, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (los tensores se distribuyen en fp16) |
| Idiomas soportados | No disponible |
| Licencia | Llama 2 |
| Formato de pesos | safetensors (`jlist.safetensors`, `james.safetensors`) |

## Arquitectura y entrenamiento

El componente J-List implementa una tecnica de interpretabilidad basada en el jacobiano: para cada una de las 39 capas del decodificador del modelo LLaVA-1.5-13b se almacena una matriz de 5120x5120 en fp16 que aproxima la transformacion lineal local entre el estado visual en esa capa y el espacio de la capa final. Aplicando esta matriz al estado de un token visual se obtiene una representacion en la base final, que al multiplicarse por la matriz de desembebido `W_U` produce una distribucion de tokens interpretable. Esto permite observar que "dice" internamente el modelo sobre un parche visual concreto en cada profundidad de la red.

El clasificador JAMES se construye sobre las menciones de objetos segun el protocolo CHAIR (Caption Hallucination Assessment with Image Relevance). Para cada mencion extrae 458 caracteristicas: 256 componentes principales del estado residual en el indice de hidden state 15, mas la evidencia derivada de J-List en las 40 capas. La model card no detalla el algoritmo de entrenamiento del clasificador (funcion de perdida, numero de ejemplos, composicion del dataset ni si hubo ajuste fino supervisado), por lo que estos datos deben considerarse no disponibles. La revision del modelo base fijada es `5dda2880bda009266dda7c4baff660b95ca64540`, lo que garantiza reproducibilidad de las representaciones sobre las que se calcularon las matrices.

## Capacidades

- Deteccion de alucinaciones en descripciones de imagen: clasifica cada mencion de objeto generada por LLaVA-1.5-13b como fiel o alucinada respecto al contenido visual.
- Interpretabilidad por capas: la lente jacobiana permite proyectar estados visuales de cualquier capa 0 a 38 al espacio de tokens final, habilitando analisis de atribucion.
- Auditoria de representaciones internas: util para estudiar en que capa emerge la evidencia visual y como se transforma hasta la salida.
- Integracion como pipeline: la libreria `james` expone `JamesPipeline.from_pretrained`, que carga el modelo base y los artefactos auxiliares en una sola llamada.
- No genera texto de forma autonoma: depende del modelo base LLaVA-1.5-13b para producir las descripciones que luego analiza.
- Soporte de tool calling, agentes, vision generativa, audio o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de fidelidad visual en investigacion: dado un conjunto de imagenes, generar descripciones con LLaVA-1.5-13b y usar JAMES para cuantificar la tasa de objetos alucinados por imagen, comparando configuraciones de decodificacion.
- Analisis de atribucion por capas: aplicar J-List a los estados visuales de cada capa para identificar en que profundidad el modelo "confunde" un parche con un objeto inexistente, apoyando estudios de mecanismos internos.
- Auditoria de sistemas VLM en entornos sensibles: en dominios como radiologia o inspeccion industrial, usar el clasificador como filtro de segunda pasada que marque descripciones con posibles objetos no presentes antes de su publicacion.
- Construccion de datasets de alucinaciones etiquetadas: emplear las salidas de JAMES como etiquetas debiles para entrenar o evaluar correctores de sesgo visual en otros modelos.
- Investigacion en interpretabilidad comparada: contrastar la evidencia jacobiana de LLaVA-1.5-13b con la de otros VLMs de la misma familia para estudiar diferencias arquitectonicas en la fidelidad visual.
- Docencia y divulgacion tecnica: ilustrar con un caso concreto como se audita un VLM mediante sondas lineales y matrices jacobianas, usando el pipeline reproducible que ofrece la libreria `james`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el modelo base: LLaVA-1.5-13b en fp16 requiere aproximadamente 26 GB de VRAM; en cuantizacion de 8 bits, en torno a 14-16 GB; en 4 bits, alrededor de 8-10 GB (estimaciones estandar para un transformer de 13B, no confirmadas en la model card).
- VRAM adicional para los artefactos: las 39 matrices de 5120x5120 en fp16 suman aproximadamente 2 GB, coherente con el tamano del repositorio (2,1 GB); el clasificador anade una carga marginal.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 ajustado o 8 bits; RTX 3090/4080 para cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo: si, con cuantizacion del modelo base en 8 o 4 bits en tarjetas de 16-24 GB.
- Opciones de despliegue: la libreria propietaria `james` para el pipeline completo; para el modelo base subyacente pueden emplearse vLLM, TGI, llama.cpp u Ollama, aunque la integracion con los artefactos J-List/JAMES solo esta documentada via `james`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JAMES-LLaVA-1.5-13b | Artefacto auxiliar sobre 13B | No disponible | Deteccion de alucinaciones e interpretabilidad | Llama 2 | Hugging Face (aimagelab) |
| LLaVA-1.5-13b | 13B | No disponible en esta ficha | VLM generativo | Llama 2 | Hugging Face (llava-hf) |
| Otros detectores de alucinacion VLM | No disponible | No disponible | Clasificacion de fidelidad | Variable | No disponible |

La comparativa con detectores alternativos de alucinacion no puede completarse con la informacion proporcionada; se indica "no disponible" para evitar datos no verificados.

## Limitaciones y advertencias

- Dependencia estricta del modelo base: las matrices J-List y el clasificador JAMES se calcularon sobre la revision concreta `5dda2880bda009266dda7c4baff660b95ca64540` de LLaVA-1.5-13b; usar otra revision o un ajuste fino invalida las proyecciones.
- Ambito limitado a descripciones de imagen: el clasificador opera sobre menciones de objetos CHAIR, por lo que no cubre alucinaciones de atributos, relaciones, acciones ni texto.
- Naturaleza experimental: cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados; no debe desplegarse en produccion sin validacion propia.
- Riesgo de falsos positivos y negativos: al ser un clasificador sobre caracteristicas internas, su calibracion no esta documentada y puede variar entre dominios visuales.
- Licencia Llama 2: impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales para el titular de la licencia, requisitos de atribucion y politicas de uso aceptable), que se heredan del modelo base.
- Idiomas: no se especifican; la cobertura linguistica queda sujeta a la del modelo base.
- Sin informacion sobre sesgos: la model card no documenta sesgos demograficos, culturales ni de dominio.
- Requiere GPU con VRAM considerable para el modelo base completo en fp16, lo que limita su uso en entornos de bajos recursos.

## Enlaces

- Hugging Face: https://huggingface.co/aimagelab/JAMES-LLaVA-1.5-13b
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-13b-hf
- Organizacion AIMAGELab: https://huggingface.co/aimagelab
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
