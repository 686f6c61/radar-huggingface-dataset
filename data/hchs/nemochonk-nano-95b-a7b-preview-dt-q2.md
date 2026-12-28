# HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q2

## Resumen

NemoChonk-Nano-95B-A7B-Preview-DT-Q2 es una cuantizacion comunitaria (no oficial) del checkpoint Mistral 5 Nano Preview, un modelo de mezcla de expertos (MoE) de 95.000 millones de parametros totales y aproximadamente 7.000 millones de parametros activos por token. La publica el usuario HCHs el 28 de diciembre de 2026 y deriva de la version Native del mismo autor, que a su vez parte del checkpoint original de Mistral. El modelo resuelve el problema del despliegue de un MoE de gran tamano en hardware limitado: reduce el peso de los 14.336 expertos enrutados principales a 2,347 bits efectivos por peso (incluidas las escalas), lo que deja el conjunto completo en 41,879 GB.

La innovacion clave es el esquema de cuantizacion Q2 propio del motor doit: un bit de signo por peso mas un selector de vector de magnitud de cuatro elementos, con identificadores de 7 bits para W1 y de 3 bits para W2. Las escalas E8M0 originales se comprimen sin perdida a un flujo de codigo de dos bits con excepciones. El modelo conserva intactos el nucleo (expertos compartidos, atencion, enrutamiento, MTP y tokenizador), el codificador de vision y los 512 expertos de borrador MXFP4, por lo que la cuantizacion solo afecta a W1 y W2 de los expertos enrutados.

Es relevante ahora porque permite ejecutar un MoE de casi 95.000 millones de parametros en hardware de consumo o semiprofesional con ROCm, descargando los expertos desde SSD con doble buffer, y porque el autor publica diagnosticos de fidelidad frente a Native (84,93 % y 86,42 % de acuerdo en pruebas sinteticas) en lugar de solo reclamaciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con atencion, expertos compartidos y expertos de borrador MTP; codificador de vision nativo |
| Parametros totales | 95B (segun el nombre del modelo; no se especifica el desglose exacto) |
| Parametros activos | A7B (aproximadamente 7B activos; solo se enrutan 14.336 expertos principales) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2 propio (bit de signo + selector de vector de magnitud de 4 elementos; W1 con IDs de 7 bits, W2 con IDs de 3 bits) para los expertos enrutados principales; MXFP4 original para los 512 expertos de borrador; escalas E8M0 comprimidas sin perdida a 2 bits con excepciones. KV cache en BF16, FP8 E4M3FN y FP4 E2M1 |
| Idiomas soportados | no disponible (las pruebas de humo incluyen coreano, ingles, aritmetica y Python) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia de pesos abiertos del ecosistema Mistral 5) |
| Formato de pesos | `.dt` (doit): nano-core.dt, nano-experts.dt y nano-vision.dt |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 14.336 expertos enrutados principales, expertos compartidos, atencion, enrutamiento aprendido y cabezas MTP (multi-token prediction) para decodificacion especulativa. Los 512 expertos de borrador MTP conservan sus bytes MXFP4 originales, lo que permite decodificacion especulativa con MTP3. El codificador de vision y su adaptador se cargan bajo demanda desde nano-vision.dt.

No se ha realizado ningun ajuste fino: la cuantizacion parte de la version Native verificada y solo recuantiza W1 y W2 de los expertos enrutados principales. El resto del modelo (nucleo, vision y expertos de borrador) es identico byte a byte a Native. El almacenamiento efectivo de los expertos cuantizados es de 2,347 bits por peso incluida escalas, y el repositorio ocupa 41,9 GB. Las cachés KV de los modelos principal y MTP admiten de forma independiente BF16, FP8 E4M3FN y FP4 E2M1, con BF16 por defecto.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de alta eficiencia por parametro activo.
- Decodificacion especulativa mediante cabezas MTP (MTP3) con expertos de borrador MXFP4.
- Razonamiento y aritmetica basica (validado en pruebas de humo con prompts de aritmetica).
- Generacion de codigo (validado en pruebas de humo con prompts de Python).
- Capacidad multilingue parcial: las pruebas de humo incluyen prompts en coreano e ingles; no hay lista oficial de idiomas.
- Vision: dispone de codificador de vision y adaptador nativos cargados bajo demanda.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de 95B en estaciones de trabajo con GPU AMD: el modelo se ejecuta con el motor doit en ROCm sobre una Radeon 8060S, cargando los expertos desde NVMe, lo que permite inferencia local de un modelo de escala de servidor en hardware no profesional.
- Prototipado de aplicaciones con decodificacion especulativa: los 512 expertos de borrador MTP3 sirven para acelerar la generacion de codigo y texto en entornos de desarrollo, con verificacion de los borradores de KV a 16, 8 y 4 bits.
- Evaluacion de tecnicas de cuantizacion agresiva: sirve como banco de pruebas para investigadores que quieran comparar Q2 frente a Native y Q3 en fidelidad (KL) y en ahorro de disco (4,54 GB menos que Q2 v1).
- Asistencia a la programacion en Python: las pruebas de humo validaron generacion de codigo Python, por lo que es apto para completado y generacion de funciones en entornos sin GPU de gama alta.
- Pipelines de vision bajo demanda: nano-vision.dt se carga solo cuando se necesita, de modo que se puede mantener el modelo en modo texto sin penalizar el consumo de memoria.
- Servicios de chat locales con API compatible: el servidor de doit expone la API `doit-nano-q2` y una interfaz de chat y monitor, util para desplegar pruebas internas de conversacion con prompts multilingues.
- Validacion de integridad de pesos en produccion: el repositorio incluye checksums (nano-q2-v2.json) y un script verify_quant.py para comprobar cada registro de experto antes del despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son diagnosticos de fidelidad frente a Native y mediciones del motor:

| Metrica | Valor |
|---|---|
| Acuerdo next-token (diagnostico mixto) | 84,93 % |
| KL media (diagnostico mixto) | 0,12653 nats |
| Acuerdo next-token (held-out) | 86,42 % |
| KL media (held-out) | 0,11462 nats |
| Prefill en Radeon 8060S (prompt Native de 4.044 tokens) | 199,6 tok/s |
| TTFT en Radeon 8060S (prompt Native de 4.044 tokens) | 20,28 s |
| Revision previa del motor (mismo test) | 117,0 tok/s y 34,60 s TTFT |
| Tamano total en disco | 41,879 GB |
| Bits efectivos por peso de experto | 2,347 bits (incluidas escalas) |

Los propios diagnosticos del autor advierten de que son pruebas sinteticas cortas y no establecen calidad general, paridad en contexto largo ni precision de vision.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 41,879 GB; el nucleo y la vision se mantienen en memoria y los expertos se transfieren desde SSD, por lo que la VRAM necesaria es inferior al tamano total del modelo. No se publica una cifra exacta de VRAM minima.
- GPU recomendadas: entorno ROCm con HIP RTC. El autor ha probado en Radeon 8060S (GPU integrada de AMD) con el archivo de expertos en un NVMe interno. No hay datos de rendimiento para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, al menos en Radeon 8060S con ROCm y SSD NVMe; no hay datos para otras GPU de consumo.
- Opciones de despliegue: exclusivamente el motor doit (servidor propio con API, interfaz de chat y monitor); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 199,6 tok/s de prefill y 20,28 s de TTFT para un prompt de 4.044 tokens en Radeon 8060S con la revision 8bd6a83 del motor. No hay datos de generacion (decode) ni de contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-DT-Q2 (este) | 95B totales, A7B activos | no disponible | 84,93 % acuerdo next-token frente a Native; 199,6 tok/s prefill en Radeon 8060S | Mistral 5 Ecosystem Open-Weight License | Hugging Face, motor doit |
| NemoChonk-Nano-95B-A7B-Preview-DT-Native | 95B totales, A7B activos | no disponible | Referencia de fidelidad (pesos sin cuantizar en expertos) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, motor doit |
| NemoChonk-Nano-95B-A7B-Preview-DT-Q2 v1 | 95B totales, A7B activos | no disponible | Calidad diagnostica igual o ligeramente inferior a v2; 46,4 GB (4,54 GB mas que v2) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, motor doit |
| Mistral 5 Nano Preview (checkpoint original) | 95B totales, A7B activos | no disponible | no disponible en la informacion proporcionada | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |

No se dispone de datos de modelos comparables de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q2 es agresiva: 2,347 bits por peso incluida escalas. Los diagnosticos de fidelidad (84,93 % y 86,42 % de acuerdo next-token) son sinteticos y cortos; no garantizan calidad general, paridad en contexto largo ni precision de vision. El autor recomienda conservar Native para recuperacion sin perdida.
- Solo se ejecuta con el motor doit en ROCm con HIP RTC; no hay soporte documentado para CUDA, vLLM, llama.cpp u otros runners. El despliegue depende del codigo y las dependencias del repositorio doit.
- El rendimiento medido corresponde a una unica configuracion (Radeon 8060S con NVMe interno); no hay datos de latencia de decode, throughput sostenido ni contexto largo.
- No se han publicado datos de sesgos, alucinacion ni evaluaciones de seguridad del modelo.
- Los idiomas soportados no estan documentados oficialmente; las pruebas de humo solo cubren coreano, ingles, aritmetica y Python.
- La licencia es la Mistral 5 Ecosystem Open-Weight License, con condiciones de uso y licenciamiento comercial; es obligatorio revisar el archivo LICENSE.md antes de un uso en produccion.
- Es una cuantizacion comunitaria no oficial, sin afiliacion con Mistral; la calidad y el soporte dependen del autor y de la comunidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q2
- Modelo base Native: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native
- Checkpoint original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0559a4da5683056bcc5547f0a2a18
- Repositorio del motor doit: https://github.com/hanchangha1127/doit
- Guia de setup: https://github.com/hanchangha1127/doit/blob/main/agent.md
- Documentacion de sensibilidad y formato: https://github.com/hanchangha1127/doit/blob/main/docs/quant.md
- Mediciones y caveats: https://github.com/hanchangha1127/doit/blob/main/docs/benchmarks.md
- Revision del motor 8bd6a83: https://github.com/hanchangha1127/doit/tree/8bd6a83b101f120d035b691e4544e9375b29a47e
- Archivos del repositorio: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q2/tree/main
- Licencia: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q2/blob/main/LICENSE.md
