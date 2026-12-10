# ficwm-team/alfworld-qwen2.5-1.5b-sft_il_sweep_19392

## Resumen

El repositorio `ficwm-team/alfworld-qwen2.5-1.5b-sft_il_sweep_19392` no es un modelo independiente, sino una coleccion de 64 adaptadores LoRA PEFT entrenados sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Lo desarrolla el equipo `ficwm-team` en el contexto de experimentos de ajuste fino supervisado (SFT) sobre el entorno ALFWorld, un banco de pruebas de agentes embodied basado en texto donde un agente debe completar tareas del hogar mediante comandos en lenguaje natural.

El interes del paquete es metodologico: agrupa barridos sistematicos de hiperparametros (epocas de entrenamiento, semillas y variantes de objetivo SFT) para comparar estrategias de aprendizaje. Concretamente, incluye las variantes Forward SFT, Inverse SFT, Paired Joint SFT, Mixed Joint SFT y FAJ-SFT, con semillas 42, 123 y 2025 y valores de IL (probablemente "imitation learning" o un parametro de mezcla) entre 1.0 y 4.0 epocas. La exclusion deliberada de FAB-DPO indica que el paquete esta pensado como referencia solo para la rama SFT.

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only de 1.500 millones de parametros con ventana de contexto de 32.768 tokens, desarrollado por Alibaba Qwen. Los adaptadores son de rango bajo y no modifican el modelo base, por lo que su utilidad practica esta ligada a tareas de agencia sobre ALFWorld y a la reproducibilidad de los experimentos, no a un uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct) con adaptadores LoRA PEFT |
| Parametros totales | 1.500 millones (modelo base); tamano de los adaptadores no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible para los adaptadores; el modelo base admite cuantizacion GGUF/AWQ/GPTQ en el ecosistema Qwen |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen2.5 es multilingue |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only con atencion por ventanas deslizantes y contexto de 32.768 tokens. El entrenamiento se realizo con PEFT (LoRA) sobre el entorno ALFWorld, un benchmark de tareas de manipulacion de objetos en un hogar simulado donde el agente recibe observaciones textuales y emite acciones textuales. El repositorio documenta un barrido de hiperparametros: variantes de objetivo SFT (Forward, Inverse, Paired Joint, Mixed Joint y FAJ-SFT), semillas 42, 123 y 2025, y valores de IL de 1.0, 2.0, 3.0 y 4.0 epocas, ademas de una rama IL-only con 0.5, 1.0, 1.5 y 2.0 epocas.

El paquete incluye un `manifest.json` que registra la ruta de origen, la seleccion, el tamano en bytes y el hash SHA-256 de cada adaptador, lo que facilita la trazabilidad y la reproducibilidad. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (FAB-DPO se excluye explicitamente). La innovacion principal no es arquitectonica sino experimental: la comparacion controlada de objetivos de SFT sobre un mismo modelo base y un mismo entorno.

## Capacidades

- Generacion de texto y razonamiento basico heredados del modelo base Qwen2.5-1.5B-Instruct.
- Ejecucion de tareas de agente sobre ALFWorld: interpretacion de observaciones textuales y emision de acciones validas.
- Seguimiento de instrucciones multi-paso en entornos simulados.
- Soporte de tool calling y function calling heredado del modelo base (no verificado especificamente en los adaptadores).
- Capacidades multilingues del modelo base (no documentadas para los adaptadores).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproduccion de experimentos de SFT: cargar el modelo base y cada adaptador segun el manifest para replicar los resultados de las tablas 8 y 9 del trabajo original.
- Investigacion en aprendizaje por imitacion: comparar Forward SFT, Inverse SFT y variantes joint sobre el mismo entorno y modelo base para aislar el efecto del objetivo de entrenamiento.
- Estudio de robustez ante semillas: evaluar la varianza de rendimiento entre las semillas 42, 123 y 2025 en tareas de ALFWorld.
- Desarrollo de agentes embodied en texto: usar los adaptadores como punto de partida para tareas de manipulacion de objetos en entornos simulados.
- Analisis de eficiencia de LoRA: medir el coste de almacenamiento y el rendimiento de 64 adaptadores frente a modelos fusionados equivalentes.
- Docencia y formacion: ilustrar un flujo completo de PEFT con modelo base compartido y multiples adaptadores versionados.
- Auditoria de reproducibilidad: verificar hashes SHA-256 del manifest contra los artefactos descargados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo base en precision completa (FP16): aproximadamente 3 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 1 GB para pesos, adecuado para GPUs consumer.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100 o H100 para entrenamiento y evaluacion a escala.
- Cabe en GPU consumer: si, el modelo base de 1.5B en FP16 o cuantizado es viable en GPUs con 6-8 GB o mas.
- Opciones de despliegue: transformers con PEFT, vLLM (con soporte de adaptadores LoRA), llama.cpp u Ollama para el modelo base cuantizado; los adaptadores requieren cargarse sobre el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este paquete (Qwen2.5-1.5B-Instruct + LoRA) | 1.5B | 32.768 | no disponible | Hugging Face (repo privado segun la model card) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Apache 2.0 (segun el modelo base) | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1.2B | 128.000 | Llama 3.2 Community License | Hugging Face |
| microsoft/Phi-3-mini-4k-instruct | 3.8B | 4.096 | MIT | Hugging Face |

La comparativa se limita al modelo base y a alternativas de tamano similar; no hay datos de rendimiento de los adaptadores para comparar en ALFWorld.

## Limitaciones y advertencias

- Los adaptadores no son modelos autonomos: requieren cargar `Qwen/Qwen2.5-1.5B-Instruct` y adjuntar exactamente un adaptador.
- El repositorio figura como `private: true` en la model card, lo que puede impedir el acceso publico.
- La licencia no esta declarada, lo que impide confirmar el uso comercial.
- El entrenamiento esta acotado a ALFWorld; el rendimiento fuera de ese entorno no esta validado.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El tamano del repo (71.5 GB) es desproporcionado para 64 adaptadores LoRA, lo que sugiere artefactos adicionales o duplicados; conviene revisar el manifest antes de descargar.
- No se especifican el protocolo de evaluacion, la plantilla de prompt ni los ajustes de decodificacion, lo que dificulta la comparacion directa con otros trabajos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ficwm-team/alfworld-qwen2.5-1.5b-sft_il_sweep_19392
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- ALFWorld (paper y repositorio): https://alfworld.github.io/
