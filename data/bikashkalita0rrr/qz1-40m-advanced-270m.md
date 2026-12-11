# bikashkalita0rrr/QZ1-40M-Advanced-270M

## Resumen

QZ1-40M-Advanced-270M es un modelo de lenguaje causal de tipo experimental desarrollado por Bikash Kalita, publicado en Hugging Face bajo licencia Apache 2.0. Su característica principal es que no emplea la arquitectura Transformer ni mecanismos de atención: se trata de un diseno propio denominado `QZ1-Brain-Memory-40M-Advanced-v2`, que combina modulos de memoria dispersa, memoria multi-polo con decaimiento de ley de potencias, cache de Hopfield para memoria episodica, un planificador bidireccional de medios-fines y un monitor de conflicto tipo ACC.

El modelo cuenta con 52.960.173 parametros (aproximadamente 53M), de los cuales el submodulo "Brain" original aporta 39.989.240 y los adaptadores de memoria y planificacion el resto. Se entreno sobre 270.010.368 tokens con una longitud de secuencia de 384 y un vocabulario BPE de 8.192 tokens. El autor lo describe explicitamente como infraentrenado: la relacion de 5,1 tokens por parametro queda muy por debajo de la guia Chinchilla de ~20 tokens por parametro.

La relevancia de este modelo es fundamentalmente investigadora. Se publica "tal cual", sin benchmarks estandar y sin garantias de capacidad conversacional, como material de inspeccion para quienes estudian arquitecturas alternativas al Transformer. No esta pensado para produccion ni para uso comercial serio, sino como artefacto de investigacion reproducible con registros de entrenamiento medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QZ1-Brain-Memory-40M-Advanced-v2, sin atencion, no Transformer (memoria dispersa, memoria multi-polo, cache de Hopfield, planificador, monitor ACC, SWR) |
| Parametros totales | 52.960.173 (~53M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens (longitud de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos fp16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` fp16 (state dicts crudos, no compatibles con `transformers`/`AutoModel`) |

## Arquitectura y entrenamiento

La arquitectura es un diseno causal no Transformer y sin atencion. El backbone es `QMiniLDLForCausalLM` (definido en `src/qz1/language_model.py`) con estados de memoria rapida de propiedad explicita del llamador; el modulo no almacena memoria de usuario o sesion internamente. Sobre ese backbone se anaden componentes especializados: `SparseBankDeltaMemory` (memoria delta de banco disperso), `PowerLawMultiPoleMemory` (memoria multi-polo con decaimiento de ley de potencias para multiples escalas temporales), una cache de Hopfield como memoria episodica, un planificador bidireccional de medios-fines, un monitor de conflicto ACC, replay hipocampal tipo SWR y un codificador causal de parches de bytes. Los nombres de los componentes describen el mecanismo previsto, no una capacidad cognitiva medida.

El entrenamiento se realizo en fp16 sobre 2x Tesla T4 con el motor `v17-puregpu-fp16-2xgpu`, a lo largo de dos sesiones y 4.917 pasos globales, con 92.160 tokens por paso, hasta alcanzar 270.010.368 tokens. Se estructuro en tres etapas: la etapa 2 comenzo en 69,57M tokens (922 pasos) y la etapa 3 (`stage3_iq_calc_v16_270m`) en 168,84M tokens (1.103 pasos). La perdida de entrenamiento (EMA) paso de 5,23 en el paso 400 a un minimo de 1,82 y un valor final de 1,94. La validacion inicial registro una perdida de 3,89 (perplejidad 48,7); al final, `iq_val` fue 2,40 y `story_val` 2,58. La precision de validacion temprana (prediccion del siguiente token, vocabulario de 8.192) fue de aproximadamente 32-33%. Las compuertas finales fueron sparse gate 0,337 y power-law gate 0,212, sin picos de perdida omitidos (`spikes_skipped: 0`). No se aplicaron tecnicas de RLHF ni DPO documentadas.

## Capacidades

- Generacion de texto causal basica en ingles, con calidad debil y poco fiable segun el propio autor.
- Modelado de lenguaje de siguiente token con vocabulario BPE de 8.192 tokens.
- Memoria episodica y de multiples escalas temporales mediante los modulos de Hopfield y multi-polo (mecanismo previsto, no capacidad medida).
- Planificacion de medios-fines mediante el planificador bidireccional incluido en la arquitectura (no validado empiricamente).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible ni documentado.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion de arquitecturas alternativas al Transformer: el modelo sirve como banco de pruebas reproducible para estudiar el comportamiento de mecanismos de memoria no atencionales, dado que incluye codigo fuente, registros de entrenamiento y checkpoints.
- Reproduccion de experimentos de entrenamiento: los archivos `metrics_history.jsonl`, `status.json` y `model_info.json` permiten replicar y auditar el proceso de entrenamiento en 2x T4 con fp16.
- Estudio de mecanismos de memoria episodica: la cache de Hopfield y la memoria multi-polo pueden inspeccionarse de forma aislada para analizar como codifican y recuperan informacion a distintas escalas temporales.
- Docencia sobre arquitecturas no convencionales: el modelo y su codigo permiten ilustrar disenos sin atencion con componentes tipo memoria y planificacion en un tamano manejable (53M parametros, checkpoints de ~106 MB).
- Analisis de infraentrenamiento: la relacion de 5,1 tokens por parametro frente a la guia Chinchilla lo convierte en un caso de estudio sobre los efectos del infraentrenamiento en modelos pequenos.
- Pruebas de carga y de integracion de pipelines personalizados: al requerir el codigo propio del repositorio (`run_chat.py` y `src/qz1/`) en lugar de `transformers`, sirve para validar flujos de inferencia con formatos de pesos no estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecutaron benchmarks estandar y que no existe una prueba de conversacion en conjunto retenido. Las unicas senales de calidad son las perdidas de validacion (`iq_val` 2,40 y `story_val` 2,58), que no demuestran capacidad conversacional.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; los checkpoints fp16 ocupan ~106 MB cada uno, por lo que caben holgadamente en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090).
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; el entrenamiento se realizo en 2x Tesla T4.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer con soporte CUDA.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos son state dicts crudos de PyTorch para los modulos de `src/qz1/`. El unico punto de entrada documentado es `run_chat.py` dentro del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El autor no proporciona comparacion con una linea base Transformer del mismo tamano, y no se han identificado en la informacion modelos comparables de arquitectura no Transformer y tamano similar con datos publicados.

## Limitaciones y advertencias

- Infraentrenado: 270M tokens para 53M parametros supone ~5,1 tokens por parametro, frente a la guia Chinchilla de ~20 (aproximadamente 1,06B tokens para este tamano). El propio autor reconoce que queda mucho entrenamiento pendiente y que la generacion sera debil e impredecible.
- Sin capacidad conversacional verificada: no se ejecutaron benchmarks estandar ni pruebas de conversacion en conjunto retenido.
- Contexto corto (384 tokens) y vocabulario pequeno (8.192 tokens), lo que limita entradas largas y palabras poco frecuentes.
- Arquitectura personalizada y no probada: no se ha comparado con una linea base Transformer del mismo tamano y carece de revision por pares. Los nombres de componentes describen el mecanismo previsto, no una capacidad medida.
- Carga dependiente del codigo del repositorio: los pesos no estan en formato `transformers` y no cargan con `AutoModel`; es necesario usar `run_chat.py` o el paquete `src/qz1/`.
- Datos de entrenamiento no completamente documentados: los archivos de cache de las etapas existen en el Drive del autor, y la verificacion de licencias de textos de terceros es responsabilidad del usuario antes de cualquier uso comercial.
- Los campos `best_val_loss` y `best_val_acc` de `status.json` son marcadores de posicion (999,0 / 0,0) y no deben citarse.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados; dado el infraentrenamiento, se debe asumir un riesgo elevado de generacion incoherente.
- Licencia Apache 2.0 permite uso comercial del codigo y los pesos, pero las restricciones sobre los datos de entrenamiento subyacentes no estan resueltas en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bikashkalita0rrr/QZ1-40M-Advanced-270M
- Paper: no disponible
- Blog: no disponible
- Repositorio de codigo: incluido en el propio repositorio de Hugging Face (`src/qz1/`, `run_chat.py`)
- Demo: no disponible
