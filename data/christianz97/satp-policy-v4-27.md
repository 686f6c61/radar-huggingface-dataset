# ChristianZ97/satp-policy-v4.27

## Resumen

SATP-policy-v4.27 es una política de aprendizaje por refuerzo de 0,2 mil millones de parámetros que no genera texto libre ni demostraciones, sino configuraciones de `aesop`, la táctica de búsqueda automatizada de Lean 4. Dado un estado de objetivo (goal state) en Lean 4, el modelo emite una configuración por problema: presupuesto de búsqueda, opciones del conjunto de reglas y reglas adicionales de tácticas y lemas. Lo desarrolla ChristianZ97 y se publica bajo licencia Apache 2.0 como un paquete de inferencia autocontenido (checkpoint más `infer.py` independiente).

Su relevancia radica en el resultado declarado: 41,4 % de problemas resueltos en el conjunto de test de miniF2F (244 problemas, decodificación greedy, Lean 4 v4.27.0), frente al 34,0 % de una configuración `aesop` ajustada por expertos procedente de DSP+, el 13,1 % de LeanHammer y el 12,7 % de `aesop` sin ajuste. La arquitectura es un encoder ByT5-small con LoRA (r16, α32 sobre q/k/v/o), mean-pooling, un MLP compartido y una cabeza de acción conjunta de 69 salidas, complementada con recuperación densa de premisas.

El modelo forma parte del ecosistema de demostración automática de teoremas en Lean 4 y se apoya en el verificador Kimina-Lean Server. El repositorio ocupa 2,2 GB e incluye el checkpoint (`best_checkpoint.pt`, ~1,12 GB de `model_state_dict`), scripts de reproducción y cachés de embeddings de premisas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5-small (encoder) + LoRA (r16, α32, q/k/v/o) + mean-pool → MLP compartido → cabeza de acción conjunta de 69 salidas (28 táctica × 10 vías + 32 lema × 172 vías + 4 config_level + 5 config_binary) + recuperación densa de premisas |
| Parametros totales | ~0,2B (modelo base ByT5-small más adaptadores LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada: estados de objetivo en Lean 4) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best_checkpoint.pt`, `model_state_dict`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de recuperación de ReProver (`kaiyuy/leandojo-lean4-retriever-byt5-small`) con adaptadores LoRA sobre las proyecciones q/k/v/o. La representación del goal state se obtiene por mean-pooling y pasa por un MLP compartido que alimenta una cabeza de acción conjunta de 69 salidas: 28 cabezas de táctica con 10 vías cada una, 32 cabezas de lema con 172 vías cada una, 4 salidas de configuración de nivel y 5 salidas de configuración binaria. Además, el sistema realiza recuperación densa de premisas sobre un corpus de 180.957 embeddings de premisas (1,07 GB) extraídos de LeanDojo Benchmark-4 v10 con el retriever congelado, por lo que los embeddings son independientes de la versión del verificador.

El entrenamiento se realizó sobre el conjunto `ChristianZ97/NuminaMath-LEAN-satp-v4.27`, con 75.008 problemas y un submuestreo de 5.000 por época, en un entorno Lean 4 v4.27.0 y con verificación mediante Kimina-Lean Server. La model card describe el proceso como aprendizaje por refuerzo sobre la política de configuración de `aesop`, con decodificación greedy en inferencia. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Lectura de estados de objetivo (goal states) de Lean 4 y emisión de configuraciones de `aesop` por problema.
- Selección de presupuesto de búsqueda: `maxRuleApplications`, `maxRuleApplicationDepth` y `maxNormIterations`.
- Adición de reglas de táctica con prioridad aprendida (por ejemplo, `linarith`, `nlinarith`, `positivity`, `omega`, `bound`, `ext`, `field_simp`, `ring`, `norm_num`, `interval_cases`, `split`, `decide`, `push_cast`, `assumption_mod_cast`).
- Adición de reglas de lema recuperadas del corpus de premisas, cada una acoplada a una táctica y una prioridad aprendidas.
- Recuperación densa de premisas sobre 180.957 entradas indexadas.
- Inferencia autocontenida mediante `infer.py` (carga, recuperación, decodificación greedy y verificación con Kimina).
- Reproducción del split de test mediante `reproduce.py`, con verificador Kimina o `lake`.
- No se documentan capacidades de generación de texto libre, visión, audio, tool calling genérico ni razonamiento multi-paso fuera del bucle de prueba de teoremas.

## Casos de uso

- Demostración automática de teoremas en Lean 4: el modelo configura `aesop` por problema para maximizar la tasa de cierre, lo que resulta adecuado porque su salida es directamente una configuración ejecutable en el entorno Lean 4 v4.27.0.
- Integración en pipelines de CI de bibliotecas formales: `infer.py` puede invocarse sobre goals pendientes y verificar con Kimina o `lake`, automatizando la comprobación de lemas auxiliares en cada commit.
- Aceleración de pruebas en Mathlib: al mejorar la configuración de `aesop` sobre la configuración por defecto (12,7 % → 41,4 % en miniF2F), reduce el trabajo manual de ajuste de tácticas en goals rutinarios.
- Investigación en aprendizaje por refuerzo aplicado a demostración: el paquete incluye checkpoint, scripts de reproducción y cachés, lo que permite reproducir el split de test y experimentar con la política.
- Comparación de estrategias de búsqueda: la configuración estática destilada (34,8 %) y las ablaciones sin táctica adicional (38,1 %) o sin lema adicional (33,2 %) sirven como líneas base para evaluar variantes.
- Sustitución de tácticas de martillo (hammer): frente a LeanHammer (13,1 % en este entorno), la política ofrece una alternativa ligera (0,2B) que no requiere selección de premisas en la nube.
- Docencia e investigación en verificación formal: permite estudiar cómo una política pequeña aprende a asignar prioridades a tácticas y lemas sin generar demostraciones completas.

## Benchmarks y rendimiento

Resultados declarados en el split de test de miniF2F (244 problemas, decodificación greedy, Lean 4 v4.27.0, `maxHeartbeats 200000`):

| Configuracion | Resueltos |
|---|---|
| `satp` (`best_checkpoint.pt`) | 41,4 % |
| `satp` con presupuesto de búsqueda por defecto | 41,4 % |
| `satp` sin táctica adicional | 38,1 % |
| `satp` sin lema adicional | 33,2 % |
| Configuración estática destilada (solo táctica) | 34,8 % |
| `aesop` ajustado por expertos, límites DSP+ (1200 s, `maxRecDepth 1024`) | 34,8 % |
| `aesop` ajustado por expertos (DSP+, sin BFS) | 34,0 % |
| LeanHammer `v4.27.0` | 13,1 % |
| `aesop` sin ajuste | 12,7 % |

Notas de la model card: DSP+ reporta 35,2 % en su propia instantánea de Lean 4 v4.17-rc1; LeanHammer `v4.33.0` (otro entorno Lean) alcanza 37,3 % en los mismos enunciados, con 58 de las 91 pruebas cerradas por `grind` y como máximo 14 citando una premisa recuperada. Todas las filas se verificaron con `lake env lean`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el `model_state_dict` ocupa ~1,12 GB, por lo que cabría en GPUs de consumo con margen para el modelo base ByT5-small y las cachés en CPU/RAM.
- GPU recomendadas: no disponibles; por tamaño, una GPU de consumo (por ejemplo, RTX 4090 o inferiores) sería suficiente para el checkpoint, aunque no se documentan requisitos oficiales.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de ~0,2B y el checkpoint de ~1,12 GB, aunque no se confirma en la información disponible.
- Opciones de despliegue: `infer.py` con PyTorch y Transformers; `reproduce.py` con verificador Kimina o `lake`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste dominante es la verificación en Lean 4 y la recuperación sobre 180.957 embeddings, no la inferencia del modelo.
- Almacenamiento: repositorio de 2,2 GB, incluyendo `cache/premise_embeddings.npy` (1,07 GB) y `cache/mathlib4_premises.txt` (38,9 MB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento miniF2F (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SATP-policy-v4.27 | ~0,2B | no disponible | 41,4 % | Apache 2.0 | Hugging Face |
| `aesop` ajustado por expertos (DSP+) | no aplica (configuración) | no aplica | 34,0–34,8 % | según DSP+ | GitHub microsoft/DSP-Plus |
| LeanHammer `v4.27.0` | no disponible | no aplica | 13,1 % | según repositorio | GitHub JOSHCLUNE/LeanHammer |
| `aesop` sin ajuste | no aplica | no aplica | 12,7 % | parte de Lean 4 | Incluido en Lean 4 |

La comparación es directa porque todas las filas se evalúan sobre los mismos 244 problemas y el mismo entorno Lean 4 v4.27.0; las diferencias de protocolo (presupuesto de tiempo, `maxRecDepth`, versión de Lean) se detallan en la model card.

## Limitaciones y advertencias

- El modelo no genera demostraciones: solo produce configuraciones de `aesop`, por lo que su utilidad depende de que `aesop` pueda cerrar el goal con esas reglas.
- Los resultados están ligados a un entorno concreto (Lean 4 v4.27.0, Mathlib en un commit específico, Kimina-Lean Server); cambiar de versión puede alterar los resultados, como ilustra la diferencia entre LeanHammer `v4.27.0` (13,1 %) y `v4.33.0` (37,3 %).
- El conjunto de evaluación es miniF2F (244 problemas); no se documentan resultados en otros benchmarks como ProofNet o Mathlib.
- Riesgo de sobreajuste a la distribución de NuminaMath-LEAN y al corpus de premisas de LeanDojo Benchmark-4 v10.
- No se documentan sesgos lingüísticos ni de otro tipo, ni evaluación multilingüe; los idiomas soportados figuran como no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia de los componentes de terceros (ByT5 base, retriever de ReProver, LeanDojo, Mathlib) antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.
- No se documentan cuantizaciones ni formatos alternativos de pesos, lo que limita el despliegue fuera de PyTorch.
- El uso de `maxHeartbeats 200000` y presupuestos de búsqueda altos puede implicar tiempos de verificación considerables en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChristianZ97/satp-policy-v4.27
- Dataset de evaluación miniF2F: https://huggingface.co/datasets/ChristianZ97/minif2f-satp-v4.27
- Dataset de entrenamiento: https://huggingface.co/datasets/ChristianZ97/NuminaMath-LEAN-satp-v4.27
- Paper de DSP+ (arXiv:2506.11487): https://arxiv.org/abs/2506.11487
- Repositorio DSP+: https://github.com/microsoft/DSP-Plus
- Repositorio LeanHammer: https://github.com/JOSHCLUNE/LeanHammer
- Kimina-Lean Server: https://github.com/project-numina/kimina-lean-server
- Retriever base (ReProver): https://huggingface.co/kaiyuy/leandojo-lean4-retriever-byt5-small
