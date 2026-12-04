# ildargiv/Qwen4-35B-A3B-Basalt-sm86-3060-12gb

## Resumen

Qwen4-35B-A3B-Basalt-sm86-3060-12gb es un paquete de inferencia preconvertido del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. El paquete lo publica el usuario ildargiv y no es un modelo nuevo ni un ajuste fino: es un artefacto `.basalt` de 33,65 GiB que empaqueta los pesos del modelo base en cuantizacion UD-Q4_K_M junto con un drafter MTP (multi-token prediction) de 31 tensores BF16 extraidos del checkpoint original de Qwen.

El objetivo es permitir la ejecucion local del modelo en una unica GPU de consumo, concretamente una NVIDIA RTX 3060 de 12 GB (arquitectura Ampere, `sm_86`), con 32 GB de RAM y Windows. Para ello utiliza el motor Basalt (fork `sm_86` de ildargiv), que reparte los expertos MoE entre VRAM, RAM y SSD. En la maquina de referencia, el reparto en decodificacion es de 7,4 GiB en VRAM (39%), 11,4 GiB en RAM (61%) y 0% en SSD.

Su relevancia es practica: demuestra que un modelo MoE de 35B parametros totales puede servirse a velocidades de entre 44 y 84 tok/s en decodificacion sobre hardware de gama media, gracias a la decodificacion especulativa con MTP y a la cuantizacion agresiva. No obstante, es un artefacto autoconvertido, no una release oficial, y esta atado a un motor y una build concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con drafter MTP para decodificacion especulativa |
| Parametros totales | 35B (segun el nombre del modelo; no se detalla el desglose en la informacion disponible) |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | No disponible como cifra oficial; la model card reporta prefill estable de 16K tokens en 32 GB de RAM y advierte de que 32K puede activar el guard de RAM del motor |
| Tipos de cuantizacion | UD-Q4_K_M (unica incluida en el repo); KV cache en int8 |
| Idiomas soportados | No disponible |
| Licencia | Qwen license (license: other, license_name: qwen); motor Basalt bajo licencia MIT |
| Formato de pesos | `.basalt` (artefacto del motor Basalt); el modelo base de origen esta en GGUF (UD-Q4_K_M) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token (deducido del sufijo A3B del nombre; la model card no aporta el desglose oficial). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del paquete no documenta el entrenamiento del modelo base.

La innovacion tecnica de este paquete reside en la capa de inferencia, no en el modelo. Se incorpora un drafter MTP (31 tensores BF16 extraidos de `Qwen/Qwen4-35B-A3B`) que habilita decodificacion especulativa: el drafter propone varios tokens y el modelo principal los verifica en paralelo. La model card reporta un barrido de profundidad especulativa (spec 1, 2, 3, 4 y 8) y concluye que spec 2 es el punto optimo en el host de referencia, mientras que spec 4 sobregenera en conversacion. Ademas, el motor Basalt reparte los expertos MoE entre VRAM y RAM del sistema, lo que permite ejecutar un modelo de 35B en una GPU de 12 GB.

## Capacidades

- Generacion de texto en modo conversacion, prosa y salida estructurada (JSON), con velocidades medidas distintas para cada tipo de tarea.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B; la model card no las detalla ni las cuantifica.
- Decodificacion especulativa mediante drafter MTP, con ganancia de throughput de hasta un 61% en JSON (83,6 tok/s frente a 51,9 tok/s en baseline).
- Soporte de salida estructurada: el modo struct (JSON) es el que mayor rendimiento alcanza en las mediciones.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y razonamiento multi-paso: no documentados en la model card de este paquete; deben asumirse los del modelo base, sin confirmacion.
- Vision: el conversor se ejecuto con la bandera `--no-vision`, por lo que este paquete no incluye capacidades multimodales.

## Casos de uso

- Asistente local en estacion de trabajo con GPU de 12 GB: el reparto de expertos entre VRAM (7,4 GiB) y RAM (11,4 GiB) permite mantener un modelo de 35B en marcha en una RTX 3060, adecuado para prototipado y uso personal sin depender de la nube.
- Generacion de JSON estructurado en pipelines: con 83,6 tok/s en modo struct (spec 2), el modelo es util para extraccion de datos, rellenado de formularios o generacion de respuestas API con esquema fijo.
- Chat multi-turno con contexto moderado: el prefill de 16K tokens es estable en 32 GB de RAM (2183 tok/s), lo que permite conversaciones con historial largo en entornos con memoria limitada.
- Redaccion y generacion de prosa: 61,3 tok/s en modo prosa con spec 2, suficiente para tareas de redaccion asistida interactiva.
- Experimentacion con decodificacion especulativa: el paquete y el fork del motor permiten reproducir el barrido de spec depths y estudiar el equilibrio entre velocidad y calidad en hardware Ampere.
- Evaluacion de modelos MoE en hardware de consumo: sirve como banco de pruebas para medir latencia, throughput y reparto de memoria de un MoE de 35B sin acceso a GPUs de datacenter.
- Despliegue offline o en entornos aislados: al ser un artefacto local con pesos empaquetados, puede ejecutarse sin conexion una vez descargados el motor y el runtime CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye mediciones de rendimiento del motor en la maquina de referencia (Basalt 0.6.2, fork `sm_86`, RTX 3060 12 GB, Xeon E5-2673 v3, 32 GB DDR4, Windows 10, CUDA 13.0.48, `kv int8`, `--ram-reserve-mib 512`, n=1 por celda):

| Prueba | spec 2 (recomendado) | spec 0 (baseline) |
|---|---:|---:|
| Decodificacion conversacion | 56,1 tok/s | 43,9 tok/s |
| Decodificacion struct (JSON) | 83,6 tok/s | 51,9 tok/s |
| Decodificacion prosa | 61,3 tok/s | 51,5 tok/s |
| Prefill 16K (motor) | 2183 tok/s | 2165 tok/s |

Barrido de profundidad especulativa (conv/struct/prosa, tok/s): spec 1 = 48,5/53,7/51,8; spec 2 = 56,1/83,6/61,3; spec 3 = 54,2/84,7/61,0; spec 4 = 32,3/79,2/57,6; spec 8 = 57,3/79,2/59,0. Reparto de expertos en decodificacion: VRAM 7,4 GiB (39%), RAM 11,4 GiB (61%), SSD 0%.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,4 GiB ocupados en decodificacion con el reparto medido; el resto de expertos (11,4 GiB) reside en RAM del sistema.
- RAM del sistema: 32 GB recomendados; el prefill de 16K es estable con esa cifra, mientras que 32K puede activar el guard de RAM del motor.
- GPU recomendadas: RTX 3060 12 GB (Ampere, `sm_86`) es el objetivo de esta build; no se documenta compatibilidad con otras arquitecturas en la informacion disponible.
- Cabe en GPU de consumo: si, en una RTX 3060 de 12 GB, con el reparto VRAM/RAM descrito.
- Opciones de despliegue: motor Basalt (fork `sm_86` de ildargiv, binarios `v0.6.2-sm86-win64`), con configuracion `configs\one-3060-32gb-mtp.json` o linea de comandos con `--kv int8 --spec 2 --ram-reserve-mib 512`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Latencia y throughput estimados: 43,9 a 83,6 tok/s en decodificacion segun modo y spec depth; 2183 tok/s en prefill de 16K. Mediciones n=1, a tratar como observaciones y no como garantias.
- Nota: el build `sm_86` tiene fallbacks sin fusionar en la cola MoE y mid_chain (limitacion del fork).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos comparables (parametros, contexto, rendimiento o licencia) que permitan una comparacion rigurosa. Como referencia interna, el propio paquete se compara consigo mismo en modo baseline (spec 0) frente a decodificacion especulativa (spec 2), con las cifras de la tabla de benchmarks.

## Limitaciones y advertencias

- Artefacto autoconvertido: el conversor de Basalt advierte de que los paquetes autoconvertidos son mas lentos que los `.basalt` oficiales.
- Mediciones n=1: los numeros de rendimiento son observaciones de una sola ejecucion, no garantias reproducibles.
- Limitacion de contexto: 16K de prefill estable en 32 GB de RAM; 32K puede activar el guard de RAM del motor, requiriendo ajustar `--ram-reserve-mib` o usar `--mmap-experts`.
- Sin AVX-512: el pool de expertos en CPU corre sobre AVX2 en el Xeon E5 v3 de referencia, lo que limita el rendimiento en hosts con esa CPU.
- Limitaciones del fork: el build `sm_86` incluye fallbacks sin fusionar en la cola MoE y mid_chain.
- Sin vision: el conversor se ejecuto con `--no-vision`, por lo que no hay capacidades multimodales.
- Licencia: los pesos siguen la Qwen license; el uso comercial esta sujeto a los terminos del modelo base. El motor Basalt es MIT, pero este repositorio no es una release oficial de Qwen ni de Basalt.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue especifica.
- Riesgo de alucinacion y sesgos: no documentados en la model card de este paquete; deben evaluarse sobre el modelo base.
- Dependencia de plataforma: la build proporcionada es para Windows x64 con runtime CUDA 13 y VC++ 2015-2022; no se documenta soporte para Linux u otras GPUs.

## Enlaces

- Repositorio del paquete: https://huggingface.co/ildargiv/Qwen4-35B-A3B-Basalt-sm86-3060-12gb
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen (referenciada): https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/LICENSE
- Motor Basalt (fork `sm_86`): https://github.com/ildargiv/basalt-3060-12gb
- Motor Basalt original: https://github.com/jesdga95/basalt
- Binarios v0.6.2-sm86-win64: https://github.com/ildargiv/basalt-3060-12gb/releases/tag/v0.6.2-sm86-win64
- Sitio del proyecto: https://ildargiv.github.io/basalt-3060-12gb/
- Registro de benchmarks: https://github.com/ildargiv/rtx3060-strata-tuning/blob/main/journal/entries/010.md
