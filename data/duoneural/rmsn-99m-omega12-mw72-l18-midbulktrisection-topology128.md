# DuoNeural/RMSN-99M-Omega12-mw72-L18-MidBulkTrisection-Topology128

## Resumen

RMSN-99M-Omega12-mw72-L18-MidBulkTrisection-Topology128 es un modelo de lenguaje de 98,8 millones de parametros desarrollado por DuoNeural Research bajo la denominacion "Resonant Metriplectic Sheaf Network" (RMSN). Se trata de una arquitectura experimental propia del laboratorio, no de un transformer convencional, entrenada con una configuracion concreta de profundidad (L=18), ancho de modelo (D=648) y un parametro interno denotado M_w=72. El modelo se publica como una muestra de un experimento de investigacion sobre dinamica de entrenamiento, no como un modelo de proposito general.

La model card describe el resultado central del experimento: el entrenamiento se realizo en el umbral exacto de cascada (D = D_min para mw72), lo que produjo un patron de "solitones" en las capas 6, 9 y 12, una configuracion simetrica en tres puntos que el autor denomina "trisection" del espacio de profundidad. Segun el autor, esta estructura se relaciona con la divisibilidad de L entre 3 (3|18), lo que impone un patron de simetria Z3.

La relevancia practica del modelo es limitada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado, sin idiomas especificados y sin benchmarks estandar publicados. Su interes es fundamentalmente teorico y reproducible para quienes estudien las hipotesis del autor sobre dinamica de redes y formacion de representaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), arquitectura propia de DuoNeural; no se especifica si es transformer, SSM o hibrida |
| Parametros totales | 98.809.920 (98,8M) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch nativo; no se publican GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo de 1,2 GB; no se especifica safetensors ni GGUF) |

Parametros internos adicionales declarados por el autor: D=648, L=18, M_w=72, M_eff=3, solitones en [L6, L9, L12], val_ppl=103,8, val_lyap final=-0,0249.

## Arquitectura y entrenamiento

La arquitectura RMSN no se describe en detalle en la informacion disponible mas alla de su nombre y de los parametros estructurales. El autor presenta el modelo como una red con dinamica "metriplectica" y estructura de "haz" (sheaf), y analiza su entrenamiento en terminos de umbrales de cascada, orbitas de frontera y formacion de solitones a lo largo de la profundidad. El punto de operacion elegido es D=648, que coincide exactamente con el valor D_min(mw72) para Omega=1/2, es decir, el umbral de cascada KZ segun la notacion del autor.

El resultado estructural destacado es la aparicion de tres solitones aislados y equiespaciados (separacion de 3 capas entre cada uno) en las capas 6, 9 y 12, que corresponden a L/3, L/2 y 2L/3 respectivamente. El autor atribuye este patron a la divisibilidad de L entre 3 y a un mecanismo de "orbita de frontera" que impide que la capa 0 se convierta en ancla ascendente, a diferencia de otras semillas del mismo experimento. No se proporciona informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva: el modelo es un modelo de lenguaje, pero no se documentan capacidades cualitativas ni evaluaciones de calidad mas alla de la perplejidad de validacion (103,8).
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues ni idiomas cubiertos.
- No se declaran capacidades especiales (modo thinking, vision, audio, decodificacion especulativa).
- Capacidad documentada de forma explicita: servir como artefacto reproducible del experimento de dinamica de entrenamiento descrito en la model card.

## Casos de uso

- Investigacion sobre dinamica de entrenamiento: el modelo permite reproducir y estudiar la hipotesis del autor sobre umbrales de cascada y formacion de solitones, comparando el checkpoint con las semillas #113 y #116 del mismo laboratorio.
- Estudio de simetrias en el espacio de profundidad: util para analizar empiricamente si la divisibilidad de L entre 3 impone patrones Z3 en las representaciones internas, tal como sostiene la model card.
- Reproduccion de experimentos de laboratorio: con licencia Apache 2.0 y 1,2 GB de pesos, es viable cargarlo en entornos de investigacion modestos para verificar los valores de perplejidad y Lyapunov declarados.
- Docencia y divulgacion: sirve como ejemplo concreto de arquitecturas alternativas al transformer en cursos sobre dinamica de redes neuronales.
- Base para experimentos de escalado controlado: al ser un modelo pequeno con configuracion documentada, puede emplearse como punto de partida para variar L, D o M_w y observar el efecto en la estructura de solitones.
- Analisis de estabilidad: el valor de Lyapunov final (-0,0249, oscilacion leve) permite estudiar regimenes de estabilidad en redes de este tipo.

No se recomienda su uso en aplicaciones de produccion orientadas a usuario final, dado que no hay evidencia de calidad linguistica ni de soporte idiomatico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es la perplejidad de validacion (val_ppl = 103,8), sin contexto sobre el dataset de evaluacion ni comparacion con lineas base.

| Metrica | Valor | Nota |
|---|---|---|
| val_ppl | 103,8 | Dataset de validacion no especificado |
| val_lyap final | -0,0249 | Oscilacion leve segun el autor |
| MMLU, HumanEval, GSM8K | no disponible | No publicados |

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (fp32): aproximadamente 0,4 GB solo para pesos (98,8M x 4 bytes), mas overhead de activaciones y runtime.
- VRAM estimada en fp16/bf16: aproximadamente 0,2 GB para pesos.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU.
- GPU recomendadas para entrenamiento o experimentacion: no se especifican; por tamano, una RTX 3090 o A100 son suficientes, pero la arquitectura no estandar puede limitar el soporte en frameworks.
- Opciones de despliegue: al ser una arquitectura propia en PyTorch, no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI; requerira el codigo del autor (no incluido en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables directos, ya que RMSN es una arquitectura propietaria del laboratorio sin equivalentes publicos conocidos. Como referencia de escala, se comparan modelos de ~100M parametros de arquitectura estandar:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RMSN-99M-Omega12 (#128) | 98,8M | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| GPT-2 small (referencia) | 124M | 1024 | MIT | Amplia |
| Pythia-160M (referencia) | 160M | 2048 | Apache 2.0 | Amplia |
| SmolLM-135M (referencia) | 135M | 2048 | Apache 2.0 | Amplia |

La comparacion es solo de escala: no hay datos de rendimiento del modelo RMSN que permitan una comparacion funcional con estas alternativas.

## Limitaciones y advertencias

- Modelo de investigacion sin validacion externa: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso por terceros.
- Sin benchmarks estandar: la unica metrica es una perplejidad de validacion sin contexto de dataset.
- Arquitectura no estandar: la falta de codigo de inferencia publicado en la informacion disponible dificulta su uso fuera del entorno del autor.
- Idiomas no declarados: no se puede asumir soporte de castellano ni de ningun idioma concreto.
- Riesgo de alucinacion: no evaluado; al ser un modelo pequeno y experimental, es previsible una calidad de generacion baja.
- Sesgos: no documentados.
- Contexto: no declarado, lo que impide planificar aplicaciones de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de garantias y de documentacion tecnica desaconseja su uso en produccion.
- Fechas de creacion y actualizacion (2026-11-29) posteriores a la fecha habitual de consulta: conviene verificar la integridad del repositorio antes de descargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-99M-Omega12-mw72-L18-MidBulkTrisection-Topology128
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
