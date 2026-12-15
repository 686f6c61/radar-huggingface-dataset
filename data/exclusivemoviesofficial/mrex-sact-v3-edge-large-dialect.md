# ExclusiveMoviesOfficial/mrex-sact-v3-edge-large-dialect

## Resumen

mrex-sact-v3-edge-large-dialect es un clasificador de dialectos del arabe desarrollado por ExclusiveMoviesOfficial. No es un modelo generativo: recibe un texto en arabe y devuelve cinco logits correspondientes a las etiquetas msa, egypt, gulf, levant y magreb. El modelo se construye sobre la arquitectura SACTv3Edge con el preset "large", que anade cabezas de clasificacion sobre un backbone de 319.885.312 parametros, alcanzando un total de 414.890.033 parametros medidos al construir el modelo.

El entrenamiento se realizo sobre las etiquetas de dialecto de ArSarcasm-v2 filtradas a las cinco clases, con 11.294 filas de entrenamiento, 1.254 de desarrollo y 3.000 de test, con hashes SHA-256 publicados para reproducibilidad. En la particion de test obtiene una precision de 0,68 y un macro-F1 de 0,2543 en cinco clases, aunque el autor senala que la cifra representativa es el macro-F1 de tres clases (msa/egypt/gulf) de 0,4238, ya que magreb y levant tienen muy pocos ejemplos.

Su relevancia es limitada y muy especifica: sirve como componente de preprocesado para enrutar texto arabe por dialecto en pipelines de NLP, no como modelo de proposito general. El modelo incluye una cabeza de cumplimiento ("compliance head") que no fue entrenada en esta ejecucion y cuyas salidas carecen de sentido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SACTv3Edge (preset large), clasificador sobre backbone transformer |
| Parametros totales | 414.890.033 (medidos al construir el modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de carga usa max_length=64) |
| Tipos de cuantizacion | no disponible (el constructor admite quantize=False/True, sin detalle de esquemas) |
| Idiomas soportados | arabe (ar) |
| Licencia | proprietary-exclusive-movies-ltd (propietaria, EXCLUSIVE MOVIES LTD.) |
| Formato de pesos | PyTorch (`model.pt`, state_dict con clave `model_state_dict`) |

## Arquitectura y entrenamiento

El modelo es un clasificador construido con la clase `SACTv3Edge` y `ModelConfig(model_preset="large", num_dialect_classes=5)`. El backbone base tiene 319.885.312 parametros; al anadir las cabezas de SACTv3Edge (clasificacion de dialecto y una cabeza de cumplimiento no entrenada) el total asciende a 414.890.033 parametros. La salida de la cabeza de dialecto es un vector de forma (1, 5) con los logits de las cinco clases.

El entrenamiento se ejecuto en GPU CUDA durante 1.797,7 segundos para 1.059 pasos y 3 epocas, sin AMP (precision mixta automatica). Los datos provienen de ArSarcasm-v2, filtrados a las cinco etiquetas de dialecto: 11.294 filas de ajuste, 1.254 de desarrollo (muestreo estratificado del 10 % con semilla 13) y 3.000 de test. El checkpoint se selecciono con la particion de desarrollo; la de test se puntuo una sola vez. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de texto arabe en cinco grupos dialectales: msa, egypt, gulf, levant y magreb.
- Salida exclusivamente de logits de dialecto (forma (1, 5)); no genera texto.
- No tiene cabeza de modelado de lenguaje entrenada ni ajuste por instrucciones.
- No responde preguntas, no sigue instrucciones y no evalua cumplimiento normativo.
- La cabeza de cumplimiento incluida en el wrapper SACTv3Edge no fue entrenada en esta ejecucion y sus salidas no tienen significado.
- No dispone de tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Enrutado de dialecto en pipelines de NLP: clasificar un texto arabe antes de enviarlo a un modelo especializado por variante (por ejemplo, un modelo de resumen entrenado en egipcio frente a uno de arabe estandar). El clasificador devuelve los cinco logits y el sistema puede aplicar un umbral de confianza.
- Deteccion de variante en sistemas de atencion al cliente: etiquetar los mensajes entrantes para asignarlos a agentes o plantillas de respuesta adecuadas al dialecto del usuario.
- Filtrado y balanceo de corpus: clasificar grandes volumenes de texto arabe para construir conjuntos de datos equilibrados por dialecto o descartar variantes poco representadas.
- Monitorizacion de contenido en redes sociales: agregar estadisticas de distribucion dialectal por region o campana a partir de los logits del modelo.
- Investigacion sociolinguistica: cuantificar la proporcion de arabe estandar frente a dialectos en un corpus concreto, siempre teniendo en cuenta la baja fiabilidad en magreb y levant.
- Componente de preprocesado en sistemas de moderacion: usar la etiqueta de dialecto como caracteristica adicional para modelos posteriores de moderacion o clasificacion de sentimiento.

## Benchmarks y rendimiento

| Particion | Precision | Macro-F1 (5 clases) | Macro-F1 (3: msa/egypt/gulf) |
|---|---|---|---|
| dev antes de entrenar | 0,1683 | 0,1261 | 0,1809 |
| dev despues (checkpoint elegido) | 0,7026 | 0,3025 | 0,5041 |
| test antes de entrenar | 0,1547 | 0,1075 | 0,1701 |
| test despues (puntuado una vez) | 0,68 | 0,2543 | 0,4238 |

El autor advierte que el macro-F1 de 0,2543 en cinco clases esta lastrado por magreb y levant, clases con muy pocos ejemplos en ArSarcasm; el modelo acierta sobre todo msa y egypt. La cifra de tres clases (0,4238) refleja mejor lo aprendido. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (float32): aproximadamente 1,7 GB solo para pesos (414,9 M de parametros), mas activaciones y overhead; el repositorio ocupa 1,7 GB.
- El ejemplo de carga del autor usa `device_map="cpu"`, por lo que la inferencia en CPU es viable para clasificacion de textos cortos.
- Entrenamiento de referencia: 1.797,7 s en una T4 (cuda, 1.059 pasos, 3 epocas, sin AMP).
- Cabe en GPU de consumo como una RTX 4090 o incluso GPUs con 4-8 GB de VRAM en float32; con cuantizacion (el constructor admite `quantize=True`, sin detalle de esquemas) el requisito seria menor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la carga se realiza con PyTorch puro mediante `torch.load` y el codigo incluido en `code/` del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia generica de la categoria (clasificacion de dialectos arabes), existirian modelos como los basados en AraBERT o MARBERT, pero no hay cifras en la informacion proporcionada para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- No es un modelo generativo: no puede generar texto, responder preguntas ni seguir instrucciones; cualquier uso en ese sentido fallara.
- La cabeza de cumplimiento incluida en el wrapper SACTv3Edge no fue entrenada; sus salidas son ruido y no deben usarse para decisiones de compliance.
- Rendimiento bajo en las clases magreb y levant (macro-F1 de 0,2543 en cinco clases), con riesgo alto de confundir estas variantes con msa o egypt.
- Contexto de entrada muy corto en el ejemplo de carga (max_length=64); la longitud maxima real no esta documentada.
- Licencia propietaria (proprietary-exclusive-movies-ltd, EXCLUSIVE MOVIES LTD.): el uso comercial requiere autorizacion expresa del titular; no es codigo abierto.
- El modelo solo soporta arabe; no hay capacidades multilingues.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas con alta confianza en clases poco representadas.
- El repositorio requiere cargar codigo Python propio (`sact_v3_edge`, `load_tokenizer`) con `weights_only=False`, lo que implica ejecutar codigo del autor; conviene auditar `code/` antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-sact-v3-edge-large-dialect
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
