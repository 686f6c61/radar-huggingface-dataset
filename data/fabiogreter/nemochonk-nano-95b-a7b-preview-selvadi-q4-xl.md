# fabiogreter/NemoChonk-Nano-95B-A7B-Preview-selvadi-q4-xl

## Resumen

NemoChonk-Nano-95B-A7B-Preview-selvadi-q4-xl es una conversion cuantizada en 4 y 8 bits del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, realizada por el desarrollador independiente fabiogreter para su servidor de inferencia selvadi, orientado a GPU Metal de Apple Silicon. El modelo combina un transformer hibrido con atencion lineal y atencion dispersa, con mezcla de expertos (MoE) de 512 expertos y 10 activos por token, y procesa tanto texto como imagenes en un unico Mac.

La relevancia de esta ficha es practica: demuestra que un modelo MoE de gran tamano puede ejecutarse en hardware de consumo de gama alta (M5 Max de 128 GB) gracias a una cuantizacion mixta que mantiene los expertos enrutados en MXFP4 de 4 bits y el resto de proyecciones en 8 bits afines, preservando la torre de vision en punto flotante y la cabeza de prediccion multi-token para decodificacion especulativa. Se trata de una preview del modelo base y de una conversion no oficial de Mistral, por lo que su evaluacion debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal y atencion dispersa, MoE |
| Parametros totales | 95B (segun nombre del modelo; no verificado) |
| Parametros activos | 7B (segun nombre del modelo; no verificado) |
| Longitud de contexto | 262 144 tokens de vocabulario; contexto de inferencia configurable hasta 131 072 tokens con `--max-seq` |
| Tipos de cuantizacion | Mixta: 4 bits MXFP4 (expertos enrutados, grupo 32) y 8 bits affine (resto de proyecciones cuantizadas, grupo 64); torre de vision y normas en punto flotante |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada) |
| Formato de pesos | safetensors (34 archivos, 1 697 tensores) |

Datos adicionales de arquitectura del modelo base: 40 capas (32 con atencion lineal y estado recurrente, 8 con atencion dispersa), 512 expertos con 10 activos por token, hidden size de 3 072 y vocabulario de 262 144 tokens.

## Arquitectura y entrenamiento

El modelo base es una arquitectura hibrida que alterna capas de atencion lineal con estado recurrente y capas de atencion dispersa, lo que reduce el coste computacional del contexto largo respecto a un transformer denso clasico. Sobre esa columna vertebral se aplica una mezcla de expertos (MoE) con 512 expertos por capa y 10 activos por token, lo que justifica el nombre "95B-A7B": el modelo tiene 95 000 millones de parametros totales pero solo activa aproximadamente 7 000 millones por token. Incluye una torre de vision para entrada de imagenes y una cabeza de prediccion multi-token (multi-token-prediction head) que el servidor selvadi utiliza para decodificacion especulativa.

La conversion realizada por fabiogreter no reentrena el modelo: parte de los bytes MXFP4 originales de los expertos enrutados, redondea a FP8 las proyecciones densas que el release servia en FP8 y las cuantiza a 8 bits con busqueda de rangos para minimizar el error cuadratico. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de completado.
- Razonamiento con esfuerzos configurables (`low`, `high` por defecto y `max`); no se puede desactivar el razonamiento.
- Procesamiento de imagenes: entrada image-text-to-text con imagenes en base64 (PNG o JPEG) mediante torre de vision en punto flotante.
- Decodificacion especulativa mediante la cabeza de prediccion multi-token del propio modelo.
- API compatible con OpenAI chat y completions a traves del servidor selvadi.
- Atencion a contexto largo configurable hasta 131 072 tokens.
- Capacidades multilingues: no disponible.
- Tool calling y soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac de sobremesa: ejecutar un modelo de 95B con vision en un unico M5 Max de 128 GB permite tener un asistente conversacional privado sin salida a la nube, con razonamiento de nivel `high` o `max`.
- Analisis de documentos e imagenes: la torre de vision admite capturas o fotos en base64, util para extraer informacion de facturas, graficos o capturas de pantalla junto con texto.
- Razonamiento de contexto largo: con hasta 131 072 tokens de ventana, adecuado para resumir o consultar repositorios de codigo, expedientes o transcripciones extensas.
- Prototipado de pipelines con API OpenAI: al hablar el mismo protocolo que OpenAI, permite sustituir llamadas a la nube por un endpoint local sin reescribir el cliente.
- Inferencia batch en local con decodificacion especulativa: hasta cuatro peticiones concurrentes, con borrador de dos tokens por paso cuando hay una sola peticion, para acelerar generacion greedy.
- Investigacion sobre cuantizacion mixta MoE: los dos checkpoints (q4 y q4-xl) permiten comparar el impacto de la precision en proyecciones no expertas sobre velocidad y logits.
- Aplicaciones de privacidad estricta: datos sensibles que no pueden salir del dispositivo encuentran un modelo de razonamiento grande que corre integramente en hardware propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta una medida interna de divergencia entre variantes: sobre 900 tokens teacher-forced, los logits de q4 y q4-xl difieren en un KL medio de 0,017, con un token top distinto en 43 de las 900 posiciones.

Rendimiento de generacion medido en un M5 Max de 128 GB (128 tokens greedy tras prompt de 1 024, 2026-12-28):

| Checkpoint | Pesos leidos por token | Sin borradores | 2 borradores (por defecto) |
|---|---:|---:|---:|
| q4 | 4,14 GB | 88 a 92 tok/s | 96 a 103 tok/s |
| q4-xl | 5,45 GB | 70 a 73 tok/s | 85 a 87 tok/s |

## Requisitos de hardware

- VRAM equivalente: aproximadamente 59 GB de pesos, sin modo reducido para maquinas pequenas.
- GPU compatibles: solo Apple Silicon de familia de GPU 10 en adelante, es decir, M5 o posterior con macOS 26 o superior; el servidor se niega a arrancar en M1 a M4.
- Solo se ha probado en un M5 Max con 128 GB de memoria unificada.
- Disco: se necesitan 59 GB libres, mas espacio para la cache de sesion si se activa la capa de disco.
- Despliegue: servidor selvadi 0.3.0 o posterior, compilado en Rust; el servidor expone la API de OpenAI. No se ha probado la carga de estos tensores en vLLM, llama.cpp, Ollama u otros motores.
- Latencia y throughput: 70-73 tok/s sin borradores y 85-87 tok/s con 2 borradores para la variante q4-xl en M5 Max; hasta cuatro peticiones concurrentes simultaneas.
- La cache K/V es solo en bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-selvadi-q4-xl | 95B totales, 7B activos | hasta 131 072 en selvadi; vocabulario 262 144 | safetensors, 4/8 bits mixto | mistral-5-ecosystem-open-weight-license | HF de autor independiente, 0 descargas |
| NemoChonk-Nano-95B-A7B-Preview-selvadi-q4 | 95B totales, 7B activos | hasta 131 072 en selvadi | safetensors, 4 bits con proyecciones adicionales en 4 bits | mistral-5-ecosystem-open-weight-license | HF, misma autoria |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, 7B activos | no disponible | pesos originales con expertos MXFP4 y proyecciones densas FP8 | mistral-5-ecosystem-open-weight-license | HF oficial de Mistral |

Diferencia entre variantes: q4-xl mantiene en 8 bits todas las proyecciones cuantizadas y la cabeza LM, mientras que q4 las baja a 4 bits; q4 es mas rapido (96-103 tok/s frente a 85-87 tok/s) a costa de leer menos pesos por token. Cual de las dos rinde mejor en tareas reales no se ha medido.

## Limitaciones y advertencias

- El modelo base es una version preview de Mistral; su calidad final no esta establecida.
- Es una conversion independiente, no una publicacion oficial de Mistral; el autor no garantiza la equivalencia numerica y advierte que los empates cercanos pueden resolverse de forma distinta.
- Solo probado en selvadi 0.3.0 o posterior y en un M5 Max de 128 GB con macOS 26; en otros motores o hardware el resultado es desconocido.
- La decodificacion especulativa solo se activa con una peticion aislada (dos borradores por paso); con dos o tres peticiones concurrentes baja a un borrador y con cuatro a ninguno.
- Imagenes solo como data URI base64 en PNG o JPEG; no admite video ni descarga de URL.
- El presupuesto de pensamiento y los ajustes del servidor estan desactivados por defecto en este modelo porque se calibraron en otro y no se han medido aqui.
- No se pueden desactivar los modos de razonamiento: si se solicita, el servidor responde con `low`.
- Licencia: la Mistral 5 Ecosystem Open-Weight License exige una licencia comercial separada de Mistral para usos concretos; conviene leer LICENSE.md antes de uso comercial.
- No consta informacion de sesgos, idiomas soportados ni riesgo de alucinacion especifica del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/fabiogreter/NemoChonk-Nano-95B-A7B-Preview-selvadi-q4-xl
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante q4: https://huggingface.co/fabiogreter/NemoChonk-Nano-95B-A7B-Preview-selvadi-q4
- Repositorio del servidor selvadi: https://github.com/fabiogreter/selvadi
- Documentacion del servidor para Mistral 5: https://github.com/fabiogreter/selvadi/blob/main/docs/server.md#mistral-5
