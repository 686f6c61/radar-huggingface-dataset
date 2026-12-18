# dad-vibes/Mistral-Medium-3.5-128B-Q4_K_S-EAGLE-rad

## Resumen

Mistral-Medium-3.5-128B-Q4_K_S-EAGLE-rad es un contenedor `.rad` para el motor de inferencia Radiance (y su fork para Windows, Brilliance) que empaqueta el modelo denso Mistral Medium 3.5 128B de Mistral AI en cuantizacion Q4_K_S junto con la cabeza EAGLE de decodificacion especulativa del propio Mistral, todo en un unico archivo de 71,05 GiB. Lo publica el usuario dad-vibes y esta orientado a hardware AMD RDNA4 (Radeon AI PRO R9700, gfx1201) con tensor parallel 4.

El valor practico es que elimina la necesidad de descargar y gestionar un drafter EAGLE separado: un solo contenedor de 8 partes ofrece decodificacion especulativa, lo que en las mediciones del autor eleva el rendimiento de 21,8 a 26,3 tok/s en un flujo unico con 3 borradores por paso (40 % de borradores aceptados). Los pesos son una importacion bloque a bloque del GGUF Q4_K_S de bartowski, sin recuantizar ni abliterar; la cabeza EAGLE se convierte de FP8 a Q8_0.

El modelo base es un transformer denso de 88 capas con 256K de contexto (tras la correccion de configuracion de contexto largo del 2026-05-01), tokenizer Tekken de Mistral y plantilla de chat embebida. Es un artefacto de preview ligado a una version concreta del motor (Brilliance 0.4.1), no un modelo independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 88 capas (modelo base Mistral Medium 3.5 128B) |
| Parametros totales | 128B (modelo base); pesos cuantizados Q4_K_S de 68,00 GiB |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | Q4_K_S (bloques Q4_K y Q5_K, cabeza de salida Q6_K, normas f32); cabeza EAGLE en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | modified-mit (etiqueta `license: other`) |
| Formato de pesos | Contenedor `.rad` (Radiance/Brilliance), 71,05 GiB en 8 partes; base GGUF Q4_K_S |

## Arquitectura y entrenamiento

El modelo base es Mistral Medium 3.5 128B, un transformer denso de 88 capas con ventana de 256K tokens. La configuracion de RoPE usa YaRN con factor 64 sobre 4096, beta_fast 4, beta_slow 1 y factor de atencion 1,4158883. El tokenizer es Tekken de Mistral, con los ids especiales 34-37 reservados para etiquetas think y de ajustes del modelo, y bos 1, eos 2, pad 11, unk 0.

Esta ficha no contiene informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles. La innovacion tecnica de este contenedor es la integracion de la cabeza EAGLE de Mistral (`mistralai/Mistral-Medium-3.5-128B-EAGLE`, 2 capas mas la proyeccion fc, 19 pesos, Q8_0 desde la release FP8) en el mismo archivo que los pesos, compartiendo embedding y cabeza de salida. La cabeza solo propone tokens y el modelo los verifica, de modo que afecta a la velocidad y no a la salida: el autor reporta 12 respuestas de prueba byte a byte identicas con EAGLE activado y desactivado. Los pesos Q4_K_S son una importacion bloque a bloque del GGUF de bartowski (hecho con imatrix); `[q | v]` se almacena fusionado en las 44 capas donde q y v comparten tipo de bloque y separado en las otras 44.

## Capacidades

- Generacion de texto en el modelo base Mistral Medium 3.5 128B (capacidades de razonamiento, codigo y matematicas propias del modelo base, no detalladas en la informacion disponible).
- Decodificacion especulativa integrada mediante cabeza EAGLE (3 borradores por paso en el perfil recomendado).
- Contexto largo de hasta 256K tokens.
- Plantilla de chat embebida en el contenedor.
- Etiquetas think y de ajustes del modelo en el tokenizer (ids 34-37).
- Vision: no incluida en este contenedor; Brilliance sirve las imagenes de Mistral Medium 3.5 desde un sidecar separado (`dad-vibes/Mistral-Medium-3.5-128B-vision-rad`), verificado con el Q4_K_M y no con este archivo.
- Tool calling, function calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo AMD RDNA4: el contenedor esta disenado para cuatro Radeon AI PRO R9700 en tensor parallel 4 con el perfil `mistral-medium-35-4card-b32-q4ks-eagle` de Brilliance 0.4.1, lo que permite servir un modelo de 128B en hardware de consumo profesional AMD.
- Despliegue con decodificacion especulativa sin gestionar dos archivos: al incluir la cabeza EAGLE en el mismo `.rad`, un unico `serve.ps1 ... -Fetch` descarga, verifica y une las partes, reduciendo la complejidad operativa frente a la configuracion Q4_K_M con drafter separado.
- Procesamiento de documentos largos: la ventana de 256K tokens permite tareas de resumen, extraccion y analisis sobre entradas extensas en un solo paso.
- Evaluacion comparativa frente a llama.cpp: el autor verifico prompts renderizados, token ids y sondas de tokenizer identicos contra llama.cpp b13030 con el mismo GGUF Q4_K_S, util para validar la fidelidad de la cuantizacion en pipelines de evaluacion.
- Prototipado de motores de inferencia: el contenedor sirve como banco de pruebas del plugin `mistral3` de Brilliance, el kernel de atencion paginada gqa-12 y los kernels nativos Q4_K.
- Uso en entornos Windows con GPU AMD: Brilliance es el fork de Radiance para Windows con HIP, y este archivo es el formato nativo de ese ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor si reporta mediciones de velocidad en un flujo unico de 256 tokens (solo decodificacion, sobre cuatro Radeon AI PRO R9700 a -20 % de potencia de placa, con una build 0.4.1 previa a los ultimos cambios de GEMV):

| Configuracion | tok/s | tokens por paso |
|---|---|---|
| Sin EAGLE | 21,8 | 1,00 |
| EAGLE, 3 borradores (ajuste del perfil) | 26,3 | 2,22 (40 % de borradores aceptados) |
| EAGLE, 4 borradores | 22,5 | 2,30 |

Otros datos medidos: carga con el modelo escuchando en 20 s; 24,8 GiB de VRAM por tarjeta con EAGLE activado y 23,55 GiB desactivado. Frente a llama.cpp b13030 en CPU con el mismo GGUF Q4_K_S: 6 de 9 respuestas greedy identicas, con las otras 3 divergiendo donde los dos candidatos principales estan a 0,01-0,23 de logprob; diferencia maxima de logprob en tokens coincidentes de 0,13. El autor indica que este archivo no se ha vuelto a medir con los cambios finales de GEMV de 0.4.1 (que llevaron al Q4_K_M con drafter separado de unos 26 a unos 30 tok/s).

## Requisitos de hardware

- VRAM: unos 24,8 GiB por tarjeta con EAGLE activado y 23,55 GiB desactivado, en tensor parallel 4 sobre cuatro tarjetas de 32 GB.
- GPU recomendadas: cuatro Radeon AI PRO R9700 (gfx1201, RDNA4) de 32 GB; no hay datos para NVIDIA u otras GPU.
- GPU de consumo: no cabe en una GPU de consumo individual; el contenedor pesa 71,05 GiB y requiere 4 tarjetas de 32 GB.
- Despliegue: motor Radiance y su fork Brilliance 0.4.1 para Windows (HIP), con el perfil `mistral-medium-35-4card-b32-q4ks-eagle` y `serve.ps1 mistral-medium-35-4card-b32-q4ks-eagle -Fetch`. Los kernels necesarios (plugin `mistral3` con cabeza EAGLE, atencion paginada gqa-12, kernels Q4_K nativos) no estan en Radiance upstream.
- Almacenamiento: 71,05 GiB para el contenedor mas unos 72 GiB libres adicionales para la union de las 8 partes (o borrar cada parte segun se une).
- Latencia y throughput: 26,3 tok/s en flujo unico con EAGLE y 3 borradores, sobre la build 0.4.1 previa a los ultimos cambios de GEMV; carga en 20 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este contenedor (Q4_K_S + EAGLE) | 128B denso, Q4_K_S | 256K | 26,3 tok/s (4x R9700, EAGLE 3 borradores) | modified-mit | Preview en Brilliance 0.4.1 |
| `dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad` + `Mistral-Medium-3.5-128B-EAGLE-rad` | 128B denso, Q4_K_M | 256K | ~26 tok/s antes de los cambios de GEMV; ~30 tok/s despues (Q4_K_M con drafter separado) | modified-mit | Recomendado por Brilliance; dos descargas |
| `mistralai/Mistral-Medium-3.5-128B` (original) | 128B denso | 256K | no disponible | licencia de Mistral | Hugging Face |
| GGUF Q4_K_S de bartowski | 128B denso, Q4_K_S | 256K | medido en CPU con llama.cpp b13030 | segun modelo base | Hugging Face |

## Limitaciones y advertencias

- Estado preview: requiere Brilliance 0.4.1 (publicado el 2026-12-07) y sus kernels especificos; no funciona con Radiance upstream tal cual.
- Hardware muy restringido: solo hay mediciones y soporte para cuatro Radeon AI PRO R9700 en tensor parallel 4; no hay datos de rendimiento en otras configuraciones.
- Mediciones incompletas: el autor no ha repetido la prueba de velocidad con los kernels finales de 0.4.1, no ha hecho una ida y vuelta de descarga y union desde el Hub, y la vision con este archivo no esta verificada (el sidecar de vision se comprobo con el Q4_K_M).
- Fidelidad numerica: 3 de 9 respuestas greedy difieren de llama.cpp en casos de empate muy ajustado (0,01-0,23 de logprob); la cabeza EAGLE en Q8_0 introduce hasta un 0,55 % de RMS por peso respecto a la release FP8, aunque solo propone tokens.
- Licencia: `modified-mit` con etiqueta `license: other`; hay que revisar el archivo LICENSE del repositorio antes de uso comercial, y la licencia del modelo base de Mistral puede imponer condiciones adicionales.
- Idiomas soportados no documentados en esta ficha.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son los inherentes al modelo base Mistral Medium 3.5 128B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un artefacto de nicho sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-Q4_K_S-EAGLE-rad
- Modelo base: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B
- Cabeza EAGLE: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B-EAGLE
- GGUF de bartowski: https://huggingface.co/bartowski/mistralai_Mistral-Medium-3.5-128B-GGUF
- Brilliance (fork de Radiance para Windows): https://github.com/adamczhang/Brilliance
- Release Brilliance 0.4.1: https://github.com/adamczhang/Brilliance/releases/tag/v0.4.1
- Contenedor Q4_K_M alternativo: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad
- Drafter EAGLE separado: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-EAGLE-rad
- Sidecar de vision: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-vision-rad
