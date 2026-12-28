# mmarreir/Muse-Glimmer-1.5-30B-Uncensored-Basalt-Ampere

## Resumen

Muse Glimmer 1.5 30B Uncensored (empaquetado como Basalt Ampere) es una redistribución en formato `.basalt` del modelo multimodal Muse Glimmer 1.5 30B de Meta, en su variante sin censura cuantizada a Q4_K_M. El repositorio, publicado por el usuario `mmarreir` el 27 de diciembre de 2026, no entrena ni cuantiza de nuevo: reempaqueta los GGUF de AtomicChat (`Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M.gguf`, el drafter DFlash 2 y la torre de visión `mmproj`) en un único archivo de 22,3 GiB para el motor de inferencia Basalt.

El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, de arquitectura `museglimmer`, con soporte de texto, imágenes y vídeo. El pack está pensado para GPUs Ampere (sm_86, como la RTX 3090) y arquitecturas posteriores, y declara una longitud de contexto verificada de 400.000 tokens (el GGUF de origen declara 1.048.576, no probados aquí). Su relevancia práctica es acotada: es un artefacto de conversión y empaquetado para un ecosistema concreto (Basalt), no un modelo nuevo, y su autor advierte explícitamente de que no ha auditado los bytes de origen ni verificado que la ablación de rechazo sea la única diferencia respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `museglimmer` (modelo base de Meta Muse Glimmer 1.5 30B, multimodal texto/imagen/vídeo) |
| Parametros totales | 30B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 400.000 tokens verificados; el GGUF de origen declara 1.048.576 (no probados) |
| Tipos de cuantizacion | Q4_K_M (pesos), KV cache en int8, drafter DFlash 2 en Q8_0, torre de visión (mmproj) en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (pack propio del motor Basalt, derivado de GGUF) |

## Arquitectura y entrenamiento

Se trata de un empaquetado, no de un entrenamiento: el autor descarga los GGUF publicados por AtomicChat bajo licencia Apache-2.0, ejecuta `tools/convert/convert.py` de Basalt en modo GGUF adjuntando drafter y mmproj, y produce un único archivo `.basalt` con pesos, tokenizador, protocolo de chat, torre de visión y drafter. No se realizó cuantización nueva: los bloques Q4_K_M se conservan tal cual. El autor indica que no existe fuente NVFP4 sin censura para este modelo y que las alternativas (merge BF16 + LoRA, PTQ NVFP4 con ModelOpt) no son viables o no están demostradas.

La parte "uncensored" proviene de AtomicChat: una ablación de dirección de rechazo de rango 1 aplicada a fuerza 1,1 en 105 sitios, incrustada en los GGUF. No hay información publicada sobre token de entrenamiento, composición del dataset, RLHF ni DPO del modelo base. El drafter DFlash 2 (Q8_0) permite decodificación especulativa sobre el modelo de 30B.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de 400.000 tokens verificados.
- Entrada multimodal: texto e imágenes (pipeline `image-text-to-text`); el modelo base admite también vídeo según la model card.
- Decodificación especulativa mediante el drafter DFlash 2 incluido en el mismo pack.
- API compatible con OpenAI y Anthropic en el servidor Basalt (`/v1/chat/completions`).
- Respuestas sin las restricciones de rechazo típicas del modelo base, gracias a la ablación de AtomicChat.
- El servidor admite configuración por GPU (`gpu`, `vision`, `kv`, `spec`, `max-context`, `max-running`).

## Casos de uso

- Investigación sobre seguridad y alineamiento: evaluar el efecto de una ablación de dirección de rechazo de rango 1 en un modelo multimodal de 30B, comparando respuestas con el modelo base `meta-models/Muse-Glimmer-1.5-30B`.
- Análisis de documentos largos: con 400.000 tokens de contexto y soporte de imagen, procesar informes extensos con figuras incrustadas en una sola pasada sin troceado.
- Prototipado local en una RTX 3090: el empaquetado está verificado a 400k de contexto con KV en int8 usando 20,07 GB (uso en vivo 18.826 MiB), lo que permite servir un 30B multimodal en hardware Ampere de 24 GB.
- Evaluación de decodificación especulativa: comparar throughput del modelo con y sin el drafter DFlash 2 en el motor Basalt (`spec: 16` en la configuración de ejemplo).
- Pruebas de compatibilidad de API: validar clientes escritos para OpenAI o Anthropic contra el endpoint local de Basalt con el id `Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M`.
- Reproducción y auditoría de una cadena de conversión: usar el peldaño reproducido (`AtomicChat` → `convert.py` → `.basalt`) para verificar trazabilidad de artefactos en entornos de I+D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato funcional del autor es una prueba de humo: la petición "What is 17 + 25? Reply with just the number." devolvió `42`.

## Requisitos de hardware

- VRAM estimada: 20,07 GB según `--gpu-plan` del autor (pesos 19,09 GB, KV completa 2,99 GB a 400k/int8); uso en vivo 18.826 MiB en una RTX 3090.
- GPU recomendadas: Ampere sm_86 o posterior; requiere un build de Basalt con soporte Ampere (por ejemplo Basalt-Ampere, fork autónomo sm_86).
- Comportamiento en GPU consumer: verificado en RTX 3090 (24 GB). No hay datos para GPUs con menos memoria.
- Despliegue: motor Basalt (`basalt serve --config ...`), con API compatible OpenAI/Anthropic en el puerto 8080; en Windows, envoltorio opcional `basalt-launcher`.
- Latencia y throughput: no disponibles, salvo que la decodificación especulativa está activada con `spec: 16`.
- Disco: el archivo `.basalt` ocupa 22,3 GiB (repo de 23,9 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `mmarreir/Muse-Glimmer-1.5-30B-Uncensored-Basalt-Ampere` | 30B | 400.000 verificado | Apache-2.0 | `.basalt` | repo con 0 descargas |
| `AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF` | 30B | no disponible | Apache-2.0 | GGUF (+ drafter, mmproj separados) | fuente del repack |
| `meta-models/Muse-Glimmer-1.5-30B` | 30B | no disponible | no disponible | no disponible | modelo base |
| Otros modelos de 30B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

Diferencias principales: el repositorio comparado no aporta mejoras de rendimiento frente a sus fuentes; aporta unicidad de archivo (pesos, tokenizador, mmproj y drafter) y compatibilidad con un motor y una arquitectura concretos.

## Limitaciones y advertencias

- Sin auditoría: el autor declara no haber auditado los bytes de los GGUF en busca de cargas ocultas ni verificado que la ablación sea la única diferencia respecto al base; recomienda revisar los archivos o el código del conversor antes de ejecutarlo.
- Verificar el SHA-256 `DD0AD37BFBEC1A25A0415FE9DB95CC0E184756E35C8FAFC8936923E6409ED830` tras la descarga y ejecutar en un entorno de confianza.
- Naturaleza del cambio: una ablación de rango 1 a fuerza 1,1 (105 sitios) sobre la dirección de rechazo tiende a reducir salvaguardas también en ámbitos no deseados; no hay evaluación de daños publicada. Uso comercial con Apache-2.0 es teóricamente posible, pero debe valorarse el riesgo de cumplimiento.
- Contexto: el valor de 1.048.576 del GGUF de origen no está probado; solo 400.000 están verificados.
- Idiomas: no se especifican; no hay datos de calidad multilingüe.
- Reproducibilidad del conversor: el propio autor reporta que `checkpoint_museglimmer.py` perdía `write_pack` en un rebase y tuvo que restaurarlo manualmente, lo que obliga a usar exactamente la versión corregida.
- Dependencia de ecosistema pequeño: Basalt y su fork Ampere no tienen benchmarks públicos de producción; el soporte y mantenimiento son limitados.
- Sin resultados de benchmarks ni evaluación cuantitativa de calidad o alucinación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mmarreir/Muse-Glimmer-1.5-30B-Uncensored-Basalt-Ampere
- Fuente de los GGUF: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Basalt: https://github.com/jesdga95/basalt
- Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere
- basalt-launcher: https://github.com/MarcelodeFreitas/basalt-launcher
