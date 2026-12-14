# Kai9987kai/Supermix-Tether

## Resumen

Supermi-Tether es un artefacto de investigación publicado en Hugging Face por el usuario Kai9987kai bajo el identificador `Kai9987kai/Supermix-Tether`. No se trata de un modelo de lenguaje generativo, sino de un receptor compacto de clasificación de dígitos (2.762 parámetros en su versión v1 y 2.786 en v2) entrenado sobre clasificadores de dígitos congelados que actúan como "especialistas". El objetivo del proyecto es estudiar mecanismos de robustez frente a la corrupción de especialistas y la atribución causal de conocimiento latente, no la generación de texto.

El modelo se distribuye exclusivamente en formato ONNX y su repositorio ocupa 0,0 GB, lo que confirma que se trata de un experimento de laboratorio de escala mínima. La model card describe una progresión de versiones (v0.1 a v0.5) centrada en técnicas de conformal prediction, atribución por Integrated Gradients, Shapley values coalicionales y defensa contra spoofing de especialistas, todo ello orientado a estudiar fiabilidad epistémica en sistemas de ensemble.

Su relevancia actual es metodológica: documenta hallazgos negativos transparentes (por ejemplo, que el consenso entre expertos colapsa al 1,39% bajo corrupción 2-de-3) y propone mecanismos de abstención segura con AUROC 1.0000. No obstante, no es un modelo utilizable para tareas de NLP, visión general o generación, y carece de licencia, idiomas y pipeline declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Receptor compacto sobre clasificadores de dígitos congelados (no es un transformer de lenguaje) |
| Parametros totales | 2.762 (v1) / 2.786 (v2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura consiste en un receptor de muy baja dimensionalidad entrenado sobre las salidas de clasificadores de dígitos congelados que actúan como donantes o especialistas. El receptor se entrena con múltiples objetivos comparados de forma controlada: aprendizaje supervisado pasivo (`passive`), dropout de donantes (`dropout`), un control de intervención de estilo IIT (`iit`), ablaciones de pérdida única (`effect_only`, `invariance_only`), un control de emparejamiento mecanicista con filas desplazadas (`unpaired`) y el receptor de doble objetivo `tether`. Los experimentos se repiten sobre ocho semillas (101 a 108) en dos estudios de confirmación independientes.

La innovación técnica principal es el uso de "conocimiento oscuro" (dark-knowledge) intrínseco del especialista: entropía de cola del runner-up y dispersión, junto con co-variación contrafactual e invariancia localizada por perturbación. En v0.3 se añade un mecanismo de epistemic trust gating con umbral θ = 0,10 que permite abstención selectiva. En v0.4 se incorporan calibración de temperatura post-hoc, conformal prediction RAPS, Integrated Gradients axiomáticos e interchange intervention activation patching. En v0.5 se añaden Shapley values cooperativos, índices de interacción Shapley-Taylor de orden 2 y conformal inference adaptativa online. No se especifican volúmenes de datos de entrenamiento ni composición del dataset.

## Capacidades

- Clasificación de dígitos manuscritos (8×8) mediante un receptor entrenado sobre especialistas congelados.
- Detección de corrupción de especialistas en escenarios 2-de-3 y 3-de-3 (damage_two, damage_common).
- Abstención selectiva segura ante spoofing total de sensores, con AUROC 1.0000 y 0% de falsos rechazos en entradas intactas.
- Atribución causal mecanicista mediante mapas de saliencia entrada × gradiente e Integrated Gradients con cuadratura de capa límite cuártica.
- Descomposición tripartita de incertidumbre: entropía aleatoria de entrada, conflicto entre especialistas (Jensen-Shannon) y riesgo forense de spoofing.
- Conformal prediction con cobertura garantizada y control de riesgo selectivo.
- Shapley values cooperativos y matriz de interacción Shapley-Taylor de orden 2 sobre las 8 coaliciones de especialistas.
- Exportación a ONNX con verificación numérica estricta (atol = 1e-5).
- Playground interactivo en navegador con lienzo de dibujo 8×8 y simulador de manipulación adversarial.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, código, matemáticas, visión general ni audio.

## Casos de uso

- Investigación en fiabilidad de ensembles: el receptor permite medir cómo la corrupción de especialistas degrada el consenso y evaluar mecanismos de defensa en un entorno controlado y reproducible con ocho semillas.
- Estudio de calibración y conformal prediction: sirve como banco de pruebas para comparar temperatura post-hoc y RAPS en un clasificador de muy baja dimensionalidad antes de trasladar las técnicas a modelos mayores.
- Auditoría de atribución causal: los mapas de saliencia y las Integrated Gradients permiten estudiar qué especialista contribuye a cada decisión, útil para docencia e investigación en interpretabilidad.
- Defensa contra spoofing de sensores: el epistemic trust gating con umbral θ = 0,10 demuestra abstención segura ante corrupción común, aplicable como patrón de diseño en sistemas de fusión de sensores.
- Docencia de teoría de juegos coalicional: los Shapley values y la matriz Shapley-Taylor de orden 2 sobre 8 coaliciones sirven para ilustrar atribución cooperativa con eficiencia exacta.
- Validación de pipelines de exportación ONNX: el repositorio incluye verificación numérica estricta, útil como referencia para probar flujos de exportación y despliegue en ONNX Runtime.
- Demostración interactiva en navegador: el playground con lienzo 8×8 y simulador de manipulación permite visualizar en tiempo real la confianza epistémica y las barras de atribución causal.

## Benchmarks y rendimiento

| Metrica | tether | iit | unpaired |
|---|---|---|---|
| Precision zero-shot en damage_two (2-de-3) | 97,75% | 80,76% | 11,18% |
| Cobertura conformal en damage_two (α = 0,05) | 97,75% | 80,76% | 15,06% |
| Precision en heldout_independent | 98,19% | No disponible | 94,04% |
| ECE en heldout_independent (tras calibracion) | 0,0243 | No disponible | No disponible |
| ECE en heldout_independent (sin calibracion) | 0,0536 | No disponible | No disponible |
| AUROC en damage_common (3-de-3) | 1,0000 | No disponible | No disponible |
| Consenso entre expertos en damage_two (v0.1) | 1,39% | No disponible | No disponible |

La mejora de tether sobre iit en damage_two es de +16,99 pp (IC 95% [+12,43 pp, +21,44 pp]), positiva en 8/8 semillas. Sobre unpaired la mejora es de +86,57 pp. La calibración de temperatura reduce el ECE un 54,7%. La cobertura conformal de tether en damage_two se mantiene en 97,75% con tamaño medio de conjunto 1,000, mientras que iit cae a 80,76% y unpaired a 15,06%. No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el modelo tiene menos de 3.000 parámetros y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU es suficiente. El autor lo describe explícitamente como "small CPU-local model".
- Cabe en cualquier GPU consumer, incluida una RTX 4090, aunque es innecesaria.
- Opciones de despliegue: ONNX Runtime (verificado con atol = 1e-5), servidor local de playground en `http://127.0.0.1:8797`, y los comandos `python -m tether export`, `python -m tether calibrate`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supermix-Tether | 2.762 / 2.786 | No aplica | Clasificacion de digitos con robustez a corrupcion | No disponible | ONNX en Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada. El modelo no es comparable con LLMs ni con clasificadores estándar de dígitos, ya que su propósito es el estudio de mecanismos de fiabilidad epistémica sobre especialistas congelados.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas, no soporta tool calling ni agentes.
- Dominio restringido a clasificación de dígitos 8×8 sobre clasificadores congelados; no generaliza a otras tareas.
- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor.
- Idiomas no declarados; el modelo no procesa lenguaje natural.
- Sin pipeline declarado en Hugging Face y con 0 descargas y 0 likes, lo que indica ausencia de validación externa.
- Los resultados reportados provienen exclusivamente de la model card del autor y no han sido replicados de forma independiente.
- Riesgo de sobreajuste al protocolo experimental concreto (semillas 101 a 108 y splits específicos); la transferibilidad a otros entornos no está demostrada.
- Repositorio de 0,0 GB y creado en 2026: la fecha de creación y actualización no permite verificar un historial de mantenimiento.
- El hallazgo negativo de v0.1 (colapso del consenso al 1,39%) sugiere que los mecanismos de consenso ingenuo entre especialistas son frágiles; no debe interpretarse como una solución general a la corrupción de ensembles.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/Supermix-Tether
- Paper de referencia citado: arXiv:1705.07874
- Paper de referencia citado: arXiv:1902.05622
- Paper de referencia citado: arXiv:2202.13415
- Paper de referencia citado: arXiv:2106.00170
- Paper de referencia citado: arXiv:1807.03888
- Paper de referencia citado: arXiv:1803.01498
- Paper de referencia citado: arXiv:1004.2515
- Paper de referencia citado: arXiv:2004.12265
- Paper de referencia citado: arXiv:1904.06019
- Paper de referencia citado: arXiv:2010.03759
- Paper de referencia citado: arXiv:1904.10421
- Paper de referencia citado: arXiv:2208.02814
- Paper de referencia citado: arXiv:1705.08500
- Paper de referencia citado: arXiv:2112.02505
