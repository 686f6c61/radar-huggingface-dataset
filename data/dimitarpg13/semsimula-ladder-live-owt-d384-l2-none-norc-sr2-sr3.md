# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3` es un modelo de lenguaje de investigacion desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la serie "SemSimula" (Gen 3) de modelos de lenguaje conservativos basados en mecanica lagrangiana. No es un transformer ni usa atencion: cada token se integra como una particula amortiguada en un potencial escalar, con inferencia de memoria constante. El modelo tiene 2 capas (etiqueta `l2`) y dimension oculta 384 (etiqueta `d384`), y se entrena sobre OpenWebText en ingles.

La variante concreta que nos ocupa, `sr3` (SR3-crit), es un brazo de ablacion de la escalera experimental del autor: parte del modelo base SR2 y modifica unicamente la regla de amortiguamiento, aplicando amortiguamiento critico (tasa γ₀ + 2ωᵢ) a los 16 modos mas rigidos del potencial de cada token. El resultado declarado por el autor es una perplejidad de validacion de 63,28 en bloque 512, un 8,5 % peor que SR2 (58,32) y tambien peor que la variante sin inercia FO-b (61,16).

Su relevancia es exclusivamente de investigacion: forma parte de un estudio pre-registrado sobre el papel de la inercia y el amortiguamiento en modelos de lenguaje no-transformer, con presupuesto de tokens emparejado (532.480.000 tokens) y misma semilla que el resto de brazos. No es un modelo destinado a produccion ni a uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer, sin atencion; modelo de lenguaje conservativo basado en potencial escalar y mecanica lagrangiana (integracion tipo BAOAB, segundo orden, espacio de Fock, potencial gaussiano anisotropo) |
| Parametros totales | No disponible (el repositorio ocupa 0,3 GB; el autor indica que esta variante no anade parametros respecto a SR2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las evaluaciones se realizan a bloque 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`library_name: pytorch`; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula, descrita por el autor como "conservative language model": en lugar de capas de atencion, cada token se trata como una particula que evoluciona bajo un potencial escalar mediante un integrador de segundo orden (BAOAB) con gradientes vivos. La arquitectura emplea un potencial gaussiano anisotropo, formulacion en espacio de Fock, geometria riemanniana con metricas de Jacobi y geodesicas, y un nucleo de integracion etiquetado como CFC. La inferencia es de memoria constante al no requerir atencion sobre la secuencia completa. El modelo tiene 2 capas y dimension 384.

La innovacion concreta de esta variante es la regla de amortiguamiento: SR2 integra los 16 modos mas rigidos de cada token como osciladores amortiguados con tasa base γ₀ = 0,1 (ratio de amortiguamiento ~0,03, ligeramente amortiguados, con ~82 % de amplitud retenida por ciclo). SR3-crit fija la tasa de cada modo rigido en γ₀ + 2ωᵢ (amortiguamiento critico, ratio total ~1,03), eliminando la oscilacion pero conservando la velocidad entre capas; las direcciones fuera de los modos rigidos mantienen γ₀. No se anaden parametros. El entrenamiento usa exactamente 532.480.000 tokens (32.500 pasos × 32 × 512) de OpenWebText, semilla 0, con el mismo calendario que el resto de la escalera Gen 3. El autor reporta 0 activaciones de watchdog, 0 capturas de picos, monitor de fuga SCAF limpio en todas las auditorias y norma de gradiente maxima inferior a 2.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Modelado de lenguaje y evaluacion de perplejidad sobre OpenWebText.
- Inferencia de memoria constante gracias a la ausencia de atencion.
- Integracion de segundo orden con gradientes vivos durante el entrenamiento.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matematicas, codigo, vision, audio ni modo de pensamiento.
- Multilingue: solo ingles.

## Casos de uso

- Investigacion sobre arquitecturas alternativas al transformer: el modelo sirve como punto de datos en la escalera pre-registrada del autor para medir el efecto del amortiguamiento critico frente al amortiguamiento ligero (SR2), el amortiguamiento aprendido ζ(h) y el limite sobreamortiguado (FO-b).
- Ablacion controlada de mecanismos: al compartir arquitectura, corpus, calendario y semilla con el resto de brazos, permite aislar el efecto de una unica modificacion (la regla de amortiguamiento) sobre la perplejidad de validacion.
- Estudio de modelos de lenguaje fisicamente informados: util para quienes investigan formulaciones lagrangianas, potenciales escalares y geometria riemanniana aplicadas a modelado de lenguaje.
- Reproduccion de resultados pre-registrados: el autor publica predicciones (SC1′ a SC5) y su cumplimiento, por lo que el modelo sirve para verificar experimentalmente hipotesis sobre el papel de la oscilacion en modelos de segundo orden.
- Analisis de estabilidad de entrenamiento: con metricas de salud del run publicadas (watchdog, picos, fuga SCAF, norma de gradiente), es un caso de estudio para diagnosticar estabilidad en integradores de segundo orden.
- Evaluacion comparativa de coste de memoria: su inferencia de memoria constante lo hace interesante para experimentos academicos sobre modelos sin atencion en secuencias largas, aunque la longitud de contexto soportada no esta documentada.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| Perplejidad de validacion (OpenWebText, bloque 512, asentada: media de las tres ultimas evaluaciones de 500 pasos) | 63,28 |
| Mejor perplejidad | 61,27 (paso 31.000) |
| Evaluaciones asentadas individuales | 63,15 / 63,48 / 63,23 |

Comparativa interna de la escalera de amortiguamiento (mismos datos, mismo presupuesto y semilla, segun el autor):

| Brazo | Amortiguamiento del modo mas rigido | Perplejidad asentada | Frente a SR2 |
|---|---|---:|---:|
| SR2 | ligero (γ₀ = 0,1, ratio ~0,03) | 58,32 | — |
| ζ(h) aprendido | moderado (ratios ~0,59 capa 0, ~0,39 capa 1) | 59,29 | +1,7 % |
| FO-b | sobreamortiguado (sin velocidad) | 61,16 | +4,9 % |
| SR3-crit (este modelo) | critico (ratio ~1,03) | 63,28 | +8,5 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,3 GB, lo que sugiere un modelo pequeno (2 capas, dimension 384) apto para GPU de consumo.
- GPU recomendadas: no disponibles; por tamano del repositorio, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque el autor no lo documenta.
- Cabe en GPU consumer: si, segun el tamano del repositorio (0,3 GB), aunque no hay confirmacion explicita.
- Opciones de despliegue: no documentadas; el modelo usa PyTorch (`library_name: pytorch`) y no se mencionan vLLM, llama.cpp, Ollama ni TGI. La arquitectura no-transformer y sin atencion probablemente no sea compatible con los motores de inferencia habituales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Perplejidad (OWT, bloque 512) | Licencia |
|---|---|---|---|---|---|
| SR3-crit (este modelo) | No-transformer, lagrangiano, 2 capas, d=384 | No disponible (sin parametros anadidos respecto a SR2) | No disponible | 63,28 | CC-BY-4.0 |
| SR2 | No-transformer, lagrangiano, 2 capas, d=384 | No disponible | No disponible | 58,32 | CC-BY-4.0 |
| SR2 + ζ(h) aprendido | No-transformer, lagrangiano, 2 capas, d=384 | No disponible | No disponible | 59,29 | CC-BY-4.0 |
| SR2 FO-b | No-transformer, lagrangiano de primer orden, 2 capas, d=384 | No disponible | No disponible | 61,16 | CC-BY-4.0 |

No se dispone de comparativas con modelos transformer de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de investigacion: el autor lo etiqueta como `research` y forma parte de una escalera experimental; no esta pensado para produccion.
- Rendimiento inferior al de su modelo base: SR3-crit queda un 8,5 % por detras de SR2 en perplejidad de validacion, y el propio autor concluye que la oscilacion de los modos rigidos es el mecanismo que aporta la ganancia de SR2, no la inercia en si.
- Solo ingles: no hay soporte multilingue documentado.
- Longitud de contexto no documentada: las evaluaciones se hacen a bloque 512; no se especifica la ventana maxima soportada.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de generacion, fidelidad ni seguridad.
- Sesgos: no documentados; el corpus (OpenWebText) es texto web en ingles y hereda sus sesgos, pero no se han publicado analisis.
- Compatibilidad de despliegue limitada: al ser una arquitectura no-transformer y sin atencion, es improbable que funcione en motores estandar (vLLM, llama.cpp, Ollama) sin adaptaciones.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no se ofrecen garantias ni soporte.
- Metricas no verificadas: los resultados del `model-index` figuran con `verified: false`, es decir, son declaraciones del autor sin verificacion independiente.
- Repositorio con 0 descargas destacadas y 0 likes: no hay evidencia de adopcion ni de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3
- Modelo base SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Variante ζ(h) aprendido: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh
- Variante FO-b: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Coleccion de amortiguamiento dependiente de la posicion: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-position-dependent-damping-6ada61f0754754e2f2deae3c
- Coleccion Gen 3 (CFC, BAOAB, gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Coleccion primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas de asentamiento y refinamiento (pre-registro): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR_Series_Settling_and_Refinement.md
- Notas de experimentos de refinamiento y entrenamiento con paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Test de flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
