# MajdiA/SANAD-SDDE

## Resumen

SANAD-SDDE es un estimador de canal MIMO-OFDM sin entrenamiento (training-free) desarrollado por Majdi Ahmad Shokri (SANAD Technologies). Reconstruye la rejilla completa de canal a partir de observaciones piloto mediante reconstruccion conjunta fractional delay-Doppler, regularizacion espacial y un mecanismo de fallback robusto, sin requerir pesos aprendidos, entrenamiento ni estadisticas ajustadas offline.

Se publica en dos versiones del mismo estimador: SDDE V0.1 (principal, con relajacion acotada de admision de soporte, penalizaciones de fiabilidad de trayectoria, regularizacion ridge sensible al ruido y regularizacion de coeficientes sensible a la correlacion) y SDDE-GC (baseline previamente integrado en Sionna Bench). No es un checkpoint de Transformers ni un endpoint de inferencia de Hugging Face, sino un repositorio de codigo de investigacion con las dos implementaciones y sus runners de Sionna Bench.

Su relevancia actual es tecnica: propone una alternativa sin aprendizaje al problema de estimacion de canal para 5G/6G y AI-RAN, con paridad verificada en CPU y unos resultados descriptivos de mejora frente a la version baseline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estimador deterministico de procesamiento de senal (metodo basado en modelo, no red neuronal); sin pesos aprendidos |
| Parametros totales | No disponible (training-free, sin parametros aprendidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa rejillas OFDM de 624 bins FFT en la configuracion canonica) |
| Tipos de cuantizacion | No aplica (no hay pesos); se describe ejecucion en precision simple |
| Idiomas soportados | No disponibles (dominio de telecomunicaciones, no NLP) |
| Licencia | Apache-2.0 |
| Formato de pesos | Sin pesos; codigo fuente PyTorch (.py) con hashes SHA-256 documentados |

## Arquitectura y entrenamiento

SANAD-SDDE no es un modelo neuronal: es un estimador deterministico que opera sobre rejillas de recursos OFDM de Sionna y reconstruye el grid de canal MIMO a partir de pilotos. El metodo combina reconstruccion conjunta fractional delay-Doppler, regularizacion espacial y un fallback robusto. La version V0.1 anade relajacion acotada de admision de soporte, penalizaciones de fiabilidad de trayectoria, regularizacion ridge sensible al ruido y regularizacion de coeficientes sensible a la correlacion.

No hay fase de entrenamiento ni dataset de aprendizaje: la implementacion requiere Sionna y su runtime de estimacion de canal OFDM. El autor documenta inferencia determinista en CPU, compilacion en eager-backend y smoke test en CPU; estas verificaciones son del autor y no han sido validado de forma independiente por los maintainers.

## Capacidades

- Estimacion de canal MIMO-OFDM completa a partir de pilotos, con reconstruccion conjunta delay-Doppler.
- Operacion training-free: no necesita pesos, entrenamiento, assets externos ni estadisticas offline.
- Regularizacion espacial y mecanismo de fallback robusto ante condiciones adversas.
- En V0.1: admision de soporte acotada, penalizacion de fiabilidad de trayectoria y regularizacion ridge/noise-aware.
- Integracion con Sionna Bench para evaluacion reproducible (configuracion 3GPP UMi uplink).
- Ejecucion determinista en CPU verificada por el autor.
- No ofrece generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues.

## Casos de uso

- Evaluacion reproductible de estimadores de canal en entornos 5G/6G: usar los runners incluidos de Sionna Bench con configuracion 3GPP UMi uplink (4x4 UPA, cuatro streams, 624 bins FFT) para comparar NMSE, BER y BLER de forma reproducible.
- Investigacion en AI-RAN: probar un estimador sin aprendizaje como baseline frente a estimadores neuronales, eliminando la dependencia de datos de entrenamiento y de pesos cuantizados.
- Prototipado de receptor en entornos simulados: integrar el estimador en una cadena de recepcion OFDM sobre Sionna para validar reconstruccion de rejilla con pilotos comb periodicos.
- Validacion en CPU de bajo coste: ejecutar la inferencia determinista en CPU para verificaciones de integridad y smoke tests sin GPU.
- Benchmark comparativo de metodos: aprovechar la comparativa documentada frente a SDDE-GC (reduccion media de NMSE del 14,16 %) como referencia en publicaciones y revisiones tecnicas.
- Desarrollo de utilidades sobre el runtime Sionna: importar `SDDEChannelEstimator` desde el checkout e integrarlo en pipelines propios que consuman rejillas de recursos y argumentos de runtime.

## Benchmarks y rendimiento

Datos descriptivos del autor para 3GPP UMi uplink normalizado, 3 km/h, 4x4 BS UPA (16 antenas de recepcion), cuatro streams, 624 bins FFT, 11 puntos Eb/N0 de -10 a +15 dB en pasos de 2,5 dB, semilla de setup 42, semilla de evaluacion 2026, 63 lotes Monte Carlo de tamano cuatro por punto y precision simple. Se comparan registros historicos con configuracion equivalente; no es un experimento emparejado nuevo ni un resultado oficial del leaderboard.

| Metrica | V0.1 frente a SDDE-GC (reduccion media relativa) | Victorias / empates / derrotas (11 puntos) |
|---|---|---|
| NMSE | 14,16 % | 11 / 0 / 0 |
| BER | 0,55 % | 10 / 0 / 1 |
| BLER | 0,96 % | 8 / 2 / 1 |

La reduccion de NMSE abarca del 10,74 % al 19,19 %. Se declara una degradacion de BER a 15 dB y una ligera degradacion de BLER a 0 dB. Menor es mejor en las tres metricas.

## Requisitos de hardware

- No requiere VRAM: implementacion training-free ejecutable en CPU.
- GPU recomendadas: no disponible; el autor solo documenta ejecucion en CPU.
- Cabe en cualquier GPU consumer, aunque no es necesario GPU.
- Despliegue: runtime compatible de Sionna Bench; instalacion separada para cada version y ejecucion de smoke y benchmark canonicos desde REPRODUCE.md.
- Latencia y throughput: no disponibles; solo se documenta inferencia determinista en CPU y smoke benchmark compartido.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| SANAD-SDDE V0.1 | Estimador delay-Doppler training-free | Sin pesos | Rejilla OFDM (624 bins FFT) | Mejora NMSE 14,16 % frente a SDDE-GC | Apache-2.0 |
| SDDE-GC | Baseline del mismo estimador | Sin pesos | Rejilla OFDM (624 bins FFT) | Referencia de comparacion | Apache-2.0 |
| Estimadores neuronales en Sionna Bench | Baselines aprendidos | No disponible | No disponible | No disponible | No disponible |

No hay otros modelos comparables con datos publicados en la informacion disponible.

## Limitaciones y advertencias

- Los resultados proceden de registros historicos con configuraciones equivalentes, no de un experimento emparejado ni de una validacion estadistica; no devono interpretarse como resultado oficial del leaderboard.
- Las verificaciones de inferencia en CPU son del autor; no hay validacion independiente de los maintainers.
- La geometria canonica probada es una UPA 4x4 de recepcion con pilotos comb periodicos ortogonales en dos epocas OFDM, pilotos de energia igual y soporte delay resoluble.
- No se demuestra comportamiento con patrones de pilotos dispersos arbitrarios, otras geometrias de recepcion, alta movilidad, canales medidos ni enlaces satelitales con Doppler extremo sin compensar.
- La varianza de error devuelta es un proxy especifico del metodo, no una posterior calibrada.
- SDDE V0.1 esta propuesto en un PR abierto y no esta representado como fusionado ni clasificado oficialmente por NVIDIA.
- No incluye pesos ni endpoint de inferencia; no sirve como checkpoint de Transformers.
- No hay datos disponibles sobre sesgos, idiomas ni alucinacion por tratarse de un estimador de senal, no de un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/MajdiA/SANAD-SDDE
- Preprint SDDE-GC: https://doi.org/10.5281/zenodo.25159554
- Preprint SDDE V0.1 (no revisado por pares): https://doi.org/10.5281/zenodo.25441340
- Software y evidencia V0.1: https://doi.org/10.5281/zenodo.25439718
- Salidas archivadas del baseline en Sionna Bench: https://github.com/NVlabs/sionna-bench/tree/2e923e9672f31ebfdd2eb192c54f0dadaea65090/outputs/mimo_ofdm_chest/shokri2026/3gpp-umi
- PR propuesto de integracion V0.1: https://github.com/NVlabs/sionna-bench/pull/9
- ORCID del autor: https://orcid.org/0009-0002-4826-3937
