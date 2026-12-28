# 1c99/zuna-p150

## Resumen

`1c99/zuna-p150` es un port no oficial de ZUNA1.1 (Zyphra) a TTNN, el stack de software de Tenstorrent, para ejecutar el codificador y el muestreador de 50 pasos de un autoencoder de difusión de EEG sobre una única tarjeta Tenstorrent Blackhole p150a. No es un modelo generativo de texto ni un modelo multimodal al uso: el artefacto publicado es código que reproduce la arquitectura y el procedimiento de inferencia de ZUNA1.1, sin incluir los pesos (se obtienen aparte desde el repositorio de Zyphra, bajo licencia Apache-2.0 y no gated).

El port toma ventanas fijas de EEG de 64 canales y 5 segundos (2560 tokens) y aplica un muestreador de difusión de 50 pasos para reconstruir canales faltantes, además de ofrecer una referencia en CPU de precisión fp32. Su relevancia es fundamentalmente experimental: demuestra que el codificador y el muestreador de ZUNA1.1 pueden ejecutarse en hardware de Tenstorrent, pero el propio autor advierte que el resultado de calidad del artículo original no se ha reproducido y que, con las posiciones de electrodos plantilla que usa el código de Zyphra, ZUNA reconstruye peor que una interpolación por spline esférico.

El repositorio es de uso exclusivamente investigador, no es un dispositivo médico y no está afiliado ni respaldado por Tenstorrent, Zyphra o PhysioNet. Los pesos no se distribuyen aquí; el código es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder de difusión de EEG basado en el codificador de ZUNA1.1 (transformer con RoPE, 16 capas en el codificador; muestreador de 50 pasos con un paso de decodificador trazado); ejecutado en TTNN |
| Parametros totales | No disponible en la información proporcionada (pesos de ZUNA1.1, no incluidos en este repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica como ventana de texto; entrada fija de 64 canales x 5 s (2560 tokens) |
| Tipos de cuantizacion | No disponible; se mencionan perfiles de ejecución `accurate` y bf16 como referencia de comparación, y una referencia fp32 en CPU |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Código: Apache-2.0. Pesos: Apache-2.0 según la model card de ZUNA1.1 (commit `10b9d6c8285ab808685f079f586bdafe3ad2c9a3`), con restricción de Zyphra a uso investigador |
| Formato de pesos | No se distribuyen pesos en este repositorio; se obtienen desde Zyphra/ZUNA1.1. Formatos: no disponible |

Otros datos operativos relevantes:

| Parametro | Valor |
|---|---|
| Hardware objetivo | 1x Tenstorrent Blackhole p150a, tt-metal `18b718f8` |
| Batch | 1 |
| Perfil | `accurate` |
| Pasos del muestreador | 50 |
| Entrada | 5 s de EEG de 64 canales |
| Salida | Unidades normalizadas (no microvoltios) |
| Versión de torch para referencia CPU | `2.11.0+cpu`, CPU con AVX2 |

## Arquitectura y entrenamiento

ZUNA1.1 es un autoencoder de difusión para señales de EEG de Zyphra. En este port se ejecutan dos componentes: el codificador (con tablas RoPE, carga de pesos y 16 capas, en modo eager) y el muestreador de 50 pasos (con un paso de decodificador trazado y sin lectura de resultados intermedios). La ventana de entrada está fija en 64 canales y 5 segundos, lo que corresponde a 2560 tokens. El único elemento variable por ventana son las muestras, los canales marcados como ausentes y el ruido inyectado.

No hay entrenamiento nuevo en este repositorio: se usan pesos sin modificar de Zyphra/ZUNA1.1. El autor indica que la referencia fp32 en CPU no se comparó salida a salida con el código de Zyphra, que el lector EDF y el filtrado son código propio del port, y que el trazado frente a eager solo se verificó bit a bit con perfiles anteriores. El artículo citado, sobre la primera versión de ZUNA, es Warner et al., arXiv:2602.18478 (2026).

## Capacidades

- Reconstrucción (imputación) de canales de EEG ausentes en ventanas de 64 canales y 5 segundos.
- Ejecución del codificador de ZUNA1.1 en una tarjeta Tenstorrent Blackhole p150a mediante TTNN.
- Ejecución del muestreador de difusión de 50 pasos con un paso de decodificador trazado.
- Referencia de precisión fp32 en CPU para comparación numérica.
- Verificación de exactitud: la comprobación v2 (`accurate`) pasa en 8 de 8 filas, midiendo cercanía a fp32 y no calidad del EEG.
- Pruebas de host sin tarjeta ni pesos (`pytest -m "not device"`).
- No es un modelo de texto: no hay generación de lenguaje, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No hay modo thinking, visión ni audio; las etiquetas think no aparecen en la documentación.

## Casos de uso

- Evaluación de la fidelidad numérica de un port: comparar la salida de la p150a con la referencia fp32 en CPU para detectar regresiones de precisión antes de integrar el modelo en un pipeline mayor. Es el uso que el propio autor documenta con el gate `accurate`.
- Prototipado de investigación en hardware Tenstorrent: medir el coste del codificador y del muestreador de ZUNA1.1 en un p150a (por ejemplo, 142,2 ms para una llamada al codificador en eager y 6958,5 ms para el muestreador de 50 pasos trazado) para estimar si la arquitectura es viable en ese acelerador.
- Reproducción metodológica de un artículo: disponer de una implementación independiente del pipeline de EEG de ZUNA1.1 para comprobar si una afirmación de calidad se sostiene fuera del código original.
- Estudio comparativo de métodos de imputación de EEG: usar el port como una de las líneas base junto a la interpolación por spline esférico, en un banco de pruebas sobre el conjunto EEG Motor Movement/Imagery Dataset 1.0.0 de PhysioNet.
- Desarrollo de kernels TTNN: el repositorio sirve como ejemplo de cómo portar un codificador transformer con RoPE y un bucle de difusión a TTNN con batch 1 y trazas de decodificador.
- Docencia y formación en despliegue de modelos biomédicos: demostrar con un caso real los problemas de cambiar de plataforma (CPU fp32 frente a acelerador), incluida la diferencia entre calidad numérica y calidad clínica.
- No se recomienda su uso para reconstrucción real de canales en aplicaciones clínicas ni de investigación biológica, dado que el resultado es peor que el spline en 10 de 12 ventanas con la disposición plantilla y en las 12 con la disposición idealizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos publicados son de reconstrucción de canales y de tiempo de ejecución:

| Metrica | Valor | Condiciones |
|---|---|---|
| NMSE de reconstrucción, ZUNA | 0,46 | 8 ventanas retenidas, 16 de 64 canales eliminados, fp32 en CPU |
| NMSE de reconstrucción, spline esférico | 0,42 | Mismas condiciones |
| NMSE de reconstrucción, p150a | 1,00 | Disposición idealizada; el spline da 0,42 |
| Ventanas con peor resultado que el spline (plantilla) | 10 de 12 | — |
| Ventanas con peor resultado que el spline (idealizada) | 12 de 12 | — |
| Llamada al codificador, eager | 142,2 ms | Batch 1, perfil `accurate`, mediana de 5, PC compartido y cargado |
| Muestreador de 50 pasos, trazado | 6958,5 ms | Mismo entorno; sin lectura de resultados |
| Paso individual del muestreador | 139,2 ms | Mediana / 50 |

El autor advierte que la diferencia de 0,46 frente a 0,42 es aproximadamente un error estándar, por lo que no hay un ganador general y no se reproduce la ventaja del artículo. El tiempo del muestreador supera los 5 s de señal de EEG que cubre. No se registró tiempo de llamada de extremo a extremo.

## Requisitos de hardware

- Una tarjeta Tenstorrent Blackhole p150a, con tt-metal `18b718f8` instalado en el entorno Python.
- VRAM no aplicable; el repositorio no publica requisitos de memoria ni ocupación del dispositivo.
- Referencia en CPU: procesador con AVX2 y torch exactamente `2.11.0+cpu`.
- No hay soporte documentado para GPU NVIDIA, ROCm, Apple Silicon ni consumer GPU.
- Despliegue: el repositorio incluye scripts (`reproduce.sh`) y código de inferencia en TTNN; no hay integraciones publicadas con vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 142,2 ms por llamada al codificador en eager y 6958,5 ms por muestreador de 50 pasos en un PC compartido y cargado; no se publica throughput.
- No cabe plantear una estimación de VRAM sin el tamaño de los pesos de ZUNA1.1, dato no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto/entrada | Rendimiento EEG | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| 1c99/zuna-p150 | Port TTNN de ZUNA1.1 (codificador + muestreador) | Pesos de ZUNA1.1, no disponibles aquí | 64 canales x 5 s (2560 tokens) | NMSE 0,46 (CPU fp32); 1,00 en p150a con disposición idealizada | Código Apache-2.0; pesos Apache-2.0 con restricción investigadora de Zyphra | Hugging Face (código) y GitHub |
| Zyphra/ZUNA1.1 | Modelo original de Zyphra | No disponible en la información proporcionada | No disponible en la información proporcionada | Referencia del artículo; no ejecutado en este port | Apache-2.0 con restricción investigadora | Hugging Face (no gated) |
| Interpolación por spline esférico (MNE-Python) | Método clásico de imputación | No aplica | No aplica | NMSE 0,42 con disposición plantilla | BSD 3-Clause (código adaptado) | Libre/abierto |

No se dispone de más alternativas comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- El resultado de calidad del artículo no se reproduce: ZUNA reconstruye peor que el spline esférico en 10 de 12 ventanas con la disposición plantilla y en las 12 con la disposición idealizada. No se deben usar los canales reconstruidos.
- La p150a ejecutó solo una disposición idealizada (NMSE 1,00), no el pipeline de Zyphra; por tanto, esto no es un veredicto sobre el artículo.
- La causa de la brecha restante no se conoce; el lector EDF y el filtrado son código propio del port.
- La referencia fp32 no se comparó salida a salida con el código de Zyphra.
- Solo se ha evaluado con un conjunto de datos, un tipo de ejecución y una semilla de ruido por sujeto; las grabaciones podrían estar en los datos de entrenamiento de ZUNA1.1.
- La comprobación de trazado frente a eager solo se verificó bit a bit con perfiles anteriores.
- Los canales reconstruidos son datos imputados, no mediciones.
- Uso exclusivamente investigador; no es un dispositivo médico ni sirve para diagnóstico o tratamiento. La model card de Zyphra restringe el software y los servicios a investigación y no los valida para uso médico o clínico.
- No es un port oficial: no está afiliado ni respaldado por Tenstorrent, Zyphra ni PhysioNet.
- El repositorio no distribuye pesos ni grabaciones; no hay comando que acepte grabaciones propias.
- Los tiempos se midieron en un PC compartido y cargado; no son cifras de host en reposo y no hay latencia extremo a extremo.
- El conjunto de datos (PhysioNet EEG Motor Movement/Imagery Dataset 1.0.0) tiene su propia licencia Open Data Commons Attribution v1.0 y requisitos de cita, independientes de los del código.
- El repositorio incluye código de terceros bajo BSD 3-Clause (Meta Lingua y MNE-Python) y la NOTICE de tt-metal.

## Enlaces

- Hugging Face: https://huggingface.co/1c99/zuna-p150
- Modelo base: https://huggingface.co/Zyphra/ZUNA1.1
- Repositorio GitHub: https://github.com/1c99/zuna-p150
- Documentación de ingeniería: https://github.com/1c99/zuna-p150/blob/main/docs/ENGINEERING.md
- Artículo citado (primera ZUNA): https://arxiv.org/abs/2602.18478
- Conjunto de datos: https://physionet.org/content/eegmmidb/1.0.0/
- Licencia del conjunto de datos: https://physionet.org/content/eegmmidb/view-license/1.0.0/
- DOI del conjunto de datos: https://doi.org/10.13026/C28G6P
- Artículo citado de PhysioNet: https://doi.org/10.1038/s44360-026-00096-z
