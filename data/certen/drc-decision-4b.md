# certen/DrC-Decision-4B

## Resumen

DrC-Decision-4B es un modelo compacto de toma de decisiones neuro-simbólico desarrollado por certen, publicado bajo licencia Apache 2.0 y diseñado para ejecutarse en Apple Silicon mediante la librería MLX. No es un modelo de generación de texto al uso: se trata de un cabezal de decisión que se apoya en `mlx-community/Qwen3-4B-4bit` como codificador de lenguaje natural cuando la entrada es texto libre, y que además acepta estados estructurados y fotogramas RGB en bruto. Su salida es una elección discreta entre un conjunto variable de acciones candidatas, con confianza calibrada y capacidad de abstención segura.

El modelo resuelve un problema concreto: la verificación de restricciones duras en la selección de acciones. Frente al Qwen3-4B-4bit original, que acierta en torno al 56-57 % en tareas de enrutamiento de flujos y deducción de Sudoku con una tasa de violación de restricciones del 7,5 %, DrC-Decision-4B declara un 98,6-100 % de acierto y un 0,0 % de violaciones en los benchmarks publicados por el autor. La latencia es de 0,48 ms en modo estructurado, unos 3 ms con píxeles y 117-155 ms cuando se requiere codificación de texto.

La relevancia actual del checkpoint radica en su enfoque híbrido: combina un LLM de 4B parámetros con un runtime simbólico que garantiza el cumplimiento de restricciones, algo especialmente útil en agentes autónomos, control de videojuegos y sistemas de decisión donde una acción prohibida tiene coste real. El repositorio tiene 106 descargas y 0 likes en el momento de la consulta, y su formato de pesos no es cargable directamente con `mlx_lm.load`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro-simbólica sobre base transformer (Qwen3-4B-4bit); cabezal de decisión con formato propio `drc_model.safetensors` |
| Parametros totales | no disponible (el modelo base Qwen3-4B tiene 4B; el cabezal DrC no declara recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (heredada del modelo base `mlx-community/Qwen3-4B-4bit`) |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`config.json` + `drc_model.safetensors`), librería MLX |

## Arquitectura y entrenamiento

La arquitectura es neuro-simbólica: un componente neuronal (el LLM Qwen3-4B-4bit, usado solo cuando se solicita codificación de texto libre) se combina con un componente simbólico que aplica restricciones duras sobre el espacio de acciones candidatas. El checkpoint se distribuye en un formato de pesos compacto propio (`config.json` + `drc_model.safetensors`) y requiere el runtime DrC para su ejecución; no es cargable como LLM de generación de texto estándar con `mlx_lm.load`. El modelo acepta tres modalidades de entrada: estado estructurado, texto en lenguaje natural y fotogramas RGB en bruto (160x144 en los benchmarks).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco detalla innovaciones de decodificación especulativa ni mecanismos de atención lineal. La innovación declarada es la garantía de 0,0 % de violaciones de restricciones mediante el componente simbólico, junto con la latencia sub-milisegundo en modo estructurado.

## Capacidades

- Selección entre acciones candidatas de aridad variable con confianza calibrada.
- Abstención segura cuando falta evidencia o esta es contradictoria.
- Procesamiento de estado estructurado, texto libre (vía Qwen3-4B-4bit) y píxeles RGB en bruto.
- Verificación de restricciones duras con tasa de violación declarada del 0,0 %.
- Deducción de restricciones en dominios tipo Sudoku 9x9.
- Control de estrategia por turnos con métricas de arrepentimiento (regret) táctico.
- Control directo desde píxeles en entornos tipo Game Boy (160x144).
- Ejecución local en Apple Silicon con latencias de 0,48 ms (estructurado), ~3 ms (píxeles) y 117-155 ms (texto).
- No se declara soporte explícito de tool calling, function calling ni modo de razonamiento multi-paso (el autor remite a `certen/DrC-Think-4B` para razonamiento deliberativo).

## Casos de uso

- Enrutamiento de incidencias con restricciones duras: dado un contexto de incidente y un conjunto de equipos candidatos, el modelo elige la acción válida y evita acciones prohibidas (por ejemplo, cerrar automáticamente un ticket crítico), con 0,48 ms de latencia en modo estructurado.
- Verificación de cumplimiento en pipelines de decisión: integrado como guardián simbólico antes de ejecutar una acción, garantiza que ninguna opción viole las restricciones declaradas, algo crítico en entornos regulados.
- Agentes autónomos con abstención segura: cuando la evidencia es incompleta o contradictoria, el modelo devuelve `abstain` en lugar de una acción arriesgada, lo que permite escalar a un humano.
- Control de videojuegos y entornos de píxeles: con entrada RGB 160x144 y ~3 ms por decisión, es adecuado para bucles de control en tiempo real en emuladores o entornos tipo Game Boy.
- Estrategia por turnos: el modelo declara 100 % de optimalidad y 0,0000 de regret táctico en el benchmark de estrategia, lo que lo hace apto para agentes de juego por turnos.
- Asistencia a la decisión en atención al cliente: con codificación de texto vía Qwen3-4B-4bit, puede clasificar la siguiente acción (escalar, derivar, cerrar) respetando políticas de negocio codificadas como restricciones.
- Razonamiento sobre rejillas y puzzles: la deducción de restricciones en Sudoku 9x9 (99,3 % de acierto) sugiere uso en solucionadores y validadores de rompecabezas con reglas estrictas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card:

| Benchmark / modalidad | Baseline (Qwen3-4B-4bit / heurística) | DrC-Decision-4B | Tasa de violación | Latencia p50 |
|---|---|---|---|---|
| Enrutamiento de flujos, restricciones no vistas (N=144) | 56,2 % | 98,6 % (142/144) | 0,0 % | 0,48 ms (estructurado) / 154,4 ms (texto) |
| Enrutamiento de flujos, casos límite (N=8) | 56,2 % | 100,0 % (8/8) | 0,0 % | 0,48 ms / 152,1 ms |
| Deducción de restricciones Sudoku 9x9 (N=140) | 57,5 % (7,5 % violaciones) | 99,3 % (139/140) | 0,0 % | 0,48 ms / 117,3 ms |
| Estrategia por turnos, regret táctico (N=62) | 98,4 % óptimo (heurística) | 100,0 % óptimo (0,0000 regret) | 0,0 % | 0,48 ms |
| Estrategia por turnos, torneo en vivo (24 partidas) | 1568,1 Elo / 62,5 % WR (heurística) | #1 Elo 1589,0 (70,8 % WR) | 0,0 % | 1,11 ms |
| Control desde píxeles RGB 160x144 (69 episodios) | No soportado por el LLM de texto | 87,0 % de victorias | 0,0 % | 3,03 ms |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al heredar la cuantización 4-bit de Qwen3-4B, el componente neuronal requiere del orden de 2-3 GB en memoria unificada, mientras que el cabezal DrC y el runtime simbólico son de tamaño reducido (el repo pesa 0,0 GB según Hugging Face).
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) mediante MLX; no se declara soporte para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no se documenta compatibilidad con RTX 4090 u otras GPU discretas.
- Opciones de despliegue: runtime DrC propietario sobre MLX; no es cargable con `mlx_lm.load` ni se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 0,48 ms p50 en modo estructurado, ~3,03 ms con píxeles y 117-155 ms con codificación de texto (medidos en los benchmarks del autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DrC-Decision-4B | base 4B + cabezal DrC | no disponible | Neuro-simbólico, decisión con restricciones, multimodal | Apache 2.0 | HF, runtime DrC (Apple Silicon) |
| Qwen3-4B-4bit (base) | 4B | no disponible | LLM de texto cuantizado 4-bit | Apache 2.0 | HF, MLX / llama.cpp |
| certen/DrC-ILP-4B | base 4B + cabezal DrC | no disponible | Verificación de restricciones en lenguaje natural | Apache 2.0 | HF |
| certen/DrC-Think-4B | base 4B + cabezal DrC | no disponible | Razonamiento deliberativo multi-paso | Apache 2.0 | HF |

Los tres modelos DrC comparten base Qwen3-4B-4bit y licencia Apache 2.0, y se diferencian en la tarea: decisión, verificación ILP y razonamiento deliberativo. Frente al Qwen3-4B-4bit original, DrC-Decision-4B mejora el enrutamiento de 56,2 % a 98,6 % y elimina las violaciones de restricciones, a costa de requerir un runtime específico y de limitarse a Apple Silicon.

## Limitaciones y advertencias

- No es un LLM de generación de texto: no puede cargarse con `mlx_lm.load` ni usarse como modelo conversacional estándar.
- Requiere el runtime DrC, que no se distribuye en el repositorio de Hugging Face según la información disponible; sin él, el checkpoint no es utilizable.
- Soporte limitado a Apple Silicon (MLX); no hay despliegue documentado en NVIDIA, AMD ni CPU genérica.
- Los benchmarks son autoinformados por el autor y de tamaño reducido (N=8 en casos límite, 24 partidas en torneo, 69 episodios en píxeles); no se han validado de forma independiente.
- No se declaran idiomas soportados ni evaluación multilingüe; el comportamiento fuera del inglés es incierto.
- La model card no documenta sesgos conocidos, riesgos de alucinación ni composición del dataset de entrenamiento.
- La abstención segura depende de que las restricciones se declaren correctamente; restricciones mal especificadas pueden producir decisiones válidas formalmente pero no deseadas.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de información sobre el dataset de entrenamiento impide descartar obligaciones adicionales derivadas del modelo base.
- El tamaño del repo aparece como 0.0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el cabezal es extremadamente compacto; conviene verificar la integridad de la descarga antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/certen/DrC-Decision-4B
- Modelo compañero DrC-ILP-4B: https://huggingface.co/certen/DrC-ILP-4B
- Modelo compañero DrC-Think-4B: https://huggingface.co/certen/DrC-Think-4B
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-4bit
- Librería MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
