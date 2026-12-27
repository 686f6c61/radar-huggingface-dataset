# FREEELON/minecraft-survival-v14.1

## Resumen

Harvest v14.1 es un agente de refuerzo para tareas de supervivencia en Minecraft, desarrollado por FREEELON (付裕龙) en el marco de un trabajo de la asignatura "人工智能理论及应用". No es un modelo de lenguaje: su pipeline es `reinforcement-learning` y el artefacto publicado es un paquete de inferencia autocontenido con 18 pesos `.pt`, c?digo de controladores y el entorno de evaluaci?n `survive_day`.

El objetivo concreto es sobrevivir un ciclo completo d?a-noche en el entorno `MineRLSurviveDay-v0` de MineRL 0.4.4: desde el amanecer hasta alcanzar 24.000 game ticks, con observaciones de 128x128 p?xeles y repetici?n de acci?n 1. Seg?n la model card, el agente consigue 10/10 supervivencias en los diez seeds fijos del curso y 8/10 con pico y espada de madera, con una mediana de 23.999 ticks; en 12 mundos nuevos de validaci?n de transferencia sobrevive y fabrica ambas herramientas.

Su inter?s es acad?mico y de evaluaci?n reproducible: no a?ade entrenamiento nuevo en esta versi?n (los pesos est?n congelados y verificados con SHA-256), expone la interfaz est?ndar `agent(observation, env) -> action` sin acceso a seeds, recompensas ni observaciones privilegiadas, y documenta el entorno exacto (Python 3.8, JDK 8, MineRL 0.4.4) necesario para reproducir los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible. Agente de aprendizaje por refuerzo con una pol?tica compuesta (`HorizonAgent`) que agrupa 18 subredes/controladores y macros de acci?n; tipo de red (CNN, MLP, recurrente) no especificado en la informaci?n disponible |
| Parametros totales | No disponible (pesos en 18 ficheros `.pt`; el repositorio completo ocupa 0,5 GB, lo que incluye c?digo y entorno) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica como contexto de texto. Ventana de observaci?n: 128x128 p?xeles por paso, repetici?n de acci?n 1 |
| Tipos de cuantizacion | No disponible (pesos PyTorch `.pt` en coma flotante; no se menciona cuantizaci?n) |
| Idiomas soportados | No hay idioma de generaci?n; etiquetas `zh` y `en` referidas a la documentaci?n |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), 18 ficheros; manifiesto de verificaci?n `frozen.sha256` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna m?s all? de la estructura del paquete: un `HorizonAgent` como agente principal (`agent.reset()` y `agent(observation, env) -> action`), subm?dulos `atlas/`, `horizon/`, `mc_rl/` y `survive_day/`, macros de acci?n y extracci?n de caracter?sticas. Existe un controlador de horizonte temporal y una bater?a de subredes (18 pesos) que deciden acciones en el espacio de MineRL. No se detalla si son CNN sobre los frames 128x128, MLPs, redes recurrentes ni c?mo se combinan.

Sobre el entrenamiento, la informaci?n disponible es limitada: se indica que los pesos provienen de "训练历史 congelado" y que la versi?n 14.1 no a?ade entrenamiento nuevo, funcionando como paquete de inferencia. No constan el n?mero de pasos de entorno, el algoritmo de RL empleado (PPO, DQN u otro), la composici?n del dataset ni el uso de imitaci?n o recompensas dise?adas. Se mencionan candidatos descartados (v14.2, v15, v16a, v16b) con an?lisis de fallo en `experiments.md`. El agente eval?a con observaciones est?ndar y sin informaci?n privilegiada, lo que reduce el riesgo de sobreajuste a seeds.

## Capacidades

- Supervivencia completa de d?a-noche en `MineRLSurviveDay-v0` hasta 24.000 ticks de juego.
- Recogida de recursos y fabricaci?n de herramientas b?sicas: pico de madera y espada de madera en 8 de los 10 seeds fijos y en los 12 mundos nuevos de validaci?n.
- Toma de decisiones secuencial de horizonte largo mediante pol?ticas jer?rquicas o de macros de acci?n.
- Pol?tica pura de inferencia: `agent(observation, env) -> action`, con `agent.reset()` para reiniciar episodios.
- No usa seeds, recompensas ni observaciones privilegiadas en inferencia.
- No dispone de generaci?n de texto, tool calling, capacidades multiling?es ni visi?n sem?ntica general; la entrada visual se limita al frame 128x128 del entorno.

## Casos de uso

- Investigaci?n acad?mica en RL: l?nea base reproducible para estudiar supervivencia de horizonte largo en entornos con recompensa dispersa, con manifiesto SHA-256 que garantiza la integridad de los pesos.
- Evaluaci?n comparativa de pol?ticas en MineRL: el paquete incluye el script `survive_day.eval.evaluate` y `write_report`, por lo que sirve para generar informes JSON (`policy.json`) de forma automatizada.
- Entrenamiento por imitaci?n o destilaci?n: el agente puede actuar como profesor que genera trayectorias expertas en `MineRLSurviveDay-v0` para entrenar pol?ticas m?s ligeras.
- Experimentos de curriculum y transferencia: los 12 mundos nuevos de validaci?n muestran un protocolo de prueba de generalizaci?n entre semillas y configuraciones.
- Docencia y pr?cticas de RL: ejemplo completo de empaquetado de un agente con entorno, requisitos fijados (Python 3.8, JDK 8, MineRL 0.4.4) y verificaci?n de integridad.
- Automatizaci?n de pruebas de entorno: ejecuci?n en cabecera con `xvfb-run -a` para validar instalaciones de MineRL y dependencias en m?quinas sin display.
- An?lisis de fallos en RL: el repositorio documenta variantes descartadas en `experiments.md`, ?til como material de estudio sobre modos de fallo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, sin comparaci?n con otros modelos:

| Metrica | Resultado |
|---|---|
| Supervivencia en los 10 seeds fijos del curso | 10/10 |
| Pico y espada de madera en los 10 seeds fijos | 8/10 |
| Mediana de supervivencia (ticks) | 23.999 |
| Validaci?n en 12 mundos nuevos | 12/12 supervivientes y 12/12 con ambas herramientas |
| Pesos incluidos | 18 ficheros `.pt`, entrenamiento nuevo: 0 |

No se han publicado resultados de benchmarks externos (por ejemplo, normalizados de MineRL) en la informaci?on disponible, ni comparaciones contra agentes baseline o modelos de la competencia.

## Requisitos de hardware

- VRAM estimada: no disponible. Los pesos suman menos de 0,5 GB en disco, por lo que el agente cabe holgadamente en cualquier GPU con 2-4 GB de memoria; no se documenta el consumo medido.
- GPU recomendadas: no se especifica ninguna. Al no requerir entrenamiento, cualquier GPU compatible con PyTorch sirve; no se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: s? previsiblemente, aunque el dato no est? confirmado en la model card. La ejecuci?n en CPU tambi?n es plausible dado el tama?o, sin datos medidos.
- Opciones de despliegue: ejecuci?n directa de Python con `submission.agent` y el m?dulo `survive_day`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un agente de RL con el entorno de MineRL). Entorno obligatorio: Linux o WSL2 (Ubuntu 22.04), Python 3.8, JDK 8 exacto y MineRL 0.4.4 instalado desde el wheel proporcionado por el curso (`minerl-0.4.4-cp38-cp38-linux_x86_64.whl`, SHA-256 `23cc9124b72fcb6641a8666174aabac4b98f73ece37645e16193f272770c205d`). Para m?quinas sin display, `xvfb-run -a`.
- Latencia y throughput: no disponibles. Solo se indica que la acci?n se repite 1 vez por paso, sin medici?n de pasos por segundo.
- Nota de compatibilidad: con NumPy 1.24 o superior hay que ejecutar `install_compat.py` para restaurar `np.bool` y `np.int`.

## Comparativa con modelos similares

No se ha proporcionado informaci?n sobre agentes comparables (por ejemplo, pol?ticas baseline de MineRL o soluciones de otros autores para `MineRLSurviveDay-v0`), por lo que no es posible construir una comparativa cuantitativa.

| Modelo | Parametros | Contexto/observaci?n | Resultado declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FREEELON/minecraft-survival-v14.1 | No disponible (18 `.pt`, repo 0,5 GB) | Frame 128x128, acci?n repetida 1 | 10/10 supervivencia; 8/10 herramientas; 12/12 en mundos nuevos | MIT | Hugging Face |
| Alternativa 1 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativa 2 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos y sobreajuste: los resultados proceden de 10 seeds fijos y 12 mundos nuevos; no hay evaluaci?n estad?stica amplia ni intervalos de confianza.
- Alucinaci?n: no aplica en sentido de generaci?n de texto; el riesgo an?logo es que el agente entre en bucles o no complete la fabricaci?n de herramientas (ocurre en 2 de los 10 seeds fijos).
- Entorno muy espec?fico: depende de MineRL 0.4.4, Python 3.8 y JDK 8; instalar MineRL desde PyPI est? desaconsejado seg?n la model card porque la fuente tiene defectos de compilaci?n. Esto complica la reproducibilidad en entornos modernos.
- Alcance limitado: la tarea es ?nicamente sobrevivir en `MineRLSurviveDay-v0`; no hay evidencia de generalizaci?n a otras tareas de MineRL, otros mapas o modos de juego.
- Documentaci?n t?cnica incompleta: faltan arquitectura, n?mero de par?metros, algoritmo de entrenamiento, presupuesto de pasos y cualquier benchmark comparativo.
- Validaci?n y mantenimiento: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 27 de diciembre de 2026; es un artefacto acad?mico, no un proyecto con soporte.
- Licencia: MIT, permisiva para uso comercial, pero el autor no declara garant?as ni condiciones adicionales sobre datos de entrenamiento.
- Reproducci?n del resultado: la model card indica ejecutar `sha256sum --quiet -c frozen.sha256` para verificar los 18 pesos y el c?digo; sin pasar ese chequeo no hay garant?a de que los resultados sean los reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FREEELON/minecraft-survival-v14.1
- Referencia del entorno original: MineRL 0.4.4 (wheel proporcionado por el curso; no se enlaza repositorio en la model card)
- No se han incluido en la informaci?n disponible otros enlaces a papers, blogs, repositorios de c?digo o demos.
