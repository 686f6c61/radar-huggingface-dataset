# hoilai-ltd/Adhara2-WSV-Horizon-27B-Preview

## Resumen

Adhara2-WSV-Horizon-27B-Preview es un paquete de investigación publicado por hoilai-ltd que agrupa componentes modulares para percepción de estado del mundo, predicción de dinámicas y decisión en entornos robóticos. No es un modelo de lenguaje generativo ni un world model de propósito general validado: se trata de un conjunto de cabezales de clasificación visual congelados, módulos de dinámica de grafos de escena condicionados por acciones y una política de clonación de comportamiento para el benchmark LIBERO-Spatial.

El sufijo "27B" del nombre no indica parámetros propios del repositorio, sino que hace referencia al backbone congelado externo `Qwen/Qwen3.8-27B` cuyas características de la capa 8 (vectores de 5.120 dimensiones) consumen los cabezales visuales. Ese backbone no está incluido en el repositorio, cuyo tamaño total es de 0,2 GB y contiene siete checkpoints que suman 144,05 MiB.

Su relevancia radica en que expone contratos de interfaz documentados, manifiestos con digests SHA-256 y resultados de evaluación históricos con resultados negativos explícitos, lo que lo convierte en un artefacto útil para investigadores que quieran reproducir o auditar componentes de percepción y predicción robótica, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete modular de cabezales de clasificación visual congelados, módulos de dinámica de grafos de escena y política de clonación de comportamiento visual; no es un transformer único |
| Parametros totales | No disponible (el "27B" del nombre se refiere al backbone externo `Qwen/Qwen3.8-27B`, no incluido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch `.pt` sin cuantización publicada) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), con manifiesto `weights/manifest.json` y `weights/SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El paquete `adhara_horizon` se organiza en tres bloques funcionales. El primero son cinco cabezales visuales congelados de la versión v1.1 (`attrs.pt`, `change.pt`, `rel_pos.pt`, `relation.pt`, `type.pt`) que clasifican tipo de objeto, cambio, relación, posición relativa y atributos de contacto/soporte a partir de características de recorte precomputadas del backbone `Qwen/Qwen3.8-27B` en su capa 8, con vectores de 5.120 dimensiones en las variantes `last` y `mean_all`, junto con geometría de cajas documentada. A ellos se añaden dos cabezales experimentales de recorte estático (`knownness_research.pt` para M9 y `type_gate_research.pt` para M10).

El segundo bloque lo componen módulos de predicción de estado y de resultado de acciones: `UnifiedDynamics` para dinámicas de grafos de tablero condicionadas por acciones a 20 Hz, `VelocityCorrection` para corrección causal de velocidad, predicción de resultado de colocación de cuencos y una utilidad de ranking de candidatos con margen (`min_gap_mm`). Estos módulos consumen tensores de estado explícitos del simulador o robot y no infieren estado físico a partir de imágenes, por lo que no requieren pesos de backbone visual. El tercer bloque es una política de clonación de comportamiento visual dual-RGB independiente para LIBERO-Spatial, con su propio contrato de observación e instrucción.

No se dispone de información sobre el número de tokens de entrenamiento, la composición de los datasets ni el uso de RLHF o DPO. La documentación indica que las puntuaciones de M9 y M10 son experimentales, solo CPU y no calibradas como señales de seguridad.

## Capacidades

- Clasificación y discriminación visual sobre características precomputadas: tipo de objeto, cambio, relación, posición relativa y atributos de contacto/soporte.
- Sondas de "knownness" experimentales (M9 y M10) para distinguir activos conocidos de desconocidos en recortes estáticos.
- Predicción de dinámicas de grafos de escena de tablero condicionadas por acciones a 20 Hz mediante `UnifiedDynamics`.
- Corrección causal de velocidad mediante `VelocityCorrection`.
- Predicción de resultado de acciones de colocación de cuencos.
- Ranking de candidatos con conciencia de margen, que devuelve `insufficient_evidence` ante empates dentro de `min_gap_mm`.
- Política de clonación de comportamiento visual dual-RGB para el benchmark de simulación LIBERO-Spatial.
- Inferencia offline con paquete núcleo solo NumPy y dependencia opcional de PyTorch (`torch>=2.6`) para los módulos respaldados por checkpoints.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión de extremo a extremo ni capacidades multilingües.

## Casos de uso

- Auditoría de componentes de percepción robótica: un investigador puede cargar los cinco cabezales v1.1 y verificar sus contratos de entrada y salida frente a características de capa 8 precomputadas del backbone externo, usando el manifiesto SHA-256 para comprobar integridad.
- Reproducción de experimentos de dinámicas de tablero: los módulos `UnifiedDynamics` y `VelocityCorrection` permiten replicar rollouts de 20 pasos sobre tensores de estado del simulador y comparar el error mediano del objeto activo frente a líneas base de persistencia y velocidad constante.
- Evaluación de predicción de resultado de acciones: la predicción de colocación de cuencos sirve para medir el error terminal en estados retenidos y compararlo con una línea base de acciones barajadas.
- Integración como componente de ranking en pipelines de decisión: la utilidad de ranking con margen puede insertarse en un bucle de planificación para descartar candidatos ambiguos devolviendo `insufficient_evidence` cuando la diferencia entre predicciones es inferior a `min_gap_mm`.
- Benchmark de clonación de comportamiento en simulación: la política visual dual-RGB de LIBERO-Spatial permite evaluar métodos de imitación en un entorno estandarizado con su propio contrato de observación e instrucción.
- Estudio de transferencia de dominio en sondas de knownness: los cabezales M9 y M10 permiten analizar la brecha entre particiones procedurales del mismo generador y activos escaneados, un caso documentado con resultados negativos de transferencia.
- Verificación de contratos y pruebas de humo: `examples/classification_demo.py` ejecuta una comprobación sintética de clasificación y discriminación sobre los siete checkpoints incluidos, útil en integración continua.

## Benchmarks y rendimiento

Los resultados provienen de experimentos de investigación congelados y no de una ejecución de extremo a extremo del paquete reensamblado. Cada estudio usa tareas, privilegios de observación y definiciones de éxito distintas, por lo que no son combinables en una única puntuación.

| Estudio | Metrica | Resultado |
|---|---|---|
| Servicio de percepción sintético (R0.1, 1.000 pares) | Event micro-F1 | 0,5325 |
| Servicio de percepción sintético (R0.1, 1.000 pares) | Strict pair exact match | 0,053 |
| Servicio de percepción sintético (R0.1, 1.000 pares) | Minimum selective pair risk | 0,874 (no alcanzó los objetivos de riesgo/cobertura) |
| Sondas M10, particiones procedurales del mismo generador | Conocidos / falsos aceptados en desconocidos | 6/9 → 9/9 conocidos; 9/9 → 0/9 falsos aceptados |
| Sondas M10, transferencia a activos escaneados | Conocidos / falsos aceptados en desconocidos | 6/11 → 1/11 conocidos; 11/13 → 13/13 falsos aceptados |
| Sondas M9 | Umbral cualificado | Ninguno encontrado |
| Rollout de tablero unificado, 20 pasos (3 semillas, 315 ventanas activas) | Error mediano del objeto activo | 59,69 mm |
| Rollout de tablero unificado (líneas base) | Persistencia / velocidad constante / acciones barajadas | 103,9 mm / 125,9 mm / 63,54 mm |
| Rollout de tablero unificado, RoboCasa365 | Trayectorias de dominio objetivo compatibles | 0 |
| LIBERO, resultado de acción de cuenco negro (16 estados retenidos) | Error terminal MLP vs. acciones barajadas | 8,05 mm vs. 24,12 mm (−16,07 mm emparejado) |
| LIBERO, resultado de acción de cuenco negro | Modelos aprendidos y línea base `grasp_aware` | 16/16 de éxito |

## Requisitos de hardware

- VRAM estimada para inferencia: los siete checkpoints incluidos ocupan 144,05 MiB en disco; el paquete núcleo funciona solo con NumPy y los cabezales pueden ejecutarse en CPU.
- GPU recomendadas: no se especifican. Las puntuaciones de M9 y M10 se describen como solo CPU.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño de los checkpoints; no se documentan requisitos concretos de modelo de GPU.
- Opciones de despliegue: instalación local vía `pip install -e .` (núcleo NumPy) o `pip install -e ".[torch]"` con `torch>=2.6`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.
- Requisito adicional: el backbone `Qwen/Qwen3.8-27B` debe obtenerse por separado si se quieren ejecutar los cabezales visuales sobre imágenes reales, junto con detector de objetos y recortador de imagen no incluidos.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (paquetes de componentes de world model para robótica con cabezales de percepción y módulos de dinámica de grafos de escena) en la información disponible.

## Limitaciones y advertencias

- Es una vista previa de investigación pública, no un world model de propósito general validado ni un controlador listo para robot.
- El backbone `Qwen/Qwen3.8-27B` no está incluido; sin él, los cabezales visuales solo pueden alimentarse con características precomputadas.
- Doce checkpoints de predicción, dinámicas y política visual registrados como `archive_only_checkpoints` en `weights/manifest.json` no están empaquetados.
- Tampoco se incluyen detector de objetos, recortador de imagen, datasets ni activos de simulador.
- Los cabezales visuales no ejecutan un pipeline de imagen ni de detector de extremo a extremo.
- Las puntuaciones M9 y M10 son experimentales, solo CPU y no calibradas como señales de seguridad.
- M10 no transfirió a activos escaneados: los conocidos cayeron de 6/11 a 1/11 y los falsos aceptados en desconocidos subieron de 11/13 a 13/13. M9 no encontró ningún umbral cualificado.
- El servicio de percepción sintético no alcanzó los objetivos de riesgo y cobertura (riesgo selectivo mínimo de 0,874).
- RoboCasa365 no produjo ninguna trayectoria de dominio objetivo compatible en el rollout de tablero unificado.
- La utilidad de ranking no proporciona autorización de seguridad ni de ejecución.
- Los resultados de benchmark provienen de experimentos congelados distintos y no son combinables en un leaderboard único.
- Licencia MIT: permisiva para uso comercial, pero sin garantías; el estado de vista previa y los resultados negativos documentados desaconsejan su uso en producción.
- No se dispone de información sobre sesgos, alucinación o cobertura idiomática, al no ser un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/hoilai-ltd/Adhara2-WSV-Horizon-27B-Preview
- Model card extendida: `MODEL_CARD.md` en el repositorio
- Documentación de clasificación y discriminación: `docs/CLASSIFICATION_AND_DISCRIMINATION.md`
- Documentación de predicción y decisión: `docs/PREDICTION_AND_DECISION.md`
- Evaluación y limitaciones: `docs/EVALUATION_AND_LIMITATIONS.md`
- Reproducibilidad: `docs/REPRODUCIBILITY.md`
- Inventario de checkpoints: `weights/README.md` y `weights/manifest.json`
- Backbone externo requerido: https://huggingface.co/Qwen/Qwen3.8-27B
