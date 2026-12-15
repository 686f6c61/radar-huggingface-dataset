# faelfernandes/Qwen4-35B-A3B-Uncensored-NeonMetal-HINT4L

## Resumen

Qwen4-35B-A3B-Uncensored-NeonMetal-HINT4L es un checkpoint experimental derivado de Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos), publicado por el usuario faelfernandes. El modelo parte de los pesos BF16 de OpenUncensored/Qwen4-35B-A3B-Uncensored y del drafter especulativo RadixArk/Qwen4-35B-A3B-Dflash2, y se distribuye en el formato propietario RFRT v1 para el motor de inferencia NeonMetal, escrito en Zig sobre Metal 4 y disenado para Apple Silicon.

El objetivo principal es ofrecer una version sin censura ("abliterated") de Qwen4-35B-A3B que quepa en el presupuesto de memoria unificada de 24 GiB de un Apple M5. Para ello se convierte directamente de BF16 a HINT8-PC en el tronco denso y a HINT4L (NF4 con bloque de 256, 4,125 bits por peso) en los 256 expertos MoE enrutados, evitando la doble cuantizacion y reduciendo el uso de VRAM activa a unos 12,59 GiB segun las mediciones del autor.

Es relevante porque combina tres elementos poco habituales: una arquitectura MoE hibrida con capas Gated DeltaNet y QSA, un pipeline de cuantizacion directa BF16 a 4 bits para expertos, y un runtime especulativo (DFlash-2 con SuffixDecoding) orientado a Mac. El estado es beta/experimental y el formato RFRT v1 no garantiza compatibilidad hacia atras antes de la version 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE hibrida: 40 capas (30 Gated DeltaNet + 10 QSA full attention), hidden_size 2048, vocab_size 248320, 256 expertos enrutados top-8 (ff 512, shared 512), torre de vision de 27 capas |
| Parametros totales | 35B (denominacion del modelo base) |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 1M nativo; perfil objetivo de 256K (262.144 tokens) en Apple M5 de 24 GB |
| Tipos de cuantizacion | HINT8-PC en tronco denso y capas compartidas (FWHT de 256 puntos + int8 por canal); HINT4L en los 256 expertos MoE (NF4_I8 B256, 4,125 bpw) |
| Idiomas soportados | Ingles y multilingue (segun tags); sin lista detallada de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | RFRT v1 (.rfrt, 39,63 GiB / 42.553.653.920 bytes); no se publican GGUF ni safetensors en este repositorio |

## Arquitectura y entrenamiento

La arquitectura subyacente es una mezcla de expertos (MoE) hibrida con 40 capas: 30 capas Gated DeltaNet (mecanismo de atencion lineal con estado recurrente) y 10 capas QSA de atencion completa. El modelo tiene hidden_size de 2048, un vocabulario de 248.320 tokens y 256 expertos enrutados con top-8, ademas de una capa compartida de 512 dimensiones. Incluye una torre de vision de 27 capas embebida en el archivo .rfrt y un drafter especulativo DFlash-2 (difusion por bloques) integrado.

El checkpoint no ha sido entrenado desde cero por el autor: es una conversion directa de los pesos BF16 de OpenUncensored/Qwen4-35B-A3B-Uncensored, un modelo base ya "abliterated" (sin censura). La innovacion tecnica de esta ficha es el pipeline de cuantizacion: se evita la pre-cuantizacion intermedia a 8 bits antes del empaquetado HINT4L de los expertos MoE, de modo que los expertos pasan de BF16 a NF4 en una sola pasada, lo que segun el autor preserva el enrutamiento y los matices del modelo abliterated. El tronco denso usa HINT8-PC con transformada FWHT de 256 puntos y cuantizacion int8 por canal, pensada para las unidades NAX W8A8 de Metal 4 en Apple M5. No se documentan datos de entrenamiento, tokens vistos, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y multilingue.
- Razonamiento y generacion de codigo como modelo de base Qwen4, aunque no se detallan capacidades especificas por tarea.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision de 27 capas, cargada bajo demanda con `--vision-on-demand`.
- Decodificacion especulativa integrada con DFlash-2 (difusion por bloques) y cascada SuffixDecoding, que acelera la generacion sin perdida de calidad.
- Gestion de contexto largo mediante MFlash-Metal: pool caliente LRU en memoria compartida mas volcado a SSD con `F_NOCACHE`, con persistencia de KV entre sesiones.
- Tablas de n-gramas Engram en CPU via mmap, que ocupan 20,27 GiB de RAM de host y 0 bytes de VRAM.
- Comportamiento sin censura ("uncensored"/"abliterated"), orientado a evitar rechazos por politica de contenido.
- No se mencionan soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 12,59 GiB de VRAM activa en un M5 de 24 GB con 256K de contexto, lo que permite mantener conversaciones multi-turno largas sin salir del equipo y sin enviar datos a la nube.
- Analisis de documentos extensos: con 256K tokens de contexto y KV cache persistente en SSD entre sesiones, es adecuado para resumir o consultar contratos, informes tecnicos o codebases completos reutilizando el prefijo ya procesado.
- Descripcion y analisis de imagenes: la torre de vision embebida permite tareas image-text-to-text (captioning, VQA, extraccion de datos de capturas) con 0 bytes de VRAM en reposo gracias a la carga bajo demanda.
- Generacion de codigo asistida en local: al ser un MoE de ~3B activos con decodificacion especulativa, puede usarse como copiloto offline en entornos con requisitos de privacidad, aunque no se documenta tool calling.
- Investigacion sobre cuantizacion de MoE: el checkpoint sirve como referencia reproducible de conversion directa BF16 a HINT4L sin doble cuantizacion, util para estudiar el impacto en calidad del enrutamiento de expertos.
- Evaluacion de motores de inferencia en Apple Silicon: permite comparar NeonMetal (Metal 4 NAX) frente a llama.cpp u oMLX en M1-M4, y medir el efecto de `--expert-slots`, DFlash-2 y MFlash-Metal en latencia y throughput.
- Despliegue de contenido sin filtros: para aplicaciones de escritura creativa o investigacion que requieran un modelo abliterated, siempre que se cumplan las obligaciones de la licencia Apache 2.0 y la legislacion aplicable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de ejecucion en Apple M5 de 24 GB:

| Metrica | Valor | Notas |
|---|---|---|
| Velocidad de decodificacion | 31-44 tok/s | Tronco HINT8-PC + MoE HINT4L + cascada DFlash-2 (K=3) |
| VRAM activa de GPU | 12,59 GiB | Con `--expert-slots 152`, sin swap |
| Perfil de contexto | 256K (262.144 tokens) | MFlash-Metal, pool caliente LRU |
| KV cache en VRAM | ~390 MiB | Pool O(1) en memoria compartida + volcado SSD |
| Arranque en frio | 2,3-4,3 s | Medido en M5 24 GB |
| Huella de vision en reposo | 0 B | Carga y descarga bajo demanda |

## Requisitos de hardware

- VRAM estimada en inferencia: 12,59 GiB activos en GPU con el perfil medido (M5 24 GB, `--expert-slots 152`). El archivo de pesos ocupa 39,63 GiB en disco y las tablas Engram anaden 20,27 GiB en RAM de host.
- GPU recomendadas: Apple M5 o superior obligatorio para NeonMetal (Metal 4 NAX, macOS 26+). En M5 24 GB se miden 31-44 tok/s; en M5 16 GB se estiman 12-22 tok/s con menos slots de expertos y mas streaming desde SSD; en M5 Pro/Max (32-128 GB, 300-600 GB/s) se estiman 70-140 tok/s con todo residente en RAM; en M5 Ultra (64-512 GB, ~1,2 TB/s) se estiman 180-280+ tok/s.
- Apple M1, M2, M3 y M4 no son compatibles con la ruta Metal 4 NAX; el autor recomienda llama.cpp u oMLX en esos equipos.
- No se documenta soporte para GPU NVIDIA, AMD ni CPU x86 en este repositorio.
- Opciones de despliegue: motor NeonMetal (Zig + Metal 4), con flags como `--expert-slots`, `--vision-on-demand`, `--draft-mode cascade`, `--kv-cache-dir` y `--cpu-embed`. Para M1-M4, llama.cpp u oMLX, aunque el formato RFRT v1 no es directamente compatible con esos motores.
- Latencia y throughput: 31-44 tok/s medidos en M5 24 GB; no hay datos de latencia por token en prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NeonMetal-HINT4L | 35B totales / ~3B activos (MoE) | 256K en M5 24 GB (1M nativo) | 31-44 tok/s en M5 24 GB | Apache 2.0 | RFRT v1, solo NeonMetal en M5+ |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / ~3B activos (MoE) | No disponible | No disponible | No disponible | Pesos BF16 en Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / ~3B activos (MoE) | No disponible | No disponible | No disponible | Pesos BF16 en Hugging Face (drafter) |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos (MoE) | Hasta 1M nativo | No disponible | No disponible | Pesos BF16 en Hugging Face |

Los modelos comparables son variantes del mismo Qwen4-35B-A3B; no se dispone de datos de benchmarks ni de licencias de esos repositorios en la informacion proporcionada.

## Limitaciones y advertencias

- Version beta/experimental: el autor advierte de que pueden aparecer errores y de que el formato RFRT v1, los flags de CLI y las caracteristicas de rendimiento pueden cambiar sin garantia de compatibilidad hacia atras antes de la version 1.0.
- Dependencia total del motor NeonMetal: los pesos no son utilizables con llama.cpp, vLLM, Ollama ni TGI, y solo funcionan en Apple M5 o superior con Metal 4 NAX y macOS 26+.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad; ademas, la cuantizacion a 4 bits de los expertos y el proceso de abliteration pueden degradar la fidelidad y aumentar respuestas erroneas o sesgadas.
- Modelo "uncensored"/"abliterated": reduce deliberadamente los rechazos de seguridad, lo que incrementa el riesgo de generar contenido danino, ilegal o inapropiado; requiere filtros y supervision en produccion.
- Idiomas: la model card solo declara ingles y "multilingual" sin lista detallada; no hay garantia de calidad en castellano.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el drafter tienen licencias no verificadas en esta informacion; conviene revisar sus repositorios antes de desplegar.
- Repositorio sin descargas ni likes en el momento de la consulta y con fecha de creacion en diciembre de 2026, lo que indica un lanzamiento muy reciente y sin validacion de la comunidad.
- El rendimiento estimado para M5 16 GB, M5 Pro/Max y M5 Ultra no esta medido, solo proyectado por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/faelfernandes/Qwen4-35B-A3B-Uncensored-NeonMetal-HINT4L
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor NeonMetal: https://github.com/faelsete/neonmetal
- llama.cpp (alternativa para M1-M4): https://github.com/ggml-org/llama.cpp
