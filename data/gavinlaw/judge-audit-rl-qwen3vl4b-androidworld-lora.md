# gavinlaw/judge-audit-rl-qwen3vl4b-androidworld-lora

## Resumen

`judge-audit-rl-qwen3vl4b-androidworld-lora` es un repositorio de artefactos de investigacion publicado por el usuario gavinlaw, no un modelo generativo independiente. Contiene adaptadores LoRA de PEFT (rango 64, alpha 128) para `Qwen/Qwen3-VL-4B-Instruct` entrenados en linea sobre AndroidWorld, junto con adaptadores de tipo judge para `Qwen/Qwen3-VL-2B-Instruct` afinados sobre etiquetas de confianza, y estadisticas de gradientes por trayectoria recogidas en checkpoints congelados de la politica.

El objetivo es auditar el aprendizaje por refuerzo en entornos de agentes GUI: comparar auditorias completas frente a auditorias parciales (aprendidas o uniformes al 5%), medir la deriva de la politica en checkpoints concretos y evaluar recetas de jueces automaticos. Es relevante para investigadores que trabajan en RL online con modelos vision-lenguaje sobre benchmarks de interaccion movil, porque publica tanto los pesos como el estado de reanudacion y los diagnosticos de gradiente necesarios para reproducir el analisis.

El repositorio es grande (43,6 GB) porque incluye adaptadores, estados de entrenamiento, rollouts grabados y matrices de Gram por paso. La licencia declarada es Apache-2.0 y la libreria de carga es PEFT. No se especifica pipeline ni idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformers vision-lenguaje Qwen3-VL; adaptadores de politica y de judge |
| Parametros totales | No disponible (depende del modelo base: Qwen3-VL-4B-Instruct y Qwen3-VL-2B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | No disponible; los adaptadores se publican en fp32 (`adapter_model.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT (`adapter_config.json` + `adapter_model.safetensors` fp32); estados `.pt` y `.tar` para reanudacion |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: publica adaptadores LoRA de rango 64 y alpha 128 sobre `Qwen/Qwen3-VL-4B-Instruct` para la politica, y adaptadores de judge sobre `Qwen/Qwen3-VL-2B-Instruct` afinados con SFT sobre entre 250 y 4000 etiquetas de confianza durante tres epocas. Los adaptadores se cargan con `peft.PeftModel.from_pretrained(base, "<dir>")`.

El entrenamiento de la politica es RL online sobre AndroidWorld con un diseno de cuatro brazos: auditoria completa, solo judge, auditoria aprendida al 5% y auditoria uniforme al 5%. Se incluyen un piloto inicial y un piloto confirmatorio con controlador de paso KL compartido, ademas de una ejecucion de control positivo con auditoria completa cuyo checkpoint `adapter-r0012` corresponde a la politica derivada theta_12. El repositorio tambien publica diagnosticos de gradiente congelados (matrices de Gram por paso, caracteristicas por paso y metadatos) en theta_0 y theta_12, con 528 y 704 rollouts por checkpoint en las confirmaciones frescas, y una recoleccion equivalente con `mPLUG/GUI-Owl-1.5-4B-Instruct` como politica alternativa.

## Capacidades

- Adaptador de politica para control de agentes GUI en AndroidWorld a partir de capturas de pantalla e instrucciones en lenguaje natural.
- Adaptador de judge para puntuar trayectorias o acciones con etiquetas de confianza, utilizado como alternativa a la auditoria humana completa.
- Diagnostico de gradientes por trayectoria y por paso para detectar deriva de politica entre checkpoints.
- Reanudacion de entrenamiento mediante `state.pt` y logs por ronda.
- Barrido de recetas de judge con seis cambios de un solo factor y sus puntuaciones de desarrollo.
- No incluye tool calling, function calling ni modo thinking declarados; son capacidades heredadas del modelo base Qwen3-VL, no documentadas en esta ficha.

## Casos de uso

- Investigacion en RL online para agentes GUI: reproducir los cuatro brazos de auditoria (completa, solo judge, aprendida al 5%, uniforme al 5%) y comparar la calidad de la politica resultante con el estado y los logs publicados.
- Auditoria de deriva de politica: cargar `adapter-r0012` del control positivo y comparar sus matrices de Gram con las de theta_0 para estudiar como cambia la senal de gradiente tras el entrenamiento.
- Evaluacion de jueces automaticos: reutilizar los adaptadores de Qwen3-VL-2B afinados con 250 a 4000 etiquetas y las puntuaciones de desarrollo para medir el coste de reducir la supervision humana.
- Seleccion de receta de judge: usar el barrido de seis cambios de un solo factor para decidir configuracion de SFT del judge antes de desplegarlo en un pipeline de RL.
- Reproduccion de experimentos: reanudar entrenamientos desde los `state.pt` y verificar los resultados del paper contra los commits fijados en cada ruta.
- Comparacion entre politicas base: emplear la recoleccion con GUI-Owl-1.5-4B-Instruct como referencia para contrastar el comportamiento de Qwen3-VL-4B en las mismas tareas de AndroidWorld.
- Analisis de eficiencia de auditoria: estimar cuantas auditorias humanas se pueden sustituir por judge sin degradar la politica, usando las confirmaciones frescas con 528 y 704 rollouts por checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe puntuaciones de desarrollo de los jueces y confirmaciones pre-registradas, pero no incluye cifras numericas de MMLU, HumanEval, GSM8K ni tasas de exito en AndroidWorld.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3-VL-4B-Instruct (politica) y Qwen3-VL-2B-Instruct (judge), no de los adaptadores LoRA.
- GPU recomendadas: no disponible. Para el modelo base de 4B en fp16 se requiere aproximadamente el espacio de los pesos mas overhead, pero no se confirma en la informacion.
- Cabe en GPU de consumo: no confirmado; el repositorio ocupa 43,6 GB por los estados y rollouts, no por el peso de inferencia.
- Opciones de despliegue: carga mediante PEFT (`peft.PeftModel.from_pretrained`) sobre el modelo base; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| judge-audit-rl-qwen3vl4b-androidworld-lora | No disponible (LoRA sobre 4B y 2B) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct | 4B | No disponible en esta ficha | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct | 2B | No disponible en esta ficha | No disponible | Apache-2.0 | Hugging Face |
| mPLUG/GUI-Owl-1.5-4B-Instruct | 4B | No disponible en esta ficha | No disponible | Ver su model card | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base Qwen3-VL correspondiente y aplicar el adaptador LoRA; no funciona como checkpoint completo.
- Los adaptadores estan especializados en AndroidWorld y en el esquema de auditoria del experimento; su transferencia a otras tareas GUI o a produccion no esta validada.
- El repositorio mezcla pesos, estados de entrenamiento y rollouts, lo que dificulta el uso directo como modelo de inferencia y aumenta el coste de almacenamiento (43,6 GB).
- No se declaran idiomas soportados ni evaluaciones multilingues.
- No hay datos publicados de sesgos, tasas de alucinacion ni robustez fuera del benchmark.
- La licencia Apache-2.0 cubre los artefactos, pero el uso de GUI-Owl y de las apps de AndroidWorld queda sujeto a sus propias licencias.
- Los resultados de las confirmaciones pre-registradas se describen de forma cualitativa; sin cifras verificables no deben citarse como rendimiento del modelo.
- Riesgo de sobreajuste al juez: el diseno compara auditorias parciales frente a completas, pero no se documenta el comportamiento fuera de la distribucion de AndroidWorld.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gavinlaw/judge-audit-rl-qwen3vl4b-androidworld-lora
- Modelo base de la politica: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Modelo base del judge: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Politica alternativa usada en la recoleccion: https://huggingface.co/mPLUG/GUI-Owl-1.5-4B-Instruct
- Dataset de rollouts del mismo autor: `androidworld-qwen3vl4b-rollouts` (referenciado en la model card, sin URL directa en la informacion disponible)
- AndroidWorld: no disponible en la informacion proporcionada
- Paper: no disponible en la informacion proporcionada
