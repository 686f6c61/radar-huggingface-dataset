# glossia/Rambley-Exp-10m-OWT-Ascend

## Resumen

Rambley-Exp-10m-OWT-Ascend es un modelo de lenguaje base de tipo SLM (small language model) con 10.013.312 parametros, desarrollado por el usuario glossia. No es un modelo pensado para uso en produccion, sino un experimento tecnico: replica la arquitectura de glossia/Rambley-V3-10M y la entrena sobre aproximadamente 1.000 millones de tokens de OpenWebText2 en un acelerador Ascend 910C de Huawei, con el objetivo de validar el port del framework de entrenamiento `lobotomy` a la NPU Ascend.

El interes del modelo es, por tanto, de caracter infrastructural mas que de capacidades: demuestra que es posible entrenar un transformer pequeno en hardware Ascend usando un stack de entrenamiento originalmente orientado a GPU, y publica metricas de entrenamiento (cross-entropy de 3.577 y perplejidad de 35.78 sobre el shard de validacion) junto con un throughput agregado de aproximadamente 343.000 tokens por segundo en configuracion DDP sobre los dos chips de un 910C.

Se distribuye bajo licencia CC-BY-SA-4.0 en formato safetensors con codigo personalizado (`custom_code`), lo que implica que su carga requiere confiar en la implementacion incluida en el repositorio. El modelo no declara idiomas soportados ni pipeline, y no se ha publicado informacion sobre benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura de glossia/Rambley-V3-10M, tag `rambley_v2`) |
| Parametros totales | 10.013.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | no disponible (entrenado sobre OpenWebText2, mayoritariamente ingles) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors con `custom_code` (requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura de glossia/Rambley-V3-10M, un transformer decoder-only de tipo SLM identificado en los tags como `rambley_v2`. Con 10 millones de parametros, se situa en el rango de los modelos de juguete o de investigacion, muy por debajo de cualquier LLM utilizable en tareas reales. No se detalla en la informacion disponible el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto de entrenamiento.

El entrenamiento se realizo sobre aproximadamente 1.000 millones de tokens de OpenWebText2, un corpus de texto web en ingles, lo que arroja una ratio de tokens por parametro de aproximadamente 100:1, coherente con las practicas de entrenamiento tipo Chinchilla. La innovacion principal no esta en el modelo sino en el stack: se utilizo el port a Ascend NPU del framework `lobotomy` (rama `feat/ascend-npu` del repositorio fizzAI/lobotomy), ejecutado en un Ascend 910C proporcionado por HiDevLab de Huawei, en configuracion DDP sobre los dos chips del acelerador. No se menciona uso de RLHF, DPO ni tecnicas de alineacion; es un modelo base puro.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por su tamano de 10 millones de parametros.
- Modelo base sin instrucciones: no sigue ordenes ni mantiene formato conversacional de forma fiable.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue no documentada; el corpus de entrenamiento (OpenWebText2) es predominantemente ingles.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Validacion de infraestructura Ascend: sirve como referencia reproducible para comprobar que el stack `lobotomy` entrena correctamente en NPU Ascend 910C antes de escalar a modelos mayores.
- Benchmark de throughput en hardware alternativo: sus ~343k tokens por segundo en DDP permiten comparar el rendimiento de Ascend frente a GPU en cargas de entrenamiento de transformers pequenos.
- Pruebas de pipelines de entrenamiento distribido: al ser un modelo diminuto, permite iterar rapidamente sobre configuraciones DDP, checkpoints y precision numerica sin coste de computo significativo.
- Experimentos academicos de scaling laws: con 10M parametros y 1B tokens, es util como punto de datos en estudios sobre relaciones tokens/parametros.
- Test de integracion de `custom_code` en Hugging Face: permite verificar flujos de carga con `trust_remote_code` y empaquetado de arquitecturas no estandar.
- Educacion y divulgacion: su tamano permite ejecutarlo y estudiarlo en entornos docentes para ilustrar el ciclo completo de entrenamiento de un transformer.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Cross-entropy en shard de validacion (heldout) | 3.577 |
| Perplejidad en shard de validacion (heldout) | 35.78 |
| Throughput agregado (DDP, 2 chips de Ascend 910C) | ~343.000 tokens/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores corresponden al entrenamiento y no son comparables con evaluaciones de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (10M parametros x 4 bytes ≈ 40 MB de pesos, mas overhead de activaciones y runtime).
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo es trivial para una RTX 3060 o superior.
- Cabe holgadamente en cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: al usar `custom_code`, la carga requiere `transformers` con `trust_remote_code=True`; no hay evidencia de conversion a GGUF ni soporte en llama.cpp u Ollama. vLLM y TGI no estan documentados para esta arquitectura.
- Latencia y throughput de inferencia: no disponibles. El dato de ~343k tps corresponde a entrenamiento, no a generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rambley-Exp-10m-OWT-Ascend | 10,0 M | no disponible | CC-BY-SA-4.0 | Hugging Face, custom_code |
| glossia/Rambley-V3-10M | 10 M (aprox.) | no disponible | no disponible | Hugging Face |
| TinyStories-1M (Microsoft) | 1 M | 512 tokens (aprox.) | MIT (aprox.) | Hugging Face |
| GPT-2 small | 124 M | 1024 tokens | MIT | Hugging Face |

La comparacion con modelos de la misma categoria es limitada porque el ecosistema de SLM de 10M parametros es muy reducido y los datos de contexto y licencia de las alternativas no estan confirmados en la informacion disponible. La diferencia clave de este modelo frente a alternativas es su origen en hardware Ascend y su funcion como artefacto de validacion de tooling, no su calidad como generador de texto.

## Limitaciones y advertencias

- Con 10 millones de parametros, la calidad de generacion es muy baja; no es apto para tareas de produccion.
- Riesgo elevado de alucinacion y de texto incoherente por limitacion de capacidad, no por sesgo de alineacion.
- No ha pasado por RLHF ni DPO; no sigue instrucciones de forma fiable.
- Sesgos heredados de OpenWebText2 (texto web en ingles), sin filtrado documentado.
- Idiomas y longitud de contexto no documentados; el uso fuera del ingles no esta garantizado.
- Licencia CC-BY-SA-4.0: permite uso comercial pero obliga a compartir obras derivadas bajo la misma licencia y a atribuir; revisar implicaciones para productos propietarios.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo arbitrario del repositorio; auditar antes de usar en entornos sensibles.
- El repositorio tiene 0 descargas y 0.0 GB de tamano reportado, lo que sugiere que los pesos pueden no estar completamente subidos o que el empaquetado es minimo; verificar antes de depender de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glossia/Rambley-Exp-10m-OWT-Ascend
- Modelo base de referencia: https://huggingface.co/glossia/Rambley-V3-10M
- Repositorio del framework `lobotomy` (rama Ascend): https://github.com/fizzAI/lobotomy/tree/feat/ascend-npu
- HiDevLab (Huawei): https://hidevlab.huawei.com/
- Ilustracion del modelo (Ascend-chan, ZipZipPipe): https://www.bilibili.com/opus/1254840996970102805
