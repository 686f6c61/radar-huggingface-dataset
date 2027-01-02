# HorizonRobotics/HWM-0-DexJoCo

## Resumen

HWM-0-DexJoCo es un paquete de pesos de politica (policy weights) publicado por HorizonRobotics para la evaluacion simulada de tareas de robotica Dexterous en el entorno JoCo (DexJoCo), con perfiles de brazo derecho y bimanual. El snapshot incluye el transformer HWM-0 en formato Safetensors, un codificador de texto congelado, un VAE de video congelado, y los ajustes de scheduler y processor necesarios para ejecutar el pipeline HWM-0. El repositorio ocupa 27,4 GB y se distribuye bajo licencia Apache 2.0.

El modelo esta disenado para el pipeline `robotics` de la libreria `hwm`, lo que lo situa como un componente de investigacion en el ambito de las politicas robotica basadas en aprendizaje por imitacion o generacion condicionada. Su relevancia ahora reside en la combinacion de un transformer de accion con un VAE de video y un codificador de texto, un patron habitual en modelos de politica generalistas que mapean instrucciones y observaciones visuales a acciones motoras. No hay informacion disponible sobre el numero de parametros, la longitud de contexto ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer HWM-0 con VAE de video y codificador de texto congelados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (verificable con `SHA256SUMS`) |

## Arquitectura y entrenamiento

El snapshot contiene un transformer HWM-0 junto con un codificador de texto congelado y un VAE de video congelado, mas la configuracion de scheduler y processor expuesta en `model_index.json` como componentes del pipeline HWM-0. Esta combinacion es coherente con una politica condicionada por instrucciones textuales y observaciones visuales que genera acciones para entornos simulados. El repositorio incluye `SHA256SUMS` para verificar la integridad de una descarga manual.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre si el transformer emplea mixture-of-experts, atencion lineal u otra innovacion. Tampoco se documenta el regimen de preentrenamiento ni el proceso de ajuste especifico para DexJoCo.

## Capacidades

- Generacion de acciones de politica robotica para simulacion DexJoCo con perfiles de brazo derecho y bimanual.
- Condicionamiento por instrucciones en texto mediante el codificador de texto incluido.
- Condicionamiento visual mediante el VAE de video incluido.
- Integracion con el pipeline `hwm` y la libreria `hwm` a traves de `model_index.json`.
- Verificacion de integridad de pesos con `SHA256SUMS`.
- Soporte de tool calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de politicas en simulacion DexJoCo: el modelo ejecuta tareas de manipulacion diestra en el simulador con perfiles de brazo derecho o bimanual, permitiendo comparar politicas bajo las mismas condiciones de entorno.
- Investigacion en aprendizaje por imitacion: los pesos sirven como baseline reproducible para estudiar transferencia entre configuraciones de robot (un brazo frente a dos brazos) en un entorno controlado.
- Integracion en pipelines de evaluacion con la libreria `hwm`: al exponer `model_index.json` con sus componentes, el modelo se puede cargar directamente en el pipeline y ejecutar batches de rollout sin reensamblar manualmente el VAE ni el codificador de texto.
- Referencia para benchmarking interno: equipos que desarrollan politicas propias pueden usar HWM-0-DexJoCo como punto de comparacion en tareas diestras simuladas, siempre que respeten los terminos de la licencia del entorno.
- Reproducibilidad de experimentos: la disponibilidad de `SHA256SUMS` y de los pesos en Safetensors permite fijar versiones exactas de modelo en entornos de investigacion donde la reproducibilidad es critica.
- Prototipacion de control bimanual: el perfil bimanual permite validar estrategias de coordinacion entre dos brazos en simulacion antes de trasladar ideas a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio de pesos ocupa 27,4 GB en Safetensors, lo que da una cota inferior para almacenamiento y para la carga completa del pipeline (transformer, VAE de video y codificador de texto).
- VRAM estimada para inferencia: no disponible. Como referencia, un snapshot de 27,4 GB requiere al menos esa cantidad de memoria si se carga en precision nativa, y previsiblemente mas para activaciones y para el VAE de video.
- GPU recomendadas: no disponible. Por el tamano del snapshot, encaja en GPUs de centro de datos con 40-80 GB (A100, H100), pero no se documenta soporte ni rendimiento.
- Compatibilidad con GPU de consumo: no disponible; el volumen de pesos hace improbable la carga completa en GPUs de 24 GB sin cuantizacion o descarga parcial de componentes.
- Opciones de despliegue: la unica via documentada es la libreria `hwm` y su pipeline `HWM-0`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HWM-0-DexJoCo | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, 78 descargas |
| Alternativas de robotica comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: no documentado para este tipo de politica; en entornos simulados el riesgo se manifiesta como acciones incorrectas o inestabilidad de rollout, no como texto generado.
- Limitaciones de contexto o idioma: no disponible; los idiomas soportados no estan declarados.
- Restricciones de licencia: la licencia Apache 2.0 cubre unicamente los pesos del modelo. No otorga derechos sobre los datasets de benchmark, los simuladores ni los assets del robot, que deben renegociarse o licenciarse por separado.
- Obligaciones de redistribucion: al redistribuir pesos o derivados hay que incluir la licencia, marcar los archivos modificados y mantener los avisos de copyright y atribucion, incluidos los de `NOTICE.md`.
- Documentacion incompleta: la model card no declara parametros, contexto, idiomas ni cuantizaciones, y no detalla resultados de benchmark ni requisitos de hardware; cualquier uso en produccion exigira validacion propia.
- Entorno de evaluacion especifico: los pesos estan orientados a evaluacion simulada con perfiles de brazo derecho y bimanual en DexJoCo; no hay garantia de transferencia a hardware real ni a otros entornos.
- Uso en produccion: dado el tamano del snapshot (27,4 GB) y la ausencia de benchmarks publicos, conviene tratarlo como artefacto de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-DexJoCo
- Licencia Apache 2.0 incluida en el repositorio: https://huggingface.co/HorizonRobotics/HWM-0-DexJoCo/blob/main/LICENSE
- Avisos de atribucion del repositorio: https://huggingface.co/HorizonRobotics/HWM-0-DexJoCo/blob/main/NOTICE.md
- Sumas de verificacion de los pesos: https://huggingface.co/HorizonRobotics/HWM-0-DexJoCo/blob/main/SHA256SUMS
- Otros enlaces (papers, blogs, repos, demos): no disponible en la informacion proporcionada.
