# euhidaman/neon-inspection-autovi

## Resumen

Neon inspection — AutoVI pipe staples es un modelo de inspeccion visual industrial desarrollado por euhidaman (bajo la etiqueta Zevion Labs) que clasifica fotografias de grapas de retencion de tuberias en ensamblajes de automocion. El modelo recibe una unica imagen de 224 × 224 RGB y devuelve una frase corta de inspeccion junto con una decision entre PASS, REJECT o UNCERTAIN. Esta entrenado especificamente sobre la categoria pipe_staple del dataset AutoVI, procedente de lineas de produccion de Renault.

Tecnicamente no es un VLM de proposito general: combina un prefijo MobileNetV2 congelado (alpha 0.35, inicializado con ImageNet) con un decodificador GRU condicionado por imagen e instruccion de 257.961 parametros entrenado desde cero. El payload compilado en INT8 ocupa aproximadamente 0,58 MB y esta disenado para ejecutarse en host Linux x86-64 o, en teoria, en placas Coral, sin necesidad de GPU.

La relevancia del modelo es acotada y debe interpretarse con cautela: ambos releases fallaron los criterios de aceptacion de calidad del proyecto, la inferencia en placa Coral fisica no ha sido verificada y el modelo solo cubre una unica vista de un unico componente. Es util como referencia de investigacion sobre inspeccion industrial de bajo coste, no como sistema de control de calidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (MobileNetV2 alpha 0.35, prefijo congelado) + decodificador GRU condicionado por imagen e instruccion |
| Parametros totales | 257.961 (solo decodificador; prefijo MobileNetV2 congelado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (maximo 24 tokens de salida, vocabulario de 41 tokens) |
| Tipos de cuantizacion | INT8 en encoder y matrices del decodificador por filas; aritmetica y activaciones del decodificador en FP32 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | TFLite (payload compilado encoder + decodificador, ~0,58 MB) |

## Arquitectura y entrenamiento

El modelo es un hibrido CNN + RNN. La parte visual es un prefijo MobileNetV2 con alpha 0.35 congelado, inicializado con pesos de ImageNet y truncado tras la expansion del bloque 13, que procesa entradas de 224 × 224 RGB. Sobre las caracteristicas extraidas se situa un decodificador GRU entrenado desde cero, condicionado por la imagen y por la instruccion, con un vocabulario de 41 tokens y un maximo de 24 tokens de salida. El encoder y las matrices del decodificador estan cuantizados a INT8 (estas ultimas por filas), mientras que las activaciones y la aritmetica del decodificador permanecen en FP32; no es un modelo completamente entero ni de 1,58 bits.

El entrenamiento uso 191 imagenes normales de origen, divididas en 153 de entrenamiento y 38 de validacion antes de aumentar. Las vistas de entrenamiento contienen anomalias sinteticas explicitas; las 117 anomalias reales del conjunto de test no se usaron como ejemplos de entrenamiento. El decodificador se entreno con 1.530 vistas aumentadas y se valido con 228. Las frases de supervision se derivaron de las etiquetas y anotaciones del dataset. No se trata de un fine-tuning de un modelo fundacional Neon existente, sino de un entrenamiento desde cero del decodificador sobre caracteristicas visuales congeladas.

## Capacidades

- Inspeccion visual binaria (defecto / sin defecto) de grapas de retencion de tuberias en una unica vista de ensamblaje.
- Generacion de una frase corta de inspeccion (por ejemplo, "reject visible anomaly.") a partir de la imagen y una instruccion.
- Emision de una decision de tres clases: PASS, REJECT o UNCERTAIN, con una comprobacion de confianza/politica que puede retener la decision aunque la frase generada suene concluyente.
- Dos modos de informe soportados: summary y location.
- Inferencia local en CPU sobre Linux x86-64 con Python 3.11, sin GPU.
- SDK Python (neon_sdk.coral_inspection) y CLI (neon_inspect.py) con modo watch para procesar directorios de entrada y volcar resultados a inspection.jsonl.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.
- No genera mascaras de segmentacion ni cajas delimitadoras del defecto.

## Casos de uso

- Inspeccion de referencia en investigacion: usar el modelo como linea base reproducible para estudiar inspeccion industrial de muy bajo coste computacional sobre el dataset AutoVI, comparando decisiones PASS/REJECT/UNCERTAIN con las etiquetas oficiales.
- Prototipado de pipelines de vision en CPU: integrar el SDK en un script Python que procese lotes de imagenes de una camara fija y registre decisiones en JSONL, aprovechando que no requiere GPU.
- Evaluacion de despliegue en hardware embebido: emplear el payload TFLite de ~0,58 MB para experimentar con compilacion para Coral u otros aceleradores, teniendo en cuenta que la inferencia en placa fisica no esta verificada.
- Triaje con revision humana: configurar el umbral de la comprobacion de politica para derivar a UNCERTAIN los casos dudosos y reducir el riesgo de falsos negativos en un flujo donde un operario revisa manualmente.
- Docencia y demostraciones: ilustrar arquitecturas hibridas CNN-RNN con decodificador condicionado por instruccion en un caso real de vision industrial, usando el fixture de entrenamiento incluido para comprobar la instalacion.
- Monitorizacion de deriva en laboratorio: ejecutar el modo watch sobre un directorio de imagenes entrantes para observar la distribucion de decisiones a lo largo del tiempo y detectar cambios en las condiciones de captura.
- Validacion de cuantizacion: comparar las predicciones del modelo INT8 con los pesos de referencia incluidos en el repositorio para estudiar el impacto de la cuantizacion en un decodificador de muy pocos parametros.

## Benchmarks y rendimiento

Resultados registrados sobre las 305 imagenes oficiales de test de la categoria, en modo location y comparando solo presencia de defecto:

| Resultado | Imagenes |
|---|---:|
| Detecta correctamente un defecto | 43 |
| Identifica correctamente ausencia de defecto | 55 |
| No detecta un defecto (falso negativo) | 17 |
| Falsa alarma (falso positivo) | 45 |
| Requiere revision humana (UNCERTAIN) | 145 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que la deteccion correcta de defecto no garantiza que la ubicacion generada sea correcta, y que ambos releases fallaron los criterios globales de aceptacion de calidad del proyecto.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU.
- GPU recomendadas: ninguna; no se requiere GPU.
- Compatibilidad con GPU de consumo: irrelevante para el diseno actual, al no usar aceleracion grafica.
- Host soportado: Linux x86-64 con Python 3.11. Otros hosts requieren una compilacion nativa de las librerias validada por separado.
- Despliegue: SDK Python incluido (package/sdk), CLI neon_inspect.py con modo watch, y payload TFLite para potencial despliegue en Coral (no verificado en placa fisica).
- Entorno de ejecucion: en el cluster Nibi la inferencia debe lanzarse dentro de una asignacion Slurm.
- Latencia y throughput: no disponibles en la informacion proporcionada. El payload compilado ocupa ~0,58 MB, pero el tamano del payload no equivale al pico de RAM.
- Restriccion de integridad: no escribir nuevos ficheros dentro de package/, ya que el SDK verifica el inventario completo y los hashes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables con otros modelos de inspeccion industrial en la informacion proporcionada. A modo de referencia estructural:

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neon inspection — AutoVI pipe staples | 257.961 (decodificador) + prefijo MobileNetV2 congelado | Imagen 224 × 224 RGB, salida de hasta 24 tokens | no disponible | Hugging Face, TFLite + SDK |
| VLMs de proposito general (p. ej. familia LLaVA, Qwen-VL) | Miles de millones | Contexto de miles de tokens, multiples tareas | variables | Hugging Face, safetensors/GGUF |
| Clasificadores CNN de inspeccion industrial | Millones | Imagen fija, salida de clase | variables | variables |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible.

## Limitaciones y advertencias

- Alcance muy restringido: solo cubre la categoria pipe_staple; no es un VLM de proposito general ni un sistema de control de calidad industrial probado.
- Ambos releases fallaron los criterios globales de aceptacion de calidad del proyecto, segun el propio autor.
- Tasa elevada de revision humana (145 de 305 imagenes) y de falsas alarmas (45), con 17 falsos negativos sobre el conjunto de test.
- La inferencia en placa Coral fisica no ha sido verificada; solo se ha ejecutado en host.
- No genera mascara de segmentacion ni caja delimitadora; las anotaciones rojas de la demo web provienen del dataset, no del modelo.
- Las acciones de controlador son simuladas, no instrucciones para maquinaria real.
- Riesgo de alucinacion en la frase generada: la comprobacion de confianza puede retener la decision aunque el texto suene definitivo.
- Solo soporta ingles.
- La licencia no esta disponible, lo que impide confirmar condiciones de uso comercial; la imagen de ejemplo del dataset AutoVI se distribuye bajo CC BY-NC-SA 4.0, lo que restringe usos comerciales sobre ese material.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con imagenes de lineas de produccion de Renault, el rendimiento puede degradarse con otras condiciones de iluminacion, camara o montaje.
- Restriccion operativa: no escribir ficheros dentro de package/ por la verificacion de hashes del SDK.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/euhidaman/neon-inspection-autovi
- Demo web: https://zevion-neon-inspection.netlify.app/?v=4
- Dataset AutoVI (Zenodo): https://zenodo.org/records/10459003
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
