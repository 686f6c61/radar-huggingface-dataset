# davidheineman/nanogpt-ladder-v3-code-heavy-8m-100tpp-seed-1337

## Resumen

NanoGPT 8M — Code heavy — 100 tokens per parameter es un modelo de lenguaje de pequeno tamano (8 millones de parametros) desarrollado por el usuario davidheineman en el contexto de investigacion sobre ciencia de datos para aprendizaje por refuerzo (science-of-rl-data). Se trata de un checkpoint de NanoGPT preentrenado sobre una mezcla de datos con sesgo hacia codigo (code-heavy), consumiendo 100 tokens por parametro durante el entrenamiento, lo que equivale a aproximadamente 800 millones de tokens procesados.

El modelo no esta pensado como un asistente conversacional ni como un modelo de produccion, sino como una pieza experimental dentro de una linea de investigacion (la "ladder" de versiones v3) que estudia como la composicion del dataset de preentrenamiento afecta al comportamiento posterior en tareas de aprendizaje por refuerzo. La nomenclatura "seed-1337" indica que es una de varias ejecuciones con semillas distintas para controlar la varianza experimental.

Su relevancia es metodologica mas que practica: sirve como referencia reproducible de bajo coste para estudiar escalado, mezclas de datos y efectos de la inicializacion en pipelines de RL. El repositorio tiene un tamano practicamente nulo (0.0 GB) y solo 34 descargas, lo que confirma su caracter de artefacto de investigacion mas que de modelo distribuido para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (NanoGPT) |
| Parametros totales | 8 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`), codigo de arquitectura en `model.py` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NanoGPT, una implementacion minimalista de un transformer decoder-only en PyTorch orientada a entrenamiento y experimentacion de bajo coste. Con 8 millones de parametros, se situa muy por debajo de los modelos de lenguaje convencionales y su diseno prioriza la simplicidad y la reproducibilidad sobre el rendimiento absoluto. El repositorio incluye el codigo de arquitectura en `model.py` y los pesos finales en `model.pt`, en el formato nativo de NanoGPT/PyTorch.

El entrenamiento se realizo sobre una mezcla de datos "code-heavy" (con mayor proporcion de codigo que la mezcla estandar) durante 100 tokens por parametro, es decir, aproximadamente 800 millones de tokens. La semilla 1337 identifica la ejecucion concreta dentro de una familia de experimentos. No se dispone de informacion sobre la composicion exacta del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.). Los tags del repositorio (`science-of-rl-data`, `reinforcement-learning`) sugieren que el modelo forma parte de un estudio sobre el impacto de los datos en el aprendizaje por refuerzo, pero la model card no detalla el pipeline de RL asociado.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el reducido tamano del modelo (8M parametros).
- Mayor familiaridad con patrones de codigo que con lenguaje natural, dado el sesgo code-heavy de la mezcla de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles; no se especifican idiomas.
- No se documentan capacidades especiales (modo thinking, vision, audio).
- Uso previsto como checkpoint de investigacion para reproducir experimentos, no como modelo de aplicacion.

## Casos de uso

- Reproduccion de experimentos de ciencia de datos: sirve como punto de partida reproducible (semilla 1337) para estudiar como la mezcla code-heavy afecta al entrenamiento posterior con RL, comparando con otras semillas de la misma familia.
- Estudio de escalado de tokens por parametro: al estar entrenado a 100 tokens por parametro, permite analizar el efecto de esta razon en modelos de 8M frente a variantes con otras razones dentro de la "ladder" v3.
- Baseline de bajo coste en investigacion academica: utilizable como referencia minima en experimentos de ablacion sobre composicion de datasets, ya que su entrenamiento es barato y rapido de replicar.
- Docencia y formacion en entrenamiento de LLM: el codigo en `model.py` y los pesos en `model.pt` permiten a estudiantes inspeccionar un transformer completo y entrenado sin infraestructura pesada.
- Pruebas de pipelines de evaluacion: sirve para validar herramientas de evaluacion, tokenizacion y carga de checkpoints en entornos de investigacion antes de escalar a modelos mayores.
- Analisis de sesgo por dominio en datos de codigo: permite estudiar como una mezcla sesgada hacia codigo influye en la generacion de texto en dominios no relacionados con programacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (8M parametros en fp32 ocupan aproximadamente 32 MB de pesos; el resto es overhead de activaciones y contexto).
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en cualquier GPU consumer y en la mayoria de entornos integrados con suficiente memoria.
- Opciones de despliegue: al estar en formato PyTorch nativo con codigo propio en `model.py`, requiere cargar la arquitectura desde el repositorio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles, aunque por el tamano del modelo seran muy bajos en terminos absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGPT 8M — Code heavy (este modelo) | 8M | no disponible | no disponible | Hugging Face (34 descargas) |
| GPT-2 small | 124M | 1024 tokens | MIT (pesos OpenAI) | Amplia, multiples formatos |
| NanoGPT estandar (reimplementacion) | Configurable (tipicamente 10M-124M) | Configurable | MIT (codigo) | GitHub (karpathy/nanoGPT) |

La comparacion con GPT-2 small es solo orientativa en cuanto a orden de magnitud: este modelo es aproximadamente 15 veces menor en parametros y no se han publicado metricas que permitan comparar rendimiento real. Frente a la implementacion de referencia de NanoGPT, este checkpoint aporta pesos ya entrenados con una mezcla concreta, pero no documenta configuracion de contexto ni licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero el sesgo code-heavy del dataset de entrenamiento probablemente infrarepresenta lenguaje natural y otros dominios.
- Riesgo de alucinacion: alto en terminos relativos, dado el reducido tamano del modelo y la ausencia de ajuste fino con RLHF/DPO documentado.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible y los idiomas soportados no se especifican.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede asumir uso comercial permitido; debe contactarse con el autor antes de cualquier uso fuera de investigacion.
- Caveat para produccion: no es un modelo apto para produccion; su tamano (8M) y su naturaleza experimental lo limitan a investigacion y docencia.
- Formato de pesos no estandar (`model.pt` + `model.py`): requiere cargar la arquitectura desde el repositorio, lo que complica la integracion con herramientas estandar de inferencia.
- Repositorio practicamente vacio en terminos de tamano reportado (0.0 GB) y muy pocas descargas: la disponibilidad y el soporte a largo plazo no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-code-heavy-8m-100tpp-seed-1337
- Repositorio de referencia de NanoGPT (karpathy/nanoGPT): https://github.com/karpathy/nanoGPT
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos especificos de este modelo.
