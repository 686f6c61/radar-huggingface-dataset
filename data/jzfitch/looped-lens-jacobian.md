# jzfitch/looped-lens-jacobian

## Resumen

`looped-lens-jacobian` es un artefacto de interpretabilidad publicado por el usuario jzfitch, no un modelo de lenguaje entrenado. Contiene matrices jacobianas promediadas que permiten construir una "lente jacobiana" (Jacobian lens) sobre el modelo `thinkingmachines/Inkling-2-Mini`, con el objetivo de leer e interpretar sus estados internos. El repositorio se creó en el contexto del Looped Lens Challenge, con el equipo Pup N Suds como autor intelectual del método.

El artefacto consiste en una única matriz `J33.safetensors` de forma 2304 × 2304 en bfloat16, correspondiente a la "visita" 33 del modelo. Cada matriz recoge el jacobiano promediado de la entrada del lector final respecto al estado que entra en una visita concreta, incluyendo la posición de origen. La lectura se realiza mediante `lm_head(norm(h_v @ J_v.T))` seguido del softcap de logits del modelo.

Su relevancia es acotada pero específica: sirve como herramienta de análisis para investigadores que quieran inspeccionar cómo fluye la información a través de las capas recurrentes de Inkling-2-Mini sin modificar el modelo subyacente. No es un modelo generativo, no tiene capacidades de inferencia propias y no debe confundirse con un checkpoint utilizable para tareas de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices jacobianas promediadas para una lente de interpretabilidad sobre `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | 2304 × 2304 elementos por matriz (no es un modelo de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica al artefacto; las matrices se ajustaron sobre pasajes de 128 tokens (posiciones 16 a 126) |
| Tipos de cuantizacion | bfloat16 (cast desde float32; error de Frobenius relativo ~0.0017) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (clave `J`, forma 2304 × 2304) |

## Arquitectura y entrenamiento

El artefacto no es un modelo con arquitectura propia, sino un conjunto de matrices derivadas del modelo `thinkingmachines/Inkling-2-Mini`. Cada matriz `J_v` representa el jacobiano promediado de la entrada del lector final respecto al estado que entra en la visita `v`, incluyendo la posición de origen. Formalmente, `J_v[i, :]` es la media sobre pasajes y posiciones de origen de la derivada de la suma de las salidas `y_i` respecto al estado `h_v[p]`, donde `p` y `q` recorren las posiciones 16 a 126 de cada pasaje de 128 tokens.

El ajuste se realizó mediante derivadas exactas en modo inverso (reverse-mode) a través de las capas del modelo, calculadas localmente y acumuladas en float32. El proceso se transmite visita a visita desde la 47 hasta la más temprana. Los datos de ajuste son 25 pasajes de texto ordinario de `NeelNanda/pile-10k`, sin etiquetas ni elementos de benchmark. La estabilidad del ajuste se midió mediante coseno split-half: 0.81 en la visita 32, 0.86 en la 33 y 0.95 en la 36. Las capas del modelo original no se modifican en ningún momento.

## Capacidades

- Lectura interpretativa de estados internos de `Inkling-2-Mini` mediante proyección jacobiana y decodificación con `lm_head`.
- Ajuste de matrices jacobianas por visita con derivadas exactas en modo inverso.
- Evaluación de estabilidad del ajuste mediante coseno split-half entre pasajes pares e impares.
- No es un modelo generativo: no produce texto, no razona, no ejecuta código ni soporta tool calling.
- No soporta agentes, multi-step reasoning ni capacidades multilingües propias.
- No incluye modo thinking, visión ni audio.
- El artefacto publicado cubre únicamente la visita 33; las demás visitas no están disponibles en este repositorio.

## Casos de uso

- Investigación en interpretabilidad mecanicista: permite proyectar estados internos de Inkling-2-Mini en el espacio del lector final para analizar qué información transporta cada visita, usando la matriz `J33` como lente sobre la visita 33.
- Análisis de flujo de información entre capas recurrentes: al disponer de una matriz por visita (en el repositorio completo del equipo), se puede trazar cómo evoluciona la representación a lo largo de las visitas 32 a 36, que son las que presentan mayor estabilidad split-half.
- Validación de métodos de atribución: la lente jacobiana sirve como referencia para comparar con otras técnicas de atribución o probing sobre el mismo modelo, dado que las derivadas son exactas y no aproximadas.
- Reproducción de experimentos del Looped Lens Challenge: investigadores que participen en retos similares pueden usar este artefacto como punto de partida o baseline para sus propias lentes.
- Estudio de la estabilidad del ajuste con pocos pasajes: con solo 25 pasajes de 128 tokens, el artefacto documenta explícitamente la variabilidad del método (coseno split-half entre 0.81 y 0.95 según la visita), lo que resulta útil para diseñar experimentos con presupuesto de datos limitado.
- Auditoría de modelos: la lente permite inspeccionar qué tokens dominan la lectura de un estado concreto sin necesidad de generar texto, lo que puede emplearse en análisis de sesgos o de representaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para cargar la matriz: aproximadamente 10.6 MB para una matriz 2304 × 2304 en bfloat16 (2304 × 2304 × 2 bytes), más el modelo base `Inkling-2-Mini` que se necesita para aplicar la lente.
- GPU recomendadas: cualquier GPU con suficiente VRAM para cargar `Inkling-2-Mini`; la matriz en sí cabe en cualquier GPU consumer. Para el modelo base se requiere consultar sus propias especificaciones, no disponibles en esta ficha.
- Cabe en GPU consumer para la matriz; el modelo base depende de su tamaño, no especificado aquí.
- Opciones de despliegue: carga directa con `safetensors` en PyTorch; el script de ajuste es `research/probe/jlens.py` del repositorio de trabajo del equipo, no incluido en este repositorio.
- Latencia y throughput: no disponibles; el artefacto no es un modelo de inferencia y el coste depende del modelo base sobre el que se aplique.

## Comparativa con modelos similares

No disponible. No se conocen artefactos públicos comparables de lentes jacobianas promediadas para `Inkling-2-Mini` en la información proporcionada. Como referencia conceptual, existen técnicas de interpretabilidad como probing lineal, logit lens o tuned lens, pero no se dispone de datos cuantitativos para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Solo se publica la matriz de la visita 33 (`J33.safetensors`); el resto de visitas no están disponibles en este repositorio.
- El ajuste se realizó sobre únicamente 25 pasajes de 128 tokens, lo que limita la generalización de las matrices.
- 16 de los 25 pasajes se ajustaron con una versión del script (`8060d09b…`) que ya no existe, por lo que el ajuste no puede reproducirse exactamente desde ese archivo.
- No se ha verificado qué cambió entre las dos versiones más tempranas del script y las posteriores.
- La precisión es bfloat16 con un error de Frobenius relativo de aproximadamente 0.0017 por matriz, aceptable para interpretabilidad pero no para usos que requieran alta fidelidad numérica.
- No es un modelo de lenguaje: no genera texto, no razona y no debe evaluarse con benchmarks de NLP.
- La licencia MIT permite uso comercial del artefacto, pero el modelo base `Inkling-2-Mini` puede tener su propia licencia que debe consultarse por separado.
- Riesgo de alucinación no aplica al artefacto en sí, pero las lecturas derivadas de la lente pueden inducir a interpretaciones erróneas si no se validan con métodos complementarios.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento multilingüe en la documentación del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jzfitch/looped-lens-jacobian
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de ajuste: https://huggingface.co/datasets/NeelNanda/pile-10k
- Script de ajuste: `research/probe/jlens.py` en el repositorio de trabajo del equipo Pup N Suds (no enlazado en la información disponible)
- Looped Lens Challenge: no disponible enlace directo en la información proporcionada
