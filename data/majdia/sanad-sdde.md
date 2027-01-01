# MajdiA/SANAD-SDDE

## Resumen

SANAD-SDDE es un estimador de canal MIMO-OFDM desarrollado por Majdi Ahmad Shokri (SANAD Technologies) que reconstruye la rejilla completa del canal a partir de las observaciones de pilotos mediante reconstruccion conjunta de retardo fraccional y Doppler, regularizacion espacial y mecanismos de respaldo robustos. No requiere pesos aprendidos, entrenamiento, activos de inferencia externos ni estadisticas preajustadas offline: es un metodo training-free basado en procesado de senal y algebra lineal.

El repositorio incluye dos implementaciones: SDDE V0.1 (version de investigacion congelada, con relajacion acotada de admision de soporte, penalizaciones de fiabilidad de trayectoria, regularizacion ridge consciente del ruido y regularizacion de coeficientes consciente de correlacion) y SDDE-GC (linea base previamente integrada en Sionna Bench). Ambas se distribuyen como codigo fuente con sus runners originales para Sionna Bench, no como checkpoint de Transformers ni como endpoint alojado en Hugging Face.

Es relevante porque aborda la estimacion de canal en escenarios 5G/6G (3GPP UMi uplink, arrays UPA 4x4) sin coste de entrenamiento y con trazabilidad de integridad de codigo (hashes SHA-256 y procedencia Git registrada). El autor ha propuesto la version V0.1 en el PR #9 de NVlabs/sionna-bench, abierto y pendiente de revision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal entrenada; estimador de procesado de senal (retardo-Doppler conjunto, regularizacion espacial) implementado en PyTorch sobre interfaces de estimacion de canal OFDM de Sionna |
| Parametros totales | No aplica (modelo training-free, sin pesos aprendidos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible (sin pesos que cuantizar) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible; se distribuye codigo fuente (Python/PyTorch) con runners de Sionna Bench |

## Arquitectura y entrenamiento

La arquitectura es un estimador determinista de canal MIMO-OFDM que reconstruye la rejilla completa de canal a partir de observaciones de pilotos. Combina reconstruccion conjunta de retardo fraccional y Doppler, regularizacion espacial y un mecanismo de respaldo robusto. La version V0.1 anade relajacion acotada de admision de soporte, penalizaciones de fiabilidad de trayectoria, regularizacion ridge consciente del ruido y regularizacion de coeficientes consciente de correlacion.

No hay entrenamiento ni fase de ajuste: el metodo es training-free y no usa pesos aprendidos, activos externos ni estadisticas preajustadas offline. Los datos de evaluacion provienen de una configuracion canonica 3GPP UMi uplink normalizado a 3 km/h con UPA 4x4 en estacion base (16 antenas receptoras), cuatro streams y 624 bins FFT, evaluada en 11 puntos Eb/N0 de -10 a +15 dB en pasos de 2,5 dB (seed de configuracion 42, seed de evaluacion 2026, 63 lotes Monte Carlo de tamano cuatro por punto, precision simple). Integridad y reproducibilidad: las implementaciones se copian sin cambios de revisiones Git fijadas; el primer bloque de 73.397 bytes del estimador V0.1 tiene SHA-256 `c1a389037c910f358bde39984770c88aa4b5eede3707651718573104aaf15d45` y el codigo completo `d2737f8917a0e19110f042004f932e877e9525a97254f0fac26da1372a0056de`.

## Capacidades

- Estimacion de canal MIMO-OFDM a partir de observaciones de pilotos, reconstruyendo la rejilla completa.
- Reconstruccion conjunta de retardo fraccional y Doppler.
- Regularizacion espacial y de coeficientes con voz de correlacion.
- Fallback robusto ante condiciones adversas (ruido y baja relacion senal-ruido).
- Operacion training-free, sin pesos aprendidos ni estadisticas preajustadas.
- Integracion con el runtime de Sionna Bench y las interfaces OFDM de Sionna 2.1.0.
- Ejecucion determinista en CPU (backend eager) y soporte de ejecucion en GPU segun el runtime de PyTorch/Sionna.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Evaluacion academica de estimadores de canal 5G/6G en Sionna Bench: permite reproducir el benchmark canonico 3GPP UMi uplink y comparar NMSE, BER y BLER frente a lineas base como SDDE-GC sin entrenamiento previo.
- Prototipado de receptores MIMO-OFDM: el estimador devuelve la rejilla completa de canal necesaria para ecualizacion y deteccion en simulaciones de enlace ascendente con arrays UPA 4x4.
- Validacion de pipelines AI-RAN en entorno de laboratorio: al no requerir pesos ni endpoints, se puede integrar en entornos de CPU (Colab gratuito verificado con el notebook de inicio rapido) para pruebas de humo funcionales.
- Investigacion en estimacion de canal training-free: sirve como referencia de un metodo determinista con regularizacion ridge consciente del ruido y penalizaciones de fiabilidad de trayectoria frente a alternativas aprendidas.
- Reproducibilidad de resultados cientificos: los hashes SHA-256 y la procedencia Git documentada permiten verificar que la implementacion ejecutada coincide con la version congelada publicada.
- Integracion en estudios comparativos de 6G: el soporte de Sionna Bench y las revisiones fijadas del upstream permiten incorporar el estimador en campañas Monte Carlo con semillas controladas.

## Benchmarks y rendimiento

Resultados del smoke test en CPU (Eb/N0 = 5,0 dB):

| Metrica | SDDE V0.1 | SDDE-GC | V0.1 frente a GC |
|---|---:|---:|---:|
| NMSE | 6,260654e-04 | 7,185507e-04 | 12,87% menor |
| BER | 2,775459e-02 | 2,749026e-02 | 0,96% mayor |
| BLER | 2,500000e-01 | 2,500000e-01 | Empate |

Comparacion historica con configuracion canonica coincidente (11 puntos Eb/N0; menor es mejor):

| Metrica | Reduccion relativa media de V0.1 frente a SDDE-GC | Victorias / empates / derrotas |
|---|---:|---:|
| NMSE | 14,16% | 11 / 0 / 0 |
| BER | 0,55% | 10 / 0 / 1 |
| BLER | 0,96% | 8 / 2 / 1 |

La reduccion de NMSE abarca el rango 10,74–19,19%. El autor declara una degradacion de BER a 15 dB y una ligera degradacion de BLER a 0 dB. Estos resultados son descriptivos, proceden de ejecuciones historicas separadas con configuraciones coincidentes y no constituyen un resultado oficial en el leaderboard de NVIDIA ni una reclamacion de significancia estadistica. No se ha publicado ningun resultado nuevo en GPU.

## Requisitos de hardware

- No hay VRAM estimada para pesos porque el modelo no tiene pesos aprendidos; el requisito es el runtime de PyTorch y Sionna.
- Entorno verificado: Python 3.12.16, PyTorch 2.11.0+cpu, Sionna 2.1.0, NumPy 2.4.4, SciPy 1.17.1, Hugging Face Hub 1.33.0 y uv 0.14.0; 52 paquetes compatibles validados con `uv pip check`.
- Cabe en CPU: el notebook de inicio rapido se ejecuto de extremo a extremo en Google Colab CPU gratuito con ambos estimadores habilitados.
- GPU: no se han publicado requisitos ni mediciones de GPU; el runtime es compatible con PyTorch (incluida compilacion CPU eager) y Sionna.
- Opciones de despliegue: ejecucion directa del codigo fuente incluido en los directorios `sdde_v01/` y `sdde_gc/`, y ejecucion mediante el runner compartido de Sionna Bench (`--smoke --device cpu`).
- Latencia y throughput: no disponible. El smoke test CPU completo devolvio exit 0 en ambos estimadores, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SANAD-SDDE V0.1 | Estimador de canal MIMO-OFDM training-free | No aplica (codigo deterministico) | No aplica | apache-2.0 | Repositorio HF con codigo fuente |
| SDDE-GC | Estimador de canal MIMO-OFDM training-free (linea base) | No aplica (codigo deterministico) | No aplica | apache-2.0 | Repositorio HF; integrado en Sionna Bench (PR #4) |
| Estimadores aprendidos de canal MIMO-OFDM | Red neuronal entrenada | No disponible | No aplica | No disponible | No disponible en la informacion proporcionada |
| Otros metodos de Sionna Bench | No disponible | No disponible | No aplica | No disponible | No disponible en la informacion proporcionada |

En la informacion proporcionada no se identifica ningun modelo comparable adicional con datos verificables de parametros o rendimiento; la comparacion se limita a las dos versiones del propio estimador.

## Limitaciones y advertencias

- No es un checkpoint de Transformers ni un endpoint de inferencia alojado en Hugging Face; es un repositorio de codigo fuente y runners.
- La version V0.1 esta propuesta en el PR #9 de NVlabs/sionna-bench, abierto y pendiente de revision; no esta fusionada ni oficialmente clasificada en el leaderboard de NVIDIA.
- Los resultados del smoke test en CPU son una prueba funcional de un solo punto, no un benchmark canonico completo de 11 puntos, y no constituyen validacion independiente del mantenedor.
- Los resultados historicos del benchmark canonico proceden de ejecuciones separadas con configuraciones coincidentes, no de un experimento emparejado nuevo; no hay datos en GPU.
- El autor reporta degradacion de BER a 15 dB y ligera degradacion de BLER a 0 dB en la comparacion historica frente a SDDE-GC.
- La configuracion evaluada es especifica: 3GPP UMi uplink a 3 km/h, UPA 4x4, cuatro streams y 624 bins FFT; el rendimiento fuera de ese escenario no esta documentado.
- Existe un coste de integracion: requiere Sionna 2.1.0 y el runtime compatible de Sionna Bench.
- Debido a su naturaleza determinista y training-free, no dispone de las capacidades de adaptacion a distribuciones no modeladas que pueda ofrecer un estimador entrenado; no obstante, esta limitacion no se cuantifica en la informacion disponible.
- El autor senala que pueden aparecer avisos anonimos de rate limit en descargas publicas sin necesidad de autenticacion.

## Enlaces

- Hugging Face: https://huggingface.co/MajdiA/SANAD-SDDE
- Procedencia ORCID: https://orcid.org/0009-0002-4826-3937
- PR #9 propuesto en NVlabs/sionna-bench: https://github.com/NVlabs/sionna-bench/pull/9
- PR #4 (linea base SDDE-GC en Sionna Bench): https://github.com/NVlabs/sionna-bench/pull/4
- Commit fijado de V0.1: https://github.com/majdishokri/sionna-bench/commit/60972c3bcae1c8c244e5762e1436dc1d4b7945ba
- Commit fijado de GC: https://github.com/NVlabs/sionna-bench/commit/2e923e9672f31ebfdd2eb192c54f0dadaea65090
