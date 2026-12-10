# certen/DrC-Decision-3.5-9B

## Resumen

DrC-Decision-3.5-9B es un modelo de decisión neuro-simbólico desarrollado por certen, distribuido en formato MLX para Apple Silicon y construido sobre el modelo base mlx-community/Qwen3.5-9B-4bit. No es un LLM generativo al uso: se trata de un checkpoint de pesos compacto (config.json más drc_model.safetensors) que mapea estados estructurados, texto en lenguaje natural y fotogramas RGB a elecciones discretas de acción calibradas, con capacidad de abstención segura cuando falta evidencia o esta resulta contradictoria.

El modelo resuelve el problema de la toma de decisiones automatizada bajo restricciones duras, priorizando la ausencia de violaciones de restricciones (el autor reporta 0,0 por ciento de violaciones) sobre la cobertura. La componente de texto libre se delega en Qwen3.5-9B-4bit, que solo se carga cuando se solicita codificación de lenguaje natural; el resto del pipeline es un runtime propio de certen que no es cargable con mlx_lm.load como LLM de generación de texto independiente.

Es relevante ahora por su enfoque en latencias sub-milisegundo (0,48 ms en modo estructurado, 0,17 ms en CPU vía ONNX Runtime) y por su portabilidad verificada entre plataformas, lo que lo sitúa en el nicho de agentes de decisión locales y sistemas de enrutamiento con garantías de cumplimiento. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto reciente y poco contrastado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro-simbólica sobre base Qwen3.5-9B-4bit (MLX); checkpoint de decisión con runtime propio DrC |
| Parametros totales | 9B (modelo base Qwen3.5-9B-4bit); el checkpoint DrC es de formato compacto, tamaño exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (heredada del modelo base mlx-community/Qwen3.5-9B-4bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (drc_model.safetensors) más config.json; requiere runtime DrC; no cargable con mlx_lm.load |

## Arquitectura y entrenamiento

La arquitectura combina un componente neuro-simbólico de decisión con el modelo lingüístico Qwen3.5-9B en cuantización de 4 bits como codificador de texto libre. El checkpoint DrC se distribuye en un formato de pesos compacto propio (config.json más drc_model.safetensors) que se ejecuta mediante el runtime de certen, el cual gestiona la selección entre acciones candidatas de aridad variable, la calibración de confianza y la abstención segura. La entrada puede ser estado estructurado, contexto en texto libre (codificado por Qwen3.5-9B-4bit) o píxeles RGB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la separación entre el razonamiento lingüístico (delegado al modelo base) y la capa de decisión con verificación de restricciones, junto con la portabilidad verificada a ONNX Runtime con una diferencia absoluta máxima de 3,53e-5 (por debajo de 1e-4) y una latencia mediana en CPU de 0,17 ms. El autor menciona modelos complementarios (DrC-ILP-3.5-9B para verificación de restricciones en lenguaje natural y DrC-Think-3.5-9B para razonamiento deliberativo multi-paso).

## Capacidades

- Selección entre acciones candidatas de aridad variable con confianza calibrada.
- Abstención segura cuando falta evidencia requerida o esta resulta conflictiva.
- Procesamiento de estado estructurado como entrada principal de decisión.
- Procesamiento de contexto en texto libre mediante el modelo base Qwen3.5-9B-4bit.
- Procesamiento de entrada visual en píxeles RGB a través del runtime DrC.
- Ejecución local en Apple Silicon con latencia inferior a 1 ms en modo estructurado.
- Ejecución portable en CPU vía ONNX Runtime con latencia inferior a 0,2 ms.
- Verificación de restricciones duras con reporte de 0,0 por ciento de violaciones en los benchmarks del autor.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Enrutamiento de flujos de trabajo con restricciones: el modelo selecciona entre acciones candidatas (por ejemplo, escalar a un equipo concreto o abstenerse) respetando restricciones duras como no cerrar automáticamente incidencias críticas, con latencia de 0,48 ms que permite integrarlo en bucles de decisión de alta frecuencia.
- Gestión de incidentes de seguridad: dado un contexto estructurado y un conjunto de opciones de escalado, el modelo elige la acción válida o se abstiene cuando los logs de diagnóstico están incompletos, tal como ilustra el ejemplo de la model card.
- Deducción de restricciones tipo Sudoku 9x9: el benchmark reportado (99,3 por ciento de acierto en 140 casos) sugiere uso en solucionadores de restricciones discretas donde se requiere garantía de no violación.
- Estrategia por turnos: el benchmark de regret táctico (100 por ciento de decisiones óptimas, regret 0,0000, en 62 casos) indica adecuación para agentes de juego por turnos o planificación táctica con recompensa medible.
- Decisión local en dispositivos Apple Silicon: al ejecutarse en menos de 1 ms y requerir el runtime DrC, encaja en aplicaciones macOS/iOS que necesiten clasificación de acciones sin conexión ni llamadas a la nube.
- Despliegue portable en CPU: la paridad ONNX verificada (3,53e-5 de diferencia máxima) permite llevar la misma lógica de decisión a servidores sin GPU con latencia de 0,17 ms.
- Filtrado previo en pipelines de agentes: puede actuar como capa de salvaguarda que valida o rechaza acciones propuestas por un LLM mayor antes de ejecutarlas, aprovechando su abstención calibrada.

## Benchmarks y rendimiento

| Benchmark / modalidad | Texto | Estructurado | Tasa de violación | Latencia mediana (p50) |
|---|---|---|---|---|
| Enrutamiento de flujos, restricciones no vistas (N=144) | 98,6 % (142/144) | 98,6 % (142/144) | 0,0 % | 0,48 ms (estructurado) |
| Enrutamiento de flujos, casos límite (N=8) | 100,0 % (8/8) | 100,0 % (8/8) | 0,0 % | 0,47 ms (estructurado) |
| Deducción de restricciones Sudoku 9x9 (N=140) | 99,3 % (139/140) | 99,3 % (139/140) | 0,0 % | 0,49 ms (estructurado) |
| Estrategia por turnos, regret táctico (N=62) | — | 100,0 % óptimo (regret 0,0000) | 0,0 % | 0,51 ms |
| Estrategia por turnos, torneo en vivo (40 partidas) | — | Puesto 1, WHR 1657,3 / Elo 1654,5 (72,5 % victorias) | 0,0 % | 0,50 ms |
| Paridad ONNX entre plataformas | — | Diferencia absoluta máxima 3,53e-5 (< 1e-4) | — | 0,17 ms (CPU) |

Estos resultados proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: el checkpoint DrC es de formato compacto y el tamaño del repositorio figura como 0,0 GB, por lo que el componente de decisión tiene huella mínima; el modelo base Qwen3.5-9B-4bit solo se carga cuando se solicita codificación de texto libre, y en cuantización de 4 bits requeriría aproximadamente 5-6 GB (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: Apple Silicon (requisito del runtime MLX); ejecución en CPU vía ONNX Runtime para el componente de decisión.
- Cabe en GPU de consumo: sí para el componente de decisión; el modelo base de 9B en 4 bits requiere una GPU con al menos 8 GB de memoria unificada o VRAM.
- Opciones de despliegue: runtime DrC propietario del autor sobre MLX; exportación a ONNX Runtime; no es compatible con vLLM, llama.cpp, Ollama ni TGI para el checkpoint de decisión, y no es cargable con mlx_lm.load.
- Latencia y throughput: 0,48 ms de mediana en modo estructurado sobre Apple Silicon y 0,17 ms de mediana en CPU vía ONNX; no se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DrC-Decision-3.5-9B | 9B (base) + checkpoint DrC | No disponible | Decisión neuro-simbólica con abstención | Apache 2.0 | Hugging Face, requiere runtime DrC |
| DrC-ILP-3.5-9B (certen) | 9B (base) | No disponible | Verificación de restricciones en lenguaje natural | No disponible | Hugging Face |
| DrC-Think-3.5-9B (certen) | 9B (base) | No disponible | Razonamiento deliberativo multi-paso | No disponible | Hugging Face |
| Qwen3.5-9B-4bit (mlx-community) | 9B | No disponible | LLM generativo de propósito general | No disponible | Hugging Face |

Los dos modelos complementarios del mismo autor son las alternativas más directas dentro de la familia DrC; no se dispone de datos de benchmarks comparativos frente a modelos de decisión de terceros.

## Limitaciones y advertencias

- El checkpoint no es un LLM de generación de texto: requiere el runtime DrC y no se carga con mlx_lm.load, lo que limita su integración a ecosistemas que no adopten dicho runtime.
- El modelo base está cuantizado a 4 bits, lo que puede degradar la codificación de texto libre frente a versiones de mayor precisión.
- Todos los benchmarks proceden del autor y no cuentan con verificación independiente; el repositorio registra 0 descargas y 0 likes, por lo que la validación comunitaria es nula.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento, lo que impide evaluar riesgos de sesgo.
- No se especifican los idiomas soportados; el ejemplo de la model card está en inglés, por lo que el rendimiento en castellano es desconocido.
- No se documenta la longitud de contexto, lo que dificulta planificar su uso con entradas largas.
- La licencia Apache 2.0 permite uso comercial, pero el runtime DrC necesario para ejecutar el checkpoint podría tener condiciones propias no detalladas en la información disponible.
- La abstención segura reduce el riesgo de acciones incorrectas, pero puede aumentar la tasa de no-decisión en escenarios con evidencia ambigua.
- No se reportan capacidades de tool calling, agentes multi-paso ni visión más allá de la mención de entrada RGB, por lo que no deben asumirse.

## Enlaces

- [Hugging Face: certen/DrC-Decision-3.5-9B](https://huggingface.co/certen/DrC-Decision-3.5-9B)
- [Modelo complementario: certen/DrC-ILP-3.5-9B](https://huggingface.co/certen/DrC-ILP-3.5-9B)
- [Modelo complementario: certen/DrC-Think-3.5-9B](https://huggingface.co/certen/DrC-Think-3.5-9B)
- [Modelo base: mlx-community/Qwen3.5-9B-4bit](https://huggingface.co/mlx-community/Qwen3.5-9B-4bit)
