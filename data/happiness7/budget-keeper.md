# happiness7/budget-keeper

## Resumen

Budget Keeper (Free Edition) es una herramienta de línea de comandos escrita en Python 3 que mantiene un libro de cuentas de presupuestos: cantidades de tokens, dinero, recuentos y magnitudes similares. La publica el autor happiness7 bajo la marca AIS (AIS Douguten) y se distribuye como copia gratuita en Hugging Face, GitHub y Zenodo. No es un modelo de lenguaje ni una red neuronal: es una utilidad determinista que registra el total, lo consumido y lo restante de cada presupuesto, y que muestra el porcentaje de uso cada vez que se anota un consumo.

El problema que aborda es el control manual del gasto cuando se trabaja con agentes de IA: sin un registro explícito, es fácil agotar un límite de tokens o un presupuesto mensual de externalización sin darse cuenta. La herramienta define líneas de aviso por porcentaje de uso (70 % y 90 % por defecto) y ofrece comandos para consultar el estado, el desglose y los informes. No mide el consumo de forma automática ni se conecta a ninguna API: solo contabiliza lo que el usuario introduce a mano.

Es relevante ahora por su enfoque minimalista y auditable: solo biblioteca estándar de Python, sin acceso a red, sin dependencias externas y con rechazo de entradas que contengan cadenas con aspecto de correo electrónico o teléfono. La edición gratuita impone un límite de 10 entradas totales entre registros de presupuesto y anotaciones de uso; las ediciones de pago eliminan ese límite.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Herramienta CLI en Python 3 (biblioteca estándar), no es un modelo neuronal |
| Parámetros totales | no disponible (no aplica) |
| Parámetros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | inglés (en), japonés (ja) |
| Licencia | other (licencia personalizada; edición gratuita sin soporte) |
| Formato de pesos | no disponible (no hay pesos; se distribuye como código fuente `budget.py`) |

## Arquitectura y entrenamiento

No hay arquitectura de aprendizaje automático ni entrenamiento. Budget Keeper es un programa de línea de comandos en Python 3 puro que usa exclusivamente la biblioteca estándar, sin instalación adicional más allá del propio intérprete de Python. Su lógica consiste en un libro de cuentas local: cada presupuesto se registra con nombre, total y unidad, y cada consumo se anota con importe y memo. El programa calcula el restante y el porcentaje de uso, y compara con las líneas de aviso configuradas.

Las decisiones de diseño destacables son la ausencia total de acceso a red (todo queda en el equipo del usuario) y un filtro de privacidad que rechaza registros cuyo nombre o memo contenga una cadena con aspecto de dirección de correo o número de teléfono. No hay RLHF, DPO ni innovaciones de inferencia porque no hay inferencia de modelo; la innovación, en todo caso, es el minimalismo operativo y la trazabilidad manual del gasto.

## Capacidades

- Registro de presupuestos con nombre, total y unidad (tokens, dinero, recuentos u otras magnitudes).
- Anotación de consumos con importe y memo mediante el comando `use`.
- Cálculo automático del restante y del porcentaje de uso tras cada anotación.
- Líneas de aviso configurables por porcentaje (70 % y 90 % por defecto).
- Consulta de estado global (`status`), detalle por presupuesto (`show`) e informes (`report`), sin límite de uso en la edición gratuita.
- Filtro de privacidad que rechaza entradas con cadenas con aspecto de correo electrónico o teléfono.
- Funcionamiento completamente local, sin red ni dependencias externas.
- Interfaz en inglés y documentación original en japonés (`README-ja.md`, `manual-ja.md`).
- No incluye notificaciones, medición automática del consumo ni reinicio automático por fecha de reset.

## Casos de uso

- Control de presupuesto de tokens en proyectos con agentes: el equipo registra el cupo mensual de tokens contratado y anota manualmente cada consumo por tarea; la herramienta avisa al cruzar el 70 % y el 90 %, lo que permite frenar el uso antes de agotar el cupo.
- Seguimiento de gasto en externalización: una empresa registra el presupuesto mensual de servicios externalizados y anota cada factura o consumo parcial, obteniendo un informe del restante sin depender de hojas de cálculo dispersas.
- Auditoría ligera de consumo en investigación: un investigador contabiliza las llamadas a APIs de modelos y las horas de cómputo asignadas a un experimento, con memos que documentan cada anotación para trazabilidad posterior.
- Gestión de cuotas en entornos sin red: al no requerir conectividad ni instalación, encaja en máquinas aisladas o con políticas restrictivas donde no se pueden desplegar herramientas con dependencias externas.
- Presupuestos de recuentos operativos: seguimiento de número de ejecuciones, solicitudes o unidades de trabajo asignadas a un equipo, con líneas de aviso para escalar antes de superar el límite.
- Formación y demostración de buenas prácticas de control de costes: al ser un programa de un solo archivo y biblioteca estándar, sirve para enseñar a equipos noveles cómo llevar un libro de cuentas de consumo de IA de forma explícita y auditable.
- Prototipado rápido de un libro de cuentas propio: el código fuente abierto permite adaptar el registro a unidades o flujos internos concretos antes de invertir en una solución más pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al no ser un modelo de lenguaje, no aplican métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: no aplica; no hay inferencia de modelo ni pesos que cargar.
- CPU: cualquier equipo capaz de ejecutar Python 3; el consumo de recursos es despreciable.
- GPU: no requiere GPU de ningún tipo.
- Cabe en cualquier equipo de consumo, incluidos portátiles de gama baja y entornos sin aceleración.
- Despliegue: ejecución directa con `python3 budget.py`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: el repositorio contiene `budget.py`, `README-ja.md` y `manual-ja.md`; el espacio ocupado es mínimo.
- Latencia y throughput: no disponibles; al ser operaciones locales de registro y consulta, la latencia depende únicamente del equipo y del tamaño del libro de cuentas.

## Comparativa con modelos similares

| Herramienta | Tipo | Límite en versión gratuita | Idiomas | Licencia | Distribución |
|---|---|---|---|---|---|
| Budget Keeper (Free Edition) | CLI Python, libro de cuentas manual | 10 entradas totales | en, ja | other | Hugging Face, GitHub, Zenodo, BOOTH |
| Budget Keeper Lite | CLI Python, funciones núcleo | Sin límite de entradas (edición de pago, 4.500 ¥) | en (manual en inglés) | Comercial | BOOTH |
| Budget Keeper Full | CLI Python, edición completa | Sin límite de entradas (edición de pago, 20.000 ¥) | en, ja (manual en japonés) | Comercial, 30 días de soporte | BOOTH |
| Hojas de cálculo manuales | Herramienta genérica | Sin límite | Múltiples | Según suite | Uso general |

No se dispone de información sobre otras herramientas CLI de gestión de presupuestos de tokens comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No mide el consumo de forma automática: solo cuenta lo que el usuario anota con `use`; el consumo olvidado no aparece en el libro.
- Los números no se concilian automáticamente con el saldo real de ningún servicio de IA ni cuenta de pago; son solo la suma de lo registrado.
- Las líneas de aviso son orientativas: la herramienta muestra cuándo se cruzan, pero no garantiza que un presupuesto no se agote.
- No hay función de notificaciones; el estado solo se muestra al ejecutar la herramienta.
- La fecha de reset, si se configura, es solo un marcador de visualización: el importe usado no se reinicia a cero automáticamente.
- La edición gratuita limita a 10 entradas totales entre registros de presupuesto y anotaciones de uso; al intentar la undécima, no se registra nada.
- La licencia es "other" y la copia de Hugging Face se distribuye sin soporte; las ediciones de pago son productos comerciales distintos de las copias de distribución.
- El filtro de privacidad rechaza entradas con cadenas con aspecto de correo o teléfono, lo que puede bloquear memos legítimos que contengan esos patrones.
- La documentación original está en japonés; el manual en inglés solo se incluye en la edición Lite de pago.

## Enlaces

- Hugging Face: https://huggingface.co/happiness7/budget-keeper
- GitHub: https://github.com/xyz7963gold79-glitch/wikipedia-capsule/tree/main/tools/budget-tool
- Zenodo (DOI): https://doi.org/10.5281/zenodo.24741173
- BOOTH (edición gratuita, 0 ¥): https://ais-douguten.booth.pm/items/9284479
- BOOTH (edición Lite, 4.500 ¥): https://ais-douguten.booth.pm/items/9300361
- BOOTH (edición Full, 20.000 ¥): https://ais-douguten.booth.pm/items/9278540
- BOOTH (conjunto de tres ediciones Lite, 10.800 ¥): https://ais-douguten.booth.pm/items/9300380
