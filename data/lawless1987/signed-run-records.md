# Lawless1987/signed-run-records

## Resumen

`Lawless1987/signed-run-records` no es un modelo de lenguaje, sino un paquete de registros de ejecución (run records) publicado en Hugging Face como repositorio de datos y scripts. Contiene 156 ficheros que documentan las ejecuciones internas de un "signed-RUN reproduction packet", desde la versión 1 hasta la 2.4, junto con las ejecuciones de terceros enlazadas desde el gist público. El autor es Lawless1987 y el contenido fue generado por Claude (un modelo de IA) bajo la dirección de Lawrence, mediante el script `build_records_extract.py` incluido en el propio repositorio.

El propósito declarado es permitir que cualquier persona verifique los resúmenes publicados contra lo que imprimieron las ejecuciones originales. Los registros provienen del repositorio privado de la Mutual Benefit Collective, en el commit `99befe973b80ae3fd12f6454e44cc0f8c06dd876`, carpeta `reviews/signed-run-packet-2026-11-17/`. Como ese repositorio es privado, el commit no puede comprobarse externamente.

El paquete está archivado en Zenodo (DOI 10.5281/zenodo.24697976) desde el 30 de noviembre de 2026, con el estado del repositorio en el commit `13fac21`. No se trata, por tanto, de un modelo entrenado ni de un artefacto de inferencia: es documentación reproducible de un sistema multiagente con puerta ética en la ruta de transacción, denominado "covenant".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; es un paquete de registros y scripts) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (ficheros JSON, TXT, Python y Markdown; no hay pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado ni pesos. Su "arquitectura" es la de un paquete de datos reproducible compuesto por 156 ficheros organizados en `runs/` (una carpeta por ejecución con `environment.json`, `results.json`, `summary.txt`, `workers_raw.json` y la salida de consola), `packet/` (versión 1), `packet-v2/` (versión 2.4), `CHANGES.md`, `READINESS.md` y `publish/`. Incluye además los scripts `build_records_extract.py`, `test_build_records_extract.py` y `verify_sanitized.py`, junto con un flujo de GitHub Actions (`.github/workflows/verify.yml`) que ejecuta las comprobaciones en cada push.

El proceso de saneado está documentado con precisión: de los 156 ficheros, 48 son copias byte a byte de los originales y en los otros 108 se aplicaron exactamente estas sustituciones: 221 reemplazos de la carpeta temporal por sesión por `<temp>`, 894 del nombre de usuario de Windows por `<user>`, 185 de la carpeta home de WSL por `<user>`, 198 de una dirección del tailnet propio por `<withheld tailnet address>` y 1 eliminación del apellido del operador en el README del paquete v1. `SANITIZED.json` lista cada fichero con el hash git blob del original, el sha256 de esta copia y los reemplazos aplicados. Se conservan a propósito las cadenas de plataforma, la versión de Python, el tipo de máquina, `127.0.0.1`, la dirección de fixture `100.127.255.254`, el rango `100.64.0.0` y el nombre Tetsu.

## Capacidades

- Documentar y hacer verificable el resultado de ejecuciones de un sistema multiagente ("covenant") con puerta ética en la ruta de transacción.
- Permitir la comprobación de resúmenes publicados (`RUNS_SUMMARY.md`) contra la salida de consola de cada ejecución.
- Ofrecer trazabilidad mediante hashes git blob y sha256 por fichero, con verificación automatizada en CI.
- Servir como material de reproducción para terceros que quieran ejecutar el paquete en su propia máquina.
- Incluir el script de saneado con sus pruebas y la lógica de comprobación previa en memoria antes de escribir.
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni soporte multilingüe: no es un modelo.

## Casos de uso

- Auditoría de reproducibilidad: un investigador descarga el paquete y compara `SANITIZED.json` con los ficheros para confirmar que las sustituciones declaradas son las únicas aplicadas.
- Verificación de integridad en CI: el flujo `verify.yml` ejecuta `verify_sanitized.py` y `test_build_records_extract.py` en cada push, de modo que cualquier alteración posterior rompe la build.
- Revisión de un sistema multiagente con gobernanza: el paquete documenta el comportamiento de "covenant" y su puerta ética, útil para quien evalúe arquitecturas de agentes con restricciones éticas en la transacción.
- Reproducción independiente: un tercero puede ejecutar `packet-v2/run_packet.py` en su máquina y contrastar `expected.json` con su propia salida, que es la comprobación que no depende del autor.
- Docencia sobre publicación responsable de datos: el paquete ejemplifica cómo documentar un saneado (qué se cambió, cuántas veces, con qué hash) sin exponer información del operador.
- Trazabilidad de artefactos científicos: el archivo en Zenodo con DOI permite citar un estado concreto e inmutable del repositorio en una publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene métricas de rendimiento de modelos; sus "resultados" son los registros de ejecución del sistema covenant, no comparables con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No requiere GPU ni VRAM: no hay inferencia de modelo.
- Requisitos reales: Python (la versión concreta figura en cada `environment.json` y en la salida de consola) y git para clonar el repositorio.
- `build_records_extract.py` lee un repositorio git, por lo que no puede ejecutarse tal cual sobre esta copia; está incluido como documentación de lo que se sustituyó.
- `verify_sanitized.py` y `test_build_records_extract.py` se ejecutan en CPU y son ligeros (recomputan sha256 y ejecutan pruebas).
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque este repositorio no es un modelo de lenguaje, sino un paquete de registros de ejecución y scripts de verificación. La comparación relevante sería con otros paquetes de reproducibilidad de sistemas multiagente, y no se dispone de datos de esos artefactos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que la copia muestra lo que dicen sus registros, no que sean ciertos: no verifica que las ejecuciones ocurrieran como se registraron ni que los registros estén completos.
- El commit de origen (`99befe973b80ae3fd12f6454e44cc0f8c06dd876`) pertenece a un repositorio privado y no puede comprobarse desde fuera.
- 108 de los 156 ficheros no son byte a byte los originales; para ellos la comprobación posible es contra las reglas de sustitución, no contra el hash del original.
- El commit `13fac21` archivado en Zenodo no incluye los cambios posteriores, como el párrafo añadido el 2026-12-06 sobre el script.
- La licencia no está declarada en la información disponible, por lo que el uso comercial queda sin marco explícito.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas porque no es un modelo generativo.
- Riesgo de confusión: el repositorio se aloja en Hugging Face, pero no debe tratarse como un modelo descargable ni cargarse con bibliotecas de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lawless1987/signed-run-records
- Gist del paquete: https://gist.github.com/LAWLESS1987/79d125f515a2a90556acbde557ae9c57
- Archivo en Zenodo: https://doi.org/10.5281/zenodo.24697976
- Repositorio de registros en GitHub: https://github.com/LAWLESS1987/signed-run-records
- Núcleo gobernado "covenant": https://huggingface.co/Lawless1987/covenant
