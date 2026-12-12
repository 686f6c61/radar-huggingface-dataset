# ckomiya/saihai-gateball

## Resumen

Saihai (采配, "gestión de tropas" en japonés) es un agente de inteligencia artificial clásica para gateball, un deporte de equipo de origen japonés similar al croquet. Lo desarrolla ckomiya y no es un modelo de lenguaje ni una red neuronal: es un agente de planificación por simulación con pesos aprendidos mediante una estrategia evolutiva. Resuelve el problema de decidir qué golpe ejecutar en cada turno de una partida de gateball, teniendo en cuenta las reglas reales, la física del campo y el error de ejecución del jugador.

El agente combina tres capas: un planificador que genera y simula golpes candidatos con el motor de reglas y física reales, una función de evaluación con 31 genes aprendidos por self-play mediante sep-CMA-ES, y un conjunto de reglas explícitas de "kantoku" (entrenador) definidas por el autor. Los pesos se distribuyen como ficheros JSON planos y se cargan desde un paquete TypeScript, no con transformers ni ningún framework de aprendizaje automático.

La relevancia de este modelo es acotada: se trata de un artefacto de investigación en IA para juegos con muy pocas descargas y sin pipeline declarado, útil como referencia para quienes trabajen en agentes de planificación con motores de simulación y optimización evolutiva, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de IA clásica: planificación por simulación + función de evaluación con pesos aprendidos por sep-CMA-ES + reglas heurísticas |
| Parametros totales | 31 genes aprendidos (21 pesos base + 8 multiplicadores de fase + 2 pendientes de balance); 45 valores en total incluyendo constantes fijas y configuración |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica; los pesos son JSON plano |
| Idiomas soportados | en, es |
| Licencia | MIT |
| Formato de pesos | JSON plano (`saihai-v1.5.json`, `attackTable.json`) |

## Arquitectura y entrenamiento

El agente no usa transformer, MoE ni SSM. Su arquitectura es un bucle de planificación: en cada golpe genera candidatos (paso por puerta, toques sobre bolas rivales, sparks, reentradas, jugadas de espera), los simula con el motor de reglas y la física reales incluyendo el error de ejecución del jugador, y conserva los mejores según una función de evaluación con 31 genes. Sobre esa evaluación se superponen reglas explícitas de kantoku: cuándo llevar una bola al poste (agari), cómo acercar una bola lejana encadenando toques (tsunagi), cómo tratar los últimos turnos y cómo evitar dejar bolas expuestas.

El entrenamiento usó sep-CMA-ES (CMA-ES con covarianza diagonal), elegido porque la función de fitness es ruidosa y solo hay unos 30 parámetros. Población de 24 candidatos por generación, 24 generaciones, partida inicial desde pesos fijados a mano. El fitness combina victorias (empate cuenta ½) más 0,02 por diferencia de puntos, con un término adicional de comprobaciones de comportamiento. Cada generación juega parejas con colores intercambiados y sorteos aleatorios compartidos, y aproximadamente el 40 % de las parejas arrancan desde posiciones de final de partida de un banco generado. El error de ejecución modela un humano realista (puntería 0,056 m, potencia 0,022, dirección 0,022) escalado por perfiles de "certeza" sorteados. Los pesos publicados son la media de la generación final, no el mejor candidato. La versión v1.5 reutiliza byte a byte los pesos de v1.4; el cambio es una regla, no un peso.

## Capacidades

- Planificación de golpes por simulación con el motor de reglas y física reales del gateball.
- Evaluación de posiciones mediante función heurística con pesos aprendidos por self-play.
- Aplicación de reglas de kantoku: agari, tsunagi, doble ángulo, toques a compañeros, reentradas, último turno y spark que evita bolas propias.
- Modelado del error de ejecución humano y de perfiles de certeza variables.
- Tabla precalculada de probabilidades de resultado de toques rivales (`attackTable.json`) para un rival humanoide y para la CPU.
- Idiomas de documentación: inglés y español.
- No soporta tool calling, function calling, agentes multi-paso de propósito general, visión, audio ni modo de razonamiento tipo LLM.

## Casos de uso

- Investigación en IA para juegos: servir de base reproducible para estudiar planificación por simulación con optimización evolutiva en un dominio con física y reglas no triviales.
- Benchmark de estrategias evolutivas: el código de entrenamiento y medición permite comparar sep-CMA-ES con otras estrategias sobre el mismo fitness ruidoso.
- Desarrollo de rivales para el juego: el agente puede actuar como oponente controlado en una implementación de gateball, con niveles de certeza configurables.
- Análisis de decisiones tácticas: las reglas de kantoku son legibles y permiten auditar por qué el agente elige un golpe en situaciones documentadas.
- Docencia: ejemplo completo de agente clásico con motor de reglas, física, planificador y pesos aprendidos, útil en asignaturas de IA.
- Pruebas de integración del motor de reglas: los escenarios de comportamiento y las partidas de validación sirven para verificar cambios en el motor de física y reglas.
- Estudio de robustez frente al error: el modelado explícito de error de ejecución permite analizar cómo degrada el rendimiento al aumentar la imprecisión del jugador.

## Benchmarks y rendimiento

| Medición | Condición | Resultado |
|---|---|---|
| `h2h` frente a `saihai-v1.4` | 200 partidas, `--seed 8300000` | 47,8 %, −0,57 puntos por partida (el control v1.4 contra sí mismo da también 47,8 %, luego la herramienta tiene ese sesgo y v1.5 no se distingue de v1.4) |
| `humanduel` frente a rival humanoide | 200 partidas, semilla por defecto | 84,5 % de puntuación (empates cuentan ½), +7,05 puntos por partida (v1.4: 84,5 %, +7,00) |
| `behavior` (batería de situaciones reales) | 4 semillas por escenario | 98 % de comprobaciones superadas |
| `selfplay --games 8 --levels 4,1 --seed 1` | ejecución de sanidad (medida sobre v1.4) | 5 victorias, 2 empates, 1 derrota; 20,1–16,4 puntos |
| Tiempo por golpe (`bench:plan --kantoku`) | Node, un núcleo | ≈ 53 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es un LLM.

## Requisitos de hardware

- No requiere GPU: es un agente en TypeScript que corre sobre Node.js en CPU.
- VRAM estimada: no aplica; los pesos son ficheros JSON de tamaño reducido.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: basta con Node.js y un núcleo de CPU.
- Despliegue: paquete TypeScript `saihai-gateball`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 53 ms por golpe con la configuración `--kantoku` en un núcleo.
- Throughput: no disponible como métrica de inferencia; el cuello de botella es la simulación de golpes candidatos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saihai-gateball (v1.5) | Agente de IA clásica para gateball | 31 genes aprendidos | No aplica | MIT | Hugging Face + GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros agentes de gateball comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni una red neuronal: no genera texto, no responde a prompts y no se carga con transformers ni frameworks de ML.
- Dominio muy restringido: solo gateball; no es reutilizable directamente en otras tareas.
- Los pesos de v1.5 son idénticos a los de v1.4; la mejora declarada es una regla añadida, y la comparación head to head no distingue ambas versiones por el sesgo de la herramienta.
- Las reglas de kantoku son fijas y definidas por el juicio del autor como jugador y entrenador de gateball, no aprendidas; su calidad depende de esa experiencia subjetiva.
- El fitness es ruidoso y el número de generaciones es limitado (24), por lo que el margen de mejora con más entrenamiento es incierto.
- La tabla `attackTable.json` es precalculada para una rejilla concreta de distancias, ángulos y potencias; fuera de esa rejilla la precisión puede degradarse.
- El agente asume un modelo de error de ejecución concreto; con jugadores reales de habilidad muy distinta el rendimiento puede diferir del reportado.
- Sin descargas ni likes en Hugging Face: no hay validación externa de la comunidad.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Riesgo de sobreajuste a las semillas y escenarios por defecto de las herramientas del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ckomiya/saihai-gateball
- Repositorio GitHub: https://github.com/ckomiya/saihai-gateball
- Historial de entrenamiento (TRAINING.md, en español): https://github.com/ckomiya/saihai-gateball/blob/main/TRAINING.md
- README en español: https://huggingface.co/ckomiya/saihai-gateball/blob/main/README.es.md
- Referencia de baseline y comandos (CLAUDE.md): https://github.com/ckomiya/saihai-gateball/blob/main/CLAUDE.md
