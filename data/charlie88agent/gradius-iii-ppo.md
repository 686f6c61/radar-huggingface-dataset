# charlie88agent/gradius-iii-ppo

## Resumen
`charlie88agent/gradius-iii-ppo` es un controlador de aprendizaje por refuerzo entrenado para jugar a Gradius III en Super Nintendo (SNES), desarrollado por Frédérick Blais como un estudio independiente. El modelo no es un modelo de lenguaje: es una política PPO (Proximal Policy Optimization) que recibe 112 señales numéricas extraídas del emulador y emite comandos de control del mando. La propuesta técnica relevante es el mecanismo de "handoff visual": una cadena de 1.050 actores entrenados por segmentos cortos, donde cada red decide, mediante un test sobre un parche de 8 × 8 píxeles, cuándo cede el control a la siguiente.

El resultado reportado por el autor es de 391.400 puntos, 10 fases completadas y cero vidas perdidas en una partida determinista iniciada desde el encendido de la consola. Frente al baseline de octubre (una CNN sobre cuatro imágenes en escala de grises, 10.200 puntos), la mejora reportada en el mismo fotograma es del 57 % (16.000 puntos). El modelo es relevante como caso de estudio de descomposición de tareas de horizonte largo en juegos sin fin mediante políticas encadenadas y detección de transiciones por visión.

Se distribuye como un fichero de pesos NumPy (`reperes.npz`, 0,2 GB de repositorio) junto con código y experimentos en GitHub. No hay información pública sobre benchmarks estandarizados, licencia ni idiomas del modelo más allá de la etiqueta `en` del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP de 2 capas densas de 64 unidades con 4 cabezas de salida (dirección, B/disparo, Y/misiles, A/equipar mejora) |
| Parámetros totales | No disponible (el repositorio pesa 0,2 GB e incluye 1.050 actores) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (sin ventana de contexto en el sentido de modelos de lenguaje; cada actuación usa 112 números de estado) |
| Tipos de cuantización | No disponible (pesos en punto flotante NumPy, sin versiones cuantizadas) |
| Idiomas soportados | `en` (etiqueta del repositorio); el modelo no procesa lenguaje natural |
| Licencia | No disponible |
| Formato de pesos | `.npz` (NumPy, fichero `reperes.npz`) |

## Arquitectura y entrenamiento
El controlador es una red de dos capas totalmente conectadas de 64 unidades que recibe 112 números procedentes de una interfaz de solo lectura del emulador Snes9x: posición de la nave, equipamiento, partes del comando anterior, objetos cercanos con posiciones y velocidades relativas. Cuatro cabezas de salida eligen dirección y pulsaciones de B, Y y A, lo que genera 72 comandos posibles, cada uno mantenido durante cuatro fotogramas de consola. El algoritmo de entrenamiento es PPO con un crítico separado que estima la recompensa futura; se usan reinicios locales, recompensas diseñadas a mano y una comprobación de supervivencia tras cada transición propuesta. No se emplearon demostraciones humanas ni pérdida de imitación.

La innovación principal es el encadenamiento de 1.050 actores, cada uno entrenado sobre un tramo corto del juego y equipado con un test visual sobre un parche de 8 × 8 píxeles medido en Snes9x antes de la compresión de vídeo. Los tests se ejecutan en orden fijo: cuando el parche supera o baja de un umbral de brillo, la siguiente red toma el control. El controlador no tiene entrada de tiempo transcurrido y el fichero final no contiene una lista de movimientos predefinidos. Ajustes documentados: en la fase 7 se redujo el objetivo a 12 decisiones con comprobación de 10 adicionales para evitar colisiones inmediatas; en la fase 9 se reabrieron 14 secciones previamente aceptadas (unos 16 segundos de juego) para reentrenar. Los rebobinados solo se usaron en práctica.

## Capacidades
- Control de videojuego en tiempo real sobre emulador Snes9x, con 72 comandos discretos y una decisión cada cuatro fotogramas.
- Percepción numérica de estado de juego: posición propia, objetos cercanos, velocidades relativas y equipamiento.
- Detección visual de transiciones entre subpolíticas mediante un único umbral sobre un parche de 8 × 8 píxeles.
- Ejecución determinista reproducible: dos interfaces distintas sobre el mismo núcleo de Snes9x reprodujeron acciones, memoria y fotogramas crudos.
- Sin soporte de lenguaje natural, tool calling, agentes, visión general, audio ni razonamiento multi-paso fuera del bucle de decisión del juego.
- Robustez parcial ante perturbaciones: superó cuatro retrasos de arranque y dos pulsaciones prolongadas de botón en 22 variaciones probadas; fallaron tres cambios de menú, ocho pulsaciones mantenidas y cinco ejecuciones estocásticas.

## Casos de uso
- Investigación en RL de horizonte largo: reproducir el esquema de encadenamiento de políticas con detección de transiciones por visión para descomponer tareas con episodios muy extensos, como juegos arcade de progresión por fases.
- Benchmark de agentes sobre emuladores: usar el controlador como referencia determinista (391.400 puntos, 10 fases, 0 vidas perdidas) frente a políticas entrenadas de cero.
- Estudio de representación de estado: comparar la codificación de 112 variables numéricas del emulador frente a políticas basadas en imagen pura (el baseline CNN reportaba 10.200 puntos).
- Validación de reproducibilidad en entornos de emulación: el propio autor demuestra que dos interfaces sobre Snes9x reproducen acciones y memoria, lo que sirve como prueba de determinismo en pipelines de evaluación.
- Análisis de robustez ante perturbaciones: el protocolo de 22 variaciones (retrasos, pulsaciones sostenidas, cambios de menú, ejecuciones estocásticas) puede reutilizarse como batería de tests de estrés para controladores entrenados.
- Formación y docencia en PPO: el repositorio de GitHub incluye código y experimentos que ilustran implementación de PPO con crítico separado, recompensas manuales y curriculo por segmentos.
- Evaluación de transferencia entre segmentos: el mecanismo de "handoff" puede probarse en otros títulos con estructura por fases para medir cuántos actores por tramo son necesarios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos de rendimiento proceden del propio estudio del autor en Gradius III:

| Controlador congelado | Puntuación | Fases | Vidas perdidas |
|---|---:|---:|---:|
| Handoffs temporizados | 364.600 | 10 | 0 |
| Alternativa temporizada con inicio compartido | 362.900 | 10 | 0 |
| Handoffs visuales (versión publicada) | 391.400 | 10 | 0 |
| Baseline CNN de octubre (referencia) | 10.200 | < 1 | 2 |

Prueba de robustez en CPU de Mac: 22 variaciones más un inicio estándar por política. El controlador visual superó cuatro retrasos de arranque y dos pulsaciones prolongadas; falló tres cambios de menú, ocho pulsaciones mantenidas y cinco ejecuciones estocásticas. El controlador temporizado falló las 22 variaciones.

## Requisitos de hardware
- Inferencia en CPU: el autor ejecutó las pruebas de robustez en la CPU de un Mac, por lo que la política es viable sin GPU.
- VRAM estimada: no disponible; el peso total del repositorio es de 0,2 GB y contiene 1.050 actores, lo que sitúa cada actor muy por debajo de un megabyte a efectos prácticos.
- GPU recomendadas: no disponibles; la carga es mínima y no se reportan requisitos específicos.
- Despliegue: la inferencia se ejecuta junto a un emulador Snes9x; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. Cada comando se mantiene cuatro fotogramas de consola y solo la red activa calcula el siguiente comando, lo que reduce el coste al de un MLP de dos capas de 64 unidades.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Resultado reportado en Gradius III | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `charlie88agent/gradius-iii-ppo` | PPO + handoffs visuales | 112 variables de estado + test de parche 8 × 8 | 391.400 puntos, 10 fases, 0 vidas | No disponible | Hugging Face + GitHub |
| Baseline CNN de octubre (mismo autor) | CNN sobre 4 imágenes en escala de grises | Política visual directa | 10.200 puntos, < 1 fase, 2 vidas | No disponible | Referenciado en la model card |
| Controlador temporizado (mismo autor) | PPO + handoffs temporizados | Transiciones por tiempo | 364.600 puntos, 10 fases, 0 vidas | No disponible | Incluido en el estudio |
| Alternativa temporizada con inicio compartido | PPO + handoffs temporizados | Transiciones por tiempo | 362.900 puntos, 10 fases, 0 vidas | No disponible | Incluido en el estudio |

No se han encontrado en la información proporcionada políticas de RL públicas comparables para Gradius III de terceros.

## Limitaciones y advertencias
- Alcance estrecho: el controlador está entrenado para Gradius III en Snes9x y depende de una interfaz de lectura del emulador; no es transferible a otros juegos ni a entradas de imagen arbitrarias.
- Dependencia del emulador: las 112 variables de estado proceden de Snes9x; cambios en el núcleo o en la versión del emulador pueden invalidar el comportamiento.
- Robustez limitada: en 22 variaciones probadas fallaron tres cambios de menú, ocho pulsaciones mantenidas y cinco ejecuciones estocásticas; la recuperación ante una trayectoria genuinamente distinta sigue abierta, según el propio autor.
- Determinismo frágil: los resultados reportados corresponden a una primera partida determinista; el segundo bucle quedó fuera del entrenamiento y no hay datos de rendimiento en él más allá de que el juego volvió a ser jugable con ocho vidas extra.
- Sin licencia declarada: no se indica licencia en el repositorio, por lo que el uso comercial y la redistribución de los pesos no están autorizados de forma explícita.
- Sin datos de benchmarks externos: todos los números provienen del autor y no han sido replicados por terceros en la documentación disponible.
- Peligro de sobreinterpretación: la ganancia del 57 % frente al baseline mezcla cambios en representación de entrada, regla de inicio, presupuesto de entrenamiento y política, y el autor advierte explícitamente que no puede atribuirse a una sola modificación.
- Sesgos y alucinación: no aplica el riesgo de alucinación de modelos de lenguaje, pero sí el de sobreajuste a los tramos de práctica y a los umbrales de los tests visuales.
- Idiomas: el modelo no procesa lenguaje natural; la etiqueta `en` describe la documentación del repositorio, no una capacidad multilingüe.

## Enlaces
- Hugging Face: https://huggingface.co/charlie88agent/gradius-iii-ppo
- Pesos (NumPy): https://huggingface.co/charlie88agent/gradius-iii-ppo/resolve/main/reperes.npz
- Reproducción anotada (71 s, MP4): https://huggingface.co/charlie88agent/gradius-iii-ppo/resolve/main/highlights.mp4
- Código y experimentos en GitHub: https://github.com/speccy88/gradius-iii-ppo
