# GY2233/nextt-arena-ngram-canon-attnres

## Resumen

NextTransformer arena v1 (variante `ngram_canon_attnres`) es un modelo de lenguaje de 1.850 millones de parametros desarrollado por GY2233 dentro del proyecto NextTransformer, un marco de investigacion sobre arquitecturas alternativas al transformer clasico. El modelo combina un tronco AttnRes-Canon (Full AttnRes sobre 23 grupos de profundidad, con capas Canon A-D) y una memoria de bigramas hasheada anadida al embedding de tokens. Fue disenado de forma autonoma por un agente (Claude Fable 5.2) mediante NextT-Gym y seleccionado en el split de desarrollo, sin intervencion humana en la sesion de investigacion.

El checkpoint es una entrada de "arena v1": un experimento controlado con protocolo de referencia fijo (49.152B tokens de entrada de ClimbMix, contexto de 2.048 tokens, 46.875 actualizaciones de 1.048.576 tokens y semilla 42). No es un modelo pensado para produccion ni para uso general, sino un artefacto de investigacion reproducible con logs completos de entrenamiento, validacion y auditoria.

Su relevancia es metodologica: publica pesos, manifiesto con SHA-256, curvas de validacion (189 resultados), seis evaluaciones CORE-22 y un ledger de computo, lo que permite auditar el coste y el rendimiento de una arquitectura no convencional frente a un ancla SSSL. La licencia MIT facilita la replicacion, aunque el modelo carece de pipeline declarado y de soporte multilingue documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NextTransformer: tronco AttnRes-Canon (Full AttnRes sobre 23 grupos de profundidad con capas Canon A-D) mas memoria de bigramas hasheada en el embedding |
| Parametros totales | 1.850.401.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en `model.pt` en punto flotante; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (entrenado sobre ClimbMix, sin evaluacion por idioma) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (checkpoint PyTorch serializado, 5.110.076.662 bytes) con `complete.json` como manifiesto de integridad |

## Arquitectura y entrenamiento

El modelo se construye sobre el tronco AttnRes-Canon: aplica Full AttnRes a lo largo de 23 grupos de profundidad e inserta capas Canon (variantes A, B, C y D) en mas sitios que la configuracion de referencia, con kernels mas anchos. A esto se suma una memoria de bigramas hasheada compuesta por dos tablas de 320.000 x 768 inicializadas a cero, que concentran 491.520.000 parametros (alrededor de una cuarta parte del total) sin anadir aritmetica matricial en la inferencia: son busquedas directas sobre el embedding de tokens. Las capas Canon se implementan como convoluciones depthwise en PyTorch eager, sin kernels fusionados.

El entrenamiento siguio el protocolo de referencia sin cambios: 49.152B tokens de entrada del dataset ClimbMix (`karpathy/climbmix-400b-shuffle`), contexto de 2.048 tokens, 46.875 actualizaciones con lotes de 1.048.576 tokens y semilla 42. El coste declarado es de 4,705561 GFLOPs por token de entrada, un 0,710% superior al ancla SSSL. No se documenta en la informacion disponible el uso de RLHF, DPO ni fases de ajuste posteriores al preentrenamiento. La seleccion del candidato se hizo sobre el split de desarrollo tras 2.048 actualizaciones, sin emplear el shard de validacion ni CORE-22 para elegir variante.

## Capacidades

- Modelado de lenguaje autorregresivo a nivel de token sobre contexto corto (2.048 tokens), orientado a medir bits por byte (BPB) y puntuacion CORE-22.
- Memoria de bigramas hasheada que aporta senal de coocurrencia local de tokens mediante dos tablas de busqueda de 320.000 entradas.
- Razonamiento de contexto corto: el modelo no esta disenado ni evaluado para tareas de razonamiento multi-paso largas.
- Generacion de texto: no se documentan evaluaciones cualitativas ni ejemplos de generacion en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-step: no disponible.
- Capacidades multilingues: no disponible; no hay evaluacion por idioma.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion en arquitecturas alternativas: sirve como punto de comparacion reproducible frente al ancla SSSL, con el mismo presupuesto de tokens y semilla, para medir el efecto de la memoria de bigramas y las capas Canon sobre BPB.
- Auditoria de coste computacional: el ledger `logs/budget.json` y la cifra de GFLOPs por token permiten estudiar la relacion entre parametros "muertos" (tablas de busqueda) y coste real de inferencia.
- Reproduccion de experimentos: los logs de validacion (189 resultados) y los seis eventos CORE-22 permiten reconstruir curvas de aprendizaje y verificar la estabilidad del entrenamiento.
- Estudio de seleccion de modelo sin fuga de datos: el diseno (seleccion en dev, evaluacion en validacion y CORE) es un caso practico de protocolo anti-leakage para papers de arquitecturas.
- Prototipado de mecanismos de memoria n-gram: las tablas hasheadas pueden servir de base para experimentos con memoria de contexto extendida en modelos pequenos.
- Docencia y formacion: un checkpoint de 1,85B parametros con contexto de 2.048 tokens y licencia MIT es util para ilustrar el entrenamiento de modelos desde cero y el analisis de curvas BPB.

## Benchmarks y rendimiento

| Metrica (actualizacion 46.875) | Valor |
|---|---:|
| CORE-22 x100 (puntuacion de arena; recorte izquierdo de 2.048 tokens) | 35,5114 |
| BPB de validacion periodica | 0,658060 |
| BPB de validacion final independiente | 0,655244 |
| BPB de entrenamiento final independiente | 0,657481 |
| Parametros | 1.850.401.032 |
| Computo de entrenamiento | 4,705561 GFLOPs por token de entrada (+0,710% frente al ancla SSSL) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta CORE-22 y BPB; no se incluyen comparaciones numericas con otros modelos en la documentacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en punto flotante ocupa 5,11 GB; en fp32 se necesitan aproximadamente 7,4 GB solo para pesos, mas activaciones y estado del optimizador si se reanuda el entrenamiento. En fp16/bf16 los pesos bajan a unos 3,7 GB, pero no se documentan conversiones oficiales.
- GPU recomendadas: no disponible en la model card. Por tamano, una GPU con 16 GB o mas (RTX 4090, A100 40 GB, H100) cubre la inferencia en fp32 con holgura; una RTX 3090/4090 de 24 GB es suficiente para cargar el modelo completo sin cuantizar.
- Cabe en GPU de consumo: si, en tarjetas con 8-16 GB si se convierte a fp16/bf16 manualmente; en fp32 requiere al menos 8 GB libres.
- Opciones de despliegue: la unica via documentada es la libreria `nexttransformer` (`load_model`), que verifica el SHA-256 contra `complete.json` antes de cargar. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, y al no existir variantes GGUF la cuantizacion no esta soportada de forma nativa.
- Latencia y throughput: no disponible. Las capas Canon son convoluciones depthwise en PyTorch eager sin kernels fusionados, lo que previsiblemente penaliza el rendimiento frente a implementaciones optimizadas, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NextTransformer `ngram_canon_attnres` | 1,85B | 2.048 | AttnRes-Canon + memoria n-gram hasheada | MIT | Pesos en HF, carga via `nexttransformer` |
| Ancla SSSL (referencia del mismo proyecto) | no disponible | 2.048 | Protocolo de referencia sin memoria n-gram | no disponible | Referencia interna del proyecto |
| GPT-2 small (referencia de escala similar) | 124M | 1.024 | Transformer clasico | MIT | Pesos en HF, amplio ecosistema |
| Pythia-1.4B (referencia de escala similar) | 1,4B | 2.048 | Transformer clasico con suite de checkpoints | Apache 2.0 | Pesos en HF, integracion con transformers |

La comparacion con GPT-2 small y Pythia-1.4B es solo orientativa por escala y contexto; no se dispone de resultados de benchmarks comunes que permitan una comparacion cuantitativa directa. El ancla SSSL es la referencia natural del propio proyecto, pero sus cifras detalladas no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados provienen de una sola semilla (42); no hay estimacion de varianza entre semillas.
- El candidato se selecciono en el split de desarrollo tras 2.048 actualizaciones; el resto del entrenamiento no se re-selecciono con validacion ni CORE, lo que limita la interpretacion de las cifras finales como rendimiento "honesto".
- Las dos tablas de busqueda concentran cerca de una cuarta parte de los parametros pero no anaden aritmetica matricial; comparar recuentos de parametros con transformers clasicos puede resultar enganoso.
- Las capas Canon son convoluciones depthwise en PyTorch eager sin kernels fusionados, lo que afecta al rendimiento real en produccion.
- Contexto de solo 2.048 tokens, insuficiente para la mayoria de aplicaciones de contexto largo.
- No hay evaluacion multilingue ni por dominio; el modelo se entreno sobre ClimbMix y solo se midio BPB y CORE-22.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al ser un modelo de investigacion sin ajuste de alineamiento documentado, no es apto para uso en produccion orientado a usuarios.
- La licencia MIT permite uso comercial, pero la ausencia de garantias y de evaluaciones de seguridad hace desaconsejable su despliegue en entornos reales.
- Los archivos de procedencia (`provenance.redacted.json`, `resume_00043000.redacted.json`) estan redactados en los campos de rutas y nombre de host; el resto de hashes se conserva.
- Los shards del optimizador y del flujo de datos (32 en total) no se publican, por lo que no es posible reanudar el entrenamiento exactamente desde el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GY2233/nextt-arena-ngram-canon-attnres
- Repositorio NextTransformer: https://github.com/Interactive-Active-AI/NextTransformer
- Codigo del metodo: https://github.com/Interactive-Active-AI/NextTransformer/tree/main/nexttransformer/methods/ngram_canon_attnres
- Registro de la ejecucion: https://github.com/Interactive-Active-AI/NextTransformer/blob/main/results/runs/ngram_canon_attnres.json
- Auditoria acumulativa: https://github.com/Interactive-Active-AI/NextTransformer/blob/main/evidence/audits/ngram_canon_attnres.json
- Ficha de divulgacion de la arena: https://github.com/Interactive-Active-AI/NextTransformer/blob/main/results/arena/ngram-canon-attnres.json
- Propuesta preregistrada (issue #70): https://github.com/Interactive-Active-AI/NextTransformer/issues/70
- Fork con el commit de entrenamiento: https://github.com/ggeeyyi/NextTransformer (commit `57b3367`)
- Dataset ClimbMix: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
