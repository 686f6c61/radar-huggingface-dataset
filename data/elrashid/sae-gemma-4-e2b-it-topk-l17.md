# elrashid/sae-gemma-4-e2b-it-topk-l17

## Resumen

`elrashid/sae-gemma-4-e2b-it-topk-l17` es un sparse autoencoder (SAE) de tipo TopK entrenado sobre la capa 17 de las activaciones internas del modelo `google/gemma-4-E2B-it`. No es un modelo generativo: es una herramienta de interpretabilidad mecanística diseñada para descomponer las representaciones residuales del modelo base en características dispersas y monosemánticas, facilitando el análisis de qué features internas se activan ante distintas entradas.

El artefacto lo publica el usuario `elrashid` en Hugging Face bajo un acuerdo de acceso restringido para uso en investigación. El repositorio ocupa aproximadamente 0,3 GB y se distribuye en formato PyTorch. Su relevancia radica en que permite auditar el comportamiento interno de Gemma 4 E2B-it (detección de sesgos, features de seguridad, análisis de circuitos) sin necesidad de reentrenar el modelo base.

Al tratarse de un SAE y no de un LLM, no dispone de ventana de contexto, capacidades generativas ni soporte multilingüe propios; hereda la dimensionalidad de las activaciones de la capa 17 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK sobre activaciones de la capa 17 de `google/gemma-4-E2B-it` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (SAE; depende de las activaciones del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | research-use-access-agreement (acceso restringido, gated) |
| Formato de pesos | PyTorch (libreria `pytorch`) |
| Tamano del repositorio | ~0,3 GB |
| Capa objetivo | 17 |
| Dataset de entrenamiento | `monology/pile-uncopyrighted` |
| Modelo base | `google/gemma-4-E2B-it` |
| DOI | 10.57967/hf/9445 |

## Arquitectura y entrenamiento

El artefacto es un sparse autoencoder con activación TopK, una variante que fuerza que exactamente K neuronas ocultas estén activas por token, lo que produce representaciones dispersas y estables sin necesidad de ajustar un coeficiente L1. Se entrena sobre las activaciones residuales de la capa 17 del modelo `google/gemma-4-E2B-it`, de modo que cada feature del diccionario aprendido corresponde a un patrón direccional en ese punto de la red.

El entrenamiento utiliza el dataset `monology/pile-uncopyrighted` como corpus de calibración para recolectar activaciones. No se especifican en la información disponible el número de tokens procesados, el tamaño del diccionario (número de features), el valor de K, la tasa de expansión ni detalles del optimizador o la función de pérdida. Tampoco se documenta si hubo etapas de ajuste fino o validación con métricas de interpretabilidad (por ejemplo, autointerpretabilidad o pérdida de reconstrucción).

## Capacidades

- Descomposición de activaciones internas de la capa 17 de Gemma 4 E2B-it en features dispersas.
- Análisis de features activas por token para estudiar qué representaciones internas se disparan ante entradas concretas.
- Soporte para estudios de interpretabilidad mecanística: identificación de features de conceptos, detección de circuitos y análisis de sesgos.
- No es un modelo generativo: no produce texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües propias; la cobertura lingüística depende del modelo base sobre el que se extrajeron las activaciones.
- No incluye modo de razonamiento, visión, audio ni otras modalidades.

## Casos de uso

- Auditoría de sesgos en Gemma 4 E2B-it: analizar qué features de la capa 17 se activan preferentemente ante prompts con sesgo de género, raza o religión, y usar esa información para documentar o mitigar comportamientos no deseados antes de desplegar el modelo en producción.
- Detección de features de seguridad: identificar direcciones asociadas a contenido dañino o a intentos de jailbreak, lo que permite construir clasificadores ligeros basados en activaciones internas sin necesidad de un segundo modelo guardián.
- Investigación académica en interpretabilidad mecanística: usar el SAE como herramienta estándar para estudiar cómo Gemma 4 E2B-it representa conceptos abstractos, entidades nombradas o relaciones sintácticas en su capa 17.
- Análisis de circuitos y atribución: combinar las features del SAE con técnicas de path patching o ablación para rastrear qué componentes internos contribuyen a una predicción concreta del modelo base.
- Monitoreo en tiempo de inferencia: enganchar el SAE al forward pass de Gemma 4 E2B-it para registrar en producción la activación de features sensibles y generar alertas cuando superan umbrales definidos.
- Estudio de alineación y refusal: examinar qué features se activan cuando el modelo rechaza una petición, para caracterizar el mecanismo interno de refusal y compararlo con el de otros modelos de la familia Gemma.
- Comparación entre capas o modelos: usar este SAE como referencia para comparar la representación de la capa 17 con SAEs entrenados en otras capas o en modelos de tamaño similar, evaluando cómo evoluciona la abstracción a lo largo de la profundidad de la red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Al tratarse de un SAE, las métricas relevantes serían de interpretabilidad (pérdida de reconstrucción, fracción de varianza explicada, número de features muertas, puntuaciones de autointerpretabilidad), pero ninguna de ellas aparece documentada en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa ~0,3 GB en disco; en memoria, el SAE requiere cargar sus matrices de encoder y decoder, lo que típicamente se traduce en menos de 1 GB de VRAM en fp32 para un diccionario de tamaño moderado, aunque el valor exacto no está disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para ejecutar el SAE; para extraer activaciones de Gemma 4 E2B-it en paralelo se recomienda una GPU con 8-16 GB (RTX 3060/4060 Ti, RTX 4090, A10, L4).
- Cabe en GPU de consumo: sí, siempre que el modelo base Gemma 4 E2B-it también quepa (E2B indica aproximadamente 2 mil millones de parámetros efectivos, apto para GPUs de consumo con cuantización).
- Opciones de despliegue: carga directa con PyTorch (`torch.load` / `safetensors` si se convierte); no está pensado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles; dependen del coste de extraer activaciones del modelo base, no del SAE en sí.

## Comparativa con modelos similares

| Modelo | Tipo | Capa objetivo | Modelo base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `elrashid/sae-gemma-4-e2b-it-topk-l17` | SAE TopK | 17 | Gemma 4 E2B-it | research-use-access-agreement (gated) | Hugging Face (acceso restringido) |
| SAEs de Gemma Scope (Google DeepMind) | SAE (JumpReLU / TopK) | Múltiples capas de Gemma 2 | Gemma 2 2B / 9B / 27B | Gemma Terms of Use | Público en Hugging Face |
| SAEs de Llama Scope | SAE | Múltiples capas de Llama 3 | Llama 3 8B | Llama 3 Community License | Público en Hugging Face |

La comparativa directa con otros SAEs entrenados sobre Gemma 4 E2B-it no está disponible en la información proporcionada. Frente a Gemma Scope y Llama Scope, la diferencia principal es el modelo base (Gemma 4 E2B-it frente a Gemma 2 o Llama 3) y el régimen de acceso (restringido frente a público).

## Limitaciones y advertencias

- Licencia `research-use-access-agreement`: el uso comercial no está permitido sin autorización expresa; el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Al ser un SAE, no es un modelo utilizable de forma autónoma: necesita el modelo base `google/gemma-4-E2B-it` para extraer activaciones, por lo que hereda las limitaciones y la licencia de este.
- La cobertura de features depende del corpus de calibración (`monology/pile-uncopyrighted`); conceptos poco representados en Pile pueden quedar sin feature dedicada.
- No se documentan métricas de calidad del SAE (features muertas, pérdida de reconstrucción, interpretabilidad), por lo que no es posible evaluar a priori su fidelidad.
- Riesgo de alucinación de interpretaciones: las features del SAE son aproximaciones; atribuir significado semántico a una feature concreta requiere validación empírica y no debe tomarse como diagnóstico definitivo.
- Solo cubre la capa 17; conclusiones sobre el comportamiento del modelo en otras capas no son extrapolables.
- No hay información sobre sesgos específicos del SAE ni sobre su comportamiento diferencial por idioma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El identificador del modelo base (`gemma-4-E2B-it`) corresponde a una versión que puede no estar ampliamente disponible o documentada; conviene verificar compatibilidad antes de integrarlo en pipelines.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/sae-gemma-4-e2b-it-topk-l17
- DOI: https://doi.org/10.57967/hf/9445
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de calibración: https://huggingface.co/datasets/monology/pile-uncopyrighted
