# jrubiosainz/microduck-hill-d49-own-policy-9e9856ae

## Resumen

`jrubiosainz/microduck-hill-d49-own-policy-9e9856ae` es una entrada para la prueba de escalada ("Hill Climb") de 1,5 m de Microduck Arena, una competición de robótica simulada. Lo publica el usuario `jrubiosainz` como un repositorio de tipo política (`microduck-policy`), derivado por *fine-tuning* de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`.

El autor indica que la política subyacente se entrenó con refuerzo (PPO) en una copia exacta del simulador de la Arena, partiendo de la red de `dafrost22`, y después se afinó para velocidad en la prueba Sprint de 2 m y en pendientes de 4, 6, 7 y 8 grados. La red tiene dos capas ocultas de 256 unidades y observa altura, velocidad y distancia. El archivo publicado no contiene la política: reproduce las acciones grabadas en los cinco arranques oficiales, con un tiempo medio declarado de 0,694 s.

Es relevante como ejemplo de política de competición reproducible y de tamaño muy reducido, pero debe tratarse como una demo de simulación: el propio autor advierte de que no es un controlador para un robot real ni un caminante general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de tipo perceptrón multicapa con dos capas ocultas de 256 unidades (según la model card; no se especifica el detalle de activaciones ni la capa de salida) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de robótica, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | No disponible |
| Formato de pesos | ONNX (tag `onnx`; política exportada para ejecución con ONNX Runtime) |

## Arquitectura y entrenamiento

Según la model card, la política es una red nueva y más pequeña que la de `dafrost22`, con dos capas ocultas de 256 unidades, y toma como entrada observaciones que incluyen altura, velocidad y distancia. El proceso de entrenamiento descrito consta de tres fases: primero aprendizaje de la marcha a partir de la red incluida en `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`, después optimización de velocidad en la prueba Sprint de 2 m en llano, y finalmente entrenamiento en pendientes de 4, 6 y 7 grados y en los 8 grados del evento. El algoritmo citado es PPO (Proximal Policy Optimization) ejecutado en una réplica exacta del simulador de la Arena.

Un detalle técnico relevante es que el archivo publicado no contiene la política en sí, porque esta requiere velocidad y altura, variables que la Arena no proporciona a las entradas. En su lugar, el archivo reproduce acciones grabadas de la política en los cinco arranques oficiales, que el autor indica haber acelerado mediante su propia búsqueda, incluido el arranque. El autor subraya que no se ha usado ninguna carrera grabada de `dafrost22`, ni total ni parcialmente. El *lookup* por fila más cercana sigue la idea de `a1rb4Ck/microduck-heist`, y el archivo `NOTICE` fija cada fuente a su revisión exacta.

## Capacidades

- Ejecución de una política de locomoción en el simulador de Microduck Arena, específicamente en la prueba Hill Climb de 1,5 m.
- Reproducción determinista de acciones grabadas en los cinco arranques oficiales de la prueba.
- Observación de variables de estado ampliadas: altura, velocidad y distancia, además de las observaciones estándar de la Arena.
- Ejecución mediante ONNX Runtime sobre Linux x86_64 con el *runner* 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Verificación de integridad de la política con SHA-256 (`9e9856ae498f312ff080a7743f3e0be7875d6bcd014b4e670ef8e04597ae195b`) y recibo de reproducción `x86-replay-receipt.json`.
- No soporta generación de texto, tool calling, agentes, capacidades multilingües ni visión.

## Casos de uso

- **Reproducción de resultados de la Arena**: el archivo permite volver a obtener los tiempos declarados en los cinco arranques oficiales con el *runner* 5, lo que sirve para auditar una entrada de competición antes de aceptarla.
- **Punto de partida para experimentos de PPO en robótica simulada**: el autor describe el entrenamiento en tres fases (marcha, velocidad en llano, pendientes de 4 a 8 grados) y la red base está pensada para seguir entrenando desde ella, por lo que sirve como línea base en MuJoCo.
- **Estudio de técnicas de búsqueda sobre traysectorias grabadas**: la mejora de tiempos "incluido el arranque" mediante una búsqueda propia es un caso reproducible para comparar métodos de optimización de acciones sobre políticas fijas.
- **Referencia para pipelines de evaluación con ONNX Runtime**: el recibo de reproducción y el hash de la política permiten integrar la entrada en un *pipeline* de CI que verifique tiempos, trazas e integridad del artefacto.
- **Comparativa de diseños de redes pequeñas en control**: una red de dos capas de 256 unidades con observaciones extra de altura, velocidad y distancia puede usarse como contrapunto frente a redes más grandes en tareas de locomoción simulada.
- **Material docente sobre competiciones de robótica simulada**: el archivo `NOTICE` con revisiones fijadas y la política de no reutilizar grabaciones ajenas documentan un flujo de trabajo con atribución y sin relicenciar fuentes.

## Benchmarks y rendimiento

Único resultado disponible: tiempos declarados por el autor en los cinco arranques oficiales de la prueba Hill Climb de 1,5 m, medidos dos veces en Linux x86_64 con el *runner* 5 de la Arena y con el mismo tiempo y la misma traza.

| Seed | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0,695 | Política propia, grabada y luego acelerada por su búsqueda, arranque incluido |
| 2 | 0,695 | Política propia, grabada y luego acelerada por su búsqueda, arranque incluido |
| 3 | 0,690 | Política propia, grabada y luego acelerada por su búsqueda, arranque incluido |
| 4 | 0,695 | Política propia, grabada y luego acelerada por su búsqueda, arranque incluido |
| 5 | 0,695 | Política propia, grabada y luego acelerada por su búsqueda, arranque incluido |
| Media | 0,694 | Resultado declarado por el autor |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de ningún otro benchmark estándar, por no ser aplicables a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo declara un tamaño de 0,0 GB y se trata de una red de dos capas de 256 unidades con acciones grabadas, por lo que la huella de memoria es muy pequeña.
- GPU recomendadas: no disponible; el autor solo documenta ejecución en Linux x86_64, sin especificar acelerador.
- Cabida en GPU de consumo: no confirmada en la información disponible; por tamaño es plausible ejecutar en CPU, pero no se aportan mediciones.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1 dentro del *runner* 5 de la Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de artefacto.
- Latencia y throughput: no disponibles; solo se publican tiempos de finalización de carrera (0,690-0,695 s) para la tarea concreta.

## Comparativa con modelos similares

| Modelo | Tipo | Red | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-hill-d49-own-policy-9e9856ae` | Política de locomoción simulada para Hill Climb 1,5 m | Dos capas ocultas de 256 | No aplica | Media de 0,694 s en 5 arranques oficiales | No disponible | ONNX en Hugging Face |
| `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` | Política base con red incluida, para seguir entrenando | No disponible | No aplica | No disponible en esta ficha | No disponible (fuentes sin licencia declarada) | Hugging Face |
| `a1rb4Ck/microduck-heist` | Referencia de *lookup* por fila más cercana | No disponible | No aplica | No disponible | No disponible | Hugging Face (citado en `CREDITS`) |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el autor afirma explícitamente que no es un controlador para un robot real.
- No es un caminante general: reproduce acciones grabadas en los cinco arranques oficiales de la prueba Hill Climb de 1,5 m.
- El archivo no contiene la política entrenada, sino una reproducción de sus acciones; no puede reentrenarse ni adaptarse a nuevas condiciones desde el ONNX publicado.
- Dependencia de variables no disponibles en la Arena: la política necesita velocidad y altura que la Arena no entrega a las entradas, lo que motiva el formato de reproducción.
- Licencia no disponible; el autor indica que las fuentes no declaran licencia y que no se relicencia ningún trabajo ajeno, por lo que el uso comercial queda sin garantías legales.
- Atribución y uso de terceros: la model card invita a abrir una discusión si algún autor se opone, y prohíbe reutilizar las carreras grabadas de `dafrost22`.
- Riesgo de sobreajuste a los cinco arranques y al *runner* 5 (MuJoCo 3.10.0, ONNX Runtime 1.24.4): los tiempos publicados están verificados solo en ese entorno.
- Sin datos de idioma, sesgos ni alucinación, por no ser un modelo de lenguaje.
- Repositorio recién creado (0 descargas, 0 *likes*) y sin revisión externa documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-hill-d49-own-policy-9e9856ae
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Referencia de *lookup* por fila más cercana: https://huggingface.co/a1rb4Ck/microduck-heist
- Ficheros citados en la model card (sin URL pública en la información disponible): `x86-replay-receipt.json`, `CREDITS`, `NOTICE`
- SHA-256 de la política: `9e9856ae498f312ff080a7743f3e0be7875d6bcd014b4e670ef8e04597ae195b`
