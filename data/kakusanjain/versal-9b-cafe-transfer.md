# kakusanjain/versal-9b-cafe-transfer

## Resumen
`kakusanjain/versal-9b-cafe-transfer` es un repositorio de Hugging Face de 2,0 GB publicado bajo el modelo base `LatentVerseTech/versal9b` y etiquetado como benchmark de manipulacion robotica (robotics, mujoco, simulation, evaluation, imitation-learning). El repositorio no contiene una model card tecnica al uso: el README describe un estudio experimental de agarre y transferencia de objetos (tazas y botellas) en simulacion MuJoCo/LitchiCore, comparando controladores locales programados con politicas ajustadas a partir de 301 demostraciones publicas y de ejemplos extraidos de modelos grandes (Versal-9B, Versal-16B, π0.5). Los resultados reportados (72/100 transferencias verificadas en Phase 10) corresponden a un controlador local pequeno con realimentacion por camara, no a inferencia del modelo base de 9B.

Es relevante porque documenta una metodologia reproducible de evaluacion de habilidades de manipulacion (agarre, elevacion, transporte, liberacion y retirada) con criterios estrictos y verificables (clean landing y verified release), y porque separa explicitamente los ejemplos de entrenamiento tomados de VLAs grandes de la ejecucion real de dichos modelos. Toda la evidencia es de simulacion y no se publican pesos, arquitectura, contexto ni licencia del modelo `versal9b` en la informacion disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio describe un benchmark de manipulacion, no la arquitectura del modelo base `LatentVerseTech/versal9b`) |
| Parametros totales | no disponible (nombre del repo "versal-9b", pero sin ficha tecnica que lo confirme) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamano del repo: 2,0 GB; el README referencia videos MP4, CSV y scripts, no pesos en safetensors/GGUF) |

## Arquitectura y entrenamiento
No se dispone de informacion sobre la arquitectura del modelo `versal9b` (tipo de transformer, atencion, MoE o hibrido) ni sobre su dataset de preentrenamiento, numero de tokens o tecnicas de alineacion (RLHF/DPO). Lo unico documentado en el README es un procedimiento de evaluacion y ajuste ligero: un controlador programado que rastrea el objeto, elige el punto de agarre, eleva, transporta, posa y se retira, mas 24 numeros ajustados a partir de 301 demostraciones publicas ("Public Skills") que deciden cuando esperar antes de cerrar la mano, a que velocidad transportar y cuando iniciar el descenso del objeto.

El entrenamiento descrito es de imitacion sobre trayectorias de demostracion, con variantes que incorporan ejemplos de modelos VLA grandes (π0.5, Versal-9B, Versal-16B) etiquetados por procedencia. El README afirma explicitamente que "no live Astra or large VLA ran" en las fases 9 y 10 y que no se actualizaron pesos de ningun VLA, por lo que estos ejemplos actuan como datos de referencia archivados y no como politicas en ejecucion.

## Capacidades
- Ejecucion de tareas de manipulacion robotica en simulacion (MuJoCo / LitchiCore): agarre, elevacion, transporte, posicionamiento, liberacion deliberada y retirada de la mano.
- Evaluacion estandarizada de politicas con 100 escenas de inicio y criterios separados: clean landing (el objeto queda de pie en la mesa sin caida ni volcado) y verified release (la mano se abre, despeja el objeto y permanece fuera).
- Control con realimentacion de camara para localizar el objeto y calcular el punto de alcance.
- Ajuste de parametros de habilidades ("Public Skills": 24 numeros aprendidos de 301 demostraciones publicas).
- Comparacion de politicas locales usando ejemplos de demostraciones extraidos de VLAs grandes (Versal-9B, Versal-16B, π0.5) como referencia de datos.
- Prueba de vertido aproximada con 28 cuentas moviles dentro de la taza.
- Generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, capacidades de agente y multilingues: no disponibles para este modelo.

## Casos de uso
- Validacion de controladores de agarre en simulacion: sirve para medir, con 100 escenas fijas y criterios verificables, cuanto mejora una politica al anadir parametros aprendidos de demostraciones (53 a 72 transferencias verificadas en Phase 10 con el controlador local).
- Diseno de protocolos de evaluacion de manipulacion: el repositorio aporta scripts, CSV de resultados por fase y criterios de veredicto (lifted, clean, verified) reutilizables para comparar politicas de forma homogenea.
- Registro de datos de demostracion para imitacion: 301 demostraciones publicas y ejemplos derivados de VLAs permiten entrenar ajustes ligeros de fase (espera antes de cerrar, velocidad de transporte, inicio del descenso) sin entrenar el modelo completo.
- Auditoria de resultados de simulacion: los enlaces a videos, resultados por fase (`phases.csv`, `results.csv`) y credenciales permiten reproducir y revisar los veredictos en local, sin computo en la nube (Phase 9 ejecutada en un Mac de 16 GB con 0 USD de coste).
- Estudio de generalizacion en posiciones nuevas: el test con 20 posiciones de taza nuevas (de 5 a 18 transferencias verificadas) sirve como protocolo de evaluacion fuera de distribucion.
- Analisis comparativo de fuentes de datos de imitacion: permite comparar el efecto de usar ejemplos de π0.5 frente a Versal-9B o Versal-16B (70, 70 y 74 transferencias verificadas sobre los mismos 100 arranques).
- Verificacion de seguridad de liberacion en entornos de laboratorio: al comprobar que la mano se retira y no vuelve a tocar el objeto, es aplicable a pruebas previas de secuencias de descarga antes de llevar el sistema a un brazo real.

## Benchmarks y rendimiento
Resultados reportados en el README para Phase 10 sobre las mismas 100 escenas de LitchiCore (100 arranques por fila):

| Politica local | P9 verificadas | P10 verificadas | Botellas / 50 | Tazas / 50 | P10 clean | Ganadas | Perdidas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Local | 53 | 72 | 39 | 33 | 93 | 24 | 5 |
| Public skills | 48 | 75 | 39 | 36 | 95 | 31 | 4 |
| Public + π0.5 examples | 48 | 70 | 37 | 33 | 94 | 28 | 6 |
| Public + Versal-9B examples | 49 | 70 | 31 | 39 | 95 | 27 | 6 |
| Public + Versal-16B examples | 49 | 74 | 36 | 38 | 96 | 30 | 5 |

Resultados de Phase 9 (controlador congelado frente a variantes aprendidas, 100 escenas):

| Controlador local | Botellas / 50 | Tazas / 50 | Elevados / 100 | Clean / 100 | Verificadas / 100 |
|---|---:|---:|---:|---:|---:|
| Controlador Phase 8 congelado | 19 | 38 | 100 | 70 | 57 |
| Public skills | 14 | 33 | 100 | 66 | 47 |
| Public + π0.5 examples | 14 | 36 | 100 | 67 | 50 |
| Public + Versal-9B examples | 10 | 36 | 100 | 68 | 46 |
| Public + Versal-16B examples | 14 | 35 | 100 | 66 | 49 |

Notas de lectura: las cifras de las filas con nombres de modelos identifican de que sistema proceden los ejemplos de demostracion, no una ejecucion del VLA. El test de agarre de taza programado paso de 5/20 a 18/20 en posiciones nuevas al modificarlo. No se han publicado benchmarks de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- Vram estimada para inferencia: no disponible (el repositorio no publica pesos del modelo `versal9b` ni pesos de las politicas).
- GPU recomendadas: no disponible. El README indica que todos los ajustes y pruebas de Phase 9 se ejecutaron en un Mac de 16 GB con 0 USD de computo en la nube, lo que corresponde a la simulacion y al controlador local, no a inferencia de un modelo de 9B.
- Aptitud para GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: no disponible; el README menciona un video comparativo de 48 segundos y 590 simulaciones puntuadas en total (100 escenas por controlador mas una repeticion de 18 escenas), sin cifras de latencia por paso.

## Comparativa con modelos similares
| Elemento | `kakusanjain/versal-9b-cafe-transfer` | `LatentVerseTech/versal9b` (modelo base declarado) | `Versal-16B` (referenciado en el README) |
|---|---|---|---|
| Tipo | Benchmark y scripts de manipulacion | Modelo base, sin ficha en la informacion | Ejemplos de demostracion citados |
| Parametros | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento citado | 70/100 transferencias verificadas como fuente de ejemplos | no disponible | 74/100 transferencias verificadas como fuente de ejemplos |
| Licencia | no disponible | no disponible | no disponible |
| Disponibilidad | Repo publico de 2,0 GB | no disponible | no disponible |

Para el modelo base no se dispone de parametros, contexto ni licencia en la informacion proporcionada, por lo que la comparativa queda limitada a la funcion de cada elemento dentro del estudio.

## Limitaciones y advertencias
- Los resultados son exclusivamente de simulacion (MuJoCo / LitchiCore) y no establecen seguridad real de vertido: el propio README indica que la prueba de agua siguio trayectorias grabadas y no puede demostrar ausencia de derrames.
- La card advierte de que el controlador congelado de Phase 8 es preferible para esta tarea, ya que las variantes con aprendizaje obtuvieron menos transferencias verificadas en Phase 9 (47, 50, 46 y 49 frente a 57).
- El desplazamiento de 23 mm depende del gripper concreto; la altura del borde medida aplica solo a las tazas evaluadas y debe medirse de nuevo para otros objetos.
- Riesgo de confusion en la nomenclatura: los nombres "Versal-9B", "Versal-16B" y "π0.5" designan el origen de los ejemplos de demostracion; no hubo ejecucion en vivo ni actualizacion de pesos de esos modelos.
- No se publican licencia, idiomas, arquitectura, parametros, cuantizaciones ni formato de pesos, lo que impide evaluar uso comercial, requisitos de atribucion o viabilidad de despliegue.
- El numero de descargas y de likes es 0, y el repositorio no presenta evidencias de validacion externa ni de replicacion independiente.
- La metrica "clean landing" puede sobreestimar el exito real: el README subraya que 95 posadas limpias se tradujeron en 75 transferencias verificadas, por lo que conviene usar siempre la metrica verificada como criterio principal.
- No se dispone de informacion sobre sesgos, alucinacion o comportamiento en contextos de texto, al no haber ficha de modelo linguistico en el repositorio.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/kakusanjain/versal-9b-cafe-transfer
- Modelo base declarado: https://huggingface.co/LatentVerseTech/versal9b
- Repositorio del benchmark (pubilcado por el autor): https://huggingface.co/kakusanjain/robot-manipulation-bench
- Video comparativo (48 s): https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/ten/comparison.mp4
- Todos los registros en video: https://github.com/kaku-san/robot-manipulation-bench-guide/blob/main/lessons/ten-videos.md
- Hallazgos completos: https://github.com/kaku-san/robot-manipulation-bench-guide/blob/main/lessons/ten.md
- Datos de Phase 10: https://huggingface.co/kakusanjain/robot-manipulation-bench/tree/main/ten/results
- Creditos: https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/ten/CREDITS.md
- Grafica por fase y modelo: https://huggingface.co/kakusanjain/robot-manipulation-bench/resolve/main/ten/results/phase-by-model.png
- Descripcion de Public Skills: https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/ten/PUBLIC_SKILLS.md
- Puntuaciones de todas las fases (CSV): https://huggingface.co/kakusanjain/robot-manipulation-bench/resolve/main/ten/results/phases.csv
- Controles de liquido: https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/ten/water/README.md
- Grafica de fases 1 a 8 y 9: https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/charts/README.md
- Numeros de fases anteriores (CSV): https://huggingface.co/kakusanjain/robot-manipulation-bench/resolve/main/charts/results.csv
