# ajensenwaud/Hy4.1-flash-EXL3-3.5-MLX4

## Resumen

Hy4.1-flash-EXL3-3.5-MLX4 es una cuantizacion comunitaria del modelo multimodal Hy4.1-flash de Tencent, publicada por el usuario ajensenwaud. El objetivo es reducir el peso del modelo para que pueda ejecutarse en un unico equipo Apple Silicon de 128 GB manteniendo una ventana de contexto de hasta 1 millon de tokens. La cuantizacion aplica EXL3 a 3,5 bits de media sobre los expertos de la capa MoE, MLX 4-bit al resto de pesos de texto, y conserva en bf16 el drafter y la torre de imagen.

El modelo base es un transformer de tipo mixture-of-experts con capacidad image-text-to-text, orientado a conversacion y razonamiento multimodal. La version cuantizada ocupa 104 GiB en disco y esta pensada para el runtime TensorFold en una rama no fusionada, por lo que no es compatible con otros cargadores EXL3 o MLX estandar. Su relevancia practica es que demuestra que un MoE multimodal de gran tamano puede servirse localmente con contexto de 1M en hardware de consumo profesional, a costa de una ligera perdida de calidad en conocimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal image-text-to-text; base tencent/Hy4.1-flash |
| Parametros totales | no disponible (el recuento del repo no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 3,5 bits de media en expertos (matrices de 3 y 4 bits); MLX 4-bit en resto de pesos de texto; bf16 en drafter y torre de imagen |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (terminos adicionales para servicios API comerciales a gran escala, seccion 10) |
| Formato de pesos | safetensors (formato MLX/EXL3 compatible con TensorFold); tamano del repo 111,7 GB; pesos cuantizados 104 GiB |
| Libreria | MLX |
| Hardware objetivo | Apple Silicon (probado en MacBook Pro M5 Max, 40 nucleos GPU, 128 GB) |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash de Tencent emplea una arquitectura transformer con capas mixture-of-experts, disenada para tareas multimodales de imagen y texto. Esta version cuantizada no reentrena el modelo: modifica los pesos mediante cuantizacion post-entrenamiento. Los expertos se comprimen con EXL3 a 3,5 bits de media, combinando matrices de 3 y 4 bits, mientras que el resto de pesos de texto se almacenan en MLX 4-bit. El drafter (usado para decodificacion especulativa) y la torre de vision se mantienen en bf16 tal como los publico Tencent.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion destacable de este paquete es la combinacion de EXL3 en expertos con MLX 4-bit en el resto, junto con el soporte de decodificacion especulativa mediante el drafter en bf16, que permite sostener velocidades de entre 30 y 70 tokens por segundo con contextos de hasta 1M en un solo equipo.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Comprension de imagenes (pipeline image-text-to-text), con soporte de JPEG y WebP; sin soporte de video.
- Razonamiento con modo "thinking" activado por defecto (etiquetas think).
- Generacion de codigo y resolucion de problemas matematicos (segun resultados de HumanEval y GSM8K reportados por el autor).
- Decodificacion especulativa mediante drafter en bf16.
- Capacidades multilingues: no disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en Apple Silicon: el modelo mantiene 58-70 tok/s generando codigo incluso con contextos de 256K-1M, lo que permite cargar repositorios completos en una sola ventana y usarlo como copiloto sin conexion a la nube.
- Analisis de documentos largos con imagenes: con 1M de contexto y torre de vision operativa, es adecuado para procesar informes extensos con figuras, tablas escaneadas o capturas de pantalla en una unica pasada.
- Razonamiento matematico asistido: el 94 % en GSM8K (100 preguntas) lo hace viable para tutoria o resolucion de problemas paso a paso en entornos educativos o de investigacion.
- Prototipado de agentes multimodales: al soportar modo thinking y contexto muy largo, sirve para experimentar con flujos de razonamiento multi-paso sobre entradas mixtas de texto e imagen en local.
- Evaluacion de cuantizaciones: el paquete incluye comparativa frente a MLX 4-bit completa (MMLU 81,8 % vs 84,0 %; GSM8K 94 % vs 92 %; HumanEval 95,0 % vs 92,5 %), lo que lo convierte en referencia practica para estudiar el impacto de EXL3 en expertos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en un MacBook Pro M5 Max de 128 GB, permite procesar datos sensibles (texto e imagen) sin salida a servidores externos.
- Investigacion sobre decodificacion especulativa: el drafter en bf16 y las metricas de velocidad por contexto (de 757 tok/s a 581 tok/s de lectura) ofrecen un banco de pruebas realista para estudiar el rendimiento de speculative decoding a escalas de 1M.

## Benchmarks y rendimiento

Datos reportados por el autor (modo thinking desactivado, greedy, en M5 Max de 40 nucleos GPU y 128 GB):

| Benchmark | Este paquete (EXL3 3,5-bit + MLX 4-bit) | MLX 4-bit completo |
|---|---|---|
| MMLU (600 preguntas) | 81,8 % | 84,0 % |
| GSM8K (100) | 94 % | 92 % |
| HumanEval (80) | 95,0 % | 92,5 % |

Velocidad (greedy, una conversacion, thinking off, M5 Max):

| Contexto | Escritura de codigo | Respuesta corta | Prosa | Lectura hasta ese contexto |
|---|---|---|---|---|
| 32K | 68 tok/s | 51 tok/s | 35 tok/s | 757 tok/s |
| 128K | 70 tok/s | 42 tok/s | 30 tok/s | 731 tok/s |
| 256K | 65 tok/s | 44 tok/s | 31 tok/s | 717 tok/s |
| 512K | 58 tok/s | 43 tok/s | 34 tok/s | 598 tok/s |
| 1M | 62 tok/s | 47 tok/s | 34 tok/s | 581 tok/s |

Memoria con contexto de 1M: 87,1 GiB justo despues de cargar, con imagenes activadas. El autor no ha comparado contra el modelo en precision completa porque no cabe en la maquina de prueba.

## Requisitos de hardware

- VRAM/unified memory estimada: 104 GiB de pesos en disco; 87,1 GiB en memoria con contexto de 1M e imagenes activas. Para contextos menores el consumo baja, pero no se reportan cifras concretas.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 128 GB (probado en MacBook Pro M5 Max con 40 nucleos GPU). No hay datos de ejecucion en GPU NVIDIA o AMD.
- Cabe en consumer GPU: no en GPUs de consumo con 24 GB o menos; requiere un equipo Apple Silicon de gama alta con 128 GB.
- Opciones de despliegue: exclusivamente TensorFold en la rama `hy41-flash-exl3` (no fusionada). Otros cargadores EXL3 o MLX no pueden leer estos pesos. Compilacion con Zig 0.17.0 y toolchain Metal de Xcode; comando de ejemplo `TF_HY4_DRAFT_BITS=8 zig-out/native/bin/tensorfold-native serve /ruta/al/modelo --context 1048576 --vision`.
- Latencia y throughput: 30-70 tok/s de generacion y 581-757 tok/s de lectura segun contexto, con decodificacion especulativa a 8 bits para el drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-EXL3-3.5-MLX4 (este) | no disponible (repo 111,7 GB, pesos 104 GiB) | 1M | MMLU 81,8 %; GSM8K 94 %; HumanEval 95,0 % | Tencent Hy License 1.0 | Hugging Face, requiere TensorFold rama no fusionada |
| Hy4.1-flash (MLX 4-bit completo) | no disponible | 1M (mismo base) | MMLU 84,0 %; GSM8K 92 %; HumanEval 92,5 % | Tencent Hy License 1.0 | Requiere mas memoria que 128 GB segun el autor |
| tencent/Hy4.1-flash (bf16) | no disponible | 1M | no disponible | Tencent Hy License 1.0 | Hugging Face; no cabe en la maquina de prueba del autor |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad en conocimiento general: MMLU cae de 84,0 % a 81,8 % frente a MLX 4-bit completo; el autor considera que la brecha es real y atribuible a los expertos en 3 bits.
- Compatibilidad restringida: los pesos solo se leen con la rama `hy41-flash-exl3` de TensorFold, no fusionada; otros cargadores EXL3 y MLX fallan.
- Bug conocido en modo sin thinking: con thinking desactivado, TensorFold sigue indicando al modelo que piense y las respuestas se degradan; existe un PR pendiente (TensorFold #11640). El modo thinking activado, que es el predeterminado, funciona correctamente.
- Limitaciones de vision: no soporta video; JPEG requiere libjpeg-turbo 3.1.4.1 y WebP requiere libwebp.
- Licencia: Tencent Hy License 1.0 incluye terminos adicionales para servicios API comerciales a gran escala (seccion 10); revisar antes de uso comercial. El paquete no esta hecho ni respaldado por Tencent.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad o alucinacion para este paquete.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- Hardware: no hay datos de ejecucion fuera de Apple Silicon; el requisito de 128 GB de memoria unificada limita su despliegue a equipos de gama alta.
- Recuento de parametros sin verificar: no deben inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajensenwaud/Hy4.1-flash-EXL3-3.5-MLX4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Repositorio TensorFold (rama hy41-flash-exl3): https://github.com/ajensenwaud/TensorFold/tree/hy41-flash-exl3
- Pull request TensorFold #11640: https://github.com/ashhart/TensorFold/pull/11640
