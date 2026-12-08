# briankkk/DeepSeek-V4.1-Flash-1017-Heretic-Sushi-STQ-2.7bpw

## Resumen

DeepSeek-V4.1-Flash-1017-Heretic-Sushi-STQ-2.7bpw es un paquete experimental de pesos publicado por el usuario briankkk en Hugging Face, pensado exclusivamente para su uso con Sushi, el runtime de inferencia para Apple Silicon desarrollado por beamivalice. No es un modelo entrenado desde cero ni un checkpoint oficial de DeepSeek: es una copia standalone del pack de cuantizacion de beamster, en el que se han sustituido 38 bancos de proyeccion de salida de atencion (`attn.wo_b`) por los del parche Heretic de pqhaz. El resto de tensores (expertos enrutados, MTP, vision, ficheros de loop) permanece identico al pack original.

El modelo subyacente es DeepSeek-V4.1-Flash, un transformer de tipo Mixture of Experts con 295.303.488.722 parametros totales segun los safetensors del repositorio, y un payload de expertos enrutados cuantizado a 2,7 bits por peso (etiqueta `2.7bpw`, que describe unicamente ese payload, no la tasa global del pack). El repositorio ocupa 401,9 GB y se distribuye bajo licencia MIT.

Su relevancia es acotada pero concreta: demuestra un flujo de trabajo de edicion selectiva de bancos de atencion sobre un pack ya cuantizado, con verificacion numerica reproducible (NMSE entre 0,00117968 y 0,00118757 en los bancos reencodeados, frente a 0,001445-0,002226 de los originales) y con reejecucion byte a byte de los 114 tensores generados. Es material de interes para quienes investigan cuantizacion post-entrenamiento y despliegue local en Apple Silicon, no para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (identificador `deepseek_v41`), con MTP y soporte de vision en el pack original |
| Parametros totales | 295.303.488.722 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en la configuracion de servicio probada (`--ctx-size 65536`) |
| Tipos de cuantizacion | STQ (Sushi Trellis Quantization) a 2,7 bpw en el payload de expertos enrutados; bancos `wo_b` en SPEC1 `spec1-w15`, ventana 15, K=5; escalas E8M0 en bloques 32x32; pesos fuente E4M3 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (shards `model-trunk-02.safetensors` a `model-trunk-39.safetensors` modificados), mas ficheros propios del formato Sushi (`trellis`, `suh`, `svh`) |
| Tamano del repositorio | 401,9 GB |
| Runtime requerido | Sushi 1.9.2 o compatible (no funciona con Transformers estandar) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con atencion multi-cabeza convencional y capas de expertos enrutados, complementado con MTP (multi-token prediction) y modulos de vision en el pack de origen. Este repositorio no entrena nada: parte del snapshot stock de Sushi `a54d27bc7053fa4a3dabd3b06377cf9c415080b8` y aplica el parche Heretic del snapshot `12d58ad0878b5008e80d720251adb969a0069412`, verificando contra la revision de indices de pesos y escalas de DeepSeek `08c8657f02291e11b6f6b63e0e16014f8e748518`.

La edicion afecta exclusivamente a `attn.wo_b` en las capas 2 a 39 (38 bancos). Cada banco editado se reencodeo con el encoder Sushi 1.9.2 (`de14c07`) mediante `sushi convert stq` en modo data-free (H=I), sin Hessian de calibracion; el autor indica explicitamente que no reprodujo la receta de calibracion privada del encoder original. Los pesos BF16 de origen se derivaron de los pesos E4M3 del parche y de las escalas E8M0 sin modificar, y una implementacion entera independiente coincidio byte a byte con las 76 matrices BF16 (parcheadas y originales). El kernel de referencia GPU de DeepSeek no se ejecuto directamente. La innovacion tecnica real es el procedimiento de sustitucion selectiva de bancos con verificacion NMSE y reproducibilidad byte a byte, no una mejora de arquitectura.

## Capacidades

- Generacion de texto conversacional multi-turno, segun las pruebas locales del autor con prompts cortos.
- Generacion de codigo: las dos respuestas de codigo de la prueba alcanzaron el limite de 256 tokens, sin evaluacion de correccion.
- Generacion de texto largo: una historia de 6.000 tokens sin runs de caracteres ni bloques repetidos de 150 caracteres detectados, aunque alcanzo el limite de salida; otra se detuvo de forma natural a los 2.667 tokens.
- Modo thinking: el pack conserva la infraestructura del modelo base, con etiquetas think en las respuestas; el autor observo una afirmacion no verificable sobre instrucciones de sistema en ese modo.
- Tool calling y function calling: no disponible (no documentado en la informacion proporcionada).
- Capacidades de agente y razonamiento multi-paso: no disponible (no documentado).
- Vision: el pack incluye ficheros de vision, pero la configuracion de servicio probada usa `--no-vision`.
- Capacidades multilingues: no disponible.
- Reduccion de rechazos: en una comparacion manual con las 10 primeras negativas confirmadas del pack stock por modo, el modelo modificado completo 3 respuestas y comenzo 5 truncadas en modo chat; en modo thinking completo 2, comenzo 3 truncadas e hizo una afirmacion no verificable. El autor advierte que no es un benchmark estandarizado.

## Casos de uso

- Investigacion en cuantizacion post-entrenamiento: el repositorio sirve como caso reproducible de sustitucion de bancos `wo_b` sobre un pack STQ ya cuantizado, con scripts y logs en `provenance/` para replicar el procedimiento en otros modelos.
- Despliegue local en Apple Silicon: con Sushi y `--memory-budget-gb 50`, permite ejecutar un MoE de 295.000 millones de parametros en un Mac de gama alta, util para prototipado offline sin GPU dedicada.
- Evaluacion de tecnicas de reduccion de rechazos: el parche Heretic permite estudiar como cambia el comportamiento de negativa del modelo sin reentrenar, comparando contra el pack stock con el mismo conjunto de prompts.
- Generacion de texto creativo de formato largo: las pruebas con historias de 2.667 y 6.000 tokens sin repeticiones detectadas lo hacen adecuado para experimentos de narrativa continua, siempre con supervision humana.
- Verificacion de formatos de cuantizacion: los tensores `trellis`, `suh` y `svh` y el decodificador CPU SPEC1 independiente permiten validar implementaciones de decodificacion STQ contra una referencia con NMSE concordante hasta 9e-12.
- Docencia y divulgacion tecnica: como ejemplo didactico de pipeline completo (snapshot, parche, reencode, medicion NMSE, reproduccion byte a byte) en cursos de compresion de modelos.
- Pruebas de inferencia con MTP y cache de prefijos: la configuracion de servicio incluye `--mtp`, `--prefix-cache-disk 20GB` y `--ssd-prefetch 65`, util para medir latencia en escenarios de contexto largo en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de error de reconstruccion (NMSE) y pruebas locales cualitativas, que no constituyen evaluaciones de capacidad:

| Metrica | Bancos reencodeados (Heretic) | Bancos stock originales |
|---|---|---|
| NMSE por capa | 0,00117968 - 0,00118757 | 0,001445 - 0,002226 |
| NMSE ponderado por energia | 0,00118193 | no disponible |
| Media aritmetica NMSE | no disponible | 0,001760 |
| Concordancia decodificador CPU independiente | dentro de 9e-12 | no aplica |

## Requisitos de hardware

- VRAM/RAM unificada: el autor probo con `--memory-budget-gb 50` en un Mac Apple Silicon; el repositorio completo ocupa 401,9 GB en disco.
- GPU recomendadas: no disponible; el runtime Sushi esta orientado a Apple Silicon y no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no hay datos que lo confirmen; el tamano del repositorio y el presupuesto de memoria de 50 GB apuntan a equipos Apple de gama alta con memoria unificada amplia.
- Opciones de despliegue: exclusivamente Sushi 1.9.2 o compatible (`sushi serve`); no es cargable con vLLM, llama.cpp, Ollama ni TGI segun la model card.
- Configuracion probada: `--ctx-size 65536 --mtp --memory-budget-gb 50 --no-vision --max-concurrent 1 --prefix-cache-disk 20GB --prefix-cache-mem 0 --ssd-prefetch 65 --expert-cache-bias medium`, con puerto por defecto 12345 (pruebas en 12347).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Runtime | Notas |
|---|---|---|---|---|---|---|
| Este pack (briankkk) | 295.303.488.722 | 65.536 | STQ 2,7 bpw + SPEC1 w15 K=5 | MIT | Sushi | 38 bancos `wo_b` sustituidos por el parche Heretic |
| beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw | no disponible | no disponible | STQ 2,7 bpw | no disponible | Sushi | Pack stock de referencia, sin parche Heretic |
| pqhaz/DeepSeek-V4.1-Flash-1017-heretic | no disponible | no disponible | no disponible | no disponible | no disponible | Checkpoint Heretic completo del que se extrajo el parche |
| DeepSeek-V4.1-Flash original | no disponible | no disponible | FP8 (E4M3 + escalas E8M0) | no disponible | GPU | Fuente de pesos y escalas verificada por el autor |

## Limitaciones y advertencias

- No es una recuantizacion completa del checkpoint Heretic: solo se sustituyeron 38 bancos `attn.wo_b`; el resto de tensores es stock.
- No es un lanzamiento oficial de DeepSeek, pqhaz ni Sushi; el autor lo califica de no oficial y experimental.
- Requiere Sushi; no funciona con un cargador generico de Hugging Face Transformers.
- El adaptador de loop incluido no se probo con estas ediciones.
- La etiqueta 2,7 bpw describe solo el payload de expertos enrutados, no la tasa global del pack.
- La calibracion data-free (H=I) no reproduce la receta privada del encoder original, lo que puede degradar la fidelidad respecto al pack stock.
- `expert-cache-bias medium` es una opcion de enrutamiento con perdida.
- Las pruebas locales son cualitativas y con muestras pequenas: cinco prompts cortos, dos respuestas de codigo truncadas a 256 tokens y comparaciones de rechazos no estandarizadas.
- No se establecio una generacion completada de forma natural por encima de 4.000 tokens.
- El autor advierte que las afirmaciones de calidad y KLD del pack stock no miden este modelo modificado.
- Riesgo de alucinacion y sesgos: no documentados especificamente; el autor observo una afirmacion no verificable sobre instrucciones de sistema en modo thinking.
- Idiomas soportados: no disponibles.
- La licencia MIT permite uso comercial, pero la ausencia de evaluaciones de seguridad y fiabilidad desaconseja produccion sin validacion propia.
- La reproducibilidad byte a byte se verifico solo en la misma maquina e instalacion de Sushi, reutilizando entradas ya descargadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/briankkk/DeepSeek-V4.1-Flash-1017-Heretic-Sushi-STQ-2.7bpw
- Pack stock de referencia: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw
- Parche Heretic: https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- Runtime Sushi: https://github.com/beamivalice/sushi
