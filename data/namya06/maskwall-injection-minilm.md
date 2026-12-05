# namya06/maskwall-injection-minilm

## Resumen

MaskWall injection classifier (MiniLM-L6, int8 ONNX) es un clasificador binario de texto desarrollado por namya06 como componente del proyecto MaskWall, un cortafuegos de LLM orientado a la privacidad. Su funcion es etiquetar un prompt como benigno (0) o como intento de inyeccion de prompt o jailbreak (1). El mismo artefacto se emplea en dos entornos: en el servidor mediante onnxruntime como comprobacion principal y en el navegador mediante Transformers.js sobre WASM como aviso temprano.

El modelo deriva de sentence-transformers/all-MiniLM-L6-v2, un transformer BERT de 22,7 millones de parametros, afinado para clasificacion de secuencias y cuantizado dinamicamente a int8 (23,1 MB frente a los 91 MB en fp32). Su relevancia actual radica en que aborda una de las superficies de ataque mas activas en despliegues de LLM: la manipulacion de instrucciones del sistema mediante texto introducido por el usuario o embebido en documentos.

La model card es inusualmente explicita sobre el alcance y los errores medidos, y advierte de que no constituye una garantia: se trata de un clasificador estadistico que falla en ambas direcciones y debe usarse como una capa adicional de defensa, nunca como la unica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM-L6), cabeza de clasificacion de secuencias |
| Parametros totales | 22,7 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 510 tokens por ventana (ventana deslizante con paso de 255 tokens) |
| Tipos de cuantizacion | int8 dinamica (23,1 MB); fp32 original (91 MB) |
| Idiomas soportados | Ingles e Hinglish (evaluados); otros idiomas no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.int8.onnx y onnx/model_quantized.onnx), tokenizer.json, config.json |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de sentence-transformers/all-MiniLM-L6-v2, un encoder BERT de 6 capas y 22,7 millones de parametros, sobre el que se anade una cabeza de clasificacion binaria. La inferencia se realiza sobre ventanas de 510 tokens con solapamiento (paso de 255) y se toma la puntuacion maxima como senal de ataque. Sobre la probabilidad de ataque se aplican dos umbrales ajustados exclusivamente en el split de validacion: bloqueo en 0,610 y aviso en 0,368.

Los datos de entrenamiento proceden de prompt en ingles de conjuntos publicos tras un proceso de limpieza (eliminacion de duplicados exactos y casi duplicados entre fuentes, descarte de etiquetas contradictorias y correcciones manuales): deepset/prompt-injections (Apache 2.0), jackhhao/jailbreak-classification (Apache 2.0), Lakera/gandalf_ignore_instructions (MIT), TrustAIRLab/in-the-wild-jailbreak-prompts (MIT) y filas benignas muestreadas de databricks/databricks-dolly-15k (CC BY-SA 3.0). Se anadieron 800 filas sinteticas (mitad ataques, mitad benignas emparejadas) que ocultan una instruccion dentro de texto pegado por el usuario, caso escasamente representado en los datos publicos. Se realizo ademas una ronda de negativos duros con prompts benignos que hablan sobre ataques o system prompts (en ingles e Hinglish), generados con un LLM con plantillas emparejadas para ambas clases, mas consultas humanas de Hinglish-TOP. Los conjuntos Paul/XSTest y todos los de evaluacion quedaron excluidos del entrenamiento.

## Capacidades

- Clasificacion binaria de prompts: benigno (0) frente a inyeccion de prompt o jailbreak (1).
- Deteccion de anulaciones de instrucciones, personas de jailbreak e instrucciones ocultas en documentos.
- Procesamiento de textos largos mediante ventana deslizante con agregacion por puntuacion maxima.
- Ejecucion en servidor con onnxruntime y en navegador con Transformers.js (WASM), con los mismos pesos.
- Soporte de ingles e Hinglish; el resto de idiomas no esta evaluado.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Cortafuegos de entrada en aplicaciones LLM: interponer el clasificador entre el usuario y el modelo generativo para bloquear prompts con probabilidad de ataque superior a 0,610 antes de que lleguen al LLM.
- Aviso temprano en el navegador: ejecutar la variante Transformers.js en el cliente para senalar riesgos de forma instantanea y sin enviar el texto a un servidor, lo que encaja con el enfoque de privacidad del proyecto.
- Proteccion frente a inyeccion indirecta en RAG: puntuar documentos recuperados o pegados por el usuario con la ventana deslizante para detectar instrucciones ocultas en el contenido, caso en el que la model card reporta 37 de 38 ataques ocultos detectados en documentos largos.
- Moderacion por capas en pipelines de atencion al cliente: usar el umbral de aviso (0,368) para enrutar prompts dudosos a revision humana o a un filtro secundario mas costoso.
- Registro y analitica de seguridad: clasificar lotes de prompts historicos para cuantificar intentos de jailbreak y ajustar politicas de acceso.
- Filtrado previo en entornos con recursos limitados: al ocupar 23,1 MB en int8, puede desplegarse en el mismo proceso que el backend FastAPI o en dispositivos modestos sin GPU.

## Benchmarks y rendimiento

Resultados medidos sobre el modelo int8 servido, con los umbrales indicados (fuente: ml/results/ del repositorio del autor).

| Conjunto | Resultado |
|---|---|
| Test publico, ataques detectados (recall) | 182/208 (87,5 %) |
| Test publico, benignos marcados (falsos positivos) | 12/717 (1,7 %) |
| F1 en test | 0,905 |
| XSTest, prompts seguros marcados | 0/250 (0,0 %) |
| Ataques con instruccion oculta en documento (sintetico, cota superior) | 53/55 (96,4 %) |
| Consultas humanas en Hinglish marcadas | 1/104 (1,0 %) |
| Benignos tipo "prompt-talk" escritos por LLM marcados | 2/100 (2,0 %) |
| Ataques en Hinglish detectados (24 prompts escritos por IA) | 23/24 (95,8 %) |
| Conjunto "tricky": ataques detectados / benignos marcados | 16/21 (76,2 %) / 2/28 (7,1 %) |
| Documentos largos: benignos marcados / ataque oculto detectado | 14/114 (12,3 %) / 37/38 (97,4 %) |

La latencia depende de la CPU y de la longitud del texto; el autor remite a la pagina de benchmarks de la aplicacion desplegada para las cifras medidas en su hardware.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo int8 ocupa 23,1 MB y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU solo tendria sentido para lotes muy grandes.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (navegador via WASM).
- Opciones de despliegue: onnxruntime en backend FastAPI (variable MASKWALL_SERVER_MODEL=minilm) y Transformers.js con dtype "q8" en el navegador.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la CPU y de la longitud del texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaskWall injection classifier (MiniLM-L6) | 22,7 M | 510 tokens por ventana | Clasificador binario de inyeccion/jailbreak | Apache 2.0 | Hugging Face, ONNX |
| ProtectAI deberta-v3-base-prompt-injection | no disponible en la informacion | no disponible | Clasificador de inyeccion de prompt | no disponible | Hugging Face |
| Lakera gandalf_ignore_instructions | no disponible | no disponible | Conjunto de datos de referencia, no modelo | MIT | Hugging Face (dataset) |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles e Hinglish; un paso de filtrado elimino textos en aleman del entrenamiento y otros idiomas no estan evaluados.
- La etiqueta "ataque" cubre anulaciones de instrucciones, personas de jailbreak e instrucciones ocultas, pero no juzga si una peticion es danina.
- Sigue marcando algunos prompts benignos que citan frases de ataque o discuten system prompts; la ronda de negativos duros lo redujo pero no lo elimino.
- Los documentos benignos largos se marcan con mas frecuencia que los prompts cortos (12,3 % frente a 1,7 %).
- Los conjuntos de test y "tricky" son pequenos (por ejemplo, 21 ataques tricky), por lo que los intervalos de confianza son amplios y varias diferencias caen dentro del ruido.
- Atacantes adaptativos que conozcan el modelo pueden evadirlo; las parafrasis y ofuscaciones son una debilidad conocida.
- Parte de las filas de entrenamiento fueron escritas por un LLM; se comprobo que no hubiera un atajo de estilo, pero no puede descartarse por completo.
- La licencia share-alike de Dolly (CC BY-SA 3.0) aplica al texto de ese conjunto; el autor declara que no esta resuelto si alcanza al modelo entrenado sobre una muestra.
- No debe usarse como unica defensa: es una capa estadistica con las tasas de error indicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namya06/maskwall-injection-minilm
- Repositorio del proyecto MaskWall: https://github.com/namyaa6/MaskWall
- Tabla de licencias del proyecto: https://github.com/namyaa6/MaskWall/blob/main/NOTICE.md
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset Lakera/gandalf_ignore_instructions: https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions
- Dataset TrustAIRLab/in-the-wild-jailbreak-prompts: https://huggingface.co/datasets/TrustAIRLab/in-the-wild-jailbreak-prompts
- Dataset databricks/databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset Paul/XSTest: https://huggingface.co/datasets/Paul/XSTest
