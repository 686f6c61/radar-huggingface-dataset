# Kai9987kai/supermix-v88

## Resumen

Supermix v88 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Kai9987kai, publicado como release intermedio entre supermix-v87 y supermix-v89 dentro del proyecto Supermix. Se trata de un modelo de pequeno tamano: 30,2 millones de parametros totales con 5,69 millones activos por token, distribuidos en 64 expertos enrutados con seleccion top-2. La arquitectura, denominada MiMoMix MoE + Recursive Thinking Core, esta orientada a tareas de razonamiento matematico, fisica y razonamiento sobre codigo.

El modelo se distribuye como checkpoint PyTorch independiente (`v88_corpus.selected.pt`) y esta pensado como hito verificable de entrenamiento mas que como modelo listo para produccion. La model card reporta metricas de entrenamiento y generalizacion sobre un corpus propio, con un checkpoint seleccionado en el paso 21.000 por criterio de precision.

Por su tamano y su enfoque experimental, resulta relevante para quienes siguen el desarrollo de arquitecturas MoE de escala reducida con modulos de razonamiento recursivo y decodificacion especulativa mediante capas draft MTP, no tanto como alternativa a modelos de gran escala. La licencia MIT facilita su reutilizacion y experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiMoMix MoE + Recursive Thinking Core (transformer con mezcla de expertos) |
| Parametros totales | 30.211.709 |
| Parametros activos | 5.693.933 por token (64 expertos enrutados, top-2) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`.pt`), libreria pytorch |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 64 expertos enrutados y seleccion top-2, lo que da lugar a 5,69 millones de parametros activos por token sobre un total de 30,2 millones. Incorpora un componente denominado Recursive Thinking Core, orientado al razonamiento en varios pasos, y dos capas draft MTP (multi-token prediction) para decodificacion especulativa.

El checkpoint liberado corresponde al paso 21.000 de entrenamiento, seleccionado por precision en una sonda de entrenamiento (0,95) con `best_dev_loss` de 0,025629. La model card reporta perdidas de generalizacion por niveles: 0,014598 en `tier1_seen_response` y 0,195604 en `tier3_unseen_sentence`, con 5 de 5 comprobaciones de generalizacion superadas. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El entrenamiento se documento en entorno Windows CPU.

## Capacidades

- Generacion de texto con enfasis en razonamiento matematico y de fisica, segun los tags del modelo.
- Razonamiento sobre codigo (code-reasoning).
- Razonamiento recursivo mediante el modulo Recursive Thinking Core.
- Decodificacion especulativa con dos capas draft MTP.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente mas alla del nucleo de razonamiento recursivo.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Experimentacion en investigacion de arquitecturas MoE: el modelo sirve como banco de pruebas de bajo coste para estudiar enrutamiento top-2 con 64 expertos y su comportamiento en razonamiento, dado su reducido tamano.
- Prototipado de decodificacion especulativa: las dos capas draft MTP permiten evaluar tecnicas de prediccion multi-token en un entorno controlado y ligero.
- Validacion de pipelines de entrenamiento: los ficheros de resultados incluidos (`generalisation_results.json`, `supervised_run.json`) permiten reproducir y auditar el proceso de seleccion de checkpoints.
- Docencia y formacion: su tamano (repo de 0,1 GB) y su ejecucion en CPU lo hacen adecuado para demostraciones de modelos MoE en entornos sin GPU.
- Pruebas de razonamiento matematico y fisico a pequena escala: util para comparar estrategias de prompting sobre tareas acotadas antes de escalar a modelos mayores.
- Integracion como componente en cadenas de investigacion del proyecto Supermix: sirve de puente entre las versiones v87 y v89 para estudiar la evolucion de metricas entre releases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta metricas internas de entrenamiento y generalizacion:

| Metrica | Valor |
|---|---|
| Paso del checkpoint seleccionado | 21.000 |
| Precision en sonda de entrenamiento | 0,95 |
| best_dev_loss | 0,025629 |
| tier1_seen_response (loss) | 0,014598 |
| tier3_unseen_sentence (loss) | 0,195604 |
| Comprobaciones de generalizacion v58 | 5/5 superadas |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 30,2 millones de parametros en precision completa (fp32) el peso ronda los 120 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU, como indica el propio autor (entrenamiento verificado en Windows CPU).
- Opciones de despliegue: el autor proporciona un ejemplo con PyTorch, NumPy y Flask (`example_usage.py`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (MoE de escala reducida con razonamiento recursivo) en la informacion disponible, y las metricas internas reportadas no son directamente comparables con benchmarks publicos de otros modelos.

## Limitaciones y advertencias

- Modelo de escala muy reducida (30,2 M parametros totales): su capacidad general esta muy por debajo de modelos de miles de millones de parametros; no es adecuado para tareas de produccion exigentes.
- Las metricas reportadas son internas (perdidas sobre corpus propio y comprobaciones de generalizacion del autor), no benchmarks estandar, por lo que no permiten comparaciones fiables con otros modelos.
- Riesgo elevado de alucinacion y de respuestas incorrectas en dominios abiertos, dado el tamano y el enfoque experimental.
- Idiomas soportados no declarados; se desconoce su competencia multilingue.
- Longitud de contexto no documentada; puede limitar conversaciones multi-turno o documentos largos.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en produccion.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Modelo publicado como hito intermedio entre v87 y v89; puede quedar obsoleto rapidamente y no recibir mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/supermix-v88
- Repositorio GitHub del proyecto: https://github.com/kai9987kai/Supermix
- Commit de integracion del release: https://github.com/kai9987kai/Supermix/commit/7feb8e0e90bcdb8d7d009fd7da12928df6a661de
- Modelo base: https://huggingface.co/Kai9987kai/supermix-v87
