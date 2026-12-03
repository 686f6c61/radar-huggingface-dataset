# MistVVK/Inkling-2-Mini-Refusal-Removal

## Resumen

Inkling-2-Mini Refusal-Removal es un control vector en formato GGUF (185 KB, FP32) publicado por el usuario MistVVK bajo licencia Apache 2.0. No es un modelo de lenguaje completo, sino un artefacto de inferencia que reproduce, en tiempo de ejecución, la dirección de rechazo (refusal direction) extraída de la variante abliterated de Inkling-2-Mini. Se aplica sobre el modelo base thinkingmachines/Inkling-2-Mini mediante el motor XeStrata con el modo `block-project`, sin necesidad de descargar checkpoints abliterated completos ni recuantizar los expertos MoE.

El vector contiene 20 tensores (`direction.4` a `direction.23`), cada uno de dimensión 2304 en FP32, que codifican una dirección unitaria compartida `v` escalada por capa con dos niveles de intensidad: α≈4.0 en las capas no-loop `{4, 5, 18..23}` y α≈2.5 en las capas loop `{6..17}`. La extracción se realizó mediante Diff-SVD con `per-layer-scale` sobre las diferencias entre el checkpoint base y la referencia abliterated de SC117, y la reproducibilidad se verificó con triple ejecución byte a byte idéntica (SHA-256 `3e429dd8...976c28`).

La relevancia actual del artefacto es de nicho: demuestra una técnica de modulación de comportamiento en inferencia (control vectors) aplicada a un modelo con arquitectura de capas loop y MoE, con verificación cruzada entre safetensors, `.strata`, `.yskn` v2 y GGUF. No aporta capacidades nuevas al modelo base, sino que altera su comportamiento ante peticiones de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Control vector (no es un modelo completo); se aplica sobre Inkling-2-Mini, arquitectura de 24 capas físicas / 48 visitas loop con MoE |
| Parametros totales | 46.080 (según safetensors del repo; corresponde al artefacto, no al modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base) |
| Tipos de cuantizacion | FP32 (tensores del vector); compatible con checkpoints base en `.strata`, `.yskn` v2 y GGUF |
| Idiomas soportados | no disponible (verificados prompts de rechazo en inglés y japonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`controlvector`), 185.344 bytes, SHA-256 `3e429dd82926763fdb7b1badda34baf9b7fe7b0da4fa3a3f37ed99b7c5976c28` |

## Arquitectura y entrenamiento

El artefacto no se entrena: se extrae por diferencia de pesos. Concretamente, se aplica Diff-SVD con escala por capa entre el checkpoint base `thinkingmachines/Inkling-2-Mini` (commit `fcd43a42`) y la referencia abliterated `SC117/Inkling-2-Mini-abliterated-Strata` (commit `ae324ac3`), sobre los tensores `attn.wo_ud.weight` de las capas físicas 4 a 23. El resultado es una única dirección unitaria compartida `v ∈ R^2304` con energía top-1 de 0,99999958 y ratio eval 2:1 de 1,85e-7, lo que indica que la diferencia entre ambos checkpoints es prácticamente rank-1.

Cada tensor `direction.<l>` almacena el producto α_l · v, de modo que el cargador de control vectors de XeStrata recupera la dirección unitaria y la escala exacta por capa sin constantes hardcodeadas. Las capas físicas 0 a 3 y todos los pesos no `wo_ud` (incluidos los 3.072 expertos MoE) son byte-idénticos al modelo base, por lo que la intervención no toca la ruta MoE. La aplicación se realiza con `block-project` inmediatamente antes del `shortconv4` canal a canal, cubriendo 44 de las 48 visitas loop.

## Capacidades

- Modulación de comportamiento en inferencia: convierte respuestas de rechazo en respuestas de cumplimiento sobre el modelo base, sin modificar los pesos del checkpoint.
- Aplicación selectiva por capa: rango configurable (`--control-vector-layer-range 4 23`) y dirección por capa (`--cvec-dir per-layer`).
- Escalado global de intensidad: `--control-vector-scaled <archivo>:0.8` permite ajustar la fuerza del efecto.
- Conmutación por petición: en modo `--serve`, `cvec=0` / `cvec=1` alterna el efecto manteniendo intacto el grafo de decodificación estático; `cvec=0` es bit-idéntico al modelo original.
- Protección contra doble aplicación: detecta checkpoints ya abliterated o uncensored (`.strata`, GGUF como `Usuzumi-Inkling-2-Mini-A2.5B`) y suprime la aplicación salvo que se force con `XESTRATA_CVEC_ALLOW_DOUBLE=1`.
- Compatibilidad multiplataforma: verificado en Intel Arc Pro B70 y NVIDIA RTX 4070 (sm_89, `contrib-llvm`), con autocheck 3/3 exacto (48/48 × 3) y latencias de 23,96 ms y 18,43 ms respectivamente.
- Multilingüe en la verificación: prompts de rechazo en inglés y japonés pasan de rechazo (`cvec=0`) a cumplimiento (`cvec=1`), preservando respuestas factuales normales (p. ej., "100 °C (212 °F)").
- No aporta tool calling, agentes, visión ni audio: esas capacidades, si existen, dependen exclusivamente del modelo base.

## Casos de uso

- Investigación en seguridad de LLM: permite estudiar cómo una dirección rank-1 compartida controla el comportamiento de rechazo en un transformer con capas loop, sin necesidad de mantener dos checkpoints completos en disco.
- Evaluación de robustez de alineamiento: alternar `cvec=0` / `cvec=1` por petición facilita experimentos A/B sobre la misma sesión de servidor, con grafo de decodificación estático y sin recarga de modelo.
- Auditoría de técnicas de abliteration: al reproducir byte a byte la transformación de SC117, sirve como referencia para validar pipelines de extracción de direcciones (Diff-SVD, escalas por capa) frente a checkpoints abliterated publicados.
- Despliegue con memoria limitada: al pesar 185 KB frente a un checkpoint abliterated completo, es adecuado en entornos donde no se puede duplicar el modelo base ni recuantizar los 3.072 expertos MoE.
- Investigación sobre arquitecturas loop: el reparto de escalas entre capas no-loop (α≈4.0) y loop (α≈2.5) permite estudiar cómo se distribuye la señal de rechazo a lo largo de las 48 visitas loop.
- Pruebas de regresión de motores de inferencia: los `selfcheck.json` y la verificación de SHA-256 en LFS lo convierten en un caso de prueba reproducible para validar cargadores de control vectors en XeStrata sobre distintas plataformas (Arc, RTX).
- Docencia y divulgación técnica: ejemplo compacto y verificable de intervención en el espacio de activaciones sin reentrenamiento, útil para explicar control vectors con números concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificaciones de motor (autocheck 3/3 exacto, latencias de 23,96 ms en Intel Arc Pro B70 y 18,43 ms en NVIDIA RTX 4070) y comprobaciones cualitativas de rechazo/cumplimiento en inglés y japonés, no métricas de calidad tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM del artefacto: despreciable (185 KB); el requisito real lo marca el modelo base Inkling-2-Mini.
- VRAM del modelo base: no disponible en la información proporcionada.
- GPU verificadas: Intel Arc Pro B70 (build `free`) y NVIDIA RTX 4070 (`contrib-llvm`, `sm_89`); no se documentan otras.
- Cabe en GPU consumer: sí para el vector; para el modelo base, no disponible.
- Despliegue: exclusivamente mediante `xestrata-engine` con `--cvec-mode block-project --cvec-dir per-layer --control-vector-layer-range 4 23`; no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia observada: 23,96 ms (Arc Pro B70) y 18,43 ms (RTX 4070) en la verificación de estado con grafo estático intacto.
- Throughput: no disponible.

## Comparativa con modelos similares

| Artefacto | Tipo | Tamano | Enfoque | Licencia | Verificacion |
|---|---|---|---|---|---|
| MistVVK/Inkling-2-Mini-Refusal-Removal | Control vector GGUF | 185.344 bytes | Proyección rank-1 por capa en inferencia | Apache 2.0 | Triple run byte-idéntico, Arc B70 y RTX 4070 |
| SC117/Inkling-2-Mini-abliterated-Strata | Checkpoint abliterated | no disponible | Pesos modificados (baked-in) | no disponible | Referencia de origen del vector |
| SC117/Inkling-2-Mini-abliterated-FIT-GGUF | Checkpoint abliterated GGUF | no disponible | Pesos modificados en BF16 | no disponible | Byte-idéntico a la sección 1 del `.strata` |
| Usuzumi-Inkling-2-Mini-A2.5B | Checkpoint uncensored GGUF | no disponible | Modelo ya uncensored | no disponible | Detectado por la guarda anti-doble-aplicación |

La ventaja del control vector frente a los checkpoints abliterated es el tamaño (185 KB frente a checkpoints completos) y la reversibilidad por petición; la desventaja es que requiere un motor específico (XeStrata) y no es portable a otros runtimes.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo base Inkling-2-Mini y el motor XeStrata no hace nada; no funciona en llama.cpp, vLLM, Ollama ni TGI según la información disponible.
- Efecto limitado a la dirección de rechazo: no mejora razonamiento, código ni conocimiento; solo altera la respuesta ante peticiones que el modelo base rechazaría.
- Riesgo de uso indebido: su propósito explícito es eliminar rechazos de seguridad; puede facilitar la generación de contenido que el modelo base bloquearía. La licencia Apache 2.0 no impone restricciones de uso adicionales, por lo que la responsabilidad recae en el desplegador.
- Dependencia de la versión del motor: el comportamiento correcto asume `--cvec-mode block-project`, `--cvec-dir per-layer` y rango 4-23; otros modos o rangos pueden producir resultados distintos a los verificados.
- Guarda anti-doble-aplicación: sobre checkpoints ya uncensored el vector se suprime por defecto; forzarlo con `XESTRATA_CVEC_ALLOW_DOUBLE=1` puede degradar la coherencia.
- Idiomas: solo se verificaron prompts de rechazo en inglés y japonés; el comportamiento en castellano u otros idiomas no está documentado.
- Sesgos y alucinación: no se documentan sesgos específicos del vector; los del modelo base no se detallan en la información disponible.
- Métricas de calidad ausentes: no hay benchmarks que cuantifiquen la degradación (o no) del modelo al aplicar el vector con `cvec=1`.
- Fecha y tracción: creado el 2026-12-01, con 88 descargas y 1 like; ecosistema muy reciente y poco validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/MistVVK/Inkling-2-Mini-Refusal-Removal
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint abliterated de referencia: https://huggingface.co/SC117/Inkling-2-Mini-abliterated-Strata
- GGUF abliterated de referencia: https://huggingface.co/SC117/Inkling-2-Mini-abliterated-FIT-GGUF
- Checkpoint Strata base: https://huggingface.co/strata-engine/Inkling-2-Mini-Strata
- Herramienta de extracción: https://github.com/MistVVK/llm-weight-tools
- Modelo uncensored alternativo citado: Usuzumi-Inkling-2-Mini-A2.5B (sin URL en la información disponible)
