# happiness7/recovery-keeper

## Resumen

Recovery Keeper es una herramienta de línea de comandos escrita en Python 3 que permite registrar el estado de trabajos largos (jobs) para poder reanudarlos desde el punto en que se interrumpieron. No es un modelo de lenguaje ni una red neuronal: es una utilidad de gestión de estado que mantiene un libro de registro (`jobs.json`) con el propósito de cada trabajo, la lista de pasos, el estado de cada paso (no iniciado, en curso, completado, en espera) y una nota de reanudación. La publica el autor `happiness7` bajo la marca AIS (AIS Douguten) y se distribuye en Hugging Face como copia gratuita de distribución.

El problema que aborda es concreto: cuando un proceso largo se detiene por un corte de luz, un límite de tiempo, la interrupción de otro trabajo o un cambio de responsable, resulta difícil saber por dónde se iba, lo que lleva a revisar todo de nuevo o a empezar desde cero. La herramienta genera una hoja de reanudación de una sola página con el propósito, los pasos completados, el punto de parada y la siguiente acción.

Es relevante para desarrolladores que orquestan agentes de IA o pipelines de larga duración, ya que el registro externo del progreso mitiga la pérdida de contexto cuando la memoria del agente se comprime. La edición gratuita limita el registro a 10 trabajos; las ediciones de pago (Lite y Full) eliminan ese límite. La herramienta no incluye ningún modelo entrenado, pesos ni arquitectura de aprendizaje automático.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Herramienta CLI en Python 3 (solo biblioteca estándar); no es un modelo neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | en, ja (documentación y manual; la interfaz de comandos es en inglés) |
| Licencia | other (licencia personalizada; ediciones de pago comercializadas aparte) |
| Formato de pesos | no disponible (no hay pesos; el código es `recovery.py`) |

## Arquitectura y entrenamiento

No hay arquitectura de aprendizaje automático ni entrenamiento. Recovery Keeper es un script Python 3 que depende únicamente de la biblioteca estándar, sin instalación adicional más allá del propio intérprete de Python. Persiste el estado en un fichero JSON (`jobs.json`) donde cada entrada contiene título, propósito, lista de pasos, estado por paso y una nota de reanudación (memo). No realiza acceso a red: toda la información permanece en la máquina local.

La herramienta incorpora una validación de privacidad: rechaza registrar entradas cuyo título, propósito, pasos o memo contengan cadenas con formato de dirección de correo electrónico o número de teléfono, de modo que no se almacenan datos personales. La lógica de reanudación es puramente de presentación: agrega el estado y lo muestra en una hoja de reanudación; no ejecuta ni reanuda trabajo de forma automática.

## Capacidades

- Registro de trabajos con título, propósito y lista de pasos mediante el comando `new`.
- Cambio de estado de pasos: `start` (en curso), `done` (completado) y `hold` (en espera, con motivo).
- Nota de reanudación (memo) que describe la situación en el momento de la parada.
- Hoja de reanudación de una página mediante `resume`, con propósito, pasos completados, punto de parada y siguiente acción.
- Vista de estado global (`status`) y generación de informe (`report`).
- Funcionamiento totalmente local, sin acceso a red.
- Filtro de datos personales: rechaza correos y teléfonos en los campos registrados.
- No incluye notificaciones, gestión de plazos ni reanudación automática del trabajo.
- No soporta tool calling, agentes autónomos, visión, audio ni razonamiento; esas capacidades corresponden al agente o persona que use la herramienta.

## Casos de uso

- Reanudación de pipelines de datos largos: antes de lanzar un proceso ETL de varias horas, se registran los pasos (extracción, transformación, carga) y, si el proceso se interrumpe, la hoja de reanudación indica qué fases se completaron y cuál es la siguiente acción, evitando reprocesar datos ya cargados.
- Orquestación de agentes de IA con memoria comprimida: el agente consulta `resume` tras una compactación de contexto para recuperar el propósito y el punto exacto de la tarea, mitigando la pérdida de hilo descrita por el propio autor.
- Trabajo compartido entre turnos o personas: al cambiar de responsable, el nuevo operador ejecuta `status` y `resume` para conocer el estado real sin revisar manualmente cada paso.
- Tareas de publicación o envío con riesgo de duplicado: la herramienta advierte de que el estado externo (si algo ya se envió o publicó) no está en el registro, por lo que sirve como checklist previa a la verificación manual y reduce el doble envío.
- Procesos por lotes con límite de tiempo en clústeres: si el planificador mata el job al alcanzar el límite, el registro permite identificar los pasos pendientes y relanzar solo lo que falta.
- Documentación de procedimientos operativos: el comando `report` genera un informe del avance de varios trabajos, útil para revisiones de equipo o auditorías internas.
- Seguimiento de tareas personales o de investigación de larga duración: el límite de 10 trabajos de la edición gratuita encaja con proyectos acotados; para volúmenes mayores se requiere la edición de pago.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al no ser un modelo de lenguaje, no aplican métricas como MMLU, HumanEval o GSM8K. No se proporcionan datos de latencia ni throughput; al operar sobre un fichero JSON local, el coste dominante es la lectura y escritura de disco.

## Requisitos de hardware

- No requiere GPU. Se ejecuta en cualquier máquina con Python 3 instalado.
- Sin dependencias externas: no necesita `pip install` ni bibliotecas de terceros.
- Huella de memoria mínima: el estado se guarda en un fichero JSON local; el consumo depende del número de trabajos y pasos registrados.
- Despliegue: ejecución directa con `python3 recovery.py <comando>`; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser operaciones de E/S sobre un fichero pequeño, la respuesta es prácticamente inmediata en hardware convencional.
- Compatible con entornos sin red (air-gapped), ya que no realiza accesos de red.

## Comparativa con modelos similares

| Herramienta | Tipo | Persistencia | Límite edición gratuita | Licencia | Distribución |
|---|---|---|---|---|---|
| Recovery Keeper | CLI Python de seguimiento de jobs | JSON local | 10 trabajos | other (ediciones de pago) | Hugging Face, GitHub, Zenodo, BOOTH |
| Summary Keeper (misma familia AIS) | CLI de resumen de estado | no disponible | no disponible | other | BOOTH (pack de tres Lite) |
| Budget Keeper (misma familia AIS) | CLI de control de presupuesto | no disponible | no disponible | other | BOOTH (pack de tres Lite) |
| Herramientas genéricas de checkpointing (p. ej., gestores de estado de pipelines) | Frameworks de orquestación | bases de datos o ficheros | variable | variable | variable |

No se dispone de datos de rendimiento comparativo con otras herramientas, ya que no se han publicado benchmarks. Las alternativas de la misma familia (Summary Keeper y Budget Keeper) se comercializan conjuntamente en un pack de tres ediciones Lite por ¥10.800.

## Limitaciones y advertencias

- No reanuda el trabajo automáticamente: la reanudación la realiza una persona o un agente de IA; la herramienta solo conserva el registro y muestra la hoja de reanudación.
- Los pasos que nunca se registraron no se pueden recuperar; registrar pasos y memos antes de la parada es un requisito previo.
- El estado externo no se puede conocer solo con el registro: si algo ya se envió o publicó queda fuera del libro; creer únicamente el registro y repetir un paso puede provocar doble envío o doble publicación.
- No incluye notificaciones: la información solo se muestra al ejecutar la herramienta.
- No gestiona plazos ni fechas límite.
- La edición gratuita limita el registro a 10 trabajos; el intento de registrar el undécimo se rechaza sin registrar nada.
- La licencia es "other" y las ediciones de pago se venden por separado; la copia de Hugging Face se distribuye sin soporte.
- Solo hay documentación en inglés y japonés; no hay manual en castellano.
- La validación de privacidad es heurística (detección de cadenas con formato de correo o teléfono) y puede no capturar todos los datos personales.
- Riesgo de sesgo o alucinación: no aplica al no ser un modelo generativo; el riesgo es de confianza excesiva en el registro frente al estado real del sistema.

## Enlaces

- Hugging Face: https://huggingface.co/happiness7/recovery-keeper
- GitHub: https://github.com/xyz7963gold79-glitch/wikipedia-capsule/tree/main/tools/recovery-tool
- Zenodo (DOI): https://doi.org/10.5281/zenodo.24741177
- BOOTH (edición gratuita, ¥0): https://ais-douguten.booth.pm/items/9284494
- BOOTH (edición Lite, ¥4.500): https://ais-douguten.booth.pm/items/9300372
- BOOTH (edición Full, ¥20.000): https://ais-douguten.booth.pm/items/9278587
- BOOTH (pack de tres Lite, ¥10.800): https://ais-douguten.booth.pm/items/9300380
