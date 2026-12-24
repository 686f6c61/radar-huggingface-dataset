# HelgeKeck/Mistral-5-Nano-95B-A7B-Nibbler

## Resumen

`HelgeKeck/Mistral-5-Nano-95B-A7B-Nibbler` no es un modelo cargable de forma autonoma, sino un fichero lateral de cuantizacion en NVFP4 (`trunk-nvfp4.safetensors`, 1.870.458.664 bytes) destinado al servidor de inferencia Nibbler para Mistral 5 Nano sobre NVIDIA N1X. Se deriva del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (95B parametros totales, 7B activos, arquitectura MoE) y contiene 200 matrices de las proyecciones lineales del trunk cuantizadas a 4 bits.

Su proposito es alimentar la opcion de trunk de 4 bits (`--trunk4`) de Nibbler, de modo que cada token generado lea menos bytes. Sin este fichero, el servidor redondea las matrices al cargar; con el, utiliza valores calibrados mediante GPTQ con escalas NVFP4, lo que reduce aproximadamente a la mitad el error introducido por el trunk de 4 bits.

Es relevante porque documenta de forma transparente el compromiso entre calidad (divergencia KL frente al modelo en BF16) y velocidad en un servidor de inferencia local, y porque publica el manifiesto completo con las cifras por matriz y los hashes del corpus de calibracion. El fichero esta pensado para usarse unicamente con el modelo base en el commit `8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Side file de cuantizacion NVFP4 (E2M1) para el trunk de un modelo MoE del base `NemoChonk-Nano-95B-A7B-Preview`; no es un modelo completo |
| Parametros totales | 95B en el modelo base; el fichero contiene 200 matrices cuantizadas |
| Parametros activos | 7B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4: valores E2M1, una escala E4M3 por cada 16 valores y una escala FP32 por matriz |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`) |
| Formato de pesos | safetensors (`trunk-nvfp4.safetensors`) mas manifiesto JSON |

## Arquitectura y entrenamiento

El fichero contiene las proyecciones lineales del trunk en NVFP4: todas las proyecciones de entrada y salida de atencion lineal (GDP) y de atencion (DSA), los `w1`/`w2` de expertos densos y compartidos y las proyecciones `latent` down/up. La cabeza MTP no se incluye y el servidor la redondea al cargar. El modelo base es un MoE de 95B parametros totales con 7B activos, con atencion lineal GDP, atencion DSA y cabeza MTP; el detalle completo de la arquitectura del base no esta disponible en la informacion proporcionada.

La cuantizacion se realizo por matriz con una escala FP32 (`amax / 2688`), asignando cada 16 valores la escala E4M3 que minimiza el error ponderado por la Hessiana, seguida de GPTQ bajo esas escalas (orden de activacion estatico, bloques de 128, damping 0,1) con el redondeo del propio servidor. Las Hessianas se obtienen de la pasada forward del modelo en BF16 en dos mitades del corpus de calibracion (aproximadamente 260K tokens cada una). El corpus de calibracion incluye solo texto publicable: fuentes de la biblioteca estandar de Python y topics de pydoc (PSF-2.0), codigo y documentacion de Nibbler (MIT) y conversaciones generadas por el modelo Qwen4 en un servidor Nibbler, recodificadas con el tokenizador de Mistral y con el formato de chat de Mistral 5 Nano.

## Capacidades

- Cuantizacion NVFP4 calibrada para las proyecciones lineales del trunk del modelo base.
- Reduccion del error de cuantizacion del trunk de 4 bits aproximadamente a la mitad frente al redondeo en carga.
- Integracion con el servidor Nibbler para el modelo Mistral 5 Nano en NVIDIA N1X mediante `--trunk4 gdp,dsa,dense,shared,mtp --trunk4-file trunk-nvfp4.safetensors`.
- Descarga automatizada y verificacion SHA-256 desde Nibbler App.
- No aporta capacidades generativas por si mismo; hereda las del modelo base (`pretraining`/chat), cuyo detalle no esta disponible.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local rapida en NVIDIA N1X: activar la opcion `--trunk4` de Nibbler con este fichero para reducir el tiempo por token de 21,3 ms (trunk de 8 bits) a 16,2 ms con `gdp,dsa,dense,shared`, priorizando velocidad sobre calidad.
- Despliegue de bajo ancho de memoria: usar el fichero para almacenar el trunk en 4 bits y reducir el trafico de memoria por token en un servidor Nibbler en produccion local.
- Evaluacion de compromiso calidad/velocidad en pipelines internos: comparar los grupos de 4 bits (`gdp,dsa` frente a `gdp,dsa,dense,shared` o anadiendo `latent`) segun las cifras de KL y coincidencia del top token publicadas en el manifiesto.
- Integracion de Nibbler App: automatizar la descarga y verificacion SHA-256 (`a3a8325b7ee36ed1e6844ad022fcad57618de66b81c79e5e8b7ce1a3d0ea1a5d`) desde el campo "4-bit side file" o el asistente de configuracion.
- Reproducibilidad de cuantizaciones: utilizar `trunk-nvfp4.manifest.json` para auditar cada matriz, sus cifras y los hashes de las mitades del corpus.
- Base para recetas GPTQ/NVFP4: reutilizar la metodologia (escala FP32 `amax/2688`, E4M3 por 16 valores, GPTQ con bloques de 128 y damping 0,1) como referencia para otros ficheros laterales.

## Benchmarks y rendimiento

Datos del autor frente al modelo en BF16 (divergencia KL media y coincidencia del top token, 1.473 posiciones; los grupos no cuantizados a 4 bits van en 8 bits y la cabeza de salida en 8 bits):

| Grupos en 4 bits | KL | Same top token |
|---|---|---|
| Ninguno (trunk de 8 bits) | 0,0015 | 98,4 % |
| `gdp,dsa` con este fichero | 0,0062 | 96,8 % |
| `gdp,dsa,dense,shared` con este fichero | 0,0092 | 96,6 % |
| `gdp,dsa,dense,shared,latent` con este fichero | 0,0139 | 96,0 % |
| Los mismos grupos redondeados al cargar (sin fichero) | 0,0301 | 94,9 % |

Latencia por paso de decodificacion de una solicitud (medida en N1X, diciembre de 2026): 21,3 ms con trunk de 8 bits, 17,6 ms con `gdp,dsa` y 16,2 ms con `gdp,dsa,dense,shared`. No hay datos de MMLU, HumanEval u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 1,87 GB; la VRAM total del modelo base no esta disponible en la informacion proporcionada.
- GPU objetivo documentada: NVIDIA N1X (es la plataforma del servidor Nibbler para Mistral 5 Nano).
- GPU recomendadas adicionales: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor Nibbler (`--trunk4 gdp,dsa,dense,shared,mtp --trunk4-file trunk-nvfp4.safetensors`) y Nibbler App para descarga y verificacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: 16,2-17,6 ms por token en N1X con trunk de 4 bits frente a 21,3 ms con trunk de 8 bits, segun los grupos activados. Throughput no disponible.

## Comparativa con modelos similares

| Criterio | Este fichero (NVFP4 con fichero) | Mismos grupos, redondeo en carga | Trunk de 8 bits |
|---|---|---|---|
| Formato | SafeTensor NVFP4 calibrado (GPTQ) | Rounding al cargar | 8 bits |
| KL frente a BF16 (`gdp,dsa`) | 0,0062 | no disponible | 0,0015 |
| Same top token (`gdp,dsa`) | 96,8 % | no disponible | 98,4 % |
| KL (`gdp,dsa,dense,shared,latent`) | 0,0139 | 0,0301 | 0,0015 |
| Latencia por token | 17,6 ms (`gdp,dsa`) / 16,2 ms (`gdp,dsa,dense,shared`) | no disponible | 21,3 ms |
| Licencia | Mistral 5 Ecosystem Open-Weight | Mistral 5 Ecosystem Open-Weight | Mistral 5 Ecosystem Open-Weight |

Comparativas con otros modelos de la misma categoria (95B MoE o cuantizaciones NVFP4 de terceros): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo cargable por si mismo: solo funciona como fichero lateral del servidor Nibbler con `mistralai/NemoChonk-Nano-95B-A7B-Preview` en el commit `8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07`.
- El trunk de 4 bits esta desactivado por defecto en Nibbler porque no supera su control de calidad propio; las respuestas difieren ligeramente del modelo original. Activar solo cuando importe mas la velocidad.
- La cabeza MTP no se incluye en el fichero y el servidor la redondea al cargar.
- Riesgo de alucinacion: no documentado en la informacion disponible; heredado del modelo base.
- Sesgos conocidos: no disponible.
- Idiomas y contexto: no disponible en la informacion proporcionada.
- Licencia `mistral-5-ecosystem-open-weight-license` con restricciones de uso; el fichero incluye `LICENSE.md` y requiere la atribucion "2026 - Mistral".
- El corpus de calibracion esta limitado a texto publicable (codigo de Python de biblioteca estandar, docs de Nibbler y conversaciones generadas por Qwen4); puede no reflejar dominios especializados.
- El repositorio registra 0 descargas y 0 likes, lo que no garantiza validacion de la comunidad; conviene verificar el SHA-256 antes de su uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HelgeKeck/Mistral-5-Nano-95B-A7B-Nibbler
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Servidor Nibbler for Mistral 5 Nano: https://github.com/HelgeMagnusKeck/Nibbler-Mistral-5-Nano
- Nibbler App: https://github.com/HelgeMagnusKeck/Nibbler-App
