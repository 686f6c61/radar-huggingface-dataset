# karthikeyan48/vaultcobol-code

## Resumen

VaultCOBOL v22m es un adaptador LoRA publicado por el usuario karthikeyan48 sobre el modelo base Qwen/Qwen3.6-27B, orientado a la generacion y modificacion de codigo COBOL. El repositorio no contiene pesos completos, sino un adaptador PEFT (`adapter_config.json` y `adapter_model.safetensors`) acompanado de scripts de evaluacion, simuladores locales y un arnes de revision. El objetivo declarado es que un ingeniero de mantenimiento pueda pedir un cambio en COBOL y comprobar el comportamiento propuesto contra un oraculo independiente.

La relevancia del proyecto reside en su evaluacion sobre COBOLEval: segun la model card, el modelo base (stock) resuelve 8 de 146 tareas (5,48%) mientras que v22m resuelve 66 de 146 (45,21%), una mejora de 58 tareas sin perder ninguna de las que el base ya superaba. Las compilaciones exitosas pasan de 15 a 127. El adaptador se entreno con 15.837 lineas JSONL mediante instruction tuning (AutoScientist) sobre Qwen3.6-27B.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no declara licencia en los metadatos de Hugging Face y no incluye informacion sobre arquitectura interna, contexto o cuantizaciones del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.6-27B; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (el adaptador es un LoRA; el base es Qwen3.6-27B, 27.000 millones de parametros nominales) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible en metadatos; la model card indica MIT para Reviewer y sus archivos de juguete, y Apache-2.0 como propuesta pendiente de confirmacion para el codigo propio |
| Formato de pesos | Safetensors PEFT (`adapter_model.safetensors`) mas `adapter_config.json`; no se distribuyen pesos completos |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA entrenado sobre Qwen/Qwen3.6-27B en la revision de inferencia `1cda14dd71a3f47115850eb790f416f165da1cb5`. El entrenamiento se realizo con AutoScientist instruction tuning usando el fichero `v22/train.jsonl`, de 15.837 lineas JSON con campos `user` y `assistant`, cuya huella SHA-256 declarada es `3e35113b70bd54be3aadc3893ed4aca3198adc48520725cd99d300df7071efc6`. La model card afirma que el modelo v22m se entreno exactamente con el dataset publicado y que este no contiene exclusiones de derechos (0 Q58 drops, 0 Q60 exclusions, 0 Q61 rights exclusions).

La model card advierte de que el servicio de entrenamiento controla la particion y el entorno de ejecucion, y que no es posible reconstruir exactamente la aleatoriedad del servicio alojado, la revision de entrenamiento del modelo base ni los historiales privados de generacion. El repositorio incluye un demo scriptado (`demo.py`), un modulo de revision (`reviewer/`), simuladores locales (`src/r16_transfer.py`, `src/r15_tools.py`) y scorers de benchmark (`benchmarks/`). No se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion y modificacion de codigo COBOL orientada a tareas de mantenimiento.
- Razonamiento sobre contratos y perfiles de entrega: el demo compara longitudes de registro y detecta truncamientos de campos.
- Soporte de un flujo de revision con oraculo independiente: el modelo propone cambios y el arnes verifica el comportamiento esperado.
- Ejecucion de pruebas de compilacion con GnuCOBOL dentro de un entorno aislado (Landlock, sin red ni secretos).
- Capacidad de proponer entradas de prueba, aunque la model card especifica que el modelo no puede elegir la salida esperada.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Mantenimiento de programas COBOL heredados: el adaptador recibe una peticion de cambio sobre un programa y genera la modificacion; se evalua con COBOLEval, donde pasa de 8/146 a 66/146 tareas, lo que lo hace adecuado para asistir en migraciones y correcciones acotadas.
- Revision de perfiles de entrega y longitudes de registro: el demo `demo.py` inspecciona un perfil y compara longitudes, detectando campos que truncan datos (por ejemplo, GAMMA) y distinguiendo entre pasar la comprobacion de longitud y validar el contenido.
- Generacion de casos de prueba para logica de negocio: el ejemplo nativo anade dos centimos donde el contrato exige duplicar; el modelo propone entradas y el oraculo independiente valida la salida esperada.
- Integracion en pipelines de CI con GnuCOBOL: los scripts `generate.py` y `replay.sh` permiten generar codigo, compilarlo y comparar resultados en un worker CPU aislado, lo que encaja en validaciones automaticas de cambios COBOL.
- Formacion y evaluacion de ingenieros: el repositorio incluye un flujo reproducible (`stock` frente a `lora`) para comparar el comportamiento del base y del adaptador sobre el mismo fixture COBOLEval.
- Auditoria de cambios con criterios de derechos: la model card insiste en revisar solo ejemplos autorizados y mantener el fixture COBOLEval fuera del entrenamiento, lo que permite usar el arnes en entornos con restricciones de licencia.
- Pruebas de infraestructura sin GPU: el modo `mock` de `scripts/generate.py` permite validar el cableado del pipeline en CPU antes de ejecutar la inferencia real.

## Benchmarks y rendimiento

| Benchmark | Modelo base (stock) | VaultCOBOL v22m | Diferencia |
|---|---|---|---|
| COBOLEval (tareas resueltas) | 8/146 (5,48%) | 66/146 (45,21%) | +58 tareas |
| Tareas perdidas respecto al base | — | 0 | — |
| Compilaciones exitosas | 15 | 127 | +112 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. La model card indica que las generaciones nuevas pueden diferir de las ejecuciones archivadas y que el benchmark historico v8large calculaba el hash de la exportacion completa, incluyendo archivos auxiliares del proveedor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un adaptador LoRA sobre un modelo base de 27.000 millones de parametros, los requisitos vendran determinados por el base y su cuantizacion, no por el adaptador.
- GPU recomendadas: no disponible. La model card menciona un unico acelerador compatible y dependencias en `requirements-gpu.txt`, sin especificar modelos.
- Cabe en GPU de consumo: no disponible; no se indica cuantizacion ni huella de memoria.
- Opciones de despliegue: inferencia via PEFT sobre Qwen/Qwen3.6-27B con cache offline del Hub; el pipeline de evaluacion usa `scripts/generate.py` y `scripts/replay.sh` con GnuCOBOL, Python y setpriv con Landlock en un worker CPU aislado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | COBOLEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VaultCOBOL v22m (LoRA sobre Qwen3.6-27B) | Adaptador LoRA; base 27B | No disponible | 66/146 (45,21%) | No disponible en metadatos; MIT para Reviewer, Apache-2.0 propuesto para codigo propio | Repositorio HF con 0 descargas |
| Qwen/Qwen3.6-27B (stock) | 27B | No disponible | 8/146 (5,48%) | No disponible en la informacion | Hub de Hugging Face, revision `1cda14dd...` |
| Alternativas de codigo COBOL | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos especializados en COBOL en la informacion proporcionada para establecer una comparativa adicional.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso externo ni validacion independiente de los resultados declarados.
- La licencia no esta declarada en los metadatos de Hugging Face; la model card solo cubre Reviewer con MIT y propone Apache-2.0 para el codigo propio pendiente de confirmacion del propietario. El uso comercial del adaptador y del modelo base queda sujeto a las licencias de Qwen3.6-27B, no detalladas aqui.
- El adaptador no incluye pesos completos: requiere descargar Qwen/Qwen3.6-27B en la revision exacta `1cda14dd71a3f47115850eb790f416f165da1cb5` y un fixture COBOLEval concreto (commit `0bb96c31...`, digest `b018d90b...`); cualquier desviacion invalida la reproducibilidad.
- La model card advierte de que no se puede reconstruir la aleatoriedad del servicio de entrenamiento ni la revision exacta del base, por lo que la reproduccion completa del entrenamiento no esta garantizada.
- El modelo no puede elegir la salida esperada en el flujo de revision: el oraculo debe ser independiente.
- Todo el codigo generado debe tratarse como no confiable; se recomienda ejecutarlo en un worker aislado sin red, sin secretos y sin montajes sensibles.
- El fixture COBOLEval debe mantenerse fuera del entrenamiento y solo deben revisarse ejemplos autorizados.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limites de contexto; al ser un adaptador sobre un base generalista, heredara los sesgos y limitaciones de Qwen3.6-27B.
- Los benchmarks declarados corresponden a ejecuciones archivadas; generaciones nuevas pueden diferir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karthikeyan48/vaultcobol-code
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset COBOLEval: https://huggingface.co/datasets/BloopAI/COBOLEval
- Ficheros referenciados en la model card (rutas relativas al repositorio): `WRITEUP.md`, `MODEL_CARD.md`, `DATASET_CARD.md`, `reviewer/README.md`, `benchmarks/README.md`, `recipe.json`, `requirements-gpu.txt`, `NOTICE.md`, `reviewer/LICENSE`, `SHA256SUMS`
- Scripts y modulos del repositorio: `demo.py`, `test_demo`, `src/r16_transfer.py`, `src/r15_tools.py`, `scripts/generate.py`, `scripts/replay.sh`, `scripts/compare.py`, `v22/train.jsonl`
