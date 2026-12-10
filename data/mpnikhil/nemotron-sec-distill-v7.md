# mpnikhil/nemotron-sec-distill-v7

## Resumen

nemotron-sec-distill-v7 es un ajuste fino (fine-tuning) de nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, un modelo de arquitectura híbrida Nemotron-H con 31.577.940.288 parámetros totales. Lo desarrolla el usuario mpnikhil y está orientado a la seguridad de agentes: en concreto, a la resistencia frente a ataques de prompt injection en entornos agénticos. El autor lo describe como el "padre entrenado" de otro modelo derivado, nemotron-sec-blend-a06, y recomienda explícitamente usar el blend en lugar de este modelo.

El modelo se entrenó con el pipeline Halo 1.3.0 en modo self-distill, empleando una técnica de destilación con KL inversa (reverse-KL SDPG) y una pista privilegiada de seguridad como contexto del profesor. El conjunto de datos es mpnikhil/synth-sec-agent-distill, con 1.128 filas. El ajuste consistió en un LoRA de rango 16 fusionado al guardar, una época y 141 pasos sobre una única GPU H200.

Es relevante como ejemplo de aplicación de destilación a la robustez de agentes frente a inyección de prompts, un problema creciente en despliegues de agentes con acceso a herramientas. No obstante, el propio autor advierte que este modelo resiste secuestros (hijacks) pero pierde más éxito de tarea que su versión blend, por lo que su interés es principalmente experimental y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (híbrida; etiqueta `nemotron_h` en Hugging Face) |
| Parametros totales | 31.577.940.288 (31,58 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 en el modelo base) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, de la familia Nemotron-H, una arquitectura híbrida que combina capas transformer con componentes de estado (SSM) según la nomenclatura del modelo base. El ajuste se realizó mediante LoRA de rango 16, fusionado al guardar, sobre una única GPU H200, con una época de entrenamiento, 141 pasos, tasa de aprendizaje de 1,6e-5 y semilla 42.

El método de entrenamiento es Halo 1.3.0 en modo `self-distill`, basado en reverse-KL SDPG (una variante de destilación por política con divergencia KL invertida), con `reference_kl_coef` de 0,08. La innovación clave es el uso de una pista privilegiada de seguridad como contexto del profesor durante la destilación: el modelo profesor dispone de información adicional sobre seguridad que el alumno no tiene en inferencia, y se le destila para que internalice ese comportamiento defensivo. El conjunto de datos empleado, mpnikhil/synth-sec-agent-distill, contiene 1.128 filas de ejemplos sintéticos orientados a agentes y seguridad.

## Capacidades

- Generación de texto y razonamiento en entornos agénticos, heredados del modelo base Nemotron 3.5 Lightning.
- Resistencia a prompt injection y secuestro de agentes (hijacking), objetivo principal del ajuste.
- Comportamiento orientado a tareas de agente con herramientas, según la naturaleza del dataset de destilación.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el modelo base y el dataset de agentes lo sugieren.
- Razonamiento multi-paso en agentes: no confirmado explícitamente.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en robustez de agentes: sirve como punto de partida para estudiar cómo la destilación con pistas privilegiadas de seguridad afecta la resistencia a prompt injection, comparándolo con su versión blend.
- Evaluación de defensas frente a inyección de prompts: permite medir la tasa de secuestro (hijack) frente a ataques conocidos en pipelines de agentes, aunque con la advertencia de menor éxito de tarea.
- Generación de datos de seguridad: puede emplearse para producir ejemplos de comportamiento defensivo que alimenten posteriores ajustes o destilaciones.
- Baseline en experimentos de alineación: útil como referencia "padre" frente al modelo blend en estudios comparativos de trade-off entre seguridad y utilidad.
- Prototipado de agentes con requisitos de seguridad: en entornos controlados donde prime la resistencia a ataques sobre la tasa de éxito de la tarea.
- Reproducción de experimentos: el autor publica la receta y el comando de entrenamiento en el repositorio de GitHub, lo que facilita replicar el pipeline Halo con el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 31,58 mil millones de parámetros en BF16 se requiere aproximadamente 63 GB de VRAM, lo que excede una GPU de consumo individual.
- GPU recomendadas: el entrenamiento se realizó en una única H200; para inferencia en BF16 se necesitan GPUs de 80 GB (A100, H100, H200) o configuraciones multi-GPU.
- ¿Cabe en GPU de consumo? No en BF16; requeriría cuantización (no documentada) para caber en tarjetas de 24 GB como la RTX 4090.
- Opciones de despliegue: no documentadas en la información disponible; al ser pesos safetensors, cabría esperar compatibilidad con vLLM o TGI, pero no está confirmado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemotron-sec-distill-v7 | 31,58 mil millones | no disponible | Seguridad de agentes (destilación) | OpenMDW 1.1 | Hugging Face |
| nemotron-sec-blend-a06 | no disponible | no disponible | Blend derivado, recomendado por el autor | no disponible | Hugging Face |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30 mil millones (A3B) | no disponible | Modelo base generalista | no disponible | Hugging Face |

El autor recomienda explícitamente el blend frente a este modelo por su mejor equilibrio entre resistencia y éxito de tarea. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte que este modelo resiste secuestros pero pierde más éxito de tarea que su versión blend; no se recomienda para producción.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia OpenMDW 1.1: conviene revisar sus términos para uso comercial antes de desplegar.
- El dataset de entrenamiento es sintético y pequeño (1.128 filas), lo que puede limitar la generalización a ataques no vistos.
- Sin descargas ni likes registrados en Hugging Face, lo que indica falta de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mpnikhil/nemotron-sec-distill-v7
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset: https://huggingface.co/datasets/mpnikhil/synth-sec-agent-distill
- Repositorio de entrenamiento (rama `work`): https://github.com/mpnikhil/halo
- Modelo blend recomendado: https://huggingface.co/mpnikhil/nemotron-sec-blend-a06
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
