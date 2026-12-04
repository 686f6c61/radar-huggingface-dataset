# Kai9987kai/SONAPSE-NEXUS

## Resumen

SONAPSE-NEXUS es un modelo de investigación publicado por el usuario Kai9987kai en Hugging Face bajo licencia MIT. No es un modelo de lenguaje en el sentido convencional: se trata de una arquitectura neuronal recurrente adaptativa (`AdaptiveConnectome`) orientada al aprendizaje continuo y a la reconstrucción autónoma de la topología de la red. El sistema consulta 70 contrastes empíricos de dos programas de investigación upstream (`SONAPSE-central` y `SUPERMIX-central`) para seleccionar, validar y confirmar modificaciones arquitectónicas bajo presupuestos estrictos de CPU, RAM y memoria de replay, con reversibilidad transaccional.

El repositorio no contiene pesos de un modelo de lenguaje, sino checkpoints estructurales (`.npz` y `.pt`) de varios brazos experimentales entrenados sobre tareas de dígitos ópticos secuenciales y control sensorimotor 2D con observabilidad parcial. Los resultados se presentan sobre paneles de 24 semillas disjuntas con corrección de Holm-Bonferroni, lo que indica un enfoque metodológico centrado en la validación estadística de la arquitectura más que en capacidades generativas.

La relevancia actual del proyecto es acotada: se enmarca en la línea de neuroarquitecturas adaptativas y aprendizaje continuo, pero no ofrece un pipeline estándar de inferencia de texto, no declara idiomas soportados y su repositorio tiene 0 GB de tamaño con 0 descargas en el momento de la consulta. Para desarrolladores e investigadores, debe evaluarse como un artefacto de investigación reproducible, no como un modelo listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente adaptativa (`AdaptiveConnectome`), con injertos tipo `Tether` y verificación no lineal auxiliar (MLP 16→48→48→4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; opera sobre tensores de entrada, p. ej. 64 dimensiones en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.npz` (`connectome_best.npz`, `connectome_healthy_core.npz`), `.pt` (`model_state_dict.pt`, `model_bundle.pt`), `metadata.json` |

## Arquitectura y entrenamiento

La arquitectura se describe como una neuroarquitectura recurrente guiada por evidencia y transaccionalmente reversible. El componente central, `AdaptiveConnectome`, consulta 70 contrastes empíricos verbatim de los programas `SONAPSE-central` y `SUPERMIX-central` en modo solo lectura (`mode=ro`) para decidir qué modificaciones estructurales aplicar. Las modificaciones se validan y confirman bajo presupuestos de CPU de Surface Pro, RAM y memoria de replay, lo que sugiere un diseño orientado a entornos con recursos limitados. Se incluyen mecanismos de injerto (`Tether graft`) con inhibición del núcleo (`core_readout_gate = 0.0`) cuando hay desacuerdo entre rutas, y un verificador auxiliar MLP compacto (`16→48→48→4`) para la tarea sensorimotora.

El entrenamiento se organiza en brazos experimentales (`Arm I`, `Arm A`, `Arm G_hyb`, `Arm H`, `Arm F_hyb`, `Arm B_hyb`, `Arm C_hyb`) evaluados sobre tres tareas secuenciales de dígitos ópticos con lesión aguda de modo común, y sobre control 2D de desvío de obstáculos con observabilidad parcial (`D_in=16` rayos ruidosos de lidar/baliza, 4 acciones, techo lineal del 60,8%). Los resultados se reportan sobre 24 semillas disjuntas (1001–1024 y 2001–2024) con corrección de Holm-Bonferroni. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset, dado que no se trata de un modelo de lenguaje. Se menciona un barrido de fidelidad del verificador auxiliar (`90% → 35%`) que cuantifica el umbral de precisión (`≥ 68,2%`) por debajo del cual la inhibición empieza a producir falsos positivos.

## Capacidades

- Aprendizaje continuo sobre secuencias de tareas con retención medida (`+4,21 pp` de retención y `+7,85 pp` en Task-2 tras daño frente a replay de reservorio).
- Reconstrucción y adaptación arquitectónica guiada por evidencia empírica con reversibilidad transaccional.
- Injerto y fallback verificado (`verified_tether_fallback_graft`) ante fallos de modo común, con recuperación reportada del `91,7%–94,8%`.
- Control sensorimotor con observabilidad parcial (4 acciones, entrada de 16 dimensiones con ruido `σ = 0,14`).
- Verificación auxiliar no lineal para decidir inhibición del núcleo, con `0,0%` de falsos positivos cuando la precisión del verificador es `≥ 68,2%`.
- No se declaran capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en aprendizaje continuo: reproducir los brazos experimentales (`Arm I`, `Arm H`, `Arm F_hyb`) sobre las 24 semillas publicadas para validar la significancia estadística reportada con corrección de Holm-Bonferroni.
- Estudio de arquitecturas adaptativas con presupuesto de recursos: el diseño apunta explícitamente a CPU de Surface Pro y RAM limitada, por lo que sirve como banco de pruebas para despliegues en hardware de gama baja.
- Control robótico con observabilidad parcial: la tarea de desvío de obstáculos 2D con lidar ruidoso y 4 acciones es un entorno de referencia para evaluar políticas adaptativas frente a líneas base fijas y UCB en línea.
- Tolerancia a fallos en modo común: el checkpoint `tether_inhibited_common_mode_s1001` documenta la recuperación de `0,9020 → 0,1002` mediante injerto con inhibición del núcleo, útil como caso de estudio de recuperación ante degradación súbita.
- Calibración de verificadores auxiliares: el barrido de fidelidad `90% → 35%` permite estudiar el umbral de precisión mínima (`68,2%`) antes de que aparezcan falsos positivos en la política de inhibición.
- Reproducibilidad y auditoría de artefactos: el `release_manifest.json` con digests SHA-256 de cada checkpoint y benchmark facilita pipelines de verificación de integridad en investigación reproducible.

## Benchmarks y rendimiento

Los datos disponibles son resultados internos del proyecto sobre paneles de 24 semillas, no benchmarks estándar de la industria (MMLU, HumanEval, GSM8K no aplican a este tipo de modelo).

| Brazo / checkpoint | Métrica | Resultado (media ± SD, n=24) | Comparación |
|---|---|---|---|
| `Arm I` (dígitos ópticos) | Precisión compuesta | 0,40185 ± 0,07918 | Supera a las 7 líneas base tras Holm (p ≤ 0,0194) |
| `Arm I` vs `Arm A` fija | Diferencia | +0,17231 | Holm p = 0,00014 (24/24) |
| `Arm I` vs `Arm G_hyb` UCB en línea | Diferencia | +0,28833 | Holm p = 0,00014 (24/24) |
| `Arm I` vs `Arm C_hyb` reglas manuales | Diferencia | +0,08910 | Holm p = 0,00110 (19/24) |
| `Arm I` vs `Arm H` replay de reservorio | Diferencia | +0,06093 | Holm p = 0,01008 |
| `tether_inhibited_common_mode_s1001` | Recuperación | 0,91435 ± 0,01419 (R = 1,0158) | 24/24 victorias frente a injerto aditivo 0,5 y reentrenamiento desde cero de 16 pasos |
| `Arm I` (sensorimotor 2D) | Precisión de acción | 0,34414 ± 0,05277 | +11,02 pp vs `Arm A` fija (Holm p = 0,00012); +7,65 pp vs `Arm G_hyb` (Holm p = 0,00020) |
| `Arm I` vs `Arm F_hyb` (sensorimotor) | Diferencia | −0,64 pp | p = 0,583 (empate) |
| `Arm I` vs `Arm H` (sensorimotor) | Diferencia | −2,31 pp | Holm p = 0,0622 (14/24 empates exactos) |
| `nonlinear_verifier_sensorimotor_s2001` | Precisión / R | 0,63912 (R = 0,94801) | 37,38% de éxito en bucle cerrado tras lesión; 0,0% de falsos positivos |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El proyecto no declara tamaño de parámetros ni huella de memoria del modelo.
- GPU recomendadas: no disponible. El diseño menciona explícitamente presupuestos de CPU de Surface Pro, lo que sugiere ejecución en CPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la única vía documentada es la carga vía `sonapse_nexus.core.connectome.AdaptiveConnectome.load_checkpoint(...)` con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El modelo no pertenece a la categoría de modelos de lenguaje y no se han identificado en la información proporcionada alternativas comparables de la misma familia (neuroarquitecturas adaptativas con verificación empírica) con parámetros, contexto o licencia equiparables.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no declara idiomas. No debe evaluarse con benchmarks tipo MMLU o HumanEval.
- El repositorio tiene 0 GB de tamaño declarado y 0 descargas, lo que sugiere que los pesos pueden no estar efectivamente alojados o que el artefacto está incompleto en el momento de la consulta.
- El autor reporta límites honestos: `Arm I` empata con `Arm F_hyb` en la tarea sensorimotora (p = 0,583) y queda por detrás de `Arm H` (−2,31 pp, Holm p = 0,0622), por lo que la superioridad no es universal.
- El verificador auxiliar falla cuando su precisión cae por debajo del 59,8% (16,7% de falsos positivos) y es inviable al 52,1% (66,7% de falsos positivos); el gating ponderado por confianza reduce falsos positivos al 4,2% pero sacrifica sensibilidad de verdaderos positivos (62,5%–66,7%).
- Los resultados se limitan a dominios muy acotados (dígitos ópticos y control 2D) y a paneles de 24 semillas; la generalización a otras tareas no está demostrada.
- Licencia MIT permite uso comercial, pero la ausencia de documentación sobre sesgos, datos de entrenamiento y evaluación externa limita su uso en producción.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el mecanismo de selección de modificaciones arquitectónicas podría confirmar cambios espurios si la evidencia empírica consultada está mal calibrada.
- Fecha de creación declarada en 2026-12-03, posterior a la fecha habitual de consulta; conviene verificar la integridad y vigencia del repositorio antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-NEXUS
- Dashboard y código: https://github.com/kai9987kai/SONAPSE-NEXUS-Dashboard
- Artefactos de benchmark citados en la model card: `benchmarks/hybrid_24seed_ablation_results.json`, `benchmarks/sensorimotor_24seed_cross_substrate_results.json`, `benchmarks/auxiliary_fidelity_sweep_24seed_results.json`
- Manifiesto de release con digests SHA-256: `release_manifest.json` (referenciado en la model card; no se proporciona URL directa)
