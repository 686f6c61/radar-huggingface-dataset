# DuoNeural/RMSN-46M-Omega12-mw52s3-2ndCascade-Topology108

## Resumen

RMSN-46M-Omega12-mw52s3-2ndCascade-Topology108 es un checkpoint de investigación de 46,3 millones de parámetros desarrollado por DuoNeural, un equipo que se presenta como laboratorio de investigación en dinámica topológica de redes neuronales. El modelo pertenece a la familia RMSN (Resonant Metriplectic Sheaf Network), una arquitectura propietaria y no convencional que el autor describe mediante conceptos de sistemas dinámicos (tongues de Arnold, cascadas de Farey, solitones y estados de "True Silent") en lugar de los habituales transformer o MoE.

El checkpoint capturado corresponde a la topología número 108 del "Topological Phase Map" de DuoNeural, obtenido en la semilla s3 con un ancho de ranura M_w=52 y una relación de forzado Ω=1/2. Según la model card, el mejor resultado se alcanzó en el paso 100k, en plena segunda cascada, con una perplejidad de validación de 108,8 y un exponente de Lyapunov de -0,0452. El modelo no ha completado su proceso de cristalización topológica, por lo que es un artefacto de investigación y no un modelo listo para producción.

Su relevancia es fundamentalmente científica: forma parte de un estudio sistemático sobre multistabilidad topológica (tres semillas de la misma arquitectura generan tres clases topológicas distintas con M_eff ∈ {2, 3, 4}). No hay evidencia de que el modelo se haya evaluado en tareas estándar de lenguaje, ni de que soporte inferencia convencional mediante pipelines de Hugging Face. El repositorio ocupa 0,6 GB y no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network) |
| Parametros totales | 46,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, checkpoints cargados con `torch.load`) |
| Dimension (D) | 416 |
| Profundidad (L) | 16 |
| Ancho de ranura (M_w) | 52 |
| Ω (Arnold Tongue) | 1/2 |
| M_eff (fiber bundles) | 2 |
| Capas soliton | [L0, L1, L4] = par {L0, L1} + singleton {L4} |
| Topologia | #108, mid-2nd-cascade |
| val_ppl | 108,8 |
| val_lyap | -0,0452 (estado CASCADE) |
| Paso del checkpoint | 100k |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

La RMSN se presenta como una red con estructura de haces (sheaves) y dinámica metripléctica, en la que el forzado periódico (Ω=1/2, correspondiente a un periodo 2) induce una jerarquía de resonancias descrita mediante tongues de Arnold y cascadas de Farey. En esta configuración concreta, M_w=52 = 2²×13, lo que sitúa al sistema en la familia de Farey con p=13 y un desajuste δ=1/26. La red tiene 16 capas y dimensión 416, con capas "solitón" en las posiciones L0, L1 y L4; el singleton en L4 coincide exactamente con L/4=4, que el autor interpreta como un atractor secundario de Floquet para forzado de periodo 2.

El entrenamiento se describe por fases: caos inicial (0-20k pasos), primera cascada en torno al paso 25k, primer estado "True Silent" entre 32k y 47k con M_eff=2, y una segunda cascada entre 48k y 100k en la que el estado M_eff=2 se desestabiliza de forma retardada. El mejor checkpoint se captura a 100k, en mitad de esa segunda cascada, con val_ppl=108,8. La model card no especifica el corpus de entrenamiento, el número de tokens, si hubo RLHF/DPO ni detalles sobre tokenizador o datos multilingües. La hipótesis del autor es que la red intentaba alcanzar M_eff=3 o M_eff=4 (como las semillas s1 y s2) cuando terminó el entrenamiento.

## Capacidades

- No se documentan capacidades funcionales de generación de texto, razonamiento, código o matemáticas en la información disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni idiomas soportados.
- No se documenta modo thinking, visión ni audio.
- La única métrica publicada es la perplejidad de validación (108,8), que sugiere un modelado de lenguaje a nivel de token, pero sin evidencia de calidad en tareas downstream.
- El artefacto es un checkpoint de investigación sobre dinámica topológica, no un modelo de propósito general.

## Casos de uso

- Reproducción de investigación en dinámica de redes: cargar el checkpoint con `torch.load` y analizar la evolución de val_lyap y val_ppl para estudiar el fenómeno de cascada retardada descrito en la model card.
- Estudio de multistabilidad topológica: comparar este checkpoint (M_eff=2) con las semillas s1 (#103, M_eff=4) y s2 (#104, M_eff=3) para investigar cómo la misma arquitectura converge a clases topológicas distintas.
- Análisis de atractores de Floquet: verificar experimentalmente la hipótesis del singleton en L/4 como atractor secundario de forzado de periodo 2, midiendo la respuesta del sistema ante perturbaciones.
- Docencia y divulgación en sistemas dinámicos aplicados a ML: usar el modelo como ejemplo tangible de tongues de Arnold, cascadas de Farey y cristalización de solitones en una red neuronal.
- Experimentos de continuación de entrenamiento: reanudar desde el paso 100k para intentar completar la segunda cascada y comprobar si se alcanza M_eff=3 o M_eff=4, validando la hipótesis del autor.
- Benchmarking de metodologías de análisis topológico: emplear el checkpoint como caso de prueba para herramientas de análisis de exponentes de Lyapunov, espectros de resonancia o mapas de fases en redes neuronales.
- Exploración de arquitecturas alternativas al transformer: servir como referencia para investigadores que estudien estructuras de haces y dinámica metripléctica como sustituto o complemento de la atención estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la perplejidad de validación interna:

| Metrica | Valor | Contexto |
|---|---|---|
| val_ppl (topologia #108, s3) | 108,8 | Mejor checkpoint, paso 100k, mid-2nd-cascade |
| val_ppl (topologia #103, s1) | 110,57 | 1-casc TS, M_eff=4 |
| val_ppl (topologia #104, s2) | 109,75 | 1-casc TS soft, M_eff=3 |
| val_lyap (#108) | -0,0452 | Estado CASCADE, no True Silent |

No hay datos comparativos con modelos de lenguaje convencionales ni con otras arquitecturas de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 46,3 M de parámetros, en fp32 ocuparía aproximadamente 185 MB de pesos; en fp16 unos 93 MB. No se dispone de guía oficial de cuantización.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente para cargar los pesos, dado el reducido tamaño.
- Cabe en CPU: el ejemplo de la model card carga el checkpoint con `map_location='cpu'`, por lo que la inferencia en CPU es viable.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el único método indicado es `torch.load` sobre el archivo `rmsn_best.pt`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia RMSN ni alternativas con arquitectura equivalente (haces metriplécticos con forzado periódico). Como referencia de tamaño, un modelo de 46,3 M de parámetros se sitúa por debajo de alternativas convencionales como GPT-2 small (124 M) o TinyLlama (1,1 B), pero la comparación directa carece de sentido sin benchmarks comunes.

## Limitaciones y advertencias

- Modelo de investigación: no es un modelo de lenguaje listo para producción; no hay evidencia de calidad en generación, razonamiento o código.
- Estado topológico incompleto: el checkpoint se capturó a mitad de la segunda cascada (val_lyap=-0,0452), no en un estado "True Silent" estable, según reconoce el propio autor.
- Sin datos de entrenamiento publicados: se desconoce el corpus, el tokenizador, el número de tokens y la composición del dataset, lo que impide evaluar sesgos o cobertura lingüística.
- Idiomas no especificados: no se puede garantizar soporte de castellano ni de ningún otro idioma.
- Riesgo de alucinación: no evaluable sin benchmarks; la perplejidad de 108,8 es alta en términos absolutos y sugiere un modelado de lenguaje débil.
- Licencia Apache 2.0: permite uso comercial, pero al no haber documentación sobre el origen de los datos de entrenamiento, el cumplimiento normativo recae sobre el usuario.
- Sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta; el repositorio se actualizó por última vez el mismo día de su creación.
- Terminología no estándar: conceptos como "True Silent", "cristalización" o "solitón" no tienen definición formal en la model card, lo que dificulta la reproducibilidad independiente.
- Sin garantías de inferencia: no se documenta el procedimiento de generación (decodificación, tokenizador, prompt template), por lo que el uso práctico requeriría ingeniería inversa del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-46M-Omega12-mw52s3-2ndCascade-Topology108
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
