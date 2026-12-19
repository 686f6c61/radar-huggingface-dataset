# jravinderr/linejudge-muse-glimmer-30b-lora

## Resumen

Line Judge Muse Glimmer 30B LoRA es un adaptador LoRA de vision-lenguaje desarrollado por el usuario jravinderr para la competicion White Circle Halo. Se monta sobre el modelo base Muse Glimmer 30B de Meta (licencia Apache 2.0, revision `1297fd7dfeac4598948a5d15886968435c81c2b7`) y especializa la torre de lenguaje en una tarea muy concreta: dictaminar si un bote de pelota en pista de tenis o badminton es IN, OUT o REVIEW a partir de una unica imagen.

El adaptador se entreno mediante SFT sobre 4.000 ejemplos de un solo fotograma: 3.000 sinteticos deterministas y 1.000 reales (570 de tenis y 430 de badminton, procedentes de 34 partidos del dataset publico RacketVision, con etiquetas derivadas de la geometria de la pista). La salida es un JSON con los campos `call`, `margin_cm` y una frase de `reason`.

Su relevancia es acotada pero clara: demuestra que un LoRA de bajo coste (1,6 GB de repositorio) puede convertir a un modelo base que practicamente siempre responde REVIEW en un clasificador calibrado con precision razonable en dominios sinteticos, aunque el rendimiento en fotogramas reales sigue siendo limitado y no apto para arbitraje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo base multimodal Muse Glimmer 30B (arquitectura interna del base no disponible) |
| Parametros totales | No disponible (el repositorio pesa 1,6 GB; el base tiene 30B segun su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA entrenado con SFT sobre la torre de lenguaje del modelo base Muse Glimmer 30B. La tarea se formula como image-text-to-text: el modelo recibe una imagen de un fotograma de pista y devuelve un objeto JSON con la decision (`IN`, `OUT` o `REVIEW`), un margen en centimetros (`margin_cm`) y una justificacion de una frase (`reason`).

El conjunto de entrenamiento consta de 4.000 fotogramas etiquetados: 3.000 sinteticos generados de forma determinista a partir de la geometria de la pista y 1.000 reales (570 de tenis y 430 de badminton, con 507 imagenes distintas, algunas reescaladas) extraidos de 34 partidos del dataset RacketVision (MIT). Las etiquetas reales se derivan de la geometria de la pista mediante script. El adaptador publicado corresponde a la semilla 42; se entrenaron y evaluaron tres semillas (42, 43 y 44). No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Clasificacion de bote de pelota en tenis y badminton con salida JSON estructurada (`call`, `margin_cm`, `reason`).
- Estimacion de margen en centimetros respecto a la linea.
- Capacidad de abstenerse mediante la etiqueta REVIEW cuando la evidencia no es clara.
- Justificacion textual breve de la decision.
- Hereda del modelo base sus capacidades generales de vision-lenguaje (no detalladas en la model card del adaptador).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion sobre arbitraje asistido: el adaptador sirve como banco de pruebas para estudiar decisiones calibradas IN/OUT/REVIEW en fotogramas de pista, con una metrica objetiva de recompensa definida por el verificador de la competicion.
- Generacion de datos de evaluacion para sistemas de vision deportiva: la salida JSON con `margin_cm` permite comparar el juicio del modelo con la geometria real de la pista y detectar errores sistematicos.
- Prototipado de asistentes de revision en video: integrado en un pipeline que extraiga fotogramas clave de un video, el modelo puede marcar candidatos a revision humana en lugar de decidir automaticamente.
- Benchmarking de adaptadores LoRA multimodales: el repositorio incluye codigo de generacion, verificador y comando de evaluacion en `projects/linejudge/`, util para reproducir experimentos de SFT sobre modelos de vision-lenguaje.
- Filtrado previo de clips en archivos deportivos: sobre grandes volumenes de fotogramas, el modelo puede separar los casos claros de los dudosos para reducir el trabajo de revision manual.
- Estudio de calibracion y absteccion: la comparativa entre semillas y la metrica de recompensa del verificador permiten analizar el equilibrio entre cobertura (llamar IN/OUT) y precision (evitar errores).

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador (semilla 42) | Rango entre semillas 42-44 |
|---|---|---|---|
| Recompensa combinada del verificador (300 sinteticos + 300 camara desplazada) | +0,0974 | +0,8889 | +0,8889 (combinado) |
| Llamadas IN/OUT incorrectas en eval | 31 % | 1,8 % | 1,8 % |
| Llamadas IN/OUT incorrectas en split desplazado | 23 % | 4,0 % | 4,0 % |
| Exactitud balanceada en 28 fotogramas reales (20 partidos no vistos) | 0,36 | 0,62 | 0,62 |
| Exactitud balanceada en 131 fotogramas reales (31 partidos no vistos) | 0,32 | 0,62 | 0,62-0,69 |
| Fotogramas claros acertados (131 reales, 98 claros) | 4 de 98 (con 122 REVIEW) | 75 de 98 | 59-75 |
| Errores IN/OUT en 131 reales | No disponible | 9 | No disponible |

El verificador otorga +1 por llamada correcta o REVIEW apropiado, +0,2 por REVIEW en un fotograma claro, -2 por llamada incorrecta y -1 por JSON invalido. En el split de 28 fotogramas reales, el adaptador acierta entre 12 y 17 de 22 fotogramas claros pero comete entre 3 y 7 errores, de modo que la recompensa en fotogramas reales varia segun la semilla.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, un modelo base de 30B en precision completa requiere del orden de 60 GB, y en cuantizacion de 4 bits alrededor de 16-20 GB, pero estos valores son estimaciones generales y no datos publicados para este adaptador.
- GPU recomendadas: no disponible. Por el tamano del base (30B), cabria esperar A100/H100 para precision completa y GPUs consumer de gama alta (RTX 4090, 24 GB) solo con cuantizacion agresiva.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible.
- Opciones de despliegue: no se documentan; el adaptador es un LoRA en safetensors que debe cargarse sobre el modelo base Muse Glimmer 30B. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador es especifico de una competicion y no se han publicado resultados frente a otros adaptadores o modelos de vision-lenguaje para la misma tarea.

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Line Judge Muse Glimmer 30B LoRA | No disponible (base 30B) | No disponible | Recompensa verificador +0,8889; exactitud balanceada real 0,62-0,69 | Apache 2.0 | Hugging Face |
| Muse Glimmer 30B (base) | 30B | No disponible | Recompensa verificador +0,0974; exactitud balanceada real 0,32-0,36 | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No validado para decisiones arbitrales: la propia model card indica que su uso previsto es la investigacion sobre llamadas calibradas, no el arbitraje.
- Rendimiento limitado en fotogramas reales: exactitud balanceada de 0,62-0,69 y entre 3 y 7 errores IN/OUT en 28 fotogramas reales; la recompensa en reales varia segun la semilla.
- Las afirmaciones sobre botes en badminton no superan una comprobacion estricta de aterrizaje; las conclusiones de aterrizaje en fotogramas reales son solo para tenis.
- Dependencia del modelo base: el adaptador no es autonomo y requiere cargar Muse Glimmer 30B en la revision indicada.
- Datos reales no redistribuidos: los fotogramas reales se reconstruyen desde RacketVision mediante script, lo que anade una dependencia externa para reproducir la evaluacion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; la salida estructurada en JSON y la opcion REVIEW mitigan parcialmente el riesgo, pero no lo eliminan.
- Idiomas soportados y contexto: no disponibles; no se puede garantizar el comportamiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso en produccion para decisiones de arbitraje queda explicitamente fuera del alcance validado.

## Enlaces

- Hugging Face: https://huggingface.co/jravinderr/linejudge-muse-glimmer-30b-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset RacketVision (MIT): no se proporciona URL en la informacion disponible
- Repositorio de la competicion (codigo de entrenamiento, verificador y evaluacion en `projects/linejudge/`): no se proporciona URL en la informacion disponible
