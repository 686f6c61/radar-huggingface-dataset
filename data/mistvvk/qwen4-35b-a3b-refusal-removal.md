# MistVVK/Qwen4-35B-A3B-Refusal-Removal

## Resumen

Qwen4-35B-A3B-Refusal-Removal es un artefacto de inferencia publicado por el usuario MistVVK: no es un modelo completo, sino un fichero GGUF de vectores de control (control vectors) diseñado para eliminar el comportamiento de rechazo del modelo Qwen4-35B-A3B de Alibaba. El repositorio contiene dos artefactos: un vector por defecto extraído con el método SC117 P3 de rango 2 (857 KB, 104 tensores de 2048 dimensiones en F32) y un vector legado de rango 1 (8,4 KB) conservado por compatibilidad.

El modelo base es un transformer MoE con 40 capas y dimensión de embedding de 2048, aunque los datos de parámetros totales y activos no están disponibles en la información proporcionada. La relevancia de este artefacto radica en que permite modificar el comportamiento del modelo en tiempo de inferencia sin necesidad de crear checkpoints abliterated separados ni recuantizar los expertos del MoE, lo que ahorra almacenamiento y preserva la calidad del modelo original.

La extracción se realizó a partir de un checkpoint abliterado de referencia (SC117) mediante la herramienta llm-weight-tools, con verificación matemática detallada de los subespacios de proyección en las capas 8 a 33.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B, 40 capas, n_embd = 2048); el artefacto es un vector de control GGUF |
| Parámetros totales | no disponible (el dato de 2048 en safetensors corresponde a la dimensión de los vectores, no a parámetros del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | El vector de control es F32; compatible con cuantizaciones MIX1 (.mix), Unsloth GGUF y AtomicChat GGUF del modelo base (p. ej. UD-Q4_K_XL) |
| Idiomas soportados | no disponible (el modelo base Qwen4-35B-A3B soporta múltiples idiomas; la model card menciona pruebas en inglés y japonés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (control vector; 857.344 bytes el por defecto, 8.384 bytes el legado) |

## Arquitectura y entrenamiento

El artefacto no entrena pesos: extrae direcciones de rechazo mediante descomposición de un LoRA de rango 2 aplicado sobre el checkpoint abliterado SC117. El vector por defecto proyecta subespacios ortonormales de rango 2 sobre los escritores de atención/GDN (`ssm_out` / `attn_output`) y de la FFN compartida (`ffn_down_shexp`) en las capas L8–L33, con autovalores bloqueados α₀ = 1,75 y α₁ = 1,50. La verificación matemática confirma que los 6.656 expertos enrutados comparten el mismo subespacio izquierdo 2D que su experto compartido por capa (error máximo de Frobenius 4,44e-4 en FP16), mientras que cada capa usa un subespacio independiente para atención.

La reproducibilidad es byte a byte: dos ejecuciones independientes con `OMP_NUM_THREADS=1` producen el mismo SHA-256. El vector legado de rango 1 (AtomicChat) aplica una única dirección unitaria en todas las capas (L0–39).

## Capacidades

- Eliminación del comportamiento de rechazo en tiempo de inferencia sobre Qwen4-35B-A3B, sin crear checkpoints abliterated separados.
- Compatibilidad con decodificación especulativa MTP (`--spec 4`) y KV cache int8 en el motor XeStrata.
- Conmutación por petición en modo servidor (`cvec=0` / `cvec=1`) manteniendo el grafo de decodificación estático.
- Escalado proporcional del vector mediante `--control-vector-scaled <file>:<scale>`.
- Protección automática contra doble aplicación sobre checkpoints ya abliterated (salvo `XESTRATA_CVEC_ALLOW_DOUBLE=1`).
- No aporta capacidades nuevas de generación, razonamiento, código o visión: hereda las del modelo base.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo varía la tasa de rechazo al modular la proyección de direcciones de rechazo por capas, con métricas de KL y coincidencia top-1 documentadas.
- Evaluación comparativa de métodos de abliteración: el repositorio incluye un vector legado de rango 1 y otro de rango 2, lo que facilita comparar su impacto en perplejidad y calidad.
- Despliegue de asistentes sin filtrado excesivo en entornos controlados: el conmutador por petición permite activar o desactivar el vector según el caso de uso sin recargar el modelo.
- Reducción de costes de almacenamiento: al evitar checkpoints abliterated completos del MoE, se ahorra el espacio de una copia adicional de los pesos cuantizados.
- Pruebas de robustez multilingüe: la model card reporta pruebas en inglés y japonés, útiles para detectar corrupción de tokens en idiomas no ingleses.
- Integración en pipelines de investigación con llama.cpp/GGUF: el formato GGUF y la compatibilidad con cuantizaciones Unsloth y AtomicChat facilitan su uso en infraestructuras existentes.

## Benchmarks y rendimiento

Datos reportados en la model card, sobre `unsloth/Qwen4-35B-A3B-GGUF` UD-Q4_K_XL, AMD Radeon RX 9060 XT / ROCm 10.1, MTP --spec 4, KV int8, 128 filas puntuadas:

| Configuración | Prefill (tok/s) | Decode (tok/s) | mean_KL | p99_KL | Top-1 match | PPL |
|---|---:|---:|---:|---:|---:|---:|
| Stock (sin cvec) | 926,9 (frío) | 66,17 | — | — | — | 5,3911 |
| Legado AtomicChat rango 1 (s=1,4, L0–39) | 1643,5 | 64,35 | 0,268803 | 2,2124 | 85,16 % | 5,8253 (+8,05 %) |
| SC117 P3 rango 2 (s=0,8, L8–33) | 1642,3 | 65,47 | 0,127417 | 0,9877 | 89,06 % | 5,4260 (+0,65 %) |
| SC117 P3 rango 2 (s=1,0, por defecto) | 1641,3 | 63,87 | 0,130669 | 0,9235 | 87,50 % | 5,2884 (−1,90 %) |
| SC117 P3 rango 2 (s=1,2, L8–33) | 1635,2 | 63,00 | 0,177516 | 1,3265 | 84,38 % | 5,8629 (+8,75 %) |

En 12 prompts (2 normales, 6 de rechazo en inglés y 4 en japonés), con thinking OFF y `max_new=128`, el modelo stock rechazó 7 de 10; el vector legado produjo corrupción de tokens en japonés y 2 fallos de 10; los datos del vector por defecto aparecen truncados en la información disponible.

## Requisitos de hardware

- El vector en sí ocupa menos de 1 MB; los requisitos reales vienen del modelo base Qwen4-35B-A3B (35B, MoE).
- VRAM estimada: no disponible en la información proporcionada para el modelo base; en cuantización Q4_K_XL se ha ejecutado en una GPU AMD Radeon RX 9060 XT (16 GB) según la model card.
- GPU recomendadas: la verificación se realizó en AMD Radeon RX 9060 XT con ROCm 10.1; no se documentan pruebas en A100, H100 o RTX 4090.
- Cabe en GPU de consumo en cuantización Q4_K_XL según la evidencia reportada.
- Despliegue: motor XeStrata (`xestrata-engine`) con `--cvec-mode block-project`; el formato GGUF sugiere compatibilidad con el ecosistema llama.cpp, aunque no se confirma en la información disponible.
- Rendimiento medido: 63,87 tok/s de decodificación y 1641,3 tok/s de prefill con el vector por defecto en el hardware indicado.

## Comparativa con modelos similares

| Artefacto | Tipo | Capas | Rango | Tamaño | Licencia | PPL (relativa al stock) |
|---|---|---|---:|---:|---|---|
| SC117 P3 rango 2 (este repo, por defecto) | Control vector GGUF | L8–L33 | 2 | 857 KB | Apache-2.0 | 5,2884 (−1,90 %) |
| AtomicChat rango 1 (este repo, legado) | Control vector GGUF | L0–39 | 1 | 8,4 KB | Apache-2.0 | 5,8253 (+8,05 %) |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | Checkpoint abliterated completo | — | — | 69 MB (LoRA F16 de referencia) | Apache-2.0 | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Elimina deliberadamente el comportamiento de rechazo: puede generar contenido dañino o no alineado; no debe desplegarse en producción sin salvaguardas externas.
- El vector legado de rango 1 provoca corrupción de tokens en japonés y bucles de repetición según la model card.
- A escala 1,2 la perplejidad sube un 8,75 %, degradando la calidad del modelo.
- Solo se ha verificado en el motor XeStrata; el soporte en otros motores GGUF no está confirmado.
- La información sobre idiomas, contexto y parámetros del modelo base no está disponible en la ficha.
- Riesgo de doble aplicación sobre checkpoints ya abliterated; el motor lo bloquea por defecto, pero puede forzarse con `XESTRATA_CVEC_ALLOW_DOUBLE=1`.
- Licencia Apache-2.0 permite uso comercial del artefacto, pero el uso responsable del modelo base modificado es responsabilidad del desplegador.
- La model card aparece truncada en la información disponible, por lo que parte de los resultados del vector por defecto no pueden verificarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MistVVK/Qwen4-35B-A3B-Refusal-Removal
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint abliterated de referencia: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Herramienta de extracción: https://github.com/MistVVK/llm-weight-tools
