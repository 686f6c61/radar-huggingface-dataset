# BrnCorp/wwt-parakeet-v2-en-npu-mediatek

## Resumen
wwt-parakeet-v2-en-npu-mediatek es un paquete de reconocimiento automatico del habla (ASR) en ingles derivado del modelo nvidia/parakeet-tdt-0.6b-v2, convertido por BrnCorp.ie para ejecutarse en la NPU de MediaTek mediante LiteRT. Su proposito concreto es servir como motor de transcripcion offline en la aplicacion Android "What was that?" (BrnCorp.ie), orientada a transcribir llamadas y reuniones sin que los datos salgan del telefono.

No se trata de un modelo nuevo: los pesos son los del modelo base, sin entrenamiento adicional, almacenados en fp16 o int8 y reempaquetados para inferencia en dispositivo con LiteRT/sherpa-onnx. El paquete ocupa 1,28 GB comprimido y va dirigido al entorno de ejecucion MediaTek con SoCs Dimensity 9300, 9400 o 9500 y 8 GB de RAM o mas.

La relevancia actual es que ilustra la tendencia de despliegue on-device: un modelo TDT de 0,6 mil millones de parametros ejecutandose en la NPU de un movil a 26-30 veces tiempo real, con 6,8 % de WER en FLEURS en limpio, sin dependencia de la nube.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de nvidia/parakeet-tdt-0.6b-v2 (familia Parakeet con decodificacion TDT, Token-and-Duration Transducer) |
| Parametros totales | 0,6 mil millones (0.6b, segun nombre del modelo base) |
| Parametros activos | No aplica; no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 o int8 (almacenamiento de pesos) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT / sherpa-onnx, empaquetados en wwt-parakeet-v2-en-npu.zip (1,28 GB) |
| Runtime | LiteRT en NPU MediaTek; compilacion parcial en el dispositivo en el primer uso |
| Plataforma | Android, MediaTek Dimensity 9300 / 9400 / 9500, 8 GB de RAM o mas |
| Modelo base | nvidia/parakeet-tdt-0.6b-v2 |
| Tamano del repo | 2,6 GB |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura TDT (Token-and-Duration Transducer) de la familia Parakeet de NVIDIA, con 0,6 mil millones de parametros, orientada a transcripcion automatica del habla. La informacion disponible no detalla matriz de atencion, capas ni configuracion interna del encoder, y no se especifican tokens de entrenamiento ni composicion del dataset del modelo original.

No se realizo entrenamiento adicional: la conversion consistio en adaptar los pesos del modelo base a LiteRT/sherpa-onnx, en fp16 o int8, para ejecucion en dispositivo. Como consecuencia, la salida puede aparecer en minusculas y sin puntuacion cuando el modelo base trabaja con texto normalizado. La innovacion practica del paquete es la compilacion parcial del grafo en la propia NPU del telefono durante el primer uso y el empaquetado verificable por sha256 (`e17dea1a5d872ec3e2681b196521e91c99fbd53e6a724f14f0709d6fa0e477eb`).

## Capacidades
- Transcripcion de voz a texto en ingles, en modo offline, sobre llamadas y reuniones.
- Ejecucion en NPU de MediaTek dentro de la aplicacion Android "What was that?".
- Rendimiento medido de 6,8 % WER en audio limpio y 7,3 % WER en banda telefonica (FLEURS en, 20 clips).
- Velocidad de 26-30 veces tiempo real en la NPU objetivo.
- Procesamiento local sin salida de datos del dispositivo.
- No se documenta soporte de tool calling, agentes, razonamiento multimodal ni otros idiomas distintos del ingles.

## Casos de uso
- Transcripcion de llamadas telefonicas en Android: el paquete esta pensado para grabar y transcribir llamadas con la calidad de banda telefonica medida (7,3 % WER a 8 kHz aproximados), funcionando sin conexion y con los datos permaneciendo en el telefono.
- Actas de reuniones en el dispositivo: la aplicacion puede transcribir reuniones en tiempo real gracias a los 26-30x tiempo real en NPU, sin subir audio a servidores externos.
- Notas de voz privadas: usuarios que graban dictados en ingles pueden obtener transcripciones instantaneas sin dependencias de servicios de terceros.
- Integracion en aplicaciones Android de terceros con LiteRT: desarrolladores que necesiten un motor ASR ingles de 0,6 B de parametros pueden empaquetar este zip e invocar la NPU MediaTek.
- Subtitulado o transcripcion de contenido grabado en movil: procesar archivos de audio en lote para generar texto con un WER en torno al 7 % en condiciones limpias.
- Escenarios sin conectividad (viajes, zonas sin cobertura, entornos con requisitos de confidencialidad): al ser offline y ejecutarse en NPU, no requiere red ni servidor.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son los del autor, medidos en FLEURS (ingles, 20 clips):

| Prueba | Resultado |
|---|---|
| FLEURS en, WER audio limpio | 6,8 % |
| FLEURS en, WER banda telefonica | 7,3 % |
| Velocidad en NPU MediaTek | 26-30x tiempo real |

No se han publicado comparativas con otros modelos ni resultados en MMLU, HumanEval o GSM8K (no aplican a un modelo ASR).

## Requisitos de hardware
- NPU MediaTek en SoC Dimensity 9300, 9400 o 9500 (requisito explicito del autor).
- Al menos 8 GB de RAM en el dispositivo.
- 1,28 GB de almacenamiento para el paquete `wwt-parakeet-v2-en-npu.zip`, ademas del espacio temporal para la compilacion en primer uso.
- Compilacion parcial en la NPU durante el primer uso; no se especifica el tiempo de compilacion.
- No cabe ni esta soportado en GPU de escritorio ni en consumer GPU de NVIDIA/AMD; el runtime es LiteRT en Android.
- Opciones de despliegue alternativas: sherpa-onnx (usado en la conversion); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 26-30 veces tiempo real; latencia absoluta no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Idiomas | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| BrnCorp/wwt-parakeet-v2-en-npu-mediatek | 0,6 B | Ingles | No disponible | CC-BY-4.0 | NPU MediaTek, LiteRT |
| nvidia/parakeet-tdt-0.6b-v2 (base) | 0,6 B | Ingles | No disponible | No disponible en la ficha | GPU NVIDIA / sherpa-onnx |
| Otros ASR ingleses de 0,5-1 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, del que este paquete no modifica los pesos. No hay datos suficientes para comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias
- Solo ingles; no soporta otros idiomas.
- La salida puede estar en minusculas y sin puntuacion por el texto normalizado del modelo base.
- La conversion no anade entrenamiento: los errores del modelo base se heredan, y el WER medido (6,8-7,3 %) con solo 20 clips es una muestra pequena y no representativa de todos los dominios.
- Restriccion fuerte de hardware: solo NPU MediaTek en Dimensity 9300/9400/9500 con 8 GB o mas de RAM; no sirve para otras plataformas.
- La licencia CC-BY-4.0 exige atribucion a NVIDIA (modelo original) y a BrnCorp.ie (conversion y pruebas).
- Al ser un paquete personal de un tercero con 0 descargas y 0 likes en el momento de la ficha, la madurez y el soporte de la comunidad no estan contrastados.
- Requiere compilacion en el primer uso, lo que anade tiempo de arranque y consumo de recursos en el telefono.
- No se documentan sesgos concretos del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/BrnCorp/wwt-parakeet-v2-en-npu-mediatek
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
