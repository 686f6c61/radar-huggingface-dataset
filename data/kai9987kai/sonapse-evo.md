# Kai9987kai/sonapse-evo

## Resumen

SONAPSE-EVO 2.0 es una arquitectura de investigación experimental publicada en Hugging Face por el usuario Kai9987kai. No es un modelo de lenguaje en el sentido convencional, sino una plataforma de redes neuronales recurrentes auto-reestructurables que investiga si un sistema artificial puede descubrir, optimizar y mantener estructuras computacionales mediante crecimiento, poda, recableado y reorganización modular evaluados de forma causal. El sistema se presenta como sucesor independiente de Sonapse-LAB y unifica diagnóstico causal de lesiones, construcción acotada de injertos neuronales, veinte operadores de variación estructural y optimización multiobjetivo de Pareto bajo garantías transaccionales atómicas.

La arquitectura se organiza en torno a un grafo conectómico generalizado con 768 neuronas (ampliable), tipos de nodo, pertenencia a módulos, signos según la ley de Dale, retardos, utilización y parámetros de adaptación. Incorpora plasticidad sináptica neuromodulada de tres factores (dopamina, acetilcolina, serotonina y noradrenalina) y ajuste de criticalidad en el borde del caos mediante el exponente de Lyapunov local más grande. El repositorio incluye benchmarks científicos propios (RigL auténtico, fine-tuning, seguimiento de covarianza en streaming) y una taxonomía tipada de evidencia que impide que datos sintéticos superen las puertas de promoción a producción.

Es relevante ahora como pieza de investigación en aprendizaje continuo y neuroevolución estructural, no como modelo generativo listo para producción. No dispone de pipeline declarado, cuenta con cero descargas y cero likes en el momento de la consulta, y su model card está redactada íntegramente en inglés. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente de tasa con conectoma grafo generalizado G=(V,E,T,W,P,M) y evolución estructural |
| Parametros totales | No disponible (el sustrato de referencia declara 768 neuronas; el recuento de parámetros no se especifica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio PyTorch con `pyproject.toml`; no se declaran safetensors ni GGUF) |

## Arquitectura y entrenamiento

El sustrato es una red recurrente de tasa sobre un grafo conectómico tipado que rastrea tipos de nodo, membresía modular, signos según la ley de Dale, retardos sinápticos, utilización y parámetros de adaptación. Sobre ese grafo actúan veinte operadores acotados de variación estructural (añadir/eliminar/recablear sinapsis, añadir/podar neuronas, dividir rutas, circuitos recurrentes locales, microcircuitos tipo B, puentes de bajo rango tipo A, duplicar/dividir/fusionar módulos, especializar rutas sensoriales y de memoria, modular el enrutamiento intermodular, ajustar plasticidad, compuerta de contexto adaptativa, poda de cómputo redundante y transferencia de módulos donantes). La búsqueda se guía por un embudo progresivo de seis etapas que va de la legalidad del grafo y la estabilidad espectral hasta la replicación confirmatoria con semillas emparejadas.

El entrenamiento combina plasticidad sináptica neuromodulada de tres factores con trazas de elegibilidad y compuerta heterosináptica gobernada por dopamina (error de predicción de recompensa), acetilcolina (novedad), serotonina (castigo) y noradrenalina (ganancia), preservando invariantes de Dale y acotación homeostática del fan-in dendrítico (suma de valores absolutos menor o igual a 2.0). Se incluyen intervenciones causales pearlianas con `do(r_i = c)` para calcular el efecto causal promedio y matrices de influencia por pares sobre 24 puertos neuronales uniformes, además de un currículo de adaptación continua en cuatro etapas (forrajeo sensorial, memoria de trabajo con señal demorada, deriva de fricción no estacionaria y evitación de obstáculos con contexto invertido). No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO, lo cual es coherente con que no se trate de un modelo de lenguaje.

## Capacidades

- Evolución estructural en dos modos: reparación dirigida por lesión (Modo A) y descubrimiento autónomo sobre redes sanas (Modo B) mediante un monitor de oportunidad que rastrea presión de capacidad, brechas de generalización e interferencia entre tareas.
- Optimización multiobjetivo de Pareto en ocho ejes: retorno en distribución, retorno fuera de distribución, eficiencia de adaptación, resistencia al olvido catastrófico, latencia de inferencia, huella de memoria, energía computacional y estabilidad dinámica.
- Diagnóstico causal de lesiones y reparación de rutas dañadas con seguridad transaccional de ganancia cero.
- Clasificación automática del régimen dinámico (subcrítico ordenado, borde del caos crítico, supercrítico caótico) y ajuste de ganancias recurrentes hacia el borde crítico.
- Aprendizaje continuo con métricas de transferencia forward, retención backward, olvido catastrófico e índice de aprendizaje continuo.
- Taxonomía tipada de evidencia (fixture sintético, smoke test, ensayo simulado, experimento emparejado, resultado confirmatorio) que bloquea la promoción de datos sintéticos.
- Observatorio interactivo con telemetría en tiempo real, gráficos de Pareto, animación de propagación de señal y medidores de Lyapunov.
- No se declaran capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes conversacionales.

## Casos de uso

- Investigación en neuroevolución estructural: usar el embudo de seis etapas para comparar operadores de variación acotados frente a líneas base como RigL auténtico o fine-tuning sin máscara, aprovechando la replicación confirmatoria con semillas emparejadas.
- Estudio de olvido catastrófico: reproducir el currículo de cuatro etapas y medir transferencia forward, retención backward e índice de aprendizaje continuo para evaluar estrategias de plasticidad neuromodulada.
- Análisis de criticalidad en redes recurrentes: emplear el cálculo del exponente de Lyapunov local y el ajuste de ganancias hacia el borde del caos para estudiar regímenes dinámicos en sistemas recurrentes artificiales.
- Reparación autónoma de redes dañadas: simular lesiones en el conectoma y aplicar el Modo A para restaurar rutas con garantía transaccional de no degradación.
- Descubrimiento de arquitectura sobre redes sanas: activar el Modo B con el monitor de oportunidad para explorar crecimiento y poda guiados por presión de capacidad y brechas de generalización.
- Atribución causal en sistemas neuronales: usar intervenciones `do(r_i = c)` sobre los 24 puertos uniformes para calcular efectos causales promedio y matrices de influencia por pares.
- Docencia y divulgación: el observatorio interactivo permite visualizar propagación de señal, fronteras de Pareto y estado de neuromoduladores en tiempo real sin recargar la página.

## Benchmarks y rendimiento

La model card reporta métricas internas del currículo de adaptación continua, no benchmarks estándar de NLP. Se recogen tal cual:

| Metrica | Valor reportado |
|---|---|
| Transferencia forward | +0.945 |
| Retención backward | 1.000 |
| Olvido catastrófico | 0.000 |
| Índice de aprendizaje continuo | 0.973 |
| Seguridad transaccional de reparación (Modo A) | R mayor o igual a 100% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del sustrato (768 neuronas de referencia) sugiere requisitos modestos, pero no se declaran cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: repositorio PyTorch con `pyproject.toml` y configuraciones YAML (`smoke.yaml`, `lesion_repair.yaml`, `confirmatory_study.yaml`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, lo cual es esperable al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; la optimización de Pareto incluye latencia y energía como objetivos, pero no se publican valores absolutos.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría (plataformas de evolución estructural de conectomas con plasticidad neuromodulada). Las líneas base internas citadas (RigL auténtico, fine-tuning sin máscara, seguimiento de covarianza en streaming) son brazos experimentales del propio estudio, no modelos publicados comparables.

## Limitaciones y advertencias

- Se trata de una arquitectura de investigación en versión 2.0, no de un modelo listo para producción; la model card la describe explícitamente como plataforma experimental.
- Cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni comunidad verificable.
- No es un modelo de lenguaje: no genera texto, código ni respuestas conversacionales, y carece de ventana de contexto declarada.
- El único idioma declarado es inglés, referido a la documentación y al entorno, no a capacidades multilingües.
- Las métricas de aprendizaje continuo reportadas (+0.945, 1.000, 0.000, 0.973) proceden del propio autor y no constan verificaciones externas.
- La taxonomía de evidencia del propio sistema advierte contra promover resultados sintéticos; conviene aplicar la misma cautela a las cifras publicadas.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto en la información disponible.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero la ausencia de pesos publicados y de pipeline limita su aplicabilidad práctica inmediata.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/sonapse-evo
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
