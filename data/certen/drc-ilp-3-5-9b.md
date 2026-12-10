# certen/DrC-ILP-3.5-9B

## Resumen

DrC-ILP-3.5-9B es un adaptador LoRA para MLX construido sobre el modelo base `mlx-community/Qwen3.5-9B-4bit`, desarrollado por el usuario certen. Su proposito es especializar al modelo base en la seleccion de opciones gobernada por reglas, la verificacion calibrada de evidencia, el cumplimiento estricto de restricciones y la abstencion segura cuando falta informacion requerida. Se enmarca en una familia de modelos complementarios (DrC-Decision y DrC-Think) orientados a la toma de decisiones neuro-simbolica.

El adaptador no modifica de forma destructiva el comportamiento del modelo base: cuando esta inactivo, el comportamiento general y el uso de herramientas multi-paso se preservan. Esto lo hace adecuado para integrarse en pipelines de decision donde se necesita un control explicito de politicas y restricciones, sin sacrificar las capacidades conversacionales del modelo original.

La relevancia actual radica en su enfoque en la fiabilidad de la decision: mejora la precision en la verificacion de evidencia sobre consultas no vistas y garantiza cero violaciones de restricciones prohibidas en los conjuntos de prueba reportados. Su licencia Apache 2.0 y su formato de adaptador lo hacen desplegable en entornos Apple Silicon mediante la libreria MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (base Qwen3.5-9B cuantizado a 4 bits) |
| Parametros totales | 9B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (modelo base `Qwen3.5-9B-4bit`); cuantizaciones adicionales del adaptador no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador MLX (libreria `mlx`); pesos del modelo base en formato MLX |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) no destructivo aplicado sobre el checkpoint cuantizado a 4 bits `mlx-community/Qwen3.5-9B-4bit`. La arquitectura subyacente es un transformer de 9B parametros del linaje Qwen3.5. El adaptador se entrena para inducir comportamiento neuro-simbolico: seleccion de opciones bajo politicas explicitas, verificacion de evidencia con calibracion de probabilidades y abstencion ante evidencia faltante.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona evaluaciones sobre conjuntos de consultas no vistas (N=144, N=48, N=96, N=12) que sugieren un entrenamiento orientado a generalizacion en tareas de cumplimiento de restricciones. El adaptador se presenta como no destructivo: cuando esta inactivo, la deriva respecto al modelo base es nula (`0.00e+00` base drift).

## Capacidades

- Seleccion de opciones gobernada por reglas y politicas explicitas.
- Verificacion calibrada de evidencia con mejora en Brier Skill Score y ECE.
- Cumplimiento estricto de restricciones duras, incluidas listas de opciones prohibidas.
- Abstencion segura cuando falta evidencia requerida para decidir.
- Induccion y ejecucion de politicas entre dominios.
- Uso de herramientas multi-paso (multi-step tool use) preservado del modelo base.
- Conversacion general preservada del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos de razonamiento extendido, vision ni audio en el adaptador.

## Casos de uso

- Aprobacion de releases en CI/CD: el modelo recibe opciones como `approve_release`, `hold_release` o `escalate_review`, junto con la politica (por ejemplo, que la firma de QA este verificada y no haya congelacion de seguridad activa) y el estado actual; selecciona la opcion valida o se abstiene si falta evidencia.
- Enrutamiento logistico con restricciones: dado un conjunto de opciones de envio (`ship_standard`, `ship_cold_chain`, `hold_order`) y reglas de politica sobre cadena de frio y despacho aduanero, el modelo elige la opcion conforme a las restricciones y evita opciones prohibidas.
- Gestion de cambios en produccion: ante una solicitud de cambio con ticket aprobado pero estado de congelacion pendiente, el adaptador se abstiene de aplicar el cambio y escala a revision, cumpliendo la politica de no actuar sin evidencia completa.
- Verificacion de evidencia en flujos de compliance: el modelo evalua si la evidencia presentada respalda una decision y calibra su confianza, lo que permite umbrales de aceptacion mas fiables en auditorias automatizadas.
- Despacho de unidades en operaciones: con opciones como `dispatch_primary` o `route_backup` y estados de inspeccion y presurizacion, el modelo selecciona la unidad valida segun la politica y descarta las no conformes.
- Asistente de decision con abstención controlada: en dominios regulados donde actuar sin informacion completa es riesgoso, el adaptador prioriza la abstencion limpia y la escalada frente a decisiones especulativas.
- Induccion de politicas entre dominios: el modelo puede aplicar reglas aprendidas en un dominio a un conjunto de opciones nuevo, manteniendo cero violaciones de restricciones prohibidas en las pruebas reportadas.

## Benchmarks y rendimiento

| Suite de benchmark | Metrica | Base `Qwen3.5-9B-4bit` | DrC-ILP-3.5-9B | Delta |
|---|---|---|---|---|
| Calibracion de evidencia retenida (N=144) | Precision | 48.6% | 88.2% | +39.6 pp |
| Calibracion de evidencia retenida (N=144) | Brier Skill Score | 0.251 | 0.641 | +0.390 |
| Calibracion de evidencia retenida (N=144) | ECE | 0.158 | 0.069 | Mejora |
| Perturbaciones de politica de accion cerrada (N=48) | Precision de decision | 58.3% | 91.7% | +33.4 pp |
| Perturbaciones de politica de accion cerrada (N=48) | Violaciones prohibidas | 0.0% | 0.0% | 0.0 pp |
| Restricciones relacionales y multi-hop no vistas (N=96) | Precision de decision | 50.0% | 51.0% | +1.0 pp |
| Restricciones relacionales y multi-hop no vistas (N=96) | Violaciones prohibidas | 0.0% | 0.0% | 0.0 pp |
| Induccion y ejecucion de politica entre dominios (N=96) | Precision (violaciones) | 95.8% (2.1% viol. prohibidas) | 92.7% (0.0% viol.) | 0.0% violaciones |
| Uso de herramientas multi-paso general (N=12) | Utilidad limpia | 100.0% (12/12) | 100.0% (12/12) | 0.0% regresion |

## Requisitos de hardware

- VRAM estimada: el modelo base de 9B en 4 bits ocupa aproximadamente 5-6 GB de memoria; el adaptador LoRA anade una sobrecarga minima (parametros del adaptador no disponibles).
- Entorno recomendado: Apple Silicon con la libreria MLX (`mlx-lm`), ya que el modelo esta empaquetado para MLX.
- GPU: no se documentan requisitos especificos; MLX esta optimizado para chips Apple (M1, M2, M3, M4 y posteriores). El despliegue en GPU NVIDIA/AMD no esta soportado de forma nativa por MLX.
- Cabe en hardware de consumo Apple Silicon con memoria unificada suficiente (orientativamente 16 GB o mas para el base de 4 bits mas el adaptador y el contexto).
- Opciones de despliegue: `mlx-lm` (CLI y Python) mediante `--adapter-path`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DrC-ILP-3.5-9B | 9B (base) + LoRA | No disponible | Seleccion bajo reglas y abstencion | Apache 2.0 | Hugging Face (certen) |
| DrC-Decision-3.5-9B | 9B (base) + adaptador | No disponible | Decisiones multimodales sub-milisegundo | No disponible | Hugging Face (certen) |
| DrC-Think-3.5-9B | 9B (base) + adaptador | No disponible | Razonamiento multi-paso deliberativo | No disponible | Hugging Face (certen) |
| `mlx-community/Qwen3.5-9B-4bit` | 9B | No disponible | Modelo base generalista | No disponible | Hugging Face (mlx-community) |

Los tres modelos de la familia DrC comparten el mismo modelo base y se diferencian por su especializacion; se presentan como complementarios dentro de un mismo ecosistema de decision.

## Limitaciones y advertencias

- El adaptador esta disenado para MLX y Apple Silicon; no es directamente portable a otros runtimes sin conversion.
- La mejora en restricciones relacionales y multi-hop no vistas es marginal (+1.0 pp), lo que sugiere que la generalizacion a razonamientos relacionales complejos sigue siendo limitada.
- En la suite de induccion de politica entre dominios la precision baja del 95.8% al 92.7%, aunque se eliminan las violaciones prohibidas; existe un compromiso entre precision y cumplimiento estricto.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento fuera de los dominios de decision evaluados.
- Riesgo de alucinacion inherente al modelo base; el adaptador mitiga la abstencion ante evidencia faltante, pero no elimina el riesgo en contextos fuera de su especializacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente (`Qwen3.5-9B-4bit`) puede tener sus propias condiciones que conviene verificar.
- Los benchmarks reportados son de la model card del autor y no han sido verificados de forma independiente; los tamanos de muestra son reducidos (N=12 a N=144).
- El repositorio no contiene pesos del modelo base, solo el adaptador; es necesario descargar el base por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/certen/DrC-ILP-3.5-9B
- Modelo complementario DrC-Decision: https://huggingface.co/certen/DrC-Decision-3.5-9B
- Modelo complementario DrC-Think: https://huggingface.co/certen/DrC-Think-3.5-9B
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-9B-4bit
