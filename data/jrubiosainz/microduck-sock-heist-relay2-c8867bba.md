# jrubiosainz/microduck-sock-heist-relay2-c8867bba

## Resumen
`microduck-sock-heist-relay2-c8867bba` es una política para robótica simulada desarrollada por el usuario jrubiosainz y publicada en Hugging Face bajo la librería `microduck`. Se trata de un remix de políticas previas (DenRakEiw/microduck-sockrates-v10-4608, DenRakEiw/microduck-sockrates-v8-4612 y alinalabaz/microduck-sock-heist-tape-v14) que no introduce entrenamiento ni pesos propios: reproduce las acciones registradas por otros jugadores sobre los cinco arranques oficiales de la prueba "6 m Sock Heist" de Microduck Arena.

El artefacto se distribuye en formato ONNX y su cometido es exclusivamente competitivo dentro de la simulación: no es un controlador para un robot físico ni un caminante generalista, tal como advierte el propio autor. Su relevancia práctica es limitada pero útil como referencia reproducible: documenta un tiempo medio de 4,609 s sobre los cinco arranques, verificado dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con un SHA-256 de política fijado.

La ficha refleja que se trata de un modelo de nicho, sin licencia declarada por las fuentes originales, por lo que su uso productivo fuera de la Arena no está respaldado por términos claros.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control en formato ONNX para Microduck Arena; no se describe arquitectura de red) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en ONNX; sin cuantizaciones documentadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Librería | microduck |
| Modelos base | DenRakEiw/microduck-sockrates-v10-4608, DenRakEiw/microduck-sockrates-v8-4612, alinalabaz/microduck-sock-heist-tape-v14 |
| Tamaño del repositorio | 0.0 GB (según metadatos de Hugging Face) |
| SHA-256 de la política | c8867bba696ee0b98919fe3f271467f9d276a958c8317708c4d7de00d2498f2f |
| Entorno de verificación | Linux x86_64, runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento
No hay información disponible sobre la arquitectura interna de la política (tipo de red, capas, dimensiones de entrada/salida ni parámetros). El autor indica explícitamente que no entrena nada nuevo: los cinco recorridos provienen de políticas publicadas por terceros (DenRakEiw, con referencias a trabajos de dafrost22, alinalabaz y rumezhak) y se reproducen sin modificar. La idea de búsqueda por vecino más cercano (nearest-row lookup) sigue el enfoque de a1rb4Ck/microduck-heist.

Por tanto, no se documentan datos de entrenamiento, número de tokens, composición del dataset, ni procesos de RLHF o DPO. El artefacto se limita a replays de acciones registradas sobre los cinco arranques oficiales, con un tiempo medio de 4,609 s (4,495 s, 4,920 s, 4,485 s, 4,490 s y 4,655 s para los seeds 1 a 5). El repositorio incluye un recibo de ejecución (`x86-replay-receipt.json`) y ficheros `NOTICE` que fijan cada fuente a su revisión exacta.

## Capacidades
- Replay determinista de acciones para la prueba "6 m Sock Heist" de Microduck Arena en sus cinco arranques oficiales.
- Ejecución en simulación mediante ONNX Runtime sobre MuJoCo.
- Reproducibilidad verificada: el autor reporta dos ejecuciones con idénticos tiempos y traza.
- No es un controlador para robots físicos.
- No es un caminante generalista ni admite comandos fuera de los recorridos registrados.
- No dispone de generación de texto, visión, tool calling, capacidades de agente ni soporte multilingüe.
- No tiene "thinking mode", audio ni otras capacidades cognitivas.

## Casos de uso
- Verificación reproducible de la Arena: ejecutar la política con el runner 5 en Linux x86_64 y comparar los tiempos (media 4,609 s) contra el recibo `x86-replay-receipt.json` para validar que el entorno de simulación converge.
- Referencia de baselines en la competición: utilizar sus cinco tiempos por seed como cota objetiva frente a nuevas políticas que se presenten a "6 m Sock Heist".
- Reproducción de resultados de terceros: al conservar sin cambios los replays de DenRakEiw, permite auditar el desempeño documentado en las tarjetas originales sin reentrenar nada.
- Integración en pipelines de benchmarking de Microduck Arena: cargar el ONNX en un script con MuJoCo y ONNX Runtime para evaluar de forma automatizada la estabilidad del entorno (dependencias fijadas: numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Estudio de métodos de búsqueda por vecino más cercano aplicados a políticas de locomoción: el artefacto ilustra la técnica empleada en a1rb4Ck/microduck-heist y sirve como caso de comparación bibliográfica.
- Archivo y trazabilidad de créditos: el `NOTICE` y la lista `CREDITS` documentan revisión exacta y autoría de cada aportación, útil para citar correctamente los orígenes en publicaciones o informes internos.
- Pruebas de regresión de nuevas versiones del runner o de las dependencias: ejecutar el replay antes y después de un cambio y comprobar que los tiempos se mantienen.

## Benchmarks y rendimiento

| Seed | Tiempo (s) | Fuente |
|---|---:|---|
| 1 | 4,495 | DenRakEiw/sockrates-v10-4608 |
| 2 | 4,920 | DenRakEiw/sockrates-v10-4608 |
| 3 | 4,485 | DenRakEiw/sockrates-v10-4608 |
| 4 | 4,490 | DenRakEiw/sockrates-v10-4608 |
| 5 | 4,655 | DenRakEiw/sockrates-v8-4612 |
| Media | 4,609 | — |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. No hay comparación de rendimiento frente a políticas alternativas dentro de la información proporcionada.

## Requisitos de hardware
- No se indica VRAM necesaria; el repositorio pesa 0,0 GB según los metadatos de Hugging Face y la política se empaqueta en ONNX.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 u otras) ni si cabe en GPUs de consumo.
- Entorno verificado: Linux x86_64, con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; no se menciona aceleración GPU.
- Opciones de despliegue: exclusivamente el runner 5 de Microduck Arena sobre ONNX Runtime y MuJoCo; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma separada; únicamente se publican los tiempos totales por seed de la prueba simulada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-sock-heist-relay2-c8867bba | Replay ONNX | "6 m Sock Heist", 5 arranques | Media 4,609 s | No disponible | Hugging Face |
| DenRakEiw/microduck-sockrates-v10-4608 | Política base | Misma prueba (origen de seeds 1 a 4) | Origen de las trazas reproducidas aquí | No disponible | Hugging Face |
| DenRakEiw/microduck-sockrates-v8-4612 | Política base | Misma prueba (origen de seed 5) | Origen de la traza reproducida aquí | No disponible | Hugging Face |
| alinalabaz/microduck-sock-heist-tape-v14 | Política base | Misma prueba (citada como fuente) | No disponible | No disponible | Hugging Face |
| a1rb4Ck/microduck-heist | Referencia técnica | Búsqueda por vecino más cercano | No disponible | No disponible | Hugging Face |

Las políticas base están relacionadas con este remix como orígenes de los replays; no se dispone de datos independientes de rendimiento para ellas más allá de los tiempos aquí reproducidos.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles. No se documenta análisis de sesgo.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de interpretar los replays como comportamiento generalizable cuando solo cubren cinco arranques fijados.
- Limitación de contexto: la política no es un caminante generalista ni responde a comandos; únicamente reproduce acciones registradas sobre los arranques oficiales.
- No es un controlador válido para un robot real; su uso fuera de la simulación no está respaldado.
- Licencia: las fuentes originales no declaran licencia y el autor indica que no re-licencia el trabajo ajeno; se aplican los Términos de Servicio de Hugging Face ("Your Content") y no consta que se haya pedido permiso a los autores citados, que pueden objetar abriendo una discusión en el repositorio. El uso comercial queda por tanto sin cobertura clara.
- Entorno de referencia muy concreto (runner 5, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); otros entornos pueden alterar los tiempos y, por tanto, la reproducibilidad.
- Fecha de creación y actualización muy recientes (diciembre de 2026) y cero descargas y cero likes, lo que implica ausencia de validación externa.
- El tamaño del repositorio figura como 0,0 GB en los metadatos, por lo que conviene verificar el contenido real antes de integrarlo en pipelines.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay2-c8867bba
- Modelo base DenRakEiw/microduck-sockrates-v10-4608: https://huggingface.co/DenRakEiw/microduck-sockrates-v10-4608
- Modelo base DenRakEiw/microduck-sockrates-v8-4612: https://huggingface.co/DenRakEiw/microduck-sockrates-v8-4612
- Modelo base alinalabaz/microduck-sock-heist-tape-v14: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v14
- Referencia técnica a1rb4Ck/microduck-heist: https://huggingface.co/a1rb4Ck/microduck-heist
- Recibo de ejecución citado en la model card: archivo `x86-replay-receipt.json` del repositorio
- Ficheros de atribución: `NOTICE` y `CREDITS` del repositorio
- No se han identificado papers, blogs ni demos adicionales en la información proporcionada.
