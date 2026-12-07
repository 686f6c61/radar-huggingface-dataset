# lxe/Qwen4-35B-A3B-AtomicChat-Uncensored-q4x-overlay

## Resumen

Este repositorio no contiene un modelo completo, sino un overlay de runtime en formato GGUF LoRA de 102 MiB que reproduce el efecto de la abliteración del modelo AtomicChat/Qwen4-35B-A3B-Uncensored sobre el modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario lxe como complemento para su motor de inferencia q4x (v0.2.3 o superior), y su función es aplicar en tiempo de ejecución una proyección en el espacio de salida sobre las 122 matrices de escritura residual del transformer, sin necesidad de recargar los pesos del modelo.

La innovación técnica es que todos los vectores `lora_b` de las 122 capas comparten un único vector unitario de dimensión 2048, lo que permite reducir el adaptador a una proyección matemáticamente exacta de la forma y ← y − s·(rᵀy)·r, aplicada dentro de los kernels CUDA fusionados de q4x con un coste de 8 KB de VRAM y conmutación en runtime sin reconstruir el grafo de cómputo. El resultado práctico es un modelo Qwen4 de arquitectura MoE (35B totales, 3B activos según la nomenclatura) con el alignment de seguridad atenuado, controlable mediante un factor de escala por petición.

Es relevante porque demuestra una vía para aplicar modificaciones de comportamiento (en este caso, eliminación de rechazos) sobre modelos cuantizados sin duplicar pesos ni reentrenar, algo útil para experimentación con variantes de estilo o de política de seguridad en pipelines de inferencia. El repositorio tiene 0 descargas y 0 likes, y el tamaño total es de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`); overlay LoRA de proyección sobre 122 matrices de escritura residual |
| Parametros totales | 26.817.024 en safetensors del repo (dato real); el modelo base se denomina 35B-A3B, pero no se dispone de desglose verificado |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | 1.048.576 tokens en el ejemplo de arranque de q4x (valor de configuración del motor, no especificación del modelo) |
| Tipos de cuantizacion | q4x (formato propietario del motor), GGUF para el overlay LoRA; KV cache en `nvfp4` según el ejemplo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (overlay LoRA de 102 MiB); el modelo base se distribuye en formato q4x |

## Arquitectura y entrenamiento

El objeto del repositorio es un adaptador LoRA de abliteración, no un modelo entrenado desde cero. Según la model card, los `lora_b` de las 122 matrices de escritura residual (token_embd, ple_value de la capa 1, 10 capas attn_output, 30 ssm_out, 40 ffn_down_exps de 256 expertos y 40 ffn_down_shexp) comparten el mismo vector unitario r ∈ ℝ²⁰⁴⁸, con `lora_a = −rᵀW` y coseno 1,00000000. Esta estructura permite que q4x verifique la consistencia en carga y sustituya la multiplicación LoRA completa por la proyección y ← y − s·(rᵀy)·r en los kernels CUDA fusionados.

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos y componentes de estado (ssm_out), con 40 capas de expertos y 256 expertos por capa según los nombres de los módulos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La abliteración original proviene de AtomicChat; este repositorio solo la reformatea como overlay de runtime. La escala por defecto es 1,8 y puede ajustarse por petición (por ejemplo, 1,4) o combinarse con otros overlays como `styletune`.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Modificación de comportamiento en runtime: activación o desactivación del efecto de abliteración mediante escala (por defecto 1,8) y combinación con otros overlays.
- Conmutación en caliente sin recarga de pesos ni reconstrucción del grafo, con coste de 8 KB de VRAM.
- Soporte de contexto largo configurable hasta 1.048.576 tokens en q4x.
- Compatibilidad con KV cache en `nvfp4`.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio, thinking mode ni multilingüismo específicas de este overlay.

## Casos de uso

- Investigación sobre alignment y abliteración: permite comparar el comportamiento del modelo con escala 0, 1,4 y 1,8 sin disponer de dos copias de los pesos, útil para estudiar cómo varían las tasas de rechazo.
- Despliegue con variantes de política por cliente: un mismo servidor q4x puede servir el modelo con distintos niveles de atenuación de seguridad según la petición, seleccionando `Qwen4-35B-A3B+uncensored:1.4` o similar.
- Evaluación de robustez de filtros: al poder activar y desactivar el overlay en caliente, se puede medir la eficacia de capas de moderación externas sobre una salida menos alineada.
- Experimentación con estilos: la combinación con `styletune` permite apilar varios overlays de bajo coste sobre el mismo modelo base cuantizado.
- Servicios de generación creativa sin restricciones de tono: para casos donde se requiere un registro más libre (ficción, guiones), con la advertencia de que se elimina parte del filtrado de seguridad.
- Pruebas de inferencia en contextos muy largos: el ejemplo de arranque con 1.048.576 tokens y KV en `nvfp4` sirve para validar el motor q4x en escenarios de memoria ajustada.
- Benchmarking de motores: el overlay es un caso de prueba reproducible para verificar la exactitud numérica de kernels que implementan proyecciones de rango 1 fusionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El overlay ocupa 102 MiB en disco y 8 KB de VRAM en q4x, pero requiere el modelo base Qwen4-35B-A3B en formato q4x ya descargado; sin ese modelo el overlay no es funcional.
- VRAM estimada para el modelo base: no disponible; con 35B totales y cuantización q4, un orden de magnitud razonable es superior a 20 GB, pero no se confirma en la información.
- GPU recomendadas: no disponible; el motor q4x usa kernels CUDA fusionados, por lo que requiere GPU NVIDIA.
- Encaje en GPU de consumo: no confirmado; probablemente no en tarjetas de 8-12 GB con contexto largo, sin datos verificados.
- Despliegue: exclusivamente mediante el motor lxe/q4x (v0.2.3 o superior) con la opción `--writer-overlay`; no se documenta compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: la model card afirma 0 ms de coste en la conmutación del overlay; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| lxe/Qwen4-35B-A3B-AtomicChat-Uncensored-q4x-overlay | Overlay sobre 35B-A3B (26,8M en safetensors del repo) | Configurable hasta 1.048.576 en q4x | GGUF LoRA + q4x | apache-2.0 | Solo funciona con q4x; conmutación en runtime |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B-A3B | no disponible | GGUF | no disponible | Modelo abliterado completo; origen del adaptador |
| Qwen/Qwen4-35B-A3B | 35B-A3B | no disponible | no disponible | no disponible | Modelo base sin abliterar |

No se dispone de datos de rendimiento comparado entre estas variantes.

## Limitaciones y advertencias

- Dependencia total del motor q4x: el overlay no es utilizable con otros runners y requiere el modelo base en formato q4x, que no se distribuye en este repositorio.
- La abliteración elimina o atenúa los rechazos del modelo; esto reduce las salvaguardas de seguridad y aumenta el riesgo de generar contenido dañino, sesgado o no conforme a políticas.
- Riesgo de alucinación heredado del modelo base; no se documentan evaluaciones específicas tras aplicar el overlay.
- No hay información sobre idiomas soportados ni sobre el comportamiento multilingüe tras la proyección.
- La licencia apache-2.0 del overlay no necesariamente cubre los términos del modelo base Qwen4 ni del adaptador de AtomicChat; conviene verificar cada componente antes de uso comercial.
- El repositorio tiene 0 descargas y fue creado y actualizado en el mismo minuto (2026-12-07), sin señales de validación por la comunidad.
- Los parámetros totales reportados en safetensors (26,8M) corresponden al adaptador, no al modelo; no deben interpretarse como el tamaño del modelo base.
- El contexto de 1.048.576 tokens es un valor de configuración del motor, no una garantía de calidad de atención a esa distancia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lxe/Qwen4-35B-A3B-AtomicChat-Uncensored-q4x-overlay
- Modelo base del adaptador: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia q4x: https://github.com/lxe/q4x
