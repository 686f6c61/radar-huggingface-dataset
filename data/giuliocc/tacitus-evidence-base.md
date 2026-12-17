# Giuliocc/tacitus-evidence-base

## Resumen

Tacitus-evidence-base es un clasificador de texto compacto (pipeline `text-classification`) publicado por el usuario Giuliocc dentro del proyecto TACITUS, orientado a la verificacion de evidencia en ingles y disenado para ejecutarse en navegador y en CPU. El modelo forma parte de un ecosistema mas amplio que incluye el dataset `Giuliocc/tacitus-evidence-data`, el espacio `tacitus-source-lab` y el verificador `Giuliocc/doxa-evidence-verifier`, y su proposito es puntuar pares de afirmaciones (claim-evidence) para detectar apoyo o contradiccion.

La model card es explicitamente restrictiva: etiqueta el modelo como `diagnostic-only` y lo "degrada" frente al adaptador neuronal (`neural_infer.py`) y frente a `doxa-evidence-verifier` cuando importa la precision de la fuente. En el Civic Benchmark (72 pares ficticios) obtiene un macro-F1 de 0,276, frente a 0,638 del adaptador neuronal, 0,859 de DOXA sin cambios y 0,929 de un DeBERTa NLI de referencia; en 24 pares de GOV.UK los valores son 0,173, 0,675, 1,000 y 0,958 respectivamente.

Su relevancia actual es limitada pero concreta: sirve como pieza portable de replay offline y como diagnostico de ranking civico, no como verificador de produccion. La arquitectura exacta, el numero de parametros y la licencia no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de texto; la model card menciona pesos compactos con hashing de features y un adaptador neuronal separado basado en un encoder congelado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en formato propio int16 con escalas por fila y sesgo |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible (la model card indica que el `verifier.py` incluido es de DOXA, Apache-2.0, con fichero `LICENSE.doxa`) |
| Formato de pesos | `model.json` en formato row-major signed little-endian int16 con per-row scales y bias; runtime propio (`inference.js` en el Space y `neural_infer.py` en CPU) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo compacto. La model card describe un formato de pesos propio (int16 row-major con escalas por fila y sesgo) pensado para inferencia en navegador y en CPU, y menciona que el flujo de inferencia neuronal alternativo (`neural_infer.py`) descarga un encoder congelado de un repositorio upstream y lo ejecuta con `onnxruntime`, `tokenizers` y `numpy`. El modelo compacto parece basarse en features hasheadas, ya que la propia model card advierte de que no debe usarse para "calibrated probability reporting from feature-hashed scores".

No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El dataset asociado es `Giuliocc/tacitus-evidence-data`, que incluye una auditoria de splits enlazada desde la model card. El codigo de entrenamiento y evaluacion esta en el directorio `toolkit` del Space `tacitus-source-lab`. La evaluacion reportada se limita al Civic Benchmark (72 pares ficticios) y a 24 pares de GOV.UK, y la propia model card advierte de que son diagnosticos provisionales y pequenos, y que el ranking puede cambiar con los datos.

## Capacidades

- Clasificacion de pares claim-evidencia en ingles (tarea de verificacion de evidencia / NLI binaria o de apoyo-contradiccion).
- Inferencia en navegador mediante `model.json` y `inference.js`, sin dependencias de servidor.
- Inferencia en CPU mediante `neural_infer.py` con `onnxruntime`, `tokenizers` y `numpy`.
- Ejecucion offline versionada mediante el portable runner del Space, que verifica el hash del modelo y devuelve un JSON con la revision estampada.
- No soporta tool calling, agentes, multi-step reasoning ni generacion de texto: es un clasificador, no un modelo generativo.
- No soporta vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Replay offline de verificaciones de evidencia: el portable runner permite reproducir una clasificacion concreta sin red y con hash de modelo verificado, util para auditorias reproducibles de decisiones pasadas.
- Diagnostico de ranking civico: el modelo puede usarse para comparar ordenaciones de claims en conjuntos pequenos y detectar si el ranking cambia al variar los datos, tal como sugiere la model card con el Civic Benchmark.
- Demos educativas en navegador: el Space `tacitus-source-lab` carga el modelo en el cliente y permite analizar pasajes nuevos en ingles localmente, sin enviar datos a un servidor.
- Filtrado preliminar de pares de baja calidad: en pipelines internos donde la precision no es critica, puede descartar pares claramente no relacionados antes de pasar al adaptador neuronal o a DOXA.
- Pruebas de regresion de infraestructura: sirve para validar que el runtime de inferencia en CPU o navegador funciona correctamente antes de desplegar modelos mayores.
- Investigacion sobre hashing de features y calibracion: al ser un modelo compacto con pesos int16 y escalas por fila, puede usarse como banco de pruebas para estudiar la perdida de calibracion en clasificadores hasheados.
- No es adecuado para verificacion de fuentes en produccion, para casos de contradiccion que requieran razonamiento multi-frase ni para informar probabilidades calibradas.

## Benchmarks y rendimiento

La model card reporta dos diagnosticos provisionales. No hay datos de MMLU, HumanEval, GSM8K ni similares porque el modelo no es generativo.

| Benchmark | tacitus-evidence-base (compacto) | Adaptador neuronal | DOXA sin cambios | DeBERTa NLI |
|---|---|---|---|---|
| Civic Benchmark (72 pares ficticios, macro-F1) | 0,276 | 0,638 | 0,859 | 0,929 |
| GOV.UK (24 pares, macro-F1) | 0,173 | 0,675 | 1,000 | 0,958 |

La propia model card advierte de que estos diagnosticos son pequenos y provisionales, y que el ranking puede cambiar con los datos. No se han publicado resultados adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para CPU y navegador, no requiere GPU.
- GPU recomendadas: no aplica; no se reportan requisitos de GPU.
- Cabe en consumer GPU: si, aunque no es necesario; el objetivo declarado es ejecucion en CPU y en navegador.
- Opciones de despliegue: runtime propio en navegador (`inference.js` en el Space `tacitus-source-lab`), `neural_infer.py` en CPU con `onnxruntime`, `tokenizers`, `numpy` y `huggingface-hub`, y portable runner offline con verificacion de hash. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Macro-F1 Civic | Macro-F1 GOV.UK | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| tacitus-evidence-base | Clasificador compacto (navegador/CPU) | no disponible | no disponible | 0,276 | 0,173 | no disponible | Hugging Face |
| Adaptador neuronal TACITUS | Clasificador neuronal con encoder congelado | no disponible | no disponible | 0,638 | 0,675 | no disponible | Incluido en el Space |
| DOXA evidence verifier (`Giuliocc/doxa-evidence-verifier`) | Verificador de evidencia | no disponible | no disponible | 0,859 | 1,000 | Apache-2.0 (segun `LICENSE.doxa`) | Hugging Face |
| DeBERTa NLI (baseline) | Clasificador NLI | no disponible | no disponible | 0,929 | 0,958 | no disponible | Toolkit del Space |

## Limitaciones y advertencias

- La model card lo marca explicitamente como `diagnostic-only` y lo degrada frente al adaptador neuronal y a `doxa-evidence-verifier` cuando importa la precision de la fuente.
- No debe usarse para verificacion de fuentes en produccion con los pesos compactos en solitario.
- No es adecuado para casos de contradiccion que requieran razonamiento multi-frase: el macro-F1 civico reportado es 0,276.
- No debe usarse para informar probabilidades calibradas a partir de scores con features hasheadas.
- No debe sustituir a `doxa-evidence-verifier` ni al adaptador neuronal cuando la precision es importante.
- No debe aplicarse a afirmaciones fuera del par VitaminC auditado sin una nueva evaluacion.
- Los benchmarks reportados son pequenos (72 y 24 pares) y provisionales; el ranking puede cambiar con los datos.
- Solo soporta ingles; no hay soporte multilingue.
- La licencia del modelo no esta disponible, lo que impide confirmar si el uso comercial esta permitido.
- El formato de pesos es propio (int16 row-major con escalas por fila y sesgo) y requiere el runtime proporcionado; no es compatible con safetensors, GGUF ni formatos estandar.
- El `verifier.py` incluido proviene de DOXA bajo Apache-2.0; su licencia debe respetarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Giuliocc/tacitus-evidence-base
- Dataset de evidencia: https://huggingface.co/datasets/Giuliocc/tacitus-evidence-data
- Civic Benchmark: https://huggingface.co/datasets/Giuliocc/tacitus-civic-benchmark
- Space TACITUS Source Lab: https://huggingface.co/spaces/Giuliocc/tacitus-source-lab
- Toolkit de entrenamiento y evaluacion: https://huggingface.co/spaces/Giuliocc/tacitus-source-lab/tree/main/toolkit
- Portable runner: https://huggingface.co/spaces/Giuliocc/tacitus-source-lab/blob/main/toolkit/PORTABLE.md
- Verificador DOXA: https://huggingface.co/Giuliocc/doxa-evidence-verifier
