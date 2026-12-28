# 1c99/medasr-p150

## Resumen
MedASR-p150 es un port no oficial del modelo MedASR de Google a aceleradores Tenstorrent Blackhole (en concreto, una tarjeta p150a), desarrollado por el usuario 1c99 y publicado en Hugging Face. El modelo original es un Conformer de 105 millones de parametros con cabeza CTC, disenado por Google para dictado medico en ingles y distribuido bajo los terminos HAI-DEF. Este repositorio aporta unicamente el codigo de ejecucion (TTNN / tt-metal) para llevar el encoder y la cabeza CTC a la tarjeta, manteniendo las caracteristicas log-mel en el host.

Su relevancia radica en demostrar que un modelo ASR medico puede ejecutarse por completo en un acelerador no-NVIDIA con latencias de unos 23 ms por segmento de 18,3 segundos (mediana, batch 1, una sola p150a). El repositorio no contiene pesos, audio ni transcripciones: solo codigo y evidencia de evaluacion, con un "accuracy gate" que compara los resultados de la tarjeta con los de la CPU (14 de 14 filas superadas).

Se publica explicitamente como "solo para investigacion", no como dispositivo medico, y no esta afiliado ni respaldado por Tenstorrent, Google ni Babylon Health.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) + cabeza CTC |
| Parametros totales | 105 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | fragmentos de 20 s, 512 frames de encoder |
| Tipos de cuantizacion | no disponible (solo se menciona ejecucion en fp32 y en 16 bits en CPU) |
| Idiomas soportados | ingles |
| Licencia | codigo Apache-2.0; pesos bajo HAI-DEF terms (restrictivos) |
| Formato de pesos | no disponible (los pesos no se alojan en el repo; se descargan de google/medasr, gated) |

## Arquitectura y entrenamiento
El modelo base es el MedASR de Google, descrito en el articulo de Wu et al. (arXiv:2605.16555). Se trata de un Conformer de 105 millones de parametros con una cabeza CTC orientada a reconocimiento de voz medico y entrenado para dictado clinico. Requiere audio en ingles, 16 kHz mono y batch 1; el encoder y la cabeza CTC se compilan y trazan para una unica forma de fragmento de 20 segundos (padded a 512 frames de encoder). Las caracteristicas log-mel se calculan en el host y se suben a la tarjeta.

En el port se implementa decodificacion CTC voraz (greedy). No se descarga ni se ejecuta el modelo de lenguaje de 6-gramos incluido en la distribucion de Google, ni la Temporal Posterior Fusion del articulo. El entrenamiento y datos exactos empleados por Google no se detallan en la informacion proporcionada; el modelo original se presenta como "pre-trained for medical dictation" y como punto de partida para desarrolladores.

## Capacidades
- Reconocimiento automatico de voz en ingles para dictado medico (el proposito declarado del modelo original).
- Transcripcion de audio mono a 16 kHz, en fragmentos de hasta 20 segundos, en batch 1.
- Ejecucion del encoder y de la cabeza CTC en una Tenstorrent Blackhole p150a mediante TTNN / tt-metal v0.81.0-rc1.
- Decodificacion greedy CTC (argmax en la tarjeta) con lectura posterior de ids de token.
- Interfaz programatica mediante scripts de evaluacion (`dev/rs_*.sh`) y tests con pytest.
- No soporta tool calling, agentes, vision, audio bidireccional ni modo de razonamiento.

## Casos de uso
- Investigacion en hardware alternativo: validar y reproducir el pipeline ASR medico sobre una p150a comparando resultados con los de CPU mediante el accuracy gate incluido.
- Benchmark de latencia en aceleradores Tenstorrent: medir tiempos de extremo a extremo (log-mel, subida, encoder trazado, cabeza CTC, argmax, lectura) sobre segmentos fijos de 18,3 s.
- Desarrollo de pipelines de dictado medico experimentales: usar el port como base de codigo para integrar MedASR en entornos de investigacion con hardware Blackhole.
- Analisis de robustez: el repositorio documenta errores sobre conversaciones medico-paciente de PriMock57 (WER 0,4713; 47 errores por cada 100 palabras) para estudiar modos de fallo, especialmente deleciones.
- Revision de transcripciones por humanos: servir como punto de partida para estudios sobre revision humana obligatoria de salidas ASR en contexto clinico (el autor recomienda que cada transcripcion sea revisada por una persona).
- Evaluacion de cuantizacion y numerica: comparar fp32 en tarjeta frente a fp32/16 bits en CPU, incluyendo los casos de transcripciones vacias (14 de 171 items vacios frente a 12 en el pipeline de Google).
- Demostracion tecnica de ports TTNN: referencia para trasladar otros modelos Conformer/CTC a tt-metal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio si publica datos de precision y velocidad propios:

| Medicion | Resultado |
|---|---|
| Accuracy gate (filas superadas) | 14 de 14 |
| WER en PriMock57 (171 segmentos, conversacion) | 0,4713 (Google: 0,4703) |
| WER doctor / paciente | 0,447 / 0,532 |
| Errores totales | 2.000 palabras, de las cuales 1.168 son deleciones |
| Transcritos vacios | 14 de 171 (Google: 12) |
| Revision IA de 20 transcripciones | 9 con termino medico o numero erroneo; 5 con perdida al inicio; 1 vacia |

| Medicion de velocidad (p150a, 18,3 s, batch 1) | Mediana | p99 | Tarjeta sola (mediana) |
|---|---|---|---|
| Ronda 1 | 23,14 ms | 24,01 ms | 20,97 ms |
| Ronda 2 | 23,12 ms | 23,94 ms | 20,97 ms |
| Ronda 3 | 23,06 ms | 23,86 ms | 20,97 ms |

Las tres rondas estan etiquetadas como "not quiet" (carga media del PC superior a 1,5 al inicio). Equipo: AMD Ryzen 7 9700X, 64 GB DDR5, PCIe Gen5 x16, Ubuntu 24.04.5, tt-metal v0.81.0-rc1 (`18b718f8`). No hay comparacion con NVIDIA.

## Requisitos de hardware
- Hardware de inferencia: una Tenstorrent Blackhole p150a; no esta soportado en CPU como destino de ejecucion del port (la CPU solo se usa para validacion y calculo de log-mel).
- VRAM: no disponible; el modelo tiene 105 M de parametros, pero no se publican cifras de memoria.
- GPU recomendadas: no aplica; no hay soporte CUDA en este repositorio.
- Cabe en GPU de consumo: no aplica al port (requiere Blackhole).
- Entorno: tt-metal v0.81.0-rc1 (`18b718f8`) compilado en `$HOME/tt-metal`, Python 3.12.
- Despliegue: scripts `dev/host_env.sh` y `dev/fetch_weights.sh`; no hay servidor ni CLI (`tt serve` y `tt-model serve` no aplican).
- Latencia: ~23 ms de mediana por segmento de 18,3 s (ver tabla de rendimiento); throughput no disponible.
- Requisitos de red previos: aceptar los terminos HAI-DEF en google/medasr con cuenta propia para descargar pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedASR-p150 (este port) | 105 M | 20 s por fragmento | WER 0,4713 en PriMock57; ~23 ms/18,3 s en p150a | Codigo Apache-2.0; pesos HAI-DEF | Codigo en HF/GitHub; pesos gated |
| MedASR (Google, original) | 105 M | no disponible | WER 0,4703 en PriMock57 con su pipeline completo (incluye LM 6-gram) | HAI-DEF terms | gated en google/medasr |
| Otros modelos ASR medico | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Solo para investigacion: no es dispositivo medico ni sirve para diagnostico, tratamiento o gestion clinica.
- El port no incluye pesos; estos permanecen en el repositorio gated de Google bajo terminos HAI-DEF que restringen el uso.
- Evaluado en conversacion (PriMock57), no en dictado, radiologia ni vocabulario especializado, que era el proposito original del modelo.
- WER altisimo en conversacion: ~47 errores por cada 100 palabras, dominado por deleciones (1.168 de 2.000).
- Puede devolver transcripciones vacias (14 de 171) y perder tramos largos al inicio de segmentos.
- Solo ingles, 16 kHz mono y batch 1; no se verifico el empalme de grabaciones mas largas que 20 s.
- Decodificacion greedy CTC; no se usa el LM de 6-gramos ni Temporal Posterior Fusion, lo que limita la precision frente al pipeline de Google.
- Una unica forma de fragmento compilada (20 s, 512 frames); no hay flexibilidad dinámica.
- Sin servidor, CLI ni imagen de contenedor: la ejecucion es mediante scripts de evaluacion.
- Mediciones de velocidad etiquetadas como "not quiet"; no se reclama ninguna mejora de rendimiento.
- Riesgo de alucinacion/errores en terminos medicos y numeros: la revision IA de 20 transcripciones detecto errores en 9; se exige revision humana de cada transcripcion.
- Sin afiliacion ni respaldo de Tenstorrent, Google ni Babylon Health.

## Enlaces
- Hugging Face: https://huggingface.co/1c99/medasr-p150
- Repositorio de codigo: https://github.com/1c99/medasr-p150
- Licencia de pesos: https://github.com/1c99/medasr-p150#model-licence-and-weights
- Modelo original (gated): https://huggingface.co/google/medasr
- Paper: https://arxiv.org/abs/2605.16555
- Referencia adicional: https://arxiv.org/abs/2204.00333
