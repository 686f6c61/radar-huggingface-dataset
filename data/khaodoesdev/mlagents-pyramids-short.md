# KhaoDoesDev/mlagents-pyramids-short

## Resumen

ML-Agents PyramidsRND es un modelo de aprendizaje por refuerzo (reinforcement learning) entrenado con ML-Agents, el toolkit de Unity para entrenar agentes en entornos simulados. Lo publica el usuario KhaoDoesDev en Hugging Face y esta vinculado al entorno ML-Agents-Pyramids, un escenario de control clasico de ML-Agents en el que un agente debe alcanzar una piramide dorada.

El paquete incluye la politica exportada en formato ONNX junto con los artefactos de entrenamiento (por ejemplo, registros de TensorBoard), pero no incluye el ejecutable de Unity necesario para instanciar el entorno. El entrenamiento se detuvo a las 100.000 iteraciones, muy por debajo del benchmark de 1 millon de pasos que menciona el cuaderno de referencia del autor.

Es relevante ahora como ejemplo de publicacion reproducible de politicas RL: el modelo declara un `model-index` con la metrica de recompensa media, lo que permite trazabilidad de resultados, aunque el valor obtenido (-0,70 +/- 0,86) indica una politica todavia poco entrenada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo (ML-Agents, exportada a ONNX); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo RL, no LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (politica exportada); artefactos de entrenamiento (TensorBoard) incluidos |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de ML-Agents para agentes de Unity: una politica neuronal que mapea observaciones del entorno a acciones, entrenada mediante refuerzo. El nombre "PyramidsRND" sugiere el uso de Random Network Distillation (RND) como mecanismo de recompensa intrinseca para exploracion, una tecnica habitual en ML-Agents, aunque la model card no detalla la configuracion concreta del entrenamiento.

El entrenamiento se realizo durante 100.000 pasos. El resumen rodante de episodios del entrenador a los 100.000 pasos fue de -0,70 +/- 0,86 (media menos desviacion tipica: -1,56). El autor indica que el verificador del curso solo exige superar -100 en esta unidad, por lo que el resultado cumple el criterio minimo, pero aclara explicitamente que se trata de una ejecucion corta y no del benchmark de 1 millon de pasos del cuaderno. No se informa sobre composicion del dataset, hiperparametros ni si se aplicaron tecnicas de regularizacion adicionales.

## Capacidades

- Control de un agente en el entorno de simulacion ML-Agents-Pyramids (escenario de alcance de una piramide).
- Inferencia mediante politica ONNX, apta para integrarse en el runtime de ML-Agents o en Unity Barracuda/ONNX Runtime.
- Registro de entrenamiento en TensorBoard para inspeccion de curvas de recompensa.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene capacidades multilingues ni vision.
- No soporta razonamiento multi-paso ni agentes basados en LLM.

## Casos de uso

- Reproduccion de experimentos de RL en ML-Agents: cargar la politica ONNX y los artefactos de TensorBoard para comparar curvas de recompensa con otras ejecuciones sobre el mismo entorno Pyramids.
- Docencia y verificacion de cursos: el autor indica que el resultado supera el umbral de -100 exigido por el verificador de su unidad, por lo que sirve como entrega de referencia.
- Punto de partida para fine-tuning: reanudar el entrenamiento desde esta politica para completar el benchmark de 1 millon de pasos.
- Evaluacion de tecnicas de exploracion (RND): comparar la recompensa media obtenida con politicas entrenadas sin recompensa intrinseca en el mismo escenario.
- Integracion en pipelines de Unity: desplegar la politica ONNX en el runtime de ML-Agents para inferencia local del agente.
- Analisis de estabilidad del entrenamiento: la desviacion tipica de 0,86 frente a una media de -0,70 permite estudiar la varianza de la politica en ejecuciones cortas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card:

| Modelo | Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| ML-Agents PyramidsRND | Reinforcement Learning | ML-Agents-Pyramids | mean_reward | -0,70 +/- 0,86 | No |

Notas del autor: media menos desviacion tipica = -1,56; el verificador del curso exige un resultado superior a -100; ejecucion de 100.000 pasos, no el benchmark de 1 millon de pasos del cuaderno. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,0 GB, lo que sugiere una politica muy pequena, pero no se publican cifras de parametros ni de memoria.
- GPU recomendadas: no disponible; por el tipo de modelo (politica RL de ML-Agents) es probable que funcione en CPU, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime de ML-Agents con Unity, ONNX Runtime o Unity Barracuda para la politica ONNX; TensorBoard para inspeccionar los artefactos de entrenamiento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni resultados de benchmark de alternativas). La unica referencia interna es el benchmark de 1 millon de pasos del cuaderno del autor, frente a los 100.000 pasos de esta ejecucion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ML-Agents PyramidsRND | no disponible | no aplica | mean_reward -0,70 +/- 0,86 (100k pasos) | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenamiento corto: 100.000 pasos frente al benchmark de 1 millon de pasos del cuaderno; la recompensa media de -0,70 +/- 0,86 indica una politica lejos de converger.
- No se incluye el ejecutable de Unity, por lo que no es posible instanciar el entorno solo con el repositorio.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion.
- No es un modelo de lenguaje ni multimodal; no tiene aplicaciones fuera del entorno RL para el que fue entrenado.
- El resultado del `model-index` esta marcado como no verificado (`verified: false`).
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica (modelo RL, no generativo de texto).
- Limitaciones de contexto o idioma: no aplica.
- Caveat para produccion: el autor califica explicitamente la ejecucion como corta y no representativa del benchmark completo.

## Enlaces

- Hugging Face: https://huggingface.co/KhaoDoesDev/mlagents-pyramids-short
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
