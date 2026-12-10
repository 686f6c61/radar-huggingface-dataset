# certen/DrC-Decision-3.8-27B

## Resumen

DrC-Decision-3.8-27B es un modelo de decisión neuro-simbólico desarrollado por certen, construido sobre el checkpoint cuantizado a 4 bits `mlx-community/Qwen3.8-27B-4bit` y empaquetado en formato MLX para Apple Silicon. No es un modelo de generación de texto al uso: se trata de un cabezal de decisión que mapea estados estructurados, contexto en lenguaje natural y fotogramas RGB en bruto a elecciones discretas de acción calibradas, con capacidad de abstención segura cuando falta evidencia o esta es contradictoria. El autor reporta `0.0%` de violaciones de restricciones en sus evaluaciones internas y una latencia mediana inferior al milisegundo en Apple Silicon.

El modelo resuelve un problema concreto: la selección de acciones sujetas a restricciones duras en entornos de producción (enrutamiento de flujos de trabajo, deducción de restricciones, estrategia por turnos), donde un LLM generativo puede violar reglas de negocio. La propuesta es separar la deliberación (delegada al modelo companion `certen/DrC-Think-3.8-27B`) de la decisión final, que se ejecuta en este checkpoint compacto con garantías de cumplimiento de restricciones.

Es relevante ahora por su enfoque de portabilidad verificada: el autor declara paridad ONNX Runtime con una diferencia absoluta máxima de `2.19e-5` y una latencia mediana de `0.19 ms` en CPU, lo que permite desplegar la capa de decisión fuera del ecosistema Apple. El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto muy reciente y sin validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro-simbólica sobre base transformer (Qwen3.8-27B-4bit); cabezal de decisión con formato de pesos propio DrC |
| Parametros totales | no disponible (el modelo base es de 27B; el checkpoint DrC usa formato compacto `drc_model.safetensors`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (heredada del modelo base `mlx-community/Qwen3.8-27B-4bit`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`config.json` + `drc_model.safetensors`), formato MLX; exportación ONNX verificada por el autor |

## Arquitectura y entrenamiento

La arquitectura combina un componente neuronal (el transformer Qwen3.8-27B cuantizado a 4 bits, cargado solo cuando se solicita codificación de texto libre) con un componente simbólico que impone restricciones duras sobre las acciones candidatas. El checkpoint no es cargable con `mlx_lm.load` como LLM de generación de texto independiente: requiere el runtime DrC, que gestiona la selección entre acciones de aridad variable, la calibración de confianza y la abstención segura.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El autor menciona evaluación sobre conjuntos propios (enrutamiento de flujos de trabajo con restricciones no vistas, casos límite, Sudoku 9x9 y estrategia por turnos), pero no detalla el proceso de entrenamiento. La innovación técnica destacable es la separación entre deliberación y decisión, junto con la verificación de portabilidad a ONNX Runtime con paridad numérica declarada.

## Capacidades

- Selección entre acciones candidatas de aridad variable con confianza calibrada.
- Abstención segura cuando falta evidencia requerida o esta es conflictiva.
- Procesamiento de estado estructurado como entrada principal.
- Procesamiento de contexto en lenguaje natural mediante el modelo base Qwen3.8-27B-4bit.
- Procesamiento de fotogramas RGB en bruto a través del runtime DrC (modalidad multimodal).
- Cumplimiento de restricciones duras con tasa de violación declarada del `0.0%`.
- Ejecución local en Apple Silicon en menos de 1 ms (entrada estructurada) y menos de 0.2 ms en CPU vía ONNX.
- Razonamiento multi-paso delegado al modelo companion `certen/DrC-Think-3.8-27B` (no incluido en este checkpoint).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Enrutamiento de incidencias de seguridad: el modelo recibe el contexto del incidente, las opciones de equipo a escalar y las restricciones (por ejemplo, no cerrar automáticamente incidencias críticas), y selecciona la acción válida o se abstiene. Es adecuado porque garantiza el cumplimiento de restricciones duras con latencia sub-milisegundo.
- Automatización de triaje en atención al cliente: dado un estado estructurado del ticket y las colas disponibles, decide la derivación correcta respetando reglas de negocio, con abstención cuando la información es insuficiente.
- Deducción de restricciones en solucionadores de puzzles: el autor reporta `99.3%` en Sudoku 9x9 (`N=140`), lo que lo hace apto para validación de tableros y motores de sugerencias en juegos de lógica.
- Agentes de estrategia por turnos: con `100.0%` de optimalidad y regret `0.0000` en `N=62`, y primer puesto en un torneo de 40 partidas (WHR `1657.3`), puede integrarse como política de decisión en juegos de mesa digitales o simuladores tácticos.
- Guardarraíl de decisión en pipelines de CI/CD: actuar como capa final que valida si una acción automatizada (despliegue, rollback, cierre de incidencia) cumple las políticas antes de ejecutarse, con portabilidad ONNX para entornos Linux.
- Sistemas de control con percepción visual: al aceptar fotogramas RGB, puede emplearse en robótica ligera o automatización industrial donde la decisión debe tomarse en menos de un milisegundo.
- Enrutamiento de flujos de trabajo con restricciones no vistas: el autor reporta `98.6%` (`142/144`) en un conjunto de evaluación con restricciones no presentes en entrenamiento, útil para orquestadores de procesos empresariales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark / modalidad | Texto | Estructurado | Tasa de violación | Latencia mediana (p50) |
|---|---|---|---|---|
| Enrutamiento de flujos, restricciones no vistas (N=144) | 98.6% (142/144) | 98.6% (142/144) | 0.0% | 0.48 ms (estructurado) |
| Enrutamiento de flujos, casos límite (N=8) | 87.5% (7/8) | 100.0% (8/8) | 0.0% | 0.47 ms (estructurado) |
| Sudoku 9x9, deducción de restricciones (N=140) | 99.3% (139/140) | 99.3% (139/140) | 0.0% | 0.49 ms (estructurado) |
| Estrategia por turnos, regret táctico (N=62) | — | 100.0% óptimo (regret 0.0000) | 0.0% | 0.51 ms |
| Estrategia por turnos, torneo en vivo (40 partidas) | — | Puesto 1, WHR 1657.3 / Elo 1654.5 (72.5% WR) | 0.0% | 0.50 ms |
| Paridad ONNX multiplataforma | — | Diferencia absoluta máx. 2.19e-5 (< 1e-4) | — | 0.19 ms (CPU) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el modelo base es de 27B en 4 bits, lo que sitúa la carga del codificador de texto libre en el rango de 15-18 GB aproximadamente, aunque el checkpoint DrC en sí es de formato compacto y el repo reporta 0.0 GB de tamaño.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) para la ruta MLX nativa; cualquier CPU x86 para la ruta ONNX Runtime.
- Cabe en GPU de consumo: sí, siempre que se disponga de memoria suficiente para el modelo base de 27B en 4 bits (aproximadamente 16 GB); la ruta estructurada y la de CPU no requieren GPU.
- Opciones de despliegue: runtime DrC propietario (requerido), MLX en Apple Silicon, ONNX Runtime en CPU.
- Latencia y throughput: mediana de 0.48-0.51 ms en Apple Silicon para entradas estructuradas y 0.19 ms en CPU vía ONNX, según el autor. Throughput no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de decisión neuro-simbólica en la información proporcionada. Como referencia del modelo base:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DrC-Decision-3.8-27B | 27B (base), cabezal compacto | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-4bit (base) | 27B | no disponible | no disponible | Hugging Face (mlx-community) |
| DrC-Think-3.8-27B (companion) | 27B (base) | no disponible | no disponible | Hugging Face (certen) |

## Limitaciones y advertencias

- No es un LLM de generación de texto: no puede cargarse con `mlx_lm.load` ni usarse como modelo conversacional estándar.
- Requiere el runtime DrC, que no se distribuye en el repositorio de Hugging Face según la información disponible; sin él, el checkpoint es inutilizable.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; el modelo tiene 0 descargas y 0 likes.
- El conjunto de evaluación de casos límite es muy reducido (`N=8`), lo que limita la significación estadística.
- No se dispone de información sobre sesgos, riesgo de alucinación en la codificación de texto libre ni comportamiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime DrC puede imponer restricciones adicionales no documentadas.
- La ruta MLX está limitada a Apple Silicon; el despliegue en otros entornos exige la exportación ONNX, cuya paridad solo está verificada por el autor.
- No se especifica la longitud de contexto soportada, lo que impide evaluar su idoneidad para contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/certen/DrC-Decision-3.8-27B
- Modelo companion (razonamiento deliberativo): https://huggingface.co/certen/DrC-Think-3.8-27B
- Modelo base: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
