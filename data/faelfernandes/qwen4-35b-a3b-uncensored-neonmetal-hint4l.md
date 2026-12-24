# faelfernandes/Qwen4-35B-A3B-Uncensored-NeonMetal-HINT4L

## Resumen

Qwen4-35B-A3B-Uncensored-NeonMetal-HINT4L es un checkpoint cuantizado del modelo MoE Qwen/Qwen4-35B-A3B, publicado por el usuario faelfernandes el 14 de diciembre de 2026. El autor lo presenta como una version "uncensored / abliterated" obtenida a partir de los pesos BF16 de OpenUncensored/Qwen4-35B-A3B-Uncensored, convertidos en una unica pasada a un formato mixto `HINT8-PC` + `HINT4L` para el motor de inferencia NeonMetal, escrito en Zig y Metal 4 y orientado a Apple Silicon.

La relevancia del modelo radica en dos factores: por un lado, el checkpoint esta disenado para caber en 24 GiB de memoria unificada de un Apple M5 (el autor reporta 12,59 GiB de VRAM activa y 256K de contexto con un pool KV de unos 390 MiB); por otro, emplea un esquema de cuantizacion mixta que evita la doble cuantizacion (sin paso intermedio de pre-cuantizacion a 8 bits antes del empaquetado MoE en `HINT4L`). El repositorio ocupa 42,6 GB e incluye torre de vision, tablas de n-gramas en CPU y un drafter especulativo DFlash-2 embebido.

El proyecto esta marcado explicitamente como beta/experimental, con formato de runtime `RFRT v1` bajo desarrollo activo y sin garantias de compatibilidad hacia atras antes de la version 1.0. La licencia declarada es Apache 2.0 y el pipeline es imagen-texto-a-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE `qwen4-moe`: 40 capas (30 Gated DeltaNet + 10 QSA full attention), hidden_size 2048, vocab_size 248320, 256 expertos enrutados top-8, ff 512, shared 512 |
| Parametros totales | 35B (denominacion del modelo base Qwen4-35B-A3B; desglose no disponible) |
| Parametros activos | 3B (denominacion A3B del modelo base; desglose no disponible) |
| Longitud de contexto | Hasta 1M de embeddings posicionales nativos; perfil objetivo de 256K (262.144 tokens) en Apple M5 de 24 GB |
| Tipos de cuantizacion | Mixta: `HINT8-PC` (FWHT de 256 puntos + int8 por canal) en tronco de atencion y capas compartidas; `HINT4L` (`NF4_I8 B256`, 4,125 bpw) en los 256 expertos MoE enrutados; ambas directas desde BF16 |
| Idiomas soportados | en, pt, zh y multilingue (segun los metadatos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | `.rfrt` (RFRT v1, 39,63 GiB / 42.553.653.920 bytes), 2050 tensores empaquetados, flags `0xe5` (hint8_pc, ple, vision, dflash2, tied=false) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE hibrido de 40 capas: 30 capas Gated DeltaNet y 10 capas QSA de atencion completa, con un espacio latente de 2048, vocabulario de 248.320 tokens y 256 expertos enrutados con seleccion top-8, mas una rama compartida de dimension 512. Incluye una torre de vision de 27 capas embebida, tablas de n-gramas "Engram" almacenadas exclusivamente en CPU mediante `mmap` (20,27 GiB, 0 bytes de VRAM de GPU) y un drafter especulativo de difusion por bloques DFlash-2 para decodificacion especulativa en cascada con SuffixDecoding.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion del modelo base. El checkpoint derivado aplica "abliteration" (eliminacion de direcciones de rechazo) segun los tags y la model card, partiendo de OpenUncensored/Qwen4-35B-A3B-Uncensored en BF16, y realiza una conversion directa de BF16 a `HINT8-PC` + `HINT4L` para evitar perdida por doble cuantizacion. El autor indica que el esquema de cuantizacion mixto busca preservar el enrutamiento de expertos y los matices introducidos por la abliteracion.

## Capacidades

- Generacion de texto y conversacion multilingue (en, pt, zh y multilingue declarado).
- Razonamiento y modo de razonamiento (tag "reasoning" en los metadatos).
- Capacidades de vision-lenguaje: el pipeline es `image-text-to-text` y la torre de vision de 27 capas se carga bajo demanda (`--vision-on-demand`).
- Codigo y matematicas: no se documentan detalles especificos en la informacion disponible.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita, aunque el modelo declara capacidad de razonamiento.
- Decodificacion especulativa con drafter DFlash-2 embebido y cascada con SuffixDecoding.
- Contexto largo: hasta 1M de posiciones nativas, con perfil verificado de 256K.
- Version "uncensored": se ha aplicado abliteration para reducir los rechazos del modelo base.

## Casos de uso

- Documentos legales o tecnicos extensos en Apple Silicon: con 256K de contexto verificado y un pool KV de unos 390 MiB en VRAM, el modelo permite analizar contratos, patentes o informes enteros sin fragmentacion agresiva en una maquina M5 de 24 GB.
- Asistente conversacional multimodal en local: la torre de vision se carga bajo demanda (0 bytes en reposo) y el pipeline es imagen-texto-a-texto, lo que permite alternar consultas de texto e imagen en el mismo hilo en un portatil.
- Investigacion sobre seguridad y comportamiento de modelos abliterated: util para estudiar como la eliminacion de direcciones de rechazo afecta al enrutamiento de expertos y a la calidad tras cuantizacion, al estar los pesos en un formato reproducible (RFRT v1).
- Prototipado en macOS con persistencia de estado: la cache KV persistente en SSD (`--kv-cache-dir`) permite reutilizar prefijos entre sesiones, adecuado para aplicaciones de asistencia con contexto fijo (manuales, bases de conocimiento).
- Generacion de codigo asistida en entornos sin acceso a la nube: un modelo MoE de 35B con 3B activos ofrece un equilibrio de velocidad (31-44 tok/s en M5) y capacidad que encaja en un portatil de 24 GB.
- Evaluacion de formatos de cuantizacion: el autor proporciona metricas comparativas frente al flujo `refract` y detalles del empaquetado (`NF4_I8 B256`, 4,125 bpw), lo que lo hace util como caso de estudio de cuantizacion mixta para MoE.
- Investigacion lingüistica en portugues, chino o ingles: al declarar soporte para esos idiomas y estar en formato local, se puede usar para tareas de traduccion o generacion sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (el autor no incluye MMLU, HumanEval, GSM8K ni metricas equivalentes). La model card unicamente reporta metricas de inferencia en Apple M5 de 24 GB:

| Metrica | Valor | Notas |
|---|---|---|
| Velocidad de decodificacion | 31-44 tok/s | `HINT8-PC` en tronco + `HINT4L` en MoE + cascada DFlash-2, K=3 |
| VRAM activa de GPU | 12,59 GiB | `--expert-slots 152`, sin swap |
| Perfil de contexto | 256K (262.144 tokens) | `MFlash-Metal` LRU hot-block pool |
| KV cache en VRAM | ~390 MiB | Pool O(1) en memoria + spill `F_NOCACHE` a SSD |
| Huella de vision en reposo | 0 B | Carga/descarga bajo demanda |
| Arranque en frio | 2,3-4,3 s | Medido en M5 24 GB |

El autor incluye estimaciones para otros chips: M5 de 16 GB (~12-22 tok/s), M5 Pro/Max (70-140 tok/s) y M5 Ultra (180-280+ tok/s). Los Mac con M1-M4 no son compatibles con el camino Metal 4 NAX de NeonMetal.

## Requisitos de hardware

- VRAM estimada: 12,59 GiB de GPU en Apple M5 de 24 GB con `--expert-slots 152`; el repositorio completo ocupa 42,6 GB (39,63 GiB el artefacto `.rfrt`).
- GPU recomendadas: exclusivamente Apple M5 o superior (Metal 4 NAX / macOS 26+) para el motor NeonMetal. Los M1, M2, M3 y M4 (Metal 3) no estan soportados; el autor recomienda usar `llama.cpp` o `oMLX` en esos equipos.
- Cabe en consumer GPU: si, en Apple Silicon M5 de 24 GB de memoria unificada; el autor reporta 0 de swap. Para el resto de GPU (NVIDIA) no hay soporte documentado del formato RFRT.
- Opciones de despliegue: NeonMetal (Zig + Metal 4), con flags como `--expert-slots`, `--vision-on-demand`, `--draft-mode cascade`, `--kv-cache-dir` y `--cpu-embed`. Alternativas para chips M1-M4: `llama.cpp` u `oMLX` (no se indica si cargan el formato RFRT v1).
- Latencia y throughput estimados: 31-44 tok/s en M5 de 24 GB; ~12-22 tok/s en M5 de 16 GB; 70-140 tok/s en M5 Pro/Max; 180-280+ tok/s en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware objetivo | Licencia | Estado |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NeonMetal-HINT4L | 35B (3B activos) | Hasta 1M nativo, 256K verificado | HINT8-PC + HINT4L (4,125 bpw) | Apple M5+ (Metal 4 NAX / macOS 26+) | apache-2.0 | Beta, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | BF16 original | Cualquiera compatible con transformers | no disponible en la informacion | Modelo base upstream |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (3B activos) | no disponible | BF16 | Multiples | no disponible en la informacion | Fuente directa de los pesos |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion | Drafter especulativo referenciado |

No hay datos publicados para comparar rendimiento de benchmarks entre estos modelos en la informacion disponible. La principal diferencia frente al base es el esquema de cuantizacion mixta y el motor de ejecucion NeonMetal; frente al checkpoint de OpenUncensored, este es una version cuantizada para 24 GiB y formato RFRT v1.

## Limitaciones y advertencias

- Beta/experimental: el autor advierte que el checkpoint y el formato RFRT v1 estan en desarrollo activo, pueden presentar errores y no garantizan compatibilidad hacia atras antes de la version 1.0.
- Riesgo de alucinacion: al ser un modelo abliterated sin datos de alineacion documentados, no hay informacion sobre mitigaciones de alucinacion ni sobre evaluaciones de seguridad.
- Sesgos y contenido: la denominacion "uncensored" implica que el modelo puede generar contenido que otros modelos rechazan; no hay documentacion sobre filtros, sesgos medidos ni evaluaciones de seguridad.
- Comportamiento incierto tras cuantizacion: el autor afirma que la conversion directa preserva el enrutamiento de expertos, pero no aporta evaluaciones cuantitativas que lo respalden.
- Limitacion de plataforma: el runtime NeonMetal y el formato RFRT v1 solo funcionan en Apple M5+ con Metal 4 NAX y macOS 26+; en M1-M4 no soportados y en GPU NVIDIA no hay soporte documentado.
- Requisitos de memoria: el artefacto pesa 39,63 GiB y las tablas de n-gramas ocupan 20,27 GiB en CPU, por lo que un equipo con menos de 24 GB de memoria unificada necesita configuraciones reducidas de `--expert-slots` con streaming desde SSD.
- Trafico a SSD: el autor menciona streaming de expertos hacia NVMe (92%+ de aciertos de cache) y spill de KV cache a SSD con `F_NOCACHE`, lo que puede degradar la latencia y el desgaste del disco.
- Licencia: Apache 2.0 en los metadatos; no se documentan restricciones adicionales de uso comercial, pero el modelo base tiene su propia licencia (no disponible en la informacion).
- Idiomas: solo se declaran en, pt, zh y multilingue; no hay evaluaciones de calidad por idioma.
- Traccion minima: 0 descargas y 0 likes en la fecha de consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/faelfernandes/Qwen4-35B-A3B-Uncensored-NeonMetal-HINT4L
- Motor NeonMetal: https://github.com/faelsete/neonmetal
- Pesos base de la conversion (OpenUncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter especulativo DFlash-2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (alternativa para M1-M4): https://github.com/ggml-org/llama.cpp
