# cbarkinozer/LFM3-1.7B-Turkish-DPO-Constraint-Following

## Resumen

LFM3-1.7B-Turkish-DPO-Constraint-Following es un ajuste fino experimental del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario cbarkinozer. Se construye en dos etapas: primero un preentrenamiento continuado en turco y un SFT por autodestilación (cbarkinozer/LFM3-1.7B-Turkish-SFT) y, sobre esa base, una ronda adicional de LoRA cuyo objetivo combina DPO con un término SFT sobre las respuestas elegidas. El resultado es un modelo que mejora de forma sustancial el cumplimiento de restricciones explícitas y verificables en turco (límites de palabras y frases, listas con viñetas, palabras obligatorias y prohibidas, ausencia de saludos o preguntas de cierre).

El problema que aborda es concreto: los modelos pequeños suelen ignorar restricciones de formato comprobables por código. Según la model card, el modelo pasa todas las restricciones en el 77,0% de las respuestas de un conjunto de test reservado de 700 prompts con 4 muestras cada uno, frente al 43,9% del modelo SFT del que parte. El autor lo presenta explícitamente como un artefacto de investigación, no como una mejora general del turco: gramática, lectura, matemáticas y tool calling se mantienen dentro del ruido estadístico.

La arquitectura subyacente es la de LFM3-1.7B de LiquidAI (familia LFM3, licencia lfm1.0), con 1.728.801.536 parámetros reales según safetensors y un repositorio de 3,5 GB. El modelo soporta turco e inglés y se distribuye en formato safetensors con código personalizado (custom_code) para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de LiquidAI; detalles internos no disponibles) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors |
| Libreria | transformers (requiere custom_code) |
| Modelo base | cbarkinozer/LFM3-1.7B-Turkish-SFT (a su vez derivado de LiquidAI/LFM3-1.7B) |
| Dataset de entrenamiento | cbarkinozer/LFM3-1.7B-Turkish-DPO-Constraint-Following-Dataset (4.012 pares de entrenamiento y 700 prompts reservados) |
| Descargas | 387 |
| Tamano del repositorio | 3,5 GB |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, al que se le aplico un preentrenamiento continuado en turco seguido de un SFT por autodestilación, dando lugar al checkpoint intermedio LFM3-1.7B-Turkish-SFT. Sobre ese checkpoint se aplica una segunda ronda de entrenamiento LoRA cuya funcion de perdida es DPO mas un termino SFT calculado sobre las respuestas elegidas, de modo que el modelo es simultaneamente un modelo SFT y un modelo DPO. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los hiperparametros del DPO.

El dataset asociado contiene 4.012 pares de entrenamiento y 700 prompts reservados para evaluacion. El autor documenta un control experimental relevante: un SFT plano sobre las mismas respuestas elegidas (sin DPO) mejora la metrica principal solo +6,8 y +8,4 puntos, mientras que el modelo completo gana +33,0 y +31,5 puntos, lo que atribuye aproximadamente +26 y +23 puntos al componente DPO (intervalo del 95% de la diferencia frente al control: +23,9 a +28,6 y +20,6 a +25,5). El modelo publicado corresponde a la semilla 101; existe una repeticion con semilla 102. No se documentan innovaciones de decodificacion especulativa ni mecanismos de atencion alternativos en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Cumplimiento de restricciones verificables en turco: numero exacto de frases, numero maximo de frases, numero maximo de palabras, listas con viñetas, palabras obligatorias, palabras prohibidas, ausencia de saludos y ausencia de preguntas de cierre.
- Razonamiento matematico, con modo thinking activable (etiquetas think) y desactivable.
- Generacion de codigo (evaluado con HumanEval en modo thinking on y off).
- Tool calling / function calling en turco e ingles.
- Razonamiento simbolico en turco e ingles.
- Comprension lectora multilingue (turco e ingles, evaluada con Belebele).
- Conocimiento grammatical del turco (evaluado con TurBLiMP).
- Seguimiento de instrucciones generales (evaluado con IFEval strict), sin mejora significativa respecto al modelo base.

## Casos de uso

- Validacion de formatos en pipelines de datos: el modelo puede generar respuestas que respetan limites exactos de frases y palabras, util para producir contenido que debe encajar en campos con restricciones de longitud verificadas por codigo.
- Generacion de resumenes con presupuesto estricto: con la restriccion de maximo de palabras mejorada del 59% al 81%, es adecuado para tareas donde el resumen debe caber en un espacio fijo (por ejemplo, meta descripciones o campos de formulario).
- Fichas y listas estructuradas: la mejora en listas con viñetas (del 62% al 96%) lo hace util para generar inventarios, pasos de procedimiento o checklists con formato predecible.
- Control de vocabulario en contenido de marca: la mejora en palabras prohibidas (del 57% al 81%) permite generar texto evitando terminos vetados, util en comunicacion corporativa o moderacion de contenido.
- Asistentes conversacionales sin muletillas: la restriccion de no incluir saludos ni preguntas de cierre encaja en flujos de atencion al cliente donde el texto se inserta en plantillas que ya aportan el saludo.
- Evaluacion de investigacion sobre DPO: al documentar el control SFT y dos semillas, sirve como artefacto reproducible para estudiar cuanto del efecto proviene de DPO frente al SFT sobre las respuestas elegidas.
- Prototipado de agentes con tool calling en turco: con una tasa de tool calls en turco del 83,8%, puede emplearse en prototipos de agentes que invocan funciones, siempre con validacion externa.

## Benchmarks y rendimiento

Resultados en porcentaje de respuestas correctas, comparando el modelo SFT base con este modelo (semilla 101) y con la repeticion de semilla 102. Datos tomados de la model card.

| Benchmark | SFT base | Este modelo | Cambio | Cambio semilla 102 |
|---|---|---|---|---|
| Restricciones en turco, todas pasadas (700 prompts x 4 muestras) | 43,9 | 77,0 | +33,0 | +31,5 |
| Control: SFT plano sobre las mismas respuestas elegidas | 43,9 | 50,7 | +6,8 | +8,4 |
| TurBLiMP (gramatica turca) | 85,9 | 86,5 | +0,6 | +0,7 |
| Belebele turco (lectura) | 48,7 | 48,9 | +0,2 | +0,6 |
| Belebele ingles (lectura) | 70,0 | 70,2 | +0,2 | +0,9 |
| Matematicas, test final (thinking on) | 91,0 | 92,0 | +1,0 | +2,0 |
| Math v2 ingles | 92,8 | 95,4 | +2,6 | +2,0 |
| Math v2 turco | 73,7 | 77,6 | +3,9 | +3,9 |
| Tool calls ingles | 91,2 | 92,5 | +1,3 | 0,0 |
| Tool calls turco | 81,2 | 83,8 | +2,5 | +3,7 |
| HumanEval, thinking on | 92,7 | 93,3 | +0,6 | -1,8 |
| HumanEval, thinking off | 73,2 | 76,2 | +3,0 | +1,2 |
| IFEval strict, thinking on | 84,4 | 86,7 | +2,2 | +0,7 |
| IFEval strict, thinking off | 70,2 | 68,9 | -1,3 | -2,2 |
| Razonamiento simbolico ingles | 100,0 | 98,3 | -1,7 | -1,7 |
| Razonamiento simbolico turco | 100,0 | 100,0 | 0,0 | 0,0 |

Desglose por tipo de restriccion (SFT base a este modelo): numero exacto de frases del 35% al 81%, maximo de frases del 58% al 97%, maximo de palabras del 59% al 81%, palabras prohibidas del 57% al 81%, viñetas del 62% al 96%. Sobre los 700 prompts reservados, este modelo es mejor en 428 y peor en 48 (4 muestras cada uno, semilla 101). El autor advierte que, salvo la primera fila, las diferencias de pocos puntos estan dentro del ruido: IFEval y HumanEval tienen entre 164 y 541 items, con intervalos del 95% de 6 a 11 puntos de amplitud.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de 1,73 mil millones de parametros en fp16 ocupa aproximadamente 3,5 GB solo en pesos, a lo que hay que sumar la cache KV y el overhead del runtime.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPU de consumo, aunque no se documentan pruebas concretas.
- Cabe en GPU de consumo: previsiblemente si (el repositorio completo pesa 3,5 GB), pero no se confirma en la informacion disponible.
- Opciones de despliegue: transformers con custom_code (requisito indicado por el tag custom_code). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Turkish-DPO-Constraint-Following | 1.728.801.536 | no disponible | lfm1.0 | DPO + SFT para restricciones en turco | Hugging Face |
| cbarkinozer/LFM3-1.7B-Turkish-SFT | no disponible (mismo tamano base) | no disponible | derivada de lfm1.0 | SFT turco por autodestilacion | Hugging Face |
| LiquidAI/LFM3-1.7B | no disponible | no disponible | lfm1.0 | Modelo base multilingue | Hugging Face |

No se dispone de datos de benchmarks de LiquidAI/LFM3-1.7B ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento se limita a las cifras del modelo SFT base recogidas en la seccion anterior.

## Limitaciones y advertencias

- Estado experimental declarado por el autor: una sola configuracion, dos semillas, un test estrecho y dos reglas de preregistro propias no cumplidas. No debe usarse como sustituto directo del modelo base.
- No es una mejora general del turco: gramatica, lectura, matematicas y tool calling se mantienen dentro del ruido, e IFEval no mejora. El nombre "Constraint-Following" refleja ese alcance limitado.
- Riesgo de alucinacion y errores lexicos: los ejemplos de la model card muestran respuestas que cumplen las restricciones pero contienen palabras inventadas o incorrectas (por ejemplo, repeticiones como "dosya dosyaları").
- El beneficio se concentra en restricciones verificables por codigo; no debe extrapolarse a calidad general del texto ni a instrucciones abiertas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto: la longitud de contexto no se especifica; no se recomienda asumir ventanas largas.
- Cobertura idiomatica limitada a turco e ingles; el resto de idiomas no esta soportado de forma declarada.
- Licencia lfm1.0: es necesario revisar los terminos del archivo LICENSE del repositorio antes de cualquier uso comercial, ya que la licencia se marca como "other" con nombre lfm1.0.
- Requiere confiar en codigo personalizado (custom_code) al cargar el modelo con transformers, lo que implica ejecutar codigo del repositorio.
- Advertencia de produccion: validar siempre las restricciones con comprobadores externos, ya que la tasa de exito es del 77,0%, no del 100%.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbarkinozer/LFM3-1.7B-Turkish-DPO-Constraint-Following
- Modelo SFT base: https://huggingface.co/cbarkinozer/LFM3-1.7B-Turkish-SFT
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/cbarkinozer/LFM3-1.7B-Turkish-DPO-Constraint-Following-Dataset
