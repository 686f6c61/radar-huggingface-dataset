# a-rk-0n/arkon

## Resumen

Arkon (`a-rk-0n/arkon`) es una cuantización en formato GGUF del modelo base `BlinkDL/rwkv7-g1`, publicada por el usuario `a-rk-0n` como parte de la familia de artefactos `Arkon v1.0.28`. El modelo emplea la arquitectura recurrente RWKV-7 (familia RWKV, alternativa a los transformers con estado lineal), lo que le permite gestionar secuencias de texto mediante un estado recurrente en lugar de un mecanismo de atención cuadrático. Cuenta con 7.200.194.560 parámetros y está orientado a generación de texto conversacional y tareas de razonamiento multi-turno.

La publicación destaca por su enfoque en cuantizaciones de baja precisión (INT3 e INT4, además de primitivas en torno a 1,60 y 2,0 bits por peso) y por su motor de inferencia propio, `arkond`, escrito en Rust y C11 con aritmética de punto fijo Q14.18 sin operaciones en coma flotante. El repositorio ocupa 14,3 GB e incluye pesos en GGUF con soporte para `mmap`, optimizaciones NEON y AVX2 para ARM64 y x86_64 respectivamente.

La relevancia actual radica en que Arkon propone una alternativa ejecutable en hardware modesto (VRAM por debajo de 2 GiB mediante streaming por capas) para un modelo de 7,2B parámetros con licencia Apache 2.0 y cobertura multilingüe de 17 idiomas, acompañada de documentación científica (preprints auto-depositados en Zenodo) sobre cuantización, memoria y especulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente lineal, familia `BlinkDL/rwkv7-g1`) |
| Parametros totales | 7.200.194.560 (aproximadamente 7,2B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT3, INT4, paneles `ARKTPN01` de 1,60 bpw, primitivas RHT+Trellis de 2,0 bpw |
| Idiomas soportados | en, ru, zh, de, fr, es, pt, it, pl, uk, ja, ko, ar, tr, hi, vi, he (17 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Arkon es una cuantización del modelo `BlinkDL/rwkv7-g1`, perteneciente a la séptima generación de la arquitectura RWKV. A diferencia de los transformers estándar, RWKV-7 combina componentes de atención lineal y recurrencia con estado, de modo que el coste de memoria durante la inferencia no crece cuadráticamente con la longitud de la secuencia. El modelo cuenta con aproximadamente 7,2B de parámetros totales en un único conjunto de pesos (no es una arquitectura MoE).

El modelo original `rwkv7-g1` está entrenado en un corpus multilingüe que cubre los 17 idiomas listados. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. Las innovaciones técnicas documentadas por el autor se centran en el motor `arkond` y en las técnicas de cuantización: codificación FWHT, paneles Base-3 `ARKTPN01` de 1,60 bpw, primitivas RHT+Trellis de 2,0 bpw, streaming por capas para ejecución en menos de 2 GiB de VRAM y decodificación especulativa `ROSA` con paridad argmax del 100% en los tests reportados.

## Capacidades

- Generación de texto conversacional en 17 idiomas (inglés, ruso, chino, alemán, francés, español, portugués, italiano, polaco, ucraniano, japonés, coreano, árabe, turco, hindi, vietnamita y hebreo).
- Razonamiento multi-turno dentro de un dialogo con estado recurrente (sin recálculo completo de la atención sobre contextos largos).
- Inferencia eficiente en hardware de consumo y ARM64 gracias a `mmap`, NEON y AVX2.
- Ejecución en punto fijo Q14.18 sin operaciones en coma flotante en x86_64 y ARM64 (motor `arkond`).
- Decodificación especulativa `ROSA` con paridad argmax idéntica a la decodificación greedy (según los tests del autor).
- Integración con endpoints compatibles mediante la etiqueta `endpoints_compatible` del Hub.
- No se documenta soporte nativo de vision, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente conversacional multilingüe en dispositivos: desplegando el GGUF con cuantización INT4 sobre CPU ARM64 o GPU domesticas, el modelo puede gestionar dialogos en 17 idiomas con un footprint de memoria reducido gracias al estado recurrente RWKV-7.
- Inferencia en equipos con poca VRAM: el pipeline de streaming por capas del motor `arkond` permite ejecutar los 7,2B en tornos a 2 GiB de VRAM, habilitando despliegues en GPUs de 4-8 GB.
- Procesamiento de texto en el borde (edge computing): la combinación de `mmap`, NEON y cuantizaciones de baja precisión permite servir el modelo en servidores ARM64 sin GPU dedicada.
- Investigación en cuantización: el modelo sirve como referencia reproducible para comparar esquemas INT3/INT4 frente a las primitivas RHT+Trellis de 2,0 bpw o los paneles `ARKTPN01` de 1,60 bpw.
- Experimentos de memoria y anonimato: los preprints del autor documentan memoria reversible L0–L3 con `crypto-shredding`, util para entornos con requisitos de borrado seguro de historiales conversacionales.
- Herramientas internas de generacion de texto en producción con requisitos de licencia permisiva (Apache 2.0) y despliegue self-hosted.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 2,00 GiB en modo streaming por capas (según el preprint "Arkon-Stream Sub-2GiB"), aproximadamente 3,50 GiB mediante adaptación de un solo pase (Null-Space Woodbury).
- GPU recomendadas: no se especifica un modelo concreto; el objetivo declarado es la ejecución en hardware de consumo y ARM64.
- Cabe en GPU de consumo: si, con cuantización INT4 o primitivas de 1,60–2,0 bpw y el motor de streaming por capas.
- Opciones de despliegue: motor propio `arkond` (Rust + C11), compatible con la etiqueta `endpoints_compatible` del Hub; se desconoce si existe soporte oficial en vLLM, llama.cpp, Ollama o TGI para RWKV-7 GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arkon (`a-rk-0n/arkon`) | RWKV-7 recurrente, GGUF cuantizado | 7,2B | no disponible | Apache 2.0 | Hugging Face |
| `BlinkDL/rwkv7-g1` (modelo base) | RWKV-7 | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Qwen2.5-7B-Instruct | Transformer denso | 7,6B | 32k (estandar del modelo) | Qwen License | Hugging Face, vLLM, llama.cpp |
| Mistral-7B-Instruct v0.3 | Transformer denso | 7,2B | 32k | Apache 2.0 | Hugging Face, vLLM, llama.cpp |

La comparativa con Qwen2.5-7B-Instruct y Mistral-7B-Instruct v0.3 se ofrece como referencia general de la categoría; no se dispone de datos de benchmarks que permitan cuantificar la diferencia de rendimiento frente a Arkon.

## Limitaciones y advertencias

- Modelo cuantizado: la precisión INT3/INT4 puede degradar tareas de razonamiento y matemáticas frente al modelo base `BlinkDL/rwkv7-g1`.
- Riesgo de alucinacion inherente a los modelos generativos de 7,2B parámetros; no se han publicado datos de evaluación que acoten el riesgo.
- No se documenta tool calling, function calling ni modo de razonamiento estructurado, lo que limita su uso en agentes complejos.
- Longitud de contexto no disponible; la ficha no puede confirmar el máximo de tokens soportado en despliegue.
- La mayor parte de la documentación técnica está en ruso; la disponibilidad de documentación en inglés es parcial.
- Las cuantizaciones extremas (1,60 bpw, 2,0 bpw) requieren el motor `arkond` y su cadena de herramientas, lo que introduce dependencia de software no estándar.
- Los preprints citados por el autor son auto-depositados en Zenodo y no han pasado revisión por pares académica.
- La licencia Apache 2.0 permite uso comercial; sin embargo, las dependencias del modelo base `rwkv7-g1` deben verificarse por separado (no disponibles en la información proporcionada).

## Enlaces

- Hugging Face: https://huggingface.co/a-rk-0n/arkon
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Web del proyecto: https://a-rk-on.github.io
- Mirror: https://a-rk-0n.github.io
- OMRI tab: https://a-rk-on.github.io/#omri
- Preprints:
  - https://doi.org/10.5281/zenodo.25245857
  - https://doi.org/10.5281/zenodo.25558191
  - https://doi.org/10.5281/zenodo.25320884
  - https://doi.org/10.5281/zenodo.25330409
  - https://doi.org/10.5281/zenodo.25321036
  - https://doi.org/10.5281/zenodo.25321394
  - https://doi.org/10.5281/zenodo.25367892
  - https://doi.org/10.5281/zenodo.25373011
  - https://doi.org/10.5281/zenodo.25380821
  - https://doi.org/10.5281/zenodo.25392895
  - https://doi.org/10.5281/zenodo.25401816
- Referencias arXiv citadas en tags:
  - https://arxiv.org/abs/2503.14456
  - https://arxiv.org/abs/2411.05239
  - https://arxiv.org/abs/2507.04453
