# ctxnn1/loss-lab-ce-brier

## Resumen

Loss Lab CE vs Brier v2.1.0 es un paquete de investigacion reproducible publicado por el usuario ctxnn1 que compara el entrenamiento de modelos nanoGPT con dos funciones de perdida: entropia cruzada (CE) y Brier score. El repositorio incluye 42 modelos principales, 42 ejecuciones de ajuste de hiperparametros y 1.248 muestras, todo empaquetado en 3,8 GB de artefactos con checkpoints en formato nativo PyTorch y exportaciones safetensors.

El objetivo no es ofrecer un modelo de produccion, sino un estudio empirico controlado sobre si el Brier score puede superar a la entropia cruzada en tareas de modelado de lenguaje. Los resultados muestran que CE obtiene un NLL de validacion menor en todos los estudios emparejados (15 semillas en total), aunque Brier conserva una precision de token ligeramente superior en el corpus de Shakespeare. El proyecto esta disenado para verificarse sin GPU mediante `python3 scripts/verify_results.py` y pasa 27 pruebas publicas.

Es relevante ahora porque las funciones de puntuacion propias (proper scoring rules) han resurgido como alternativa a CE en el debate sobre calibracion y geometria de gradientes en LLM, y este repositorio aporta evidencia reproducible con protocolo congelado, checksums y datos de calibracion (ECE) y normas de gradiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo nanoGPT (decoder-only) |
| Parametros totales | no disponible (modelos descritos como "pequenos") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors y checkpoints nativos PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo sigue la implementacion de nanoGPT de Karpathy (commit `3adf61e154c3fe3fca428ad6bc3818b27a3b8291`), un transformer decoder-only de escala reducida. No es un checkpoint compatible con AutoModel: requiere el codigo personalizado incluido en el repositorio. El estudio entrena pares de modelos identicos en arquitectura, cambiando unicamente la funcion de perdida (entropia cruzada frente a Brier score), con cinco semillas por configuracion y una rejilla de learning rates seleccionada por NLL de validacion final.

Los datasets empleados son TinyStories (prefijos en orden de fuente, con tokenizacion por bytes UTF-8) y Shakespeare (tokenizacion por caracteres). Se incluyen tres estudios: `scale-tinystories`, `v2-shakespeare` y `v2-tinystories`, ademas de un estudio TinyStories de 64 MiB que duplica tanto el prefijo de entrenamiento como el presupuesto de actualizaciones. El protocolo esta congelado en `source/configs/research-plan.json` y `source/docs/RESEARCH_PLAN.md`, con preparacion de datos fijada y verificada por checksum. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles sobre dominios acotados (cuentos infantiles y texto teatral).
- Modelado de lenguaje a nivel de token (caracter o byte) para experimentos de investigacion.
- Evaluacion comparativa de funciones de perdida: NLL, Brier score, accuracy y ECE.
- Medicion de geometria de gradientes: normas de gradiente de logits condicionales CE/Brier, bins de probabilidad objetivo y predicciones erroneas con alta confianza.
- Verificacion reproducible sin GPU ni dependencias de ML mediante scripts incluidos.
- No dispone de tool calling, soporte de agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion sobre funciones de puntuacion propias: el repositorio permite reproducir el protocolo completo (42 modelos, 15 semillas emparejadas) para validar si Brier supera a CE en un corpus concreto antes de adoptar una perdida alternativa.
- Estudio de calibracion en modelos pequenos: los registros incluyen ECE por estudio (por ejemplo, 0,9007 % para CE frente a 1,0042 % para Brier en `scale-tinystories`), utiles para analizar el compromiso entre NLL y calibracion.
- Analisis de geometria de gradientes: las normas de gradiente de logits calculadas de forma analitica y verificadas con autograd sirven para estudiar por que CE converge mejor que Brier en estos regimenes.
- Docencia y formacion: el paquete portable se verifica con `python3 scripts/verify_results.py` y 27 pruebas publicas, lo que lo hace adecuado como material didactico sobre reproducibilidad en ML.
- Auditoria de resultados: `FILES_SHA256.json` y `MODEL_INDEX.json` permiten comprobar integridad de artefactos y trazabilidad de checkpoints en revisiones internas.
- Punto de partida para experimentos propios: los checkpoints nanoGPT y el codigo fuente completo permiten extender el estudio a otros corpus o funciones de perdida manteniendo el protocolo congelado.

## Benchmarks y rendimiento

| Estudio | CE test NLL | Brier test NLL | Brier - CE | CE accuracy | Brier accuracy | CE ECE | Brier ECE |
|---|---:|---:|---:|---:|---:|---:|---:|
| scale-tinystories | 0,55443 ± 0,00124 | 0,63605 ± 0,00225 | +0,08162 | 82,2908 ± 0,0140 % | 81,3380 ± 0,0747 % | 0,9007 ± 0,1008 % | 1,0042 ± 0,0846 % |
| v2-shakespeare | 1,56379 ± 0,01165 | 1,68114 ± 0,00924 | +0,11735 | 55,2815 ± 0,0743 % | 55,6866 ± 0,1380 % | 8,4838 ± 0,1786 % | 11,3936 ± 0,3511 % |
| v2-tinystories | 0,62480 ± 0,00209 | 0,73783 ± 0,00512 | +0,11303 | 80,1483 ± 0,0701 % | 78,7193 ± 0,1182 % | 0,9102 ± 0,0359 % | 1,2438 ± 0,1349 % |

Las unidades de NLL son especificas de cada tokenizacion (caracteres en Shakespeare, bytes UTF-8 en TinyStories) y no son comparables entre estudios. Las bandas indican desviacion estandar muestral entre semillas, no intervalos de confianza. En todos los estudios expandidos y en las 15 semillas emparejadas, CE obtiene menor NLL de test; Brier solo gana en accuracy de token en Shakespeare.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los modelos se describen como "pequenos" y el repo ocupa 3,8 GB en total, por lo que la inferencia individual cabe previsiblemente en GPU consumer.
- GPU recomendadas: no disponible; el autor indica que la verificacion del paquete portable no requiere GPU.
- Cabe en GPU consumer: si, para inferencia de los checkpoints individuales (tamano exacto no disponible).
- Opciones de despliegue: no es compatible con vLLM, TGI ni Ollama por usar codigo nanoGPT personalizado; el despliegue se realiza ejecutando el codigo fuente incluido en `source/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loss Lab CE vs Brier v2.1.0 | no disponible (pequenos) | no disponible | Estudio comparativo CE vs Brier sobre nanoGPT | MIT | Hugging Face (repo ctxnn1/loss-lab-ce-brier) |
| nanoGPT (Karpathy) | configurable | configurable | Implementacion base de referencia | MIT | GitHub |
| GPT-2 small | 124 M | 1.024 tokens | Modelo de lenguaje generalista | MIT | Hugging Face |

La comparativa con GPT-2 small es solo orientativa: Loss Lab no es un modelo generalista sino un conjunto de checkpoints experimentales sobre corpus acotados. No se dispone de datos de parametros ni contexto del modelo de Loss Lab para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Los modelos son pequenos y entrenados sobre subconjuntos en orden de fuente de TinyStories y Shakespeare; no generalizan a dominios abiertos.
- Cinco semillas y una rejilla reducida de learning rates no permiten establecer superioridad universal de CE o Brier.
- La tokenizacion por bytes y la seleccion fija de checkpoint final limitan la generalizacion de los resultados.
- El estudio de TinyStories de 64 MiB duplica prefijo y presupuesto de actualizaciones a la vez, por lo que su mejora no aislа el efecto de cada cambio.
- Posible sobreajuste en el corpus de Shakespeare, segun el propio autor.
- Los NLL absolutos no son comparables entre estudios por usar tokenizaciones distintas.
- Las mediciones de gradiente describen geometria de scores, no son normas de gradiente de parametros ni explicaciones causales.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para produccion.
- No es un checkpoint AutoModel; requiere el codigo nanoGPT incluido y no funciona con pipelines estandar de Hugging Face.
- Solo soporta ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ctxnn1/loss-lab-ce-brier
- Descarga del proyecto portable v2.1.0: https://huggingface.co/ctxnn1/loss-lab-ce-brier/resolve/v2.1.0/loss-lab-v2.1.0.zip?download=true
- Informe de investigacion (PDF): RESEARCH_REPORT.pdf (incluido en el repositorio)
- Dashboard interactivo: dashboard.html (incluido en el repositorio)
- Codigo fuente: directorio source/ del repositorio
- Implementacion nanoGPT fijada: https://github.com/karpathy/nanoGPT/tree/3adf61e154c3fe3fca428ad6bc3818b27a3b8291
- Referencia sobre alternativas a entropia cruzada (Su Jianlin): https://spaces.ac.cn/archives/11854
- TinyStories (dataset): https://huggingface.co/datasets/r (enlace truncado en la model card)
