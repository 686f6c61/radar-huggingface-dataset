# gavinlaw/gui-agent-rl-weights

## Resumen

`gavinlaw/gui-agent-rl-weights` es un conjunto de checkpoints publicados en Hugging Face que recogen el resultado de un proyecto de ajuste fino con aprendizaje por refuerzo (RL) sobre el modelo base multimodal `Qwen/Qwen3-VL-4B-Instruct`. El autor, identificado como `gavinlaw`, ha entrenado tres variantes con GRPO (Group Relative Policy Optimization) sobre el split de entrenamiento de MobileGym, un entorno de tareas de interaccion con interfaces moviles. El modelo esta pensado para actuar como agente GUI: recibe capturas de pantalla y decide acciones sobre la interfaz.

La relevancia de esta publicacion es metodologica mas que de producto: se liberan los pesos fusionados (merged) de cada ejecucion junto con las definiciones de recompensa y los scripts de entrenamiento en un repositorio de codigo asociado. Esto permite reproducir y comparar tres esquemas de recompensa distintos (binaria, de resultado y con penalizacion por cambios destructivos en datos del usuario) sobre el mismo modelo base de 4.000 millones de parametros.

El repositorio ocupa 29,0 GB y contiene tres subdirectorios de checkpoint (`binary_ent0_s0`, `outcome_ent0_s0` y `fcip_c1_ent0_s0`), cada uno con dos shards de safetensors, tokenizer y configuraciones del processor heredadas del modelo base. No se han publicado metricas de evaluacion ni detalles sobre el volumen de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; heredada de Qwen/Qwen3-VL-4B-Instruct (modelo multimodal de vision-lenguaje) |
| Parametros totales | 4.000 millones (indicado en el nombre del modelo base: 4B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repo; los pesos se distribuyen en safetensors (presumiblemente bfloat16 o float16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards por checkpoint, pesos fusionados) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-VL-4B-Instruct` (revision `ebb281ec70b05090aa6165b016eac8ec08e71b17`), una arquitectura multimodal de vision-lenguaje de 4.000 millones de parametros que procesa imagenes y texto. Sobre esa base se aplica aprendizaje por refuerzo con el algoritmo GRPO, una variante de policy gradient sin critic que estima ventajas a partir de un grupo de muestras por prompt.

Se han publicado tres ejecuciones, todas con bonus de entropia 0, coeficiente KL 0,001, semilla 0 y 29 pasos de entrenamiento:

| Directorio | Recompensa | Inicio |
|---|---|---|
| `mobilegym/grpo-sighted-20261214/binary_ent0_s0/step_29/` | `binary` | 2026-12-14 |
| `mobilegym/grpo-sighted-20261214/outcome_ent0_s0/step_29/` | `outcome` | 2026-12-14 |
| `mobilegym/grpo-sighted-20261214/fcip_c1_ent0_s0/step_29/` | `fcip_c1` (exito 1, fallo limpio 0, fallo que modifica datos del usuario -1) | 2026-12-22 |

El entrenador observa las capturas de pantalla ("sighted"), es decir, la politica no es ciega a la observacion visual. Las definiciones de recompensa se encuentran en `code/mgrl/rewards.py` y el lanzamiento del entrenamiento en `code/radix/mg_rl_train.sh`; la fusion de pesos se realiza con `code/radix/mg_merge.sh`. Cada directorio incluye un `MANIFEST.sha256` con los checksums de sus ficheros. No se documenta el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO adicional.

## Capacidades

- Control de interfaces graficas moviles a partir de capturas de pantalla (entorno MobileGym).
- Razonamiento visual y toma de decisiones secuenciales sobre observaciones de imagen.
- Politica entrenada con refuerzo para optimizar una recompensa explicita: exito binario, resultado final o balance exito/fallo destructivo.
- Herencia de las capacidades del modelo base Qwen3-VL-4B-Instruct: comprension de imagen, generacion de texto y probablemente soporte multilingue y de tool calling, aunque no se detallan en la model card.
- Distincion entre fallos limpios y fallos que alteran datos del usuario en la variante `fcip_c1`, lo que permite entrenar politicas mas conservadoras.
- No se documenta modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Automatizacion de pruebas de aplicaciones moviles: el agente puede ejecutar flujos de navegacion sobre capturas y registrar si completa la tarea o falla, util para generar pruebas end-to-end sin scripting manual.
- Agentes de asistencia en dispositivos moviles: el modelo interpreta la pantalla actual y decide el siguiente toque o entrada de texto, adecuado para asistentes que ayudan a usuarios con tareas repetitivas dentro de apps.
- Investigacion en aprendizaje por refuerzo para agentes GUI: los tres checkpoints permiten comparar el efecto de distintas funciones de recompensa (binaria, de resultado y con penalizacion destructiva) sobre el mismo modelo base y semilla.
- Evaluacion de seguridad de agentes: la variante `fcip_c1`, que penaliza con -1 los fallos que modifican datos del usuario, sirve para estudiar politicas mas prudentes en entornos donde una accion erronea puede borrar o alterar informacion.
- Generacion de datos de entrenamiento: un agente capado con estos pesos puede etiquetar trayectorias de exito sobre tareas de MobileGym para ampliar datasets de imitacion.
- Prototipado de agentes multimodales en local: al ser un modelo de 4B con licencia Apache 2.0, puede ejecutarse en GPUs de consumo para experimentar con politicas GUI antes de escalar a modelos mayores.
- Analisis comparativo de recompensas en RL: util para investigadores que quieran reproducir el pipeline GRPO con los scripts liberados (`rewards.py`, `mg_rl_train.sh`, `mg_merge.sh`) y extenderlo a otros entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito en MobileGym ni metricas comparativas entre los tres checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16/float16: alrededor de 8-9 GB para los 4.000 millones de parametros mas el overhead de activaciones y del codificador visual.
- En cuantizacion de 8 bits: aproximadamente 4-5 GB; en 4 bits, en torno a 2,5-3 GB (estimaciones basadas en el tamano del modelo, no publicadas por el autor).
- GPU recomendadas: A100 40GB, H100 80GB o L40S para entrenamiento y lotes grandes; para inferencia son suficientes RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) o incluso GPUs de 12 GB con cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en precision completa y en 8 GB o menos con cuantizacion de 4 bits.
- Opciones de despliegue: al estar en formato transformers con safetensors, es compatible con vLLM, TGI, transformers y, tras conversion, con llama.cpp y Ollama (no se ha publicado GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gavinlaw/gui-agent-rl-weights | 4B | No disponible | Agente GUI entrenado con GRPO sobre Qwen3-VL-4B | Apache 2.0 | Hugging Face (repo de 29 GB, 3 checkpoints) |
| Qwen/Qwen3-VL-4B-Instruct | 4B | No disponible | Vision-lenguaje generalista, base del anterior | Apache 2.0 | Hugging Face |
| Otros agentes GUI open source | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con otros agentes GUI open source no esta documentada en la informacion proporcionada; el unico punto de referencia claro es el modelo base Qwen3-VL-4B-Instruct, del que este proyecto hereda arquitectura y licencia y sobre el que aplica ajuste por refuerzo especifico para MobileGym.

## Limitaciones y advertencias

- No hay metricas publicadas: se desconoce la tasa de exito real de los tres checkpoints en MobileGym o en otros entornos, por lo que no puede asumirse rendimiento en produccion.
- El ajuste se limita al split de entrenamiento de MobileGym con 29 pasos de GRPO; la generalizacion a otras apps o tareas no esta validada.
- Entrenamiento con solo 29 pasos y semilla unica (s0): los resultados pueden ser sensibles a la semilla y no se ha explorado varianza entre ejecuciones.
- Riesgo de alucinacion visual y de acciones erroneas sobre la interfaz: al ser un agente que actua sobre pantallas, un error puede traducirse en toques o entradas no deseadas.
- La variante `fcip_c1` penaliza fallos destructivos, pero no se documenta que elimine por completo el riesgo de modificar datos del usuario.
- El repositorio pesa 29 GB con tres checkpoints duplicados en formato completo; no se ofrecen versiones cuantizadas ni GGUF.
- No se detallan sesgos ni cobertura idiomatica del modelo base en esta ficha; conviene revisar la model card de Qwen3-VL-4B-Instruct.
- Licencia Apache 2.0: permite uso comercial, pero los pesos derivados del modelo base quedan sujetos tambien a la licencia y condiciones de Qwen.
- No es un modelo listo para producto: se presenta como material de investigacion y reproduccion de experimentos.

## Enlaces

- Hugging Face: https://huggingface.co/gavinlaw/gui-agent-rl-weights
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio de codigo del proyecto (mencionado en la model card, sin URL directa): `code/mgrl/rewards.py`, `code/radix/mg_rl_train.sh`, `code/radix/mg_merge.sh`
- Paper o demo de MobileGym: no disponible en la informacion proporcionada
