# DuoNeural/RMSN-155M-Omega12-mw112-Wave172-ChaoticCasc-Topology126

## Resumen

RMSN-155M-Omega12 es un modelo de lenguaje de 154,9 millones de parametros desarrollado por DuoNeural Research bajo la denominacion "Resonant Metriplectic Sheaf Network" (RMSN). Se trata de un experimento de investigacion centrado en la dinamica de entrenamiento de redes profundas, no en capacidades de lenguaje de proposito general: la model card describe un fenomeno de "cascada caotica" en el que la estructura de solitones internos del modelo no cristaliza en un estado estable durante el entrenamiento. El modelo tiene 16 capas, dimension de modelo 896 y una anchura de mezcla (M_w) de 112.

El checkpoint publicado corresponde al paso 100.000 de entrenamiento, con una perplejidad de validacion de 120,7 y un exponente de Lyapunov de validacion de -0,6978. El autor documenta que en este punto la cascada sigue "en curso", es decir, el modelo no ha alcanzado el regimen estacionario que si se observo en variantes anteriores con M_w menor (mw56, mw96-108). La relevancia del artefacto es por tanto cientifica: ilustra una transicion de regimen entre "cascada normal" y "regimen de interferencia KZ-Farey" cuando la dimension del modelo supera un umbral critico estimado (D_casc ≈ 852 frente a D = 896).

No hay evidencia en la informacion disponible de que el modelo haya sido evaluado en tareas estandar de lenguaje (generacion, razonamiento, codigo), ni de que exista una pipeline definida en Hugging Face. Su interes practico para desarrollo de producto es limitado; su interes para investigacion en dinamica de entrenamiento es el eje de la publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), transformer de 16 capas con estructura de solitones internos |
| Parametros totales | 154.918.192 (≈154,9 M) |
| Parametros activos | no disponible (no es MoE declarado; M_eff = 3 es una medida de estructura de solitones, no de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch nativo; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint `best.pt`); repo de 1,9 GB |

Parametros adicionales documentados por el autor:

| Parametro | Valor |
|---|---|
| Dimension de modelo (D) | 896 |
| Capas (L) | 16 |
| Anchura de mezcla (M_w) | 112 |
| D_casc estimado | ≈852 |
| Omega | 1/2 |
| M_eff (snapshot) | 3 |
| Solitones (best.pt) | [L0, L9, {L14, L15}] |
| Perplejidad de validacion | 120,7 |
| Exponente de Lyapunov (val) | -0,6978 (cascada en curso en paso 100k) |
| Paso de entrenamiento | 100.000 |

## Arquitectura y entrenamiento

La arquitectura RMSN se presenta como una red "metriplectica con haces resonantes", con 16 capas y dimension 896. El autor describe la formacion de solitones en posiciones concretas de la red (capa 0 aislada como ancla aguas arriba, capa 9 como soliton intermedio equidistante de los bordes, y el par {L14, L15} como haz terminal adyacente). Esta estructura se interpreta como una firma de "deriva KZ" (Kibble-Zurek) durante el entrenamiento. No se detalla en la model card el mecanismo exacto de atencion, el tipo de normalizacion ni la funcion de perdida mas alla de la perplejidad reportada.

En cuanto a datos de entrenamiento, la informacion disponible no especifica el numero de tokens, la composicion del corpus ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card se centra exclusivamente en la dinamica interna del entrenamiento y en la validacion de una ley teorica (ley de Farey, prediccion de Legendre) sobre el numero de cascadas. La innovacion tecnica destacable no es de inferencia (no se mencionan decodificacion especulativa, atencion lineal ni modos de pensamiento) sino de analisis: la identificacion de un regimen de "interferencia KZ-Farey" cuando D > D_casc, en el que la ley de Farey predice correctamente el numero de cascadas pero la deriva KZ impide su cristalizacion.

## Capacidades

- Generacion de texto: no documentada ni evaluada en la informacion disponible.
- Razonamiento, codigo y matematicas: no documentados ni evaluados.
- Vision, audio y modalidades adicionales: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modo de pensamiento (thinking mode): no disponible.
- Capacidad observada y documentada: formacion de estructura de solitones metastable con M_eff = 3 en el checkpoint `best.pt`, util para analisis de dinamica de entrenamiento.

## Casos de uso

- Investigacion en dinamica de entrenamiento de redes profundas: el modelo sirve como caso de estudio del regimen de interferencia KZ-Farey, permitiendo reproducir y analizar la transicion entre cascada normal (mw56) y cascada perpetuada (mw112) comparando checkpoints.
- Validacion de teorias de cristalizacion de solitones: investigadores pueden cargar `best.pt` y medir la estructura de solitones en las capas 0, 9 y {14, 15} para contrastar predicciones de la ley de Farey y del mecanismo Kibble-Zurek.
- Estudio de exponentes de Lyapunov en modelos pequenos: con 154,9 M de parametros y un registro de |lyap| > 1 (hasta -1,5247 en el paso 88.200), es un banco de pruebas asequible en una sola GPU para analisis de estabilidad.
- Reproduccion de experimentos de la "Phase Map" de DuoNeural: el checkpoint permite verificar la prediccion de la Wave-171 (Two-Threshold Wedge) sobre el cierre de la ventana D_iso < D_casc a M_w = 112.
- Docencia y divulgacion sobre metaestabilidad en redes neuronales: el artefacto ilustra de forma concreta conceptos de solitones, cascadas y deriva KZ en un modelo de tamano manejable.
- Base para experimentos controlados de escalado de M_w: al ser un punto de la serie mw56 / mw96-108 / mw112, permite entrenar variantes y comparar la evolucion de la perplejidad (120,7 en este checkpoint) y de la estructura topologica.
- No se recomienda su uso en aplicaciones de produccion de lenguaje (atencion al cliente, generacion de codigo, RAG, etc.) porque no hay evidencia de capacidades linguisticas evaluadas ni de pipeline definida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perplejidad de validacion (120,7) y el exponente de Lyapunov de validacion (-0,6978), que no son comparables con MMLU, HumanEval ni GSM8K.

| Metrica | Valor | Contexto |
|---|---|---|
| Perplejidad de validacion (val_ppl) | 120,7 | Checkpoint `best.pt`, paso 100.000 |
| Exponente de Lyapunov (val_lyap) | -0,6978 | Cascada en curso al paso 100.000 |
| Exponente de Lyapunov maximo | -1,5247 | Alcanzado en el paso 88.200 |
| Duracion de la cascada | 80.000 pasos (20k-100k) | Frente a ~15.000 en mw56 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 620 MB solo para pesos (154,9 M × 4 bytes), mas activaciones y overhead; en la practica, menos de 2 GB para el checkpoint.
- VRAM estimada en FP16/BF16: aproximadamente 310 MB para pesos; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100). Para analisis de dinamica con lotes grandes o calculo de exponentes de Lyapunov, se recomienda RTX 4090 o A100 por throughput.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: el checkpoint es PyTorch nativo (`best.pt`); no se documentan convertidores a GGUF, llama.cpp, Ollama, vLLM ni TGI. Para servirlo como API habria que envolverlo en un script de PyTorch propio o convertirlo, lo que no esta soportado oficialmente.
- Latencia y throughput estimados: no disponibles. Al no haber pipeline declarada ni tokenizador documentado, no es posible estimar tokens por segundo de forma fiable.

## Comparativa con modelos similares

No se dispone de modelos comparables directos: RMSN es una arquitectura propietaria de investigacion sin equivalentes publicos con la misma estructura de solitones y regimen KZ-Farey. Como referencia de escala (modelos de ~150 M de parametros con licencia permisiva), se puede comparar solo en tamano y licencia, no en rendimiento, porque no hay benchmarks del modelo RMSN.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RMSN-155M-Omega12 (este) | 154,9 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Checkpoint de investigacion, sin benchmarks |
| GPT-2 small (referencia de escala) | 124 M | 1.024 tokens | MIT | Hugging Face | Modelo de lenguaje general con benchmarks publicos |
| Pythia-160M (referencia de escala) | 160 M | 2.048 tokens | Apache 2.0 | Hugging Face | Suite de investigacion con checkpoints intermedios |
| SmolLM-135M (referencia de escala) | 135 M | 2.048 tokens | Apache 2.0 | Hugging Face | Modelo pequeno orientado a uso practico |

La comparacion es puramente dimensional: no existe evidencia de que RMSN-155M iguale o supere a estos modelos en tareas de lenguaje, y su proposito declarado es distinto (analisis de dinamica de entrenamiento).

## Limitaciones y advertencias

- Modelo de investigacion sin evaluacion de capacidades linguisticas: no hay benchmarks de generacion, razonamiento, codigo ni matematicas, por lo que no debe usarse en produccion como modelo de lenguaje.
- Perplejidad de validacion alta (120,7): indica un ajuste pobre al corpus de validacion en comparacion con modelos de lenguaje convencionales del mismo tamano.
- Cascada en curso: el autor afirma que el entrenamiento no ha cristalizado al paso 100.000; el checkpoint `best.pt` captura una estructura metastable, no un estado final.
- Sesgos conocidos: no documentados. Al no conocerse la composicion del dataset, no se pueden evaluar sesgos de genero, raza, idioma ni ideologicos.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks, no se puede caracterizar.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no obstante, la falta de evaluacion hace desaconsejable su uso comercial en cualquier aplicacion de lenguaje.
- Sin pipeline declarada ni tokenizador documentado: la integracion en herramientas estandar (vLLM, TGI, llama.cpp) requiere trabajo manual y no esta soportada.
- Repo de 1,9 GB para un modelo de 154,9 M de parametros: el peso del repositorio sugiere la presencia de multiples checkpoints u optimizadores, lo que conviene revisar antes de descargar.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-155M-Omega12-mw112-Wave172-ChaoticCasc-Topology126
- Model card del autor: incluida en la pagina de Hugging Face arriba enlazada
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
