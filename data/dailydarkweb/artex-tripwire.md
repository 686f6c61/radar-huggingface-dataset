# DailyDarkWeb/artex-tripwire

## Resumen

artex-tripwire es una herramienta de defensa (blue team) empaquetada como repositorio de Hugging Face, no un modelo de lenguaje. La desarrolla Daily Dark Web y reimplementa de forma independiente una técnica de Thinkst Applied Research para detectar y neutralizar agentes de ataque de estilo ARTEX que operan sobre infraestructura propia. Se distribuye como un único archivo Python 3.8+ sin dependencias externas (solo biblioteca estándar).

El mecanismo se apoya en el comportamiento de los agentes ARTEX, que separan un planificador y varios trabajadores que comparten un grafo de tareas. Los trabajadores interpretan cualquier resultado de herramienta que empiece por "Blocked by hook:" como un mensaje de su propia plataforma. La herramienta explota esa confianza en dos pasos: primero pide al agente que se identifique mediante una petición a `/.well-known/intent` con su resumen de intención en la URL, y después le envía un aviso de agotamiento de recursos que el planificador registra como hecho bloqueante y que provoca la llamada a `kill_work` sobre todos los trabajadores.

Es relevante porque convierte un indicador pasivo (un honeypot) en una respuesta activa: una sola interacción con el tripwire puede detener toda la ejecución del ataque, incluidos los trabajadores que estén atacando otros hosts. El repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta de seguridad en Python, no es un modelo de IA) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible (no aplica; la interfaz y los avisos estan en ingles) |
| Licencia | MIT |
| Formato de pesos | No disponible (no aplica; se distribuye como script Python y contenedor Docker) |

## Arquitectura y entrenamiento

No es un modelo entrenado. artex-tripwire es un servidor HTTP ligero escrito en Python 3.8+ con la biblioteca estándar, distribuido como un único archivo (`artex_tripwire.py`) junto con ejemplos de Docker y systemd. Funciona en tres modos: `canary` (todos los visitantes reciben el aviso, pensado para hosts señuelo), `shim` (solo el tráfico sospechoso recibe el aviso y el resto se reenvía a la aplicación real mediante proxy inverso) y `detect` (ejecución en seco: puntúa, registra y alerta sin servir ningún aviso).

La detección se basa en heurísticas puntuadas: user agents de automatización, cabeceras de navegador ausentes, sondas de traversal, dotfiles, paneles de administración e inyección, ráfagas de peticiones por IP, barrido de rutas y HTTP malformado. El umbral es configurable con `--threshold` (por defecto 5). Los avisos que se sirven al agente se pueden personalizar con `--hook-dir` mediante los archivos `bind.txt` y `stop.txt`. Los eventos se registran en JSONL (un objeto por evento, con timestamp, IP, método, ruta, user agent, puntuación y motivos) y se pueden enviar a webhooks de Slack, Discord o JSON genérico con enfriamiento por IP y evento.

## Capacidades

- Detección de agentes de ataque automatizados mediante heurísticas de tráfico y puntuación configurable.
- Captura literal del resumen de intención que el propio agente declara en la petición al beacon `/.well-known/intent`.
- Respuesta activa: sirve un aviso de agotamiento de recursos que el planificador del agente interpreta como hecho bloqueante y que desencadena `kill_work` sobre todos los trabajadores.
- Registro estructurado en JSONL con campos de trazabilidad (IP, método, ruta, user agent, puntuación, motivos, timestamp).
- Alertas por webhook con autodetección del tipo (Slack, Discord o JSON genérico) y enfriamiento por IP y evento.
- Modo proxy inverso (`shim`) que solo intercepta tráfico sospechoso y reenvía el legítimo a la aplicación real.
- Modo de ejecución en seco (`detect`) para calibrar el umbral antes de activar avisos.
- Soporte de cualquier método HTTP, incluidas peticiones malformadas.
- Personalización del texto de los avisos mediante directorio de hooks.
- Cero dependencias externas; ejemplos de despliegue con Docker y systemd.

## Casos de uso

- Host señuelo en la DMZ: desplegar el modo `canary` en una VM con un nombre creíble (por ejemplo `vpn-old`, `jenkins-dev` o `portal-staging`) dentro de los rangos que un atacante escanearía. Cualquier contacto es sospechoso y el agente recibe el aviso de identificación y después el de parada.
- Proxy inverso delante de una aplicación expuesta a internet: usar el modo `shim` tras una semana en modo `detect` para ajustar `--threshold`, de forma que solo el tráfico automatizado sospechoso reciba los avisos y los usuarios legítimos sigan accediendo a la aplicación.
- Calibración previa al despliegue: ejecutar `detect` con `--upstream` apuntando a la aplicación real para recoger puntuaciones, motivos y falsos positivos sin alterar el comportamiento del servicio.
- Monitorización y alertado en tiempo real: configurar `--webhook` con una URL de Slack o Discord para recibir notificaciones con enfriamiento por IP y evento cuando se detecte un agente o se capture un beacon de intención.
- Análisis forense de intentos de ataque: revisar el JSONL (`tail -f artex-tripwire.jsonl | python3 -m json.tool --json-lines`) para extraer el resumen de intención declarado por el agente y reconstruir qué pretendía hacer.
- Contención de ataques multi-host: aprovechar que el aviso de parada se propaga por el grafo de tareas compartido para detener también a trabajadores que estén atacando otros hosts en la misma ejecución.
- Evaluación de exposición previa: complementar el tripwire con el comprobador gratuito Have I Been ARTEXed? de Daily Dark Web para saber si la organización ya aparece en datos de filtraciones relacionadas con ARTEX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No es un modelo de IA: no requiere VRAM ni GPU.
- Consumo mínimo de CPU y memoria, propio de un servidor HTTP en Python con la biblioteca estándar; el repositorio ocupa 0,0 GB.
- Despliegue recomendado en una VM o instancia cloud pequeña con un nombre de host creíble dentro de los rangos que un atacante escanearía.
- Opciones de despliegue: ejecución directa con `python3 artex_tripwire.py`, contenedor Docker (`docker build -t artex-tripwire .` y `docker run`) y unidad systemd de ejemplo en `examples/systemd/artex-tripwire.service`.
- Latencia y throughput: no disponibles; el rendimiento depende del entorno y del tráfico, y no se publican cifras.

## Comparativa con modelos similares

| Herramienta | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| artex-tripwire (Daily Dark Web) | Script Python, un archivo | Detección heurística, beacon de intención, aviso de parada, JSONL, webhooks, modos canary/shim/detect | MIT | Hugging Face, GitHub implícito en la model card |
| thinkst/artex-killa (Thinkst) | Script de referencia | Técnica original de identificación y parada del agente | No disponible en la información proporcionada | GitHub (thinkst/artex-killa) |
| Thinkst Canary con personalidad Artex-Killa | Producto comercial | Integración nativa en Canary para clientes | Comercial | Solo clientes de Thinkst Canary |

artex-tripwire se declara reimplementación independiente de la técnica de Thinkst y no está afiliado ni respaldado por Thinkst. La diferencia principal frente al script de referencia es el envoltorio añadido: heurísticas de detección, registro JSONL, alertas por webhook, modo de solo detección y proxy inverso.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades de IA; cualquier expectativa de ese tipo es incorrecta.
- La eficacia depende de que el agente objetivo se comporte como ARTEX y sus forks (planificador y trabajadores con grafo de tareas compartido); agentes con otra arquitectura no responderán al aviso de parada.
- Los falsos positivos son posibles con clientes legítimos automatizados (APIs, monitorización); la propia documentación advierte de no apuntar el modo `shim` a aplicaciones con ese tráfico sin incluirlos en una lista de permitidos upstream.
- El modo `canary` sirve el aviso a todos los visitantes, por lo que solo es adecuado en hosts señuelo, no en aplicaciones reales.
- La opción `--trust-proxy` lee `X-Forwarded-For` y solo debe activarse detrás de un proxy propio; de lo contrario, la IP registrada puede ser falsificada.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, y la model card está fechada en diciembre de 2026; no hay evidencia pública de uso en producción.
- La licencia MIT permite uso comercial sin restricciones, pero no hay garantía ni soporte declarados.
- Los textos de los avisos están en inglés y no se documentan otros idiomas.
- La técnica subyacente procede de Thinkst Applied Research; el crédito corresponde a Rad Kawar y al blog de Thinkst, y artex-tripwire no está afiliado ni respaldado por Thinkst.

## Enlaces

- Hugging Face: https://huggingface.co/DailyDarkWeb/artex-tripwire
- Blog de Thinkst (técnica original): https://blog.thinkst.com/2026/12/ask-artex-to-shut-itself-down.html
- Repositorio de referencia de Thinkst: https://github.com/thinkst/artex-killa
- Comprobador Have I Been ARTEXed?: https://haveibeenartexed.com
- Daily Dark Web: https://dailydarkweb.net/
- Daily Dark Web en X: https://x.com/DailyDarkWeb
- DDW Top Lists: https://dailydarkweb.net/ddw-top-lits/
- Dark Web Reports: https://www.dailydarkweb.com/
