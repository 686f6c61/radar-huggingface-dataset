# GokuSan-FDU/distilbert-emotion-21db089140

## Resumen
`GokuSan-FDU/distilbert-emotion-21db089140` es un clasificador de emociones en ingles de seis clases obtenido mediante ajuste fino de `distilbert/distilbert-base-uncased` sobre el dataset `dair-ai/emotion` (16.000 ejemplos de entrenamiento, 2.000 de validacion y 2.000 de test). Devuelve una de las etiquetas `sadness`, `joy`, `love`, `anger`, `fear` o `surprise` para una frase corta en ingles. Es un modelo pequeno (66.958.086 parametros totales segun los metadatos del Hub, 0,3 GB de repositorio) pensado por su autor para experimentos de aula, no para produccion.

La relevancia practica es la de un baseline ligero de clasificacion emocional: cabe en CPU o en cualquier GPU de gama baja, se integra por `pipeline("text-classification")` de Transformers y expone pesos en `safetensors`. Su utilidad principal es ilustrar el flujo completo de ajuste fino supervisado de un encoder con seleccion por validacion (accuracy y macro F1) y servir como referencia comparativa frente a modelos mas grandes.

No es un modelo generativo: no conversa, no razona y no ejecuta llamadas a herramientas. El identificador incluye un sufijo alfanumerico (`21db089140`) que sugiere un artefacto generado automaticamente, y el repositorio no tiene descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (encoder transformer destilado de BERT), cabeza de clasificacion de 6 clases |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base admite hasta 512 tokens, dato no declarado en la model card) |
| Tipos de cuantizacion | no disponible; pesos publicados en `safetensors` (float32/float16 no declarado) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (biblioteca `transformers`) |

## Arquitectura y entrenamiento
Encoder transformer de tipo DistilBERT, con 66,9 millones de parametros, inicializado desde `distilbert/distilbert-base-uncased` y con una cabeza lineal de clasificacion de seis salidas. El ajuste fino se realizo sobre el split estandar de `dair-ai/emotion`: 16.000 ejemplos de entrenamiento, 2.000 de validacion y 2.000 de test.

Hiperparametros declarados: seleccion del checkpoint por accuracy y, en caso de empate, por macro F1; epoca seleccionada 2; learning rate inicial 2e-05; batch size 8; optimizador AdamW; semilla 42. La model card no indica numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF, DPO u otra etapa de alineacion; en un clasificador supervisado de este tipo no se espera ninguna de las ultimas. Tampoco se documenta ninguna innovacion tecnica adicional: no hay decodificacion especulativa, atencion lineal ni modo de razonamiento.

## Capacidades
- Clasificacion de texto en ingles en seis emociones: `sadness`, `joy`, `love`, `anger`, `fear`, `surprise`.
- Salida por frase individual mediante `transformers.pipeline("text-classification")`.
- Compatible con `text-embeddings-inference` y endpoints dedicados (tags del Hub `text-embeddings-inference` y `endpoints_compatible`).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni flujos de agentes.
- No tiene capacidades multilingues: solo ingles.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso
- Experimentos de aula y aprendizaje: el propio autor lo declara "intended for classroom experiments"; permite demostrar el ciclo completo de ajuste fino con `Trainer`, particion de validacion y metrica macro F1.
- Prototipado de analisis de sentimiento y emociones sobre resenas cortas en ingles: clasificar opiniones de producto o comentarios de un formulario en las seis categorias y agregar las predicciones por lotes.
- Etiquetado asistido de corpus: preanotar frases de un dataset propio en ingles para reducir el trabajo manual, revisando despues las predicciones con baja confianza.
- Filtrado de contenido en foros: marcar mensajes con probabilidad alta de `anger` o `fear` para revision humana en un tablero de moderacion, sin automatizar decisiones.
- Moderacion y enrutado de tickets de soporte: usar la etiqueta como senal auxiliar para enrutar quejas y peticiones hacia colas distintas, combinada con reglas.
- Baseline en investigacion sobre deteccion de emociones: punto de partida reproducible (semilla 42, hiperparametros documentados) frente al que medir otros encoders de mayor tamano.
- Analisis de encuestas en ingles: procesar respuestas abiertas campo por campo y obtener distribuciones agregadas de emociones por segmento.

## Benchmarks y rendimiento
Datos declarados por el autor en la model card, sobre el split de test de 2.000 ejemplos de `dair-ai/emotion`:

| Metrica | Valor |
|---|---|
| Accuracy (test) | 0,9235 |
| Macro F1 (test) | 0,8754 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en float32 (66,9 millones de parametros, unos 268 MB de pesos mas activaciones y overhead del runtime). Cabe en CPU sin GPU.
- GPU recomendadas: innecesarias; funciona correctamente en CPU y en cualquier GPU consumer (GTX 1060, RTX 3050, RTX 4090) con un consumo despreciable.
- Cabe en cualquier GPU consumer: si.
- Opciones de despliegue: `transformers` (pipeline), Text Embeddings Inference (tag del Hub), endpoints compatibles del Hub e `llama.cpp` no aplica por no haber pesos GGUF publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en emociones |
|---|---|---|---|---|
| GokuSan-FDU/distilbert-emotion-21db089140 | 66,9 M | no disponible | no disponible | accuracy 0,9235, macro F1 0,8754 en `dair-ai/emotion` test |
| `distilbert/distilbert-base-uncased` (base sin ajuste fino) | 66,9 M | hasta 512 tokens | Apache-2.0 (segun el repositorio del modelo base) | no es un clasificador de emociones; sirve como punto de partida |
| Modelos de la familia BERT-base ajustados a emociones | 109 M aprox. | hasta 512 tokens | no disponible | no disponible |
| RoBERTa-base ajustados a emociones | 125 M aprox. | hasta 512 tokens | no disponible | no disponible |

La comparativa se limita al modelo base declarado; no se dispone de resultados de benchmarks de terceros para modelos equivalentes, por lo que los valores de rendimiento de las filas alternativas se marcan como no disponibles.

## Limitaciones y advertencias
- Idiomas: solo ingles; en castellano o en cualquier otra lengua la prediccion no es fiable.
- Fuera de dominio: el dataset de entrenamiento son frases cortas y sencillas; el rendimiento caera con textos largos, tecnicos o con jerga.
- Ironia, emociones mixtas y cambios de dominio pueden provocar errores, segun advierte la propia model card.
- Riesgo de alucinacion en el sentido de etiquetas espurias: el modelo devuelve siempre una de las seis clases, incluso cuando ninguna aplica; en frases neutras o factologicas la prediccion no tiene significado.
- Uso etico: la model card prohibe inferir la salud mental de una persona. No debe usarse en contextos clinicos, de contratacion ni de evaluacion personal.
- Licencia no declarada: no hay licencia en el repositorio, de modo que los terminos de uso comercial no estan claros y no debe asumirse ningun permiso.
- Repositorio con 0 descargas y 0 likes y sin documentacion sobre sesgos del dataset `dair-ai/emotion`; se trata de un artefacto de bajo mantenimiento, sin garantia de soporte.
- No es apto para generacion de texto, agentes ni tool calling; debe integrarse unicamente como clasificador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/GokuSan-FDU/distilbert-emotion-21db089140
- Dataset utilizado: https://huggingface.co/datasets/dair-ai/emotion
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
