# CKL/crater-t4-selfplay-ckpts

## Resumen

Crater-t4-selfplay-ckpts es una coleccion de checkpoints de investigacion (solo pesos) correspondientes a la etapa T4_selfplay de un linaje de entrenamiento denominado "Halo-competition", construido sobre el modelo base Ministral 3 3B Base 2512 de Mistral AI. El autor, CKL, parte de la revision concreta `6f9c4b12a95b139af68670a6713616b757923735` del modelo base y aplica un proceso de ajuste supervisado (SFT) seguido de autoaprendizaje con GRPO, empleando como entorno de entrenamiento un juego de artilleria por turnos llamado Crater.

El modelo no esta disenado para uso general: se trata de un artefacto de investigacion que documenta un experimento de aprendizaje por refuerzo en un entorno de juego con recompensa basada en pagos (payoff). El repositorio incluye unicamente los pesos por paso de optimizador, acompanados de un `MANIFEST.json` con tamanos y hashes sha256, pero no publica estado del optimizador, registros, datos ni elementos de evaluacion.

Con 3 mil millones de parametros y una licencia Apache 2.0 heredada del modelo base, resulta relevante para quienes investigan tecnicas de self-play, GRPO con recompensas de entorno y linajes de entrenamiento por etapas en modelos de lenguaje pequenos. Su tamano lo hace manejable en hardware de consumo, aunque su naturaleza de checkpoint intermedio limita su utilidad fuera del contexto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Ministral 3 3B Base 2512) |
| Parametros totales | 3 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 38.5 GB |
| Modelo base | mistralai/Ministral-3-3B-Base-2512 (revision 6f9c4b12a95b139af68670a6713616b757923735) |
| Etapa de entrenamiento | T4_selfplay (GRPO con recompensa de payoff) |
| Modelo padre | crater-t2-sft-ckpts (paso 25 de la etapa T2) |
| Pasos de optimizador | multiples checkpoints, cada carpeta `ckpt/step-NNNN/` es un paso guardado |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Ministral 3 3B Base 2512, un transformer denso de 3 mil millones de parametros desarrollado por Mistral AI. Sobre esta base, el autor aplica un linaje de entrenamiento por etapas: el estudiante parte del modelo base y se entrena en el juego de artilleria por turnos Crater con un prompt de completacion simple. Las etapas SFT imitan movimientos de un profesor, mientras que las etapas de self-play emplean GRPO con recompensa de entorno (payoff) segun el marco Halo. Existe ademas una etapa de control que entrena contra una recompensa aleatoria, presumiblemente para comparar la senal de aprendizaje.

Cada carpeta `ckpt/step-NNNN/` corresponde a un paso de optimizador guardado, y la actualizacion equivale a dos pasos. El repositorio incluye un `MANIFEST.json` que lista cada archivo con su tamano, sha256 y el padre correspondiente. No se especifica el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO. La innovacion tecnica destacable es el uso de GRPO con recompensa de entorno en un juego por turnos como mecanismo de self-play, dentro de un linaje de competicion con etapa de control.

## Capacidades

- Generacion de texto y completacion de prompts, heredadas del modelo base Ministral 3 3B.
- Razonamiento en entornos de juego por turnos (artilleria), adquirido mediante SFT y self-play.
- Aprendizaje por refuerzo con recompensa de entorno (GRPO), orientado a maximizar el payoff en Crater.
- Capacidad de actuar como estudiante en un linaje de imitacion de profesor (SFT) y de autoaprendizaje.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma general; el entrenamiento se limita al entorno del juego.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: el checkpoint permite reproducir o analizar la etapa T4_selfplay de un linaje GRPO con recompensa de entorno, comparando el comportamiento frente a la etapa de control con recompensa aleatoria.
- Estudio de self-play en juegos por turnos: sirve para examinar como un modelo de 3B aprende estrategias de artilleria mediante imitacion de profesor y refuerzo posterior.
- Analisis de linajes de entrenamiento: al conservarse los pasos de optimizador y el manifiesto con hashes, se puede trazar la evolucion de los pesos etapa a etapa.
- Reproducibilidad de experimentos: los hashes sha256 del `MANIFEST.json` permiten verificar la integridad de los checkpoints en replicaciones.
- Punto de partida para fine-tuning experimental: al estar en safetensors y con licencia Apache 2.0, puede servir como inicializacion para nuevas etapas de investigacion.
- Docencia y divulgacion: util para ilustrar en un curso o articulo como se estructura un pipeline de SFT mas GRPO con checkpoints intermedios en un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un transformer denso de 3B en precision completa (fp16) se requieren aproximadamente 6-7 GB de VRAM solo para pesos, mas memoria para activaciones y cache KV.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU con 16 GB o mas (RTX 4080, RTX 4090, A100, H100) permite inferencia comoda en fp16.
- Cabe en GPU de consumo: si, en modelos con 8-12 GB o mas en cuantizaciones de 8 o 4 bits, aunque el repo no publica versiones cuantizadas.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI son compatibles con el formato safetensors del modelo base, aunque no se documentan configuraciones especificas para estos checkpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Crater-t4-selfplay-ckpts | 3B (base) | no disponible | Apache 2.0 | Hugging Face (checkpoints de investigacion) |
| Ministral 3 3B Base 2512 | 3B | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Crater-t2-sft-ckpts | 3B (base) | no disponible | Apache 2.0 | Hugging Face (etapa previa del linaje) |
| Alternativas de 3B de proposito general | 3B | variable | variable | no disponible en la informacion |

La comparativa con modelos de proposito general no es directa, ya que estos checkpoints estan especializados en un entorno de juego y no se han evaluado en tareas estandar.

## Limitaciones y advertencias

- Checkpoints de investigacion: no estan ajustados para uso general y su comportamiento fuera del entorno Crater es incierto.
- No se publican datos de evaluacion, registros ni elementos de test, lo que impide verificar su rendimiento de forma independiente.
- Riesgo de alucinacion: inherente al modelo base y potencialmente acentuado por el entrenamiento en un dominio estrecho.
- Sesgos conocidos: no documentados por el autor; se heredan los del modelo base Ministral 3 3B.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte que no es un modelo para produccion.
- El repositorio ocupa 38.5 GB por la acumulacion de multiples pasos de optimizador, lo que exige espacio de almacenamiento considerable.
- No se incluye estado del optimizador, lo que limita la reanudacion exacta del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/CKL/crater-t4-selfplay-ckpts
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repo de la etapa previa (SFT): https://huggingface.co/CKL/crater-t2-sft-ckpts
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
