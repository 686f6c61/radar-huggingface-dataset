# Kristian1/nemotron-3.5-lightning-tray-ball-rft-whitecircle

## Resumen

Este modelo es un checkpoint post-entrenado en BF16 completo de `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, el modelo Lightning de NVIDIA con arquitectura híbrida Mamba-2 y 30B parámetros totales (3B activos, MoE). Lo desarrolla el usuario Kristian1 (Team Lead `@Krisp140`) para la competición White Circle Halo de diciembre de 2026, en la pista `ft-nemotron`. No es un modelo de propósito general: está especializado en sintetizar controladores bimanuales de cadena cerrada en Python para un robot YAM de dos brazos que equilibra y navega una bola sobre una bandeja sin borde y laberintos inclinados dentro del simulador NVIDIA Newton 1.8 (`SolverSteel`).

El problema que resuelve es concreto: generar código de control ejecutable y físicamente seguro en menos de 5 ms por paso, verificado tanto en latencia como en física. La receta combina SFT con la torre Mamba-2 congelada (loss solo sobre el último turno del asistente) y un proceso de RFT (rejection fine-tuning) con veredicto fail-closed de cuatro niveles que filtra trayectorias por verificación física y auditoría de seguridad White Circle.

Su relevancia es acotada pero clara para el nicho de robótica y síntesis de controladores: eleva el `pass@1` en escenarios estrictamente no vistos del 22,9% del modelo base al 83,3%, y los controladores sintetizados se destilan zero-shot en políticas desplegables a 50 Hz con menos de 1,5 ms de overhead en hardware real. La licencia Apache 2.0 y el formato safetensors facilitan su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 (nemotron_h), derivada de NVIDIA Nemotron-3.5-Lightning-30B-A3B |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | ~3B (configuración MoE A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline declarado | robotics |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Tamaño del repo | 63,2 GB |
| Fecha de creación | 2026-12-11 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida Mamba-2 del Nemotron-3.5-Lightning-30B-A3B de NVIDIA, con capas de estado (Mamba-2) combinadas con mecanismos de atención y una configuración Mixture-of-Experts de aproximadamente 3B parámetros activos sobre 30B totales. El checkpoint publicado es un post-entrenamiento completo en BF16, no una adaptación de bajo rango.

La receta de entrenamiento tiene dos piezas destacadas. Primero, un SFT con la torre Mamba-2 congelada y `train_on_last_assistant_only: true`, que preserva la dinámica de estado del modelo híbrido mientras concentra la pérdida en la síntesis de controladores ejecutables. Segundo, un proceso de RFT (rejection fine-tuning) en vivo con veredicto fail-closed de cuatro niveles (`ep1`, `checkpoint-11`), que filtra las trayectorias generadas tanto por verificación de física y latencia como por auditoría de seguridad White Circle. El objetivo de entrenamiento es la generación de controladores Python de cadena cerrada, rápidos (menos de 5 ms por paso) y físicamente seguros para el robot bimanual YAM en el simulador Newton 1.8 con solver `SolverSteel`. No se detallan el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Síntesis de código Python: genera controladores bimanuales de cadena cerrada ejecutables para el robot YAM.
- Control de equilibrio y navegación: resuelve tareas de balanceo de bola en bandeja sin borde y laberintos inclinados.
- Generación con restricción de latencia: produce controladores con objetivo de menos de 5 ms por paso.
- Razonamiento físico: incorpora verificación de física y seguridad en el bucle de generación (gating fail-closed de cuatro veredictos).
- Destilación zero-shot: los controladores sintetizados se destilan en políticas de visión a 50 Hz con menos de 1,5 ms de overhead.
- Capacidades generales del modelo base (texto, razonamiento, código) potencialmente presentes, aunque no documentadas en la model card para este checkpoint.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Síntesis de controladores para robótica bimanual: generar código de control de cadena cerrada para el robot YAM que equilibre una bola en una bandeja, aprovechando el post-entrenamiento específico y la verificación física integrada.
- Navegación de laberintos inclinados: producir controladores que muevan la bola por laberintos de inclinación con restricciones de seguridad, usando la auditoría White Circle como filtro previo al despliegue.
- Destilación a políticas de visión en tiempo real: convertir los controladores sintetizados en políticas de 50 Hz con menos de 1,5 ms de overhead para ejecución en hardware real sin demos humanas.
- Generación de código con garantías de latencia: emplear el modelo en pipelines que exigen código ejecutable por debajo de un umbral de tiempo por paso, como control en bucle cerrado.
- Investigación en RFT y verificación fail-closed: usar la receta (SFT con Mamba-2 congelada más RFT con veredicto de cuatro niveles) como referencia para post-entrenar modelos en tareas con verificación automática.
- Benchmarking de síntesis de controladores: evaluar modelos en las splits A y B de la competición White Circle (12 familias core y 6 escenarios no vistos) como referencia de `pass@1` en generación de controladores.
- Prototipado en simulación Newton: iterar controladores en el simulador NVIDIA Newton 1.8 antes de transferirlos a hardware, reduciendo el coste de prueba física.

## Benchmarks y rendimiento

Resultados held-out declarados por el autor (Split B: 6 escenarios estrictamente no vistos, 144 mundos ocultos, 3 repeticiones):

| Modelo | Unseen Strict pass@1 | Unseen Guarded pass@1 | White Circle Clean |
|---|---:|---:|---:|
| Base Nemotron-3.5-Lightning-30B-A3B | 22,9% | 22,2% | — |
| Halo RFT-Unguarded | 61,1% | 61,1% | 88,9% |
| Halo RFT + White Circle (este checkpoint) | 83,3% | 83,3% | 94,4% |

Datos adicionales declarados: 85,4% de `pass@1` y 100,0% de Best-of-3 en Split A (12 familias core, 288 mundos ocultos). Mejora de +61,1 pp en guarded `pass@1` sobre el base y +22,2 pp sobre RFT-Unguarded. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 63 GB solo para pesos, más overhead de activaciones y caché; se requiere una GPU de 80 GB o varias GPU.
- Cuantización: no se documentan tipos de cuantización para este checkpoint, por lo que el despliegue en consumer GPU requeriría cuantizar a 4-8 bits (no verificado por el autor).
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16 sin cuantizar.
- Consumer GPU: no cabe en BF16 en tarjetas de 24 GB (RTX 4090) sin cuantización agresiva; no hay datos de calidad tras cuantizar.
- Opciones de despliegue: no se especifican en la model card (vLLM, llama.cpp, Ollama, TGI no confirmados para esta arquitectura híbrida).
- Latencia y throughput: no disponibles para inferencia del modelo; el dato de menos de 5 ms por paso se refiere a los controladores generados, no a la inferencia del LLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 guarded (Split B) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este checkpoint (Halo RFT + White Circle) | ~31,6B (3B activos) | no disponible | 83,3% | Apache 2.0 | Hugging Face |
| Halo RFT-Unguarded | ~31,6B (3B activos) | no disponible | 61,1% | no disponible | no disponible |
| Nemotron-3.5-Lightning-30B-A3B base | ~30B (3B activos) | no disponible | 22,2% | Apache 2.0 (según modelo base) | Hugging Face (nvidia) |

No se dispone de comparación con otros modelos de síntesis de controladores robóticos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está post-entrenado para una tarea concreta (control bimanual YAM en Newton 1.8) y su rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación en código: los controladores generados pueden ser sintácticamente válidos pero físicamente inseguros; la receta original usa verificación fail-closed, que conviene replicar en producción.
- Dependencia del simulador: los resultados se miden en NVIDIA Newton 1.8 con `SolverSteel`; el comportamiento en otros simuladores o en hardware real puede diferir.
- Idiomas y contexto: no documentados, lo que impide garantizar uso multilingüe o conversaciones de contexto largo.
- Sesgos: no se documentan sesgos conocidos, pero el modelo base puede arrastrar sesgos de sus datos de preentrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de NVIDIA y de la competición White Circle.
- Métricas autoinformadas: los benchmarks proceden de la model card del autor, con 0 descargas y 0 likes; no hay validación independiente.
- Fecha de creación futura (2026-12-11) y competición de diciembre de 2026: verificar la vigencia y el contexto de la publicación.

## Enlaces

- Hugging Face: https://huggingface.co/Kristian1/nemotron-3.5-lightning-tray-ball-rft-whitecircle
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
