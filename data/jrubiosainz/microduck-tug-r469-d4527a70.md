# jrubiosainz/microduck-tug-r469-d4527a70

## Resumen
`jrubiosainz/microduck-tug-r469-d4527a70` es una política neuronal en formato ONNX para el torneo Tug of War de Microduck Arena, un entorno de robótica simulado basado en MuJoCo. El modelo no es un LLM ni un sistema de propósito general: es un controlador que genera secuencias de acciones para una simulación de tracción robótica, y el propio autor advierte explícitamente que no sirve como controlador de un robot real.

Se trata de un remix ("search remix") construido a partir de 20 modelos base publicados por jrubiosainz, DenRakEiw, alinalabaz, rumezhak y alexhegit. La contribución del autor es una búsqueda local que ajusta unas pocas acciones al final de cada combate (los primeros 26 pasos de cada episodio quedan intactos) y conserva el cambio solo si la recompensa simulada mejora. El resultado reportado es una media de 169,050896 cm en cinco semillas de rating, con una mejora marginal sobre los modelos de partida.

Su relevancia es acotada: es una entrada de arena de competición con 0 descargas y 0 likes, orientada a la reproducibilidad y a la comparación entre políticas de la comunidad Microduck, no a despliegue productivo. Los pesos ocupan 0,0 GB en el repositorio, por lo que el artefacto es muy pequeño y cabe en cualquier máquina.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (controlador) exportada a ONNX; no disponible el detalle de capas |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (política por episodio; los primeros 26 pasos de cada combate son fijos) |
| Tipos de cuantización | no disponible (formato ONNX; no se documenta cuantización) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia salvo la de alexhegit, Apache-2.0) |
| Formato de pesos | ONNX (con artefactos auxiliares de replay x86-64) |

## Arquitectura y entrenamiento
El repositorio no documenta la arquitectura interna de la red (capas, dimensiones de entrada/salida ni función de pérdida). Lo que sí consta es que el artefacto se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1, y que la política deriva de un merge de 20 modelos base con `base_model_relation: merge`. La política se identifica por el SHA-256 `d4527a70dc63b0b5ab8825c0794ec32acaaa4c62ec92f1b2da84c2481555eedf`.

El «entrenamiento» declarado no es un entrenamiento clásico, sino una búsqueda de acciones supervisada por recompensa en el simulador: se parte del mejor combate publicado para cada semilla, se modifica un número reducido de acciones cerca del final del episodio y se re-ejecuta el combate con el código propio de la arena, aceptando el cambio solo si la puntuación aumenta. La tabla del autor detalla los cinco combates de rating y lo que la búsqueda añade en cada uno: semilla 1, 169,07330 cm (+0,001866 cm); semilla 2, 169,21841 cm (+0,085902 cm); semilla 3, 168,93462 cm (+0,110775 cm); semilla 4, 169,47011 cm (+0,000757 cm); semilla 5, 168,55804 cm (misma puntuación, 25 valores de acción ajustados). El resto de combates, incluidos todos los de copa, se juega con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`. No se menciona RLHF, DPO ni entrenamiento por refuerzo convencional.

## Capacidades
- Generación de secuencias de acciones de control en el simulador Tug of War de Microduck Arena.
- Ejecución reproducible: dos procesos Linux x86-64 independientes en el runner 5 de la arena obtienen los mismos cinco resultados y la misma traza (véase `x86-replay-receipt.json`).
- Ajuste fino local de acciones finales de episodio para maximizar la distancia de tracción.
- Compatibilidad con el ecosistema `microduck` y con el pipeline `robotics` de Hugging Face.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso con agentes.
- No tiene capacidades multilingües ni etiquetas think.
- No es un controlador para robots reales: el autor restringe su uso a simulación.

## Casos de uso
- Benchmark comunitario en Microduck Arena: presentar esta política como entrada del torneo Tug of War y comparar su media de 169,050896 cm frente a otros envíos del ranking.
- Investigación sobre optimización de políticas en simulación: usar el procedimiento de búsqueda local sobre acciones finales como referencia metodológica reproducible para experimentos de hill-climbing guiado por recompensa.
- Reproducción de trazas: validar la coherencia de resultados ejecutando la política en dos procesos x86-64 distintos y comparando trazas, como hace el propio autor con `x86-replay-receipt.json`.
- Estudiar el efecto de los merges de modelos: analizar cómo la combinación de 20 políticas base con un modesto ajuste posterior se traduce en mejoras de centésimas de centímetro.
- Base para experimentos de ajuste: partir de la política cup8 y explorar nuevas modificaciones de acciones con el mismo esquema de aceptación por recompensa.
- Educación en robótica simulada: ilustrar un pipeline completo de política neuronal exportada a ONNX, ejecutada con MuJoCo y ONNX Runtime, con una licencia y créditos que hay que gestionar.
- Integración como componente de prueba en entornos CI que comprueben la estabilidad de MuJoCo u ONNX Runtime frente a una política minimalista y determinista.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son las puntuaciones de combate del torneo Tug of War, recogidas en la model card:

| Combate | Distancia (cm) | Origen | Aporte de la búsqueda |
|---|---|---|---|
| Seed 1 | 169,07330 | DenRakEiw `git-pull-force-v17zs-169009` (169,07144 cm) | +0,001866 cm |
| Seed 2 | 169,21841 | alinalabaz `tug-rating-v66` (169,13251 cm) | +0,085902 cm |
| Seed 3 | 168,93462 | alinalabaz `tug-rating-v69` (168,82384 cm) | +0,110775 cm |
| Seed 4 | 169,47011 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935 cm) | +0,000757 cm |
| Seed 5 | 168,55804 | DenRakEiw `git-pull-force-v17zt-169011` (168,55804 cm) | 0 cm (25 acciones ajustadas) |
| Media | 169,050896 | — | — |

## Requisitos de hardware
- VRAM estimada: muy baja; el repositorio ocupa 0,0 GB y la política es ejecutable en CPU, aunque no se publican cifras exactas de memoria.
- GPU recomendadas: no disponibles; el entorno de referencia es Linux x86-64 en CPU con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 (runner 5 de la arena).
- Cabe en cualquier GPU de consumo y en CPU estándar, dado el tamaño nulo del repositorio.
- Opciones de despliegue: ONNX Runtime (versión documentada 1.24.4) y el paquete `microduck`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado / notas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r469-d4527a70` | Política ONNX, remix de 20 bases | Media 169,050896 cm en 5 semillas | no disponible | ONNX en HF; 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v66` | Política de rating | 169,13251 cm en Seed 2 (base de partida) | no disponible | Pública en HF |
| `alinalabaz/microduck-tug-rating-v69` | Política de rating | 168,82384 cm en Seed 3 (base de partida) | no disponible | Pública en HF |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política de rating | 169,46935 cm en Seed 4 (base de partida) | no disponible | Pública en HF |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política para combates de copa | Juega todos los combates no-rating | no disponible | Pública en HF |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; no hay análisis de comportamiento fuera de la arena.
- Riesgo de alucinación: no aplica en el sentido habitual, pero la política es específica del simulador y producirá acciones sin sentido si se traslada a un robot físico.
- Limitaciones de contexto o idioma: la política no procesa lenguaje ni texto; su entrada depende exclusivamente de las observaciones del entorno Tug of War.
- Restricciones de licencia: la model card declara que, salvo alexhegit (Apache-2.0), las fuentes no especifican licencia; el autor no re-licencia el trabajo ajeno y no pidió permiso previo a los autores. Es un riesgo legal a evaluar para uso comercial o redistribución.
- Caveat de producción: el autor prohíbe explícitamente su uso como controlador de un robot real ("Simulation only", "Not a controller for a real robot").
- La mejora sobre los modelos base es marginal (entre 0 y +0,110775 cm); no debe interpretarse como una mejora sustancial de rendimiento.
- El repositorio tiene 0 descargas y 0 likes en la fecha de creación; no hay evidencia de comunidad ni de mantenimiento.
- El modelo depende de versiones específicas de MuJoCo (3.10.0) y ONNX Runtime (1.24.4); otras versiones pueden alterar los resultados.

## Enlaces
- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r469-d4527a70
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base destacados:
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v66
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v69
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- Artefacto de verificación citado en la model card: `x86-replay-receipt.json` (en el repositorio)
- Artefacto de créditos citado en la model card: `NOTICE` (en el repositorio)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
