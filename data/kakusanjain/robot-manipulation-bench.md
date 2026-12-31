# kakusanjain/robot-manipulation-bench

## Resumen

Robot manipulation benchmark es un repositorio de evaluación publicado por kakusanjain (usuario de Hugging Face y de GitHub bajo el alias kaku-san) centrado en robótica de manipulación en simulación Mujoco. No se trata de un modelo generativo clásico, sino de un banco de pruebas que agrupa políticas de control locales, grabaciones y resultados de diez fases de experimentos sobre agarre, transporte y liberación de objetos (botellas y tazas) con un brazo robótico simulado.

El núcleo técnico es un controlador programado con retroalimentación de cámara al que se añaden 24 parámetros aprendidos a partir de 301 demostraciones públicas (denominado "Public Skills"), que regulan tiempos de espera al cerrar la mano, velocidad de transporte y momento de descenso. Sobre ese controlador se comparan variantes entrenadas con ejemplos procedentes de modelos externos de visión-lenguaje-acción (VLA), como π0.5, Versal-9B y Versal-16B, sin que estos modelos se ejecuten en tiempo real durante los ensayos.

La relevancia actual radica en que documenta de forma reproducible una mejora medible en una tarea de manipulación: el controlador local pasa de 53 a 72 transferencias verificadas sobre 100 escenas LitchiCore, y de 5 a 18 sobre 20 posiciones nuevas de taza cuando se cambia únicamente el agarre programado. El repositorio ocupa 2,0 GB e incluye vídeos, hojas CSV de resultados y las variantes por fase. El autor indica explícitamente que todos los resultados describen simulación y que las pruebas con líquido siguen trayectorias grabadas, por lo que no establecen seguridad real frente a derrames.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de evaluación de políticas robóticas; controlador programado con retroalimentación de cámara y parámetros aprendidos por imitación) |
| Parámetros totales | no disponible (24 números ajustados para la variante Public Skills) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene vídeos, imágenes y CSV; se menciona "modelos base" LatentVerseTech/versal9b solo como referencia de ejemplos de entrenamiento) |

Otros datos del repositorio:

| Dato | Valor |
|---|---|
| ID en Hugging Face | kakusanjain/robot-manipulation-bench |
| Autor | kakusanjain |
| Pipeline declarado | robotics |
| Etiquetas | robotics, mujoco, simulation, evaluation, imitation-learning, region:us |
| Tamaño del repositorio | 2,0 GB |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creación | 2026-12-27 |
| Última actualización | 2026-12-30 |
| Modelo base declarado | LatentVerseTech/versal9b |
| Entorno de simulación | Mujoco, escenas LitchiCore |
| Demostraciones usadas para el ajuste | 301 demostraciones públicas |

## Arquitectura y entrenamiento

La ficha del repositorio no describe una arquitectura de red neuronal concreta. Lo que se documenta es un esquema de control híbrido: un controlador programado que localiza el objeto mediante cámara, elige un punto de agarre, eleva, transporta, deposita y retira la mano, al que se superponen 24 parámetros ajustados a partir de 301 demostraciones públicas. Estos parámetros gobiernan decisiones temporales y cinemáticas: cuándo esperar antes de cerrar la pinza, a qué velocidad transportar y cuándo iniciar el descenso. El posicionamiento de alcance se sigue calculando a partir de la imagen de cámara, no de los parámetros aprendidos.

El entrenamiento por imitación se compara con ejemplos extraídos de tres modelos VLA externos (π0.5, Versal-9B y Versal-16B) bajo la etiqueta "Public + X examples". El autor aclara que los nombres de los modelos solo identifican los ejemplos de demostración archivados y que ninguno de los VLA grandes ni "GPT Astra" se ejecutó durante las fases 9 y 10; los pesos de los VLA no se actualizaron. Tampoco se mencionan RLHF, DPO, decodificación especulativa ni mecanismos de atención lineal.

Una innovación metodológica destacable es la separación explícita entre "aterrizaje limpio" (el objeto queda de pie en la mesa de destino sin caída, vuelco ni pérdida de contenido) y "transferencia verificada" (además exige apertura deliberada de la mano, retirada y ausencia de contacto posterior). El autor subraya que 95 aterrizajes limpios pueden corresponder solo a 75 transferencias verificadas, lo que evita inflar métricas. Las pruebas con taza emplean 28 cuentas móviles para aproximar derrames.

## Capacidades

- Simulación y evaluación de manipulación robótica en Mujoco sobre escenas LitchiCore (100 escenas por fase).
- Control de agarre, elevación, transporte, depósito y retirada de botellas y tazas con retroalimentación de cámara.
- Ajuste de habilidades ("Public Skills") mediante imitación a partir de 301 demostraciones públicas, limitado a 24 parámetros temporales y cinemáticos.
- Comparación entre políticas: controlador local congelado, Public Skills y variantes con ejemplos de π0.5, Versal-9B y Versal-16B.
- Métricas de doble umbral: aterrizaje limpio y transferencia verificada con liberación deliberada.
- Pruebas de generalización de agarre sobre 20 posiciones nuevas de taza.
- Controles de líquido sobre trayectorias grabadas (con la salvedad de que no validan seguridad real frente a derrames).
- Registro reproducible: vídeos por fase, gráficos comparativos y ficheros CSV de puntuaciones.

No se declaran capacidades de generación de texto, visión general, tool calling, agentes o multilingüismo, ya que el repositorio es un banco de evaluación y no un modelo de lenguaje.

## Casos de uso

- Evaluación reproducible de políticas de manipulación: el repositorio permite puntuar controladores sobre las mismas 100 escenas LitchiCore con dos umbrales definidos (aterrizaje limpio y transferencia verificada), lo que facilita comparar versiones sin ambigüedad de criterios.
- Ajuste de habilidades con pocas demostraciones: con 24 parámetros ajustados sobre 301 demostraciones se logra pasar de 72/100 a 75/100 transferencias verificadas, útil para validar si la imitación aporta valor frente a un controlador programado.
- Investigación en imitación desde modelos VLA: las variantes "Public + π0.5 examples", "Public + Versal-9B examples" y "Public + Versal-16B examples" permiten medir cuánto aportan ejemplos generados o archivados por modelos grandes sin necesidad de ejecutarlos en línea.
- Validación de reglas de liberación: el repositorio separa explícitamente el aterrizaje limpio de la transferencia verificada, útil para detectar controladores que dejan el objeto de pie pero no retiran la mano o mantienen contacto no deseado.
- Pruebas de generalización de agarre: el experimento de las 20 posiciones nuevas de taza (de 5/20 a 18/20 al cambiar solo el agarre programado) sirve como protocolo de comprobación de sensibilidad al diseño de pinza.
- Estudio de coste cero en cómputo: todas las fases 9 se ejecutaron en un Mac de 16 GB con 0 USD de cómputo en nube y 590 simulaciones puntuadas, lo que sirve como referencia de protocolo de bajo presupuesto.
- Controles de derrame aproximados: el uso de 28 cuentas móviles en la taza ofrece una métrica discreta y reproducible para experimentos exploratorios, siempre que se tenga presente que las trayectorias de líquido están grabadas.

## Benchmarks y rendimiento

Resultados de la fase 10 sobre 100 escenas LitchiCore por política:

| Política local | P9 verificado | P10 verificado | Botellas / 50 | Tazas / 50 | P10 limpio | Ganadas | Perdidas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Local | 53 | 72 | 39 | 33 | 93 | 24 | 5 |
| Public skills | 48 | 75 | 39 | 36 | 95 | 31 | 4 |
| Public + π0.5 examples | 48 | 70 | 37 | 33 | 94 | 28 | 6 |
| Public + Versal-9B examples | 49 | 70 | 31 | 39 | 95 | 27 | 6 |
| Public + Versal-16B examples | 49 | 74 | 36 | 38 | 96 | 30 | 5 |

Resultados de la fase 9 original en Mac (100 escenas, liberación verificada):

| Controlador local | Botellas / 50 | Tazas / 50 | Elevados / 100 | Limpios / 100 | Verificados / 100 |
|---|---:|---:|---:|---:|---:|
| Controlador de fase 8 congelado | 19 | 38 | 100 | 70 | 57 |
| Public skills | 14 | 33 | 100 | 66 | 47 |
| Public + π0.5 examples | 14 | 36 | 100 | 67 | 50 |
| Public + Versal-9B examples | 10 | 36 | 100 | 68 | 46 |
| Public + Versal-16B examples | 14 | 35 | 100 | 66 | 49 |

Datos adicionales citados en la ficha:

| Experimento | Resultado |
|---|---|
| Mejora del controlador local, 100 escenas LitchiCore (fase 10 frente a fase 9) | 53 a 72 transferencias verificadas |
| Puntuación de taza del controlador local | 13 a 33 sobre 50 |
| Puntuación de botella del controlador local | 40 a 39 sobre 50 (regla de botella sin cambios) |
| 20 posiciones nuevas de taza (solo agarre programado) | 5 a 18 transferencias verificadas |
| Simulaciones puntuadas en total (fase 9, incluye repetición de 18 escenas) | 590 |

No hay resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K u otros) porque el repositorio no es un modelo de lenguaje.

## Requisitos de hardware

- No se publican requisitos de VRAM para el repositorio en sí: no contiene pesos de un modelo generativo propio.
- El autor indica que todas las fases 9 se ajustaron y ejecutaron en un Mac de 16 GB de memoria unificada, con 0 USD de gasto en cómputo en nube.
- Dado que la simulación se realiza en Mujoco con 100 escenas y hasta 590 simulaciones puntuadas, el cuello de botella es CPU y memoria del sistema, no VRAM de GPU.
- No se indica compatibilidad con GPU ni con aceleradores concretos (A100, H100, RTX 4090) ni se ofrecen opciones de despliegue como vLLM, llama.cpp, Ollama o TGI.
- Latencia y rendimiento (throughput): no disponible.
- El modelo base declarado, LatentVerseTech/versal9b, no se ejecutó en las fases 9 y 10; sus pesos no se actualizaron en este trabajo.

## Comparativa con modelos similares

| Elemento | Robot manipulation benchmark | LatentVerseTech/versal9b | π0.5 | Versal-9B / Versal-16B |
|---|---|---|---|---|
| Naturaleza | Banco de evaluación de manipulación con controlador programado y habilidades aprendidas | Modelo base declarado en la ficha | Modelo VLA de referencia citado como fuente de ejemplos | Modelos VLA citados como fuente de ejemplos |
| Parámetros | No disponible (24 parámetros ajustados en Public Skills) | No disponible en la información | No disponible en la información | No disponible en la información (denominación 9B y 16B) |
| Contexto | No disponible | No disponible | No disponible | No disponible |
| Rendimiento documentado | Fase 10: hasta 75/100 transferencias verificadas; fase 9: hasta 57/100 | No disponible | No disponible (solo se reportan 50/100 con ejemplos π0.5) | No disponible (solo se reportan 49/100 y 46/100 con ejemplos Versal) |
| Licencia | No disponible | No disponible | No disponible | No disponible |
| Disponibilidad | Repositorio público en Hugging Face de 2,0 GB | Enlace de modelo base declarado | Citado, sin enlace | Citado, sin enlace |

El autor deja claro que los tres VLA grandes y "GPT Astra" no se ejecutaron durante las fases 9 y 10, por lo que la comparativa es entre políticas locales que usan sus ejemplos, no entre modelos ejecutándose en tiempo real.

## Limitaciones y advertencias

- Todos los resultados describen simulación; no establecen rendimiento en un robot físico ni seguridad frente a derrames reales.
- Las pruebas con líquido siguieron trayectorias grabadas y el autor advierte explícitamente de que no pueden establecer seguridad real frente a derrames.
- El desplazamiento de 23 mm depende de esta pinza concreta y no es transferible a otro hardware sin recalibración.
- Se recomienda usar la altura de borde medida para estas tazas y verificar la liberación de forma separada de la recogida.
- Diferencia crítica entre métricas: 95 aterrizajes limpios pueden corresponder solo a 75 transferencias verificadas; usar solo "limpio" sobreestima el éxito.
- La fase 10 usó escenas LitchiCore y las reglas de puntuación sin cambios; los resultados no son directamente comparables con otras simulaciones o con datos reales.
- No se ejecutaron los VLA grandes ni "GPT Astra"; los nombres de modelo solo etiquetan los ejemplos de demostración archivados.
- Los pesos de los VLA no se actualizaron en este trabajo.
- Licencia no disponible: antes de reutilizar los datos o el código conviene confirmar los términos con el autor.
- No hay evaluación de sesgos, alucinación, capacidades multilingües ni de contexto porque el repositorio no es un modelo de lenguaje.
- El tamaño del repositorio (2,0 GB) incluye vídeos y recursos multimedia; no debe interpretarse como un paquete de pesos listo para inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kakusanjain/robot-manipulation-bench
- Vídeo de comparación de la fase 10 (48 segundos): https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/ten/comparison.mp4
- Grabaciones de la fase 10: https://github.com/kaku-san/robot-manipulation-bench-guide/blob/main/lessons/ten-videos.md
- Conclusiones completas de la fase 10: https://github.com/kaku-san/robot-manipulation-bench-guide/blob/main/lessons/ten.md
- Datos de la fase 10: https://huggingface.co/kakusanjain/robot-manipulation-bench/tree/main/ten/results
- Créditos de la fase 10: https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/ten/CREDITS.md
- Documento Public Skills: https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/ten/PUBLIC_SKILLS.md
- Hojas de puntuaciones por fase (CSV): https://huggingface.co/kakusanjain/robot-manipulation-bench/resolve/main/ten/results/phases.csv
- Controles de líquido: https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/ten/water/README.md
- Gráfico de evolución por fase y modelo: https://huggingface.co/kakusanjain/robot-manipulation-bench/resolve/main/ten/results/phase-by-model.png
- Documentación de gráficos y configuración de la fase 8: https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/charts/README.md
- Gráfico a tamaño completo de fases 1 a 8: https://huggingface.co/kakusanjain/robot-manipulation-bench/resolve/main/charts/phase-by-model.png
- Números de los gráficos (CSV): https://huggingface.co/kakusanjain/robot-manipulation-bench/resolve/main/charts/results.csv
- Modelo base declarado: https://huggingface.co/LatentVerseTech/versal9b
