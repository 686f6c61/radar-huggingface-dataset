# Acro748/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-RCO-IQ3_S-STQ-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive (RCO IQ3_S STQ-Trellis, Basalt v2) es una cuantizacion agresiva de un modelo denso de 30 000 millones de parametros con torre de vision (ViT-G/14) y pipeline `image-text-to-text`, publicado por el usuario Acro748 sobre el fine-tune sin censura de HauhauCS y el modelo original de Meta (identificado en la model card como Meta Superintelligence Labs). Su objetivo es permitir la inferencia completa en VRAM de GPU consumer de 16 GB (RTX 5070 Ti, RTX 5080) sin renunciar a contexto largo ni a capacidades multimodales.

El pack emplea un plan de asignacion de bits mixto RCO `IQ3_S` con una media ponderada de 2,765 bpw sobre las 260 proyecciones densas del modelo de lenguaje, empaquetado en un unico fichero en formato Basalt v2 con codec STQ-Trellis (`PAIR1`, `pair1-w16-v1`). El peso en disco es de 12,915 GiB, con 11,25 GiB de pesos en GPU mas 1,74 GiB de drafter de decodificacion especulativa DFlash-2, lo que deja margen para cache KV cuantizada en int8 y contextos de hasta 65 536 o 131 072 tokens segun sistema operativo.

Es relevante ahora porque demuestra que un modelo multimodal de 30B puede ejecutarse a velocidades de 83-145 tokens/s en una GPU de 16 GB mediante decodificacion especulativa verificada como lossless, e incluye una variante con drafter optimizado para prosa en coreano que mejora hasta un 34 % la velocidad en ese idioma. La model card reporta metricas detalladas de fidelidad frente al BF16 original (PPL, KLD y acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (modelo de lenguaje de 52 capas + encoder de vision ViT-G/14), cuantizado en formato STQ-Trellis con decodificacion especulativa DFlash-2 |
| Parametros totales | 30B (segun nombre y model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 65 536 tokens en Windows y 131 072 tokens en Linux (configuracion recomendada por el autor) |
| Tipos de cuantizacion | STQ-Trellis `pair1-w16-v1` (PAIR1), asignacion mixta RCO IQ3_S (2,125-3,75 bpw, media 2,765 bpw), KV cache int8; `lm_head` en NVFP4; 209 tensores de normas en BF16 |
| Idiomas soportados | Ingles, coreano y multilingue (segun metadatos) |
| Licencia | `apache-2.0-with-hauhaucs-attribution` (campo `license: other`, requiere atribucion a HauhauCS) |
| Formato de pesos | Basalt v2 (fichero unico `.basalt`), libreria `basalt` v0.11.0+ |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 30B con 52 capas y un encoder de vision ViT-G/14 heredado del contenedor oficial `Muse-Glimmer-1.5-30B-NVFP4.basalt`. La model card no detalla la arquitectura interna del transformer ni el proceso de preentrenamiento o alineacion (RLHF/DPO) del modelo original; esa informacion no esta disponible en la ficha.

Lo que si documenta el autor es el proceso de cuantizacion: se parte del fine-tune BF16 de HauhauCS (modelo sin censura con estilo "Aggressive") y se aplica un plan de bits RCO `IQ3_S` derivado de trabajos previos de ISTA-DASLab y reah74. El reparto varía entre 2,125 y 3,75 bpw por proyeccion densa, con una media de 2,765 bpw sobre las 260 proyecciones, dando un payload STQ de 8,100 GiB. La calibracion emplea un corpus multi-dominio de ExLlamaV3 (C4, codigo, wiki, multilingue, tecnico y aleatorio) con propagacion de activaciones cuantizadas capa a capa y 16-bit tail-biting Viterbi (PAIR1), ademas de Cholesky LDLQ en bloques de 16 con Hessian escalada, chequeo de sensibilidad de salida MLP y reajuste de escalas FP16 ponderado por Hessiana tras el LDLQ. Las 209 normas BF16, los embeddings, el `lm_head`, la torre de vision, el drafter y el tokenizador se mantienen intactos respecto al contenedor oficial.

## Capacidades

- Generacion de texto y razonamiento general en contexto largo (hasta 131 072 tokens en Linux).
- Comprension de imagen y texto (`image-text-to-text`) gracias al encoder de vision ViT-G/14.
- Generacion de codigo, incluyendo Python, con acuerdo top-1 del 92,34 % frente al BF16 original segun las pruebas del autor.
- Capacidades multilingues centradas en ingles y coreano, con soporte adicional multilingue declarado.
- Fine-tune sin censura ("uncensored") con estilo "Aggressive", es decir, menor rechazo ante peticiones que los modelos alineados convencionales suelen declinar.
- Decodificacion especulativa lossless mediante drafter DFlash-2 de 5 bloques (`--spec 16`), con variante KO-DFlash2 que acelera la generacion de prosa en coreano.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o modo de razonamiento explicito con etiquetas think.

## Casos de uso

- **Asistente multimodal en estacion local de trabajo**: el modelo acepta imagenes y texto y cabe en una GPU de 16 GB con KV cache int8; sirve para describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas tecnicos sin depender de servicios en la nube.
- **Generacion de codigo y explicaciones tecnicas**: los datos del autor muestran 3,77-3,81 tokens por ventana especulativa (unos 145 tok/s) en prompts de Python con explicacion en coreano, lo que permite iterar rapido en tareas de programacion asistida localmente.
- **Escritura creativa y editorial en coreano**: la variante KO-DFlash2 mejora un 31,8 % la aceptacion especulativa y un 34 % la velocidad en prosa creativa coreana (111,9 tok/s frente a 83,5 tok/s), adecuada para borradores largos en ese idioma.
- **Analisis de documentos extensos**: con contexto configurable de hasta 65 536 tokens en Windows y 131 072 en Linux, puede resumir o extraer informacion de contratos, informes o transcripciones largas en una sola pasada.
- **Prototipado de aplicaciones sin censura**: al tratarse de un fine-tune "uncensored", es util para investigacion sobre alineacion, evaluacion de sesgos o generacion de contenido que los modelos alineados rechazan, siempre dentro del marco legal del usuario.
- **Evaluacion de tecnicas de cuantizacion**: la model card publica metricas de fidelidad (PPL 2,9001 frente a 2,5988 en BF16, KLD 0,05603, acuerdo top-1 del 92,34 %) que lo convierten en un caso de estudio reproducible para comparar metodologias STQ-Trellis y RCO frente a GGUF.
- **Despliegue de servidor local con `basalt serve`**: la CLI de Basalt v0.11.0+ expone el modelo como servidor con parametros de contexto y KV, apto para integrarlo en herramientas internas de una oficina o laboratorio.

## Benchmarks y rendimiento

La model card no incluye benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos publicados son pruebas de fidelidad de la cuantizacion y rendimiento de inferencia en hardware concreto:

| Metrica | Valor |
|---|---|
| Perplejidad BF16 (sonda EN/KO/codigo, 222 tokens) | 2,5988 |
| Perplejidad STQ en Python (decuantizacion) | 2,9061 (KLD 0,05603) |
| Perplejidad `basalt.exe` con `--kv int8` | 2,9001 |
| Acuerdo top-1 frente a BF16 | 92,34 % (99,55 % frente a STQ en Python) |
| NMSE de pesos (mediana / media / max) | 0,02639 / 0,03359 / 0,09025 |
| Error proxy de Hessiana (mediana / media / max) | 0,00274 / 0,00390 / 0,02434 (0 outliers) |
| Velocidad prosa creativa coreana (stock / KO-DFlash2) | 83,5 / 111,9 tok/s (+34,0 %) |
| Velocidad prosa explicativa coreana | 109,8 / 119,1 tok/s (+8,5 %) |
| Velocidad Python + explicacion coreana | 145,5 / 144,6 tok/s (paridad) |
| Velocidad prosa tecnica inglesa | 141,5 / 139,7 tok/s (paridad) |

Medido en Windows con RTX 5070 Ti de 16 GB, `basalt v0.11.0`, `--spec 16 --kv int8 --greedy` y 256 tokens generados, con prompts verificados como 100 % identicos en tokens entre `--spec 0`, drafter stock y KO-DFlash2.

## Requisitos de hardware

- VRAM estimada: 11,25 GiB de pesos en GPU mas 1,74 GiB del drafter DFlash-2 (13,0 GiB en total), dejando aproximadamente 3 GB para cache KV y margen del sistema en una GPU de 16 GB.
- GPU objetivo segun el autor: RTX 5070 Ti y RTX 5080 de 16 GB; no se documenta funcionamiento en GPUs de menor VRAM.
- Cabe en GPU consumer de 16 GB; el tag `16gb-vram` indica que ese es el objetivo de diseno. En GPUs de 24 GB (RTX 4090) habria margen adicional para contexto, aunque no hay datos medidos.
- Hardware profesional (A100, H100) no aparece evaluado en la informacion disponible.
- Opciones de despliegue: `basalt serve` (v0.11.0+), disponible en Windows (`--kv int8 --spec 16 --max-context 65536 --vram-reserve-mib 300`) y Linux (anadiendo `--kv-resident auto --max-context 131072`). No hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI en esa version.
- Advertencia del autor: evitar `--kv nvfp4` (degrada la calidad de razonamiento); `--kv int8` preserva precision y reduce a la mitad la memoria de KV. `--kv-resident auto` es solo para Linux.
- Latencia y throughput: entre 83 y 145 tokens/s segun tipo de prompt en la RTX 5070 Ti; 2,11-3,81 tokens por ventana especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RCO IQ3_S STQ, Basalt v2) | 30B denso + ViT-G/14 | Hasta 131 072 (Linux) | STQ-Trellis PAIR1 IQ3_S (2,765 bpw), 12,915 GiB en disco | apache-2.0-with-hauhaucs-attribution | Hugging Face, 0 descargas, 0 likes |
| `HauhauCS/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-BF16` | 30B + ViT-G/14 | No disponible | BF16 sin cuantizar | Segun el modelo base | Hugging Face |
| `ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF` | 30B denso | No disponible | GGUF con plan GSQ-RCO | Segun el modelo base | Hugging Face |
| `reah74/Muse-Glimmer-1.5-30B-Uncensored-RCO-STQ-Basalt-16GB` | 30B denso | No disponible | RCO STQ Basalt para 16 GB | Segun el modelo base | Hugging Face |

El modelo se posiciona como una variante de cuantizacion mas agresiva y documentada que los tres trabajos previos de los que deriva: frente al BF16 reduce el peso a 12,915 GiB de disco y 13,0 GiB de VRAM con drafter, y frente a las publicaciones GGUF y STQ-Basalt aporta el drafter KO-DFlash2 y verificacion de fidelidad detallada.

## Limitaciones y advertencias

- Alucinacion: como todo modelo de 30B cuantizado a 2,765 bpw, la model card reporta un acuerdo top-1 del 92,34 % frente al BF16 original, es decir, cerca de un 8 % de divergencia en tokens predichos que puede acumularse en generaciones largas.
- Cuantizacion agresiva: aunque las metricas de NMSE (mediana 0,02639) y de proxy de Hessiana (mediana 0,00274) son buenas, la perplejidad sube de 2,5988 a 2,9001; en tareas sensibles al detalle puede haber degradacion no medida en los benchmarks publicados.
- Licencia: la etiqueta es `other` con nombre `apache-2.0-with-hauhaucs-attribution`, no una licencia estandar; el uso comercial probablemente requiere atribucion a HauhauCS y revisar el fichero LICENSE del repositorio.
- Contenido sin censura: el fine-tune "uncensored" puede generar contenido que los modelos alineados rechazan; en produccion exige moderacion por capas y revisiones legales.
- Idiomas: el soporte declarado se centra en ingles y coreano; el rendimiento en espanol no esta documentado.
- Contexto largo: las pruebas de velocidad solo usan 256 tokens; no hay mediciones de rendimiento a 65 536 o 131 072 tokens, donde la KV cache int8 puede consumir buena parte de los 16 GB.
- Dependencia de `basalt` v0.11.0+: no hay indicacion de exportacion a GGUF ni compatibilidad con runtimes habituales, lo que limita el despliegue a instalaciones con esta libreria.
- Fecha y popularidad: el repositorio se creo el 2026-12-26 y tiene 0 descargas y 0 likes, por lo que la comunidad apenas lo ha validado.
- Sesgos: no hay informacion sobre sesgos del modelo original ni del fine-tune en la model card proporcionada.

## Enlaces

- Repositorio que contiene las cuantizaciones: https://huggingface.co/Acro748/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-RCO-IQ3_S-STQ-Basalt
- Modelo base BF16: https://huggingface.co/HauhauCS/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Plan RCO IQ3_S en GGUF: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Variante previa RCO STQ Basalt 16GB: https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-RCO-STQ-Basalt-16GB
- Parche drafter KO-DFlash2: https://huggingface.co/bjh1004/Muse-Glimmer-1.5-KO-DFlash2-Basalt-Patch
