# linn0x/vac-pro

## Resumen

VAC-PRO (`v2.2`) es un conjunto de herramientas de análisis offline de demos (`.dem`) de Counter-Strike 2 orientado a la revisión forense de partidas y a la auditoría de mecánicas de puntería, movimiento e input. Lo desarrolla el usuario `linn0x` y se publica en Hugging Face bajo licencia MIT, con código en GitHub y una demo interactiva en un Space. No es un modelo generativo al uso: es un pipeline que combina geometría 3D ray-capsule de Source 2, verificación de la rejilla cuántica del ratón USB a 128–512 Hz (`CSGOInputHistoryEntryPB`), aislamiento de visión por observador (`m_bSpottedByMask`) y dos modelos neuronales de terceros (`frisson-labs/Syte-80M` y `CS2CD/AntiCheatPT_256`).

El sistema produce ocho canales ortogonales de triaje (`T1`–`T8`) que cubren aimlock, soft-aim sub-tick, disparo a través de muros, ESP tras pared, triggerbot de 0 ticks, macros de control de retroceso, scripts de bunnyhop y SOCD/Snap Tap de teclado. Cada canal emite una señal estadística o cinemática que sirve para priorizar la revisión humana de la demo (`demo_gototick`), no para sancionar automáticamente.

Es relevante ahora porque el análisis de demos de CS2 se ha vuelto una tarea de forensia de input de alta frecuencia: los cheats modernos inyectan pasos fraccionarios por debajo del recuento entero de un ratón USB HID, y las herramientas clásicas basadas en capturas de pantalla o en heurísticas de ticks no los detectan. VAC-PRO ataca ese problema en el dominio físico y cinemático, con verificación de coherencia de fase de Fourier sobre la sensibilidad del jugador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: geometría 3D ray-capsule de Source 2 + análisis de rejilla cuántica de input USB + dos modelos Transformer de terceros (`Syte-80M` y `AntiCheatPT_256`) |
| Parametros totales | No disponible para el pipeline; los componentes neuronales referenciados son `Syte-80M` (80M) y `AntiCheatPT_256` (tamaño no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa demos completas de partidas, ventanas de kill de 256 ticks en `AntiCheatPT_256`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (interfaz CLI y web en inglés y chino según la model card) |
| Licencia | MIT |
| Formato de pesos | No disponible (los pesos de `Syte-80M` y `AntiCheatPT_256` se resuelven desde caché local o se descargan vía `huggingface_hub`) |

## Arquitectura y entrenamiento

VAC-PRO no entrena un modelo propio: orquesta señales físicas, sub-tick y neuronales sobre el replay `.dem`. La parte geométrica reconstruye rayos 3D contra cápsulas de cabeza y comprueba oclusión y línea de visión por observador mediante `m_bSpottedByMask`. La parte de input recupera la sensibilidad exacta del jugador como cuanto `Δq` de la rejilla USB HID (`Δθ = k · 0,022° × sensibilidad`) mediante coherencia de fase de Fourier; la model card reporta coherencia `1,000` verificada en diez profesionales de LAN de IEM Cologne Major (por ejemplo `b1t = 0,825`, `w0nderful = 1,27`, `SunPayus = 1,80`, `huNter- = 1,35`). Sobre esa rejilla detecta pasos flotantes sub-1-count (`0,00015° < |Δθ| < 0,72 Δq`) típicos de aimbots C++ que inyectan `usercmd_input_history` fraccionario.

La parte neuronal usa `Syte-80M` para ratios de verosimilitud contrafactuales (LLR) por observador y `AntiCheatPT_256` para ventanas de kill de 256 ticks con atención sobre duels y "aimkey bursts". Los canales `T1`–`T8` combinan umbrales numéricos explícitos: por ejemplo `T1` exige ratio snap-to-stop `>35` en 1 tick, desincronización de ratón `>4%` en `CUserCmd` o `AntiCheatPT_256 >= 0,70` en partida completa; `T3` usa doble puerta (wallbang/smoke oculto `>30%` y fuego sin LOS `>40%`) para no marcar a jugadores que disparan a humo; `T5` marca triggerbot con reacción LOS-a-disparo `<= 2 ticks` (31 ms) en más del 35% de los casos, con encogimiento Empirical Bayes cuando hay menos de 5 kills; `T6` ajusta `R²_RCS > 0,55` sobre la cancelación de `2 * m_predictableBaseAngle`; `T8` distingue modo raw-button (`>=60` flips `A↔D`, `0%` solapamiento `A+D`, `>55%` flips de 1 tick) de un fallback limitado a `<= 49%` marcado como `SUSPECT`. No se documentan datos de entrenamiento, número de tokens ni uso de RLHF/DPO para los componentes neuronales.

## Capacidades

- Triaje forense offline de demos `.dem` de Counter-Strike 2 con ocho canales (`T1`–`T8`) y niveles de severidad (`Tier-1 Critical`, `Tier-2 Macro/Script`, `Tier-3 Input`).
- Detección de aimlock y soft-aim sub-tick mediante análisis de la rejilla cuántica del ratón USB HID y coherencia de fase de Fourier.
- Detección de auto-wall y blind fire con doble puerta anti-falso-positivo sobre oclusión y línea de visión.
- Detección de ESP tras pared mediante rayos 3D a cápsula de cabeza y LLR contrafactual de `Syte-80M`.
- Detección de triggerbot por tiempo de reacción LOS-a-disparo en ticks.
- Detección de macros de control de retroceso (RCS) mediante ajuste `R²_RCS` sobre la curva de spray.
- Detección de scripts de bunnyhop por cadenas de salto con permanencia en suelo `<= 2 ticks`.
- Detección de SOCD/Snap Tap de teclado con modo raw-button y fallback.
- Exportación de comandos `demo_gototick` para saltar a los ticks anómalos en el reproductor de demos.
- Modo `--anonymize` para ocultar identidades de jugadores y modo `--focus` para separar escuadrón propio y rival.
- Interfaz CLI y Gradio web local, con soporte de CUDA, Apple Silicon MPS y CPU.
- Modo `--fast` que omite el LLR de `Syte-80M` y completa el triaje geométrico y sub-tick en menos de 5 segundos.

## Casos de uso

- Revisión de demos en ligas amateur y torneos: el pipeline genera una lista priorizada de ticks sospechosos con `demo_gototick`, de modo que un administrador con poco tiempo revisa primero los `Tier-1 Critical` en lugar de visionar la partida completa.
- Auditoría de cumplimiento de reglas de input en torneos: el canal `T8` detecta SOCD/Snap Tap en teclados magnéticos y emite una alerta de reglamento antes de que el jugador compita, sin necesidad de inspeccionar el hardware físicamente.
- Coaching de puntería y control de retroceso: el canal `T6` separa macros de RCS de patrones humanos de spray, y los informes de `T2` permiten revisar duelos con `aimkey` para corregir técnica.
- Análisis anti-cheat de servidores comunitarios: el modo `--fast` procesa una demo en menos de 5 segundos y permite clasificar lotes de partidas en un servidor antes de escalar casos a revisión humana.
- Investigación forense de input de alta frecuencia: la verificación de rejilla cuántica USB (`subtick.py`) sirve como banco de pruebas para estudiar cómo los aimbots C++ inyectan pasos fraccionarios en `usercmd_input_history` y para validar nuevos detectores.
- Detección de ESP y wallhack en competición: el canal `T4` exporta el replay 3D de rayos que atraviesan cápsulas de cabeza antes del contacto visual, material reutilizable como evidencia en disputas.
- Filtrado de falsos positivos en revisión de "smoke spammers": la doble puerta de `T3` evita marcar a jugadores que disparan a humo o a través de muros de forma legítima, reduciendo el coste de revisión manual.
- Análisis de duplas sospechosas: el canal `T7` (bhop) se documenta como señal secundaria sobre cheaters con ESP y se combina con co-señales de cola en dúo para priorizar investigaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta datos cualitativos de validación: coherencia de fase de Fourier `1,000` en diez profesionales de LAN de IEM Cologne Major, con valores individuales de `Δq` (`b1t = 0,825`, `w0nderful = 1,27`, `SunPayus = 1,80`, `huNter- = 1,35`) y umbrales numéricos por canal (`T1`–`T8`). No hay métricas de precisión, recall, AUC ni comparativas frente a otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El componente neuronal más grande referenciado es `Syte-80M` (80M de parámetros), que en FP16 ocupa del orden de 160 MB de pesos más activaciones; `AntiCheatPT_256` es de tamaño no disponible.
- GPU recomendadas: no disponible. El pipeline declara soporte de CUDA, Apple Silicon MPS y CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con unos pocos GB de VRAM, dado que el mayor componente neuronal tiene 80M de parámetros; no se especifica una GPU mínima.
- Opciones de despliegue: ejecución local vía `uv sync` o `pip install -e .`, CLI `vac-pro` y aplicación Gradio (`app.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este pipeline.
- Latencia y throughput estimados: el modo `--fast` completa el triaje geométrico, sub-tick y `AntiCheatPT` en menos de 5 segundos por demo; el modo completo con LLR de `Syte-80M` no tiene cifra publicada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye herramientas comparables ni datos de rendimiento frente a alternativas como Overwatch, VACnet u otros pipelines de análisis de demos de CS2. Los únicos componentes con nombre propio son `frisson-labs/Syte-80M` y `CS2CD/AntiCheatPT_256`, que actúan como submódulos de VAC-PRO y no como alternativas.

## Limitaciones y advertencias

- Los canales `T1`–`T8` son señales estadísticas, físicas y cinemáticas derivadas de telemetría offline; la propia model card advierte que nunca deben usarse como único fundamento automatizado para bans de cuenta ni para acusaciones públicas contra jugadores no anonimizados.
- Riesgo de falsos positivos en jugadores de alto nivel: los umbrales (`snap-to-stop > 35`, reacción `<= 2 ticks`, `R²_RCS > 0,55`) están calibrados con datos de profesionales de LAN, pero la model card no publica tasas de error ni validación fuera de ese conjunto.
- El canal `T3` (auto-wall) depende de doble puerta para no marcar a jugadores que disparan a humo; aun así, la detección de oclusión en Source 2 puede verse afectada por geometría de mapa y por humo dinámico.
- El canal `T5` (triggerbot) usa encogimiento Empirical Bayes cuando hay menos de 5 kills, lo que reduce la fiabilidad en partidas cortas o con pocos duelos.
- El canal `T8` (SOCD) tiene un fallback limitado a `<= 49%` marcado como `SUSPECT`, de modo que en modo stripped-button no puede confirmar SOCD y solo lo señala como sospecha.
- No hay información sobre sesgos, idiomas soportados por los modelos neuronales ni sobre el dataset de entrenamiento de `Syte-80M` y `AntiCheatPT_256`.
- La licencia MIT cubre el código de VAC-PRO, pero los pesos de terceros (`frisson-labs/Syte-80M`, `CS2CD/AntiCheatPT_256`) se rigen por sus propias licencias, que no se detallan en la información disponible; conviene revisar `THIRD_PARTY_NOTICES.md` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB, lo que sugiere que los pesos no están alojados en el propio repo y se resuelven en tiempo de ejecución; en entornos sin red o con caché incompleta el pipeline puede fallar.
- La model card está redactada en inglés y chino; no se garantiza documentación ni interfaz en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/linn0x/vac-pro
- GitHub: https://github.com/linn0x/vac-pro
- HF Space (demo interactiva): https://huggingface.co/spaces/linn0x/vac-pro
- Modelo neuronal de terceros `frisson-labs/Syte-80M`: no se proporciona URL directa en la información disponible
- Modelo neuronal de terceros `CS2CD/AntiCheatPT_256`: no se proporciona URL directa en la información disponible
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada
