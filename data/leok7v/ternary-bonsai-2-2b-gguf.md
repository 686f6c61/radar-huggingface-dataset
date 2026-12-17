# leok7v/Ternary-Bonsai-2-2B-gguf

## Resumen

Ternary Bonsai 2 2B es un modelo multimodal de tipo imagen-texto a texto desarrollado originalmente por Prism ML, reempaquetado por el usuario leok7v como instantánea fija en un único archivo por variante. Se trata de un modelo híbrido basado en la arquitectura Qwen3.5 (`general.architecture = qwen35`), con unos 2B de parámetros en el modelo de lenguaje y una torre de visión Qwen3-VL de 24 bloques cuantizada en Q8_0. Su rasgo distintivo es que los pesos están cuantizados en ternario puro {-1, 0, +1}, lo que reduce el almacenamiento a 1,75 bits por peso en el bloque PTQ1_0 y 2,25 bits por peso en el bloque Q2_0.

La relevancia de este repositorio es logística más que algorítmica: fusiona los pesos de texto, el proyector de visión y la tarjeta de muestreo en un solo archivo `.ggxf`, de modo que el modelo no pueda quedar silenciosamente sin visión o mal muestreado si falta un archivo auxiliar. El formato `.ggxf` es GGUF extendido con tensores y claves de metadatos propios de ChatOKF, y no está pensado para cargarse en lectores GGUF genéricos como llama.cpp principal. La licencia es Apache 2.0 y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 híbrida (`qwen35`): atención completa combinada con bloques de atención lineal Gated DeltaNet, más torre de visión Qwen3-VL de 24 bloques |
| Parametros totales | Aproximadamente 2B en el modelo de lenguaje (más la torre de visión, cuyos parámetros no se detallan) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos ternarios {-1, 0, +1} en bloques PTQ1_0 (1,75 bits/peso) y Q2_0 (2,25 bits/peso); proyector de visión en Q8_0 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ggxf` (GGUF extendido con tensores de proyector y tarjeta de muestreo embebida); también existen los GGUF originales en el repo upstream |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 híbrida: 24 bloques con dimensión oculta 2048, 8 cabezas de consulta y 2 de clave-valor, y una proporción de tres bloques de atención lineal Gated DeltaNet por cada bloque de atención completa. Los pesos del modelo de lenguaje son ternarios puros {-1, 0, +1}. En el bloque PTQ1_0 (id de tipo ggml 143), cada 128 pesos se almacenan en 28 bytes: 24 bytes `qs`, 2 bytes `qh` y una escala FP16 `d`, con la reconstrucción `(trit - 1) * d` y trit en {0, 1, 2}; un byte contiene cinco trits. En el bloque Q2_0, cada 64 pesos se almacenan en 18 bytes con una escala FP16 y códigos de 2 bits, reconstruidos como `(code - 1) * d`.

Un detalle técnico crítico es el pliegue de Hadamard (claves `prism.hadamard.*`, bloque 512, versión 2, cabeza atada): los pesos incorporan una rotación de Hadamard plegada y el runtime debe transformar las activaciones antes de cada capa lineal rotada y después del token gather, tal como hace el fork de llama.cpp de PrismML desde la build b11556. Un lector que ignore esas claves obtiene basura. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación en inglés con pesos ternarios de bajo coste de almacenamiento.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante la torre de visión Qwen3-VL incluida en el mismo archivo.
- Modo de razonamiento con etiquetas think, controlable mediante la tarjeta de muestreo embebida (activado: temperatura 1.0, top_p 0.95, top_k 20, presence_penalty 1.0; desactivado: 0.7, 0.80, 20, 1.5).
- Tokens de parada explícitos en el archivo: `<|im_end|>` (248046) y `<|endoftext|>` (248044).
- No se documenta soporte de tool calling, function calling ni uso agéntico multi-paso en la información disponible.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- Inferencia en dispositivo con memoria muy limitada: el archivo PTQ1_0 ocupa 797 MB y el Q2_0 914 MB, lo que permite cargar el modelo completo (texto y visión) en teléfonos o equipos embebidos donde un modelo de 2B en FP16 no cabría.
- Aplicaciones de descripción de imágenes en local: la torre de visión Q8_0 va embebida en el mismo archivo, de modo que un pipeline de captioning o VQA puede desplegarse con un único artefacto sin gestión separada de `--mmproj`.
- Archivado reproducible de pesos: al ser una instantánea fijada con hashes SHA-256 documentados por tensor y por archivo, sirve para reproducir experimentos aunque el repositorio upstream desaparezca o se mueva.
- Evaluación de cuantización ternaria: los dos bloques (PTQ1_0 y Q2_0) contienen los mismos pesos ternarios en distintos empaquetados, lo que permite comparar fidelidad y rendimiento entre 1,75 y 2,25 bits por peso con el mismo modelo base.
- Despliegue en runtimes tipo ChatOKF: el formato `.ggxf` está diseñado para lectores que extraen el proyector del propio archivo, con alineación de 16 KB pensada para mapeo de memoria en iOS.
- Prototipado de asistentes de chat con control de muestreo fiable: la tarjeta de generación va dentro del archivo, evitando que un despliegue use parámetros de muestreo incorrectos por omisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite explícitamente al repositorio original de Prism ML para benchmarks y whitepaper.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para los pesos en PTQ1_0 (797 MB) y Q2_0 (914 MB), más el estado de activaciones y caché KV, cuyo tamaño exacto no está disponible.
- GPU recomendadas: no se especifican; por tamaño, el modelo es apto para GPU de consumo, iGPU y aceleradores móviles, aunque no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: sí, con amplio margen en cualquier GPU con 2 GB o más de memoria, siempre que el runtime soporte el formato.
- Opciones de despliegue: ChatOKF (runtime de referencia del formato `.ggxf`); el fork de llama.cpp de PrismML, rama `prism`, desde la build b11556, usando el repositorio upstream de dos archivos. llama.cpp principal no carga estos archivos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Ternary Bonsai 2 2B (este repo) | ~2B + torre de visión | No disponible | Ternaria PTQ1_0 / Q2_0, proyector Q8_0 | Apache 2.0 | Formato `.ggxf` de un solo archivo, solo ChatOKF y fork de PrismML |
| Ternary Bonsai 2 2B (upstream, prism-ml) | ~2B + torre de visión | No disponible | Ternaria PTQ1_0 / Q2_0, proyector Q8_0 y BF16 | Apache 2.0 | Dos archivos GGUF, compatible con llama.cpp del fork; fuente autoritativa con benchmarks |
| Modelos Qwen3.5 de ~2B en cuantización estándar | ~2B | No disponible | GGUF Q4/Q8 habituales | Según variante | Referencia de la misma familia arquitectónica, sin pesos ternarios; datos concretos no disponibles |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no es la fuente autoritativa: es un re-host de terceros; para benchmarks y documentación completa hay que acudir a Prism ML.
- llama.cpp principal falla al cargar estos archivos (`wrong number of tensors` por los 298 tensores extra del proyector) y no reconoce el tipo PTQ1_0 ni el id de tipo 1042.
- Un runtime que ignore las claves `prism.hadamard.*` y no aplique la rotación de Hadamard a las activaciones produce resultados incorrectos.
- Solo inglés declarado; no hay información sobre sesgos, tasas de alucinación ni evaluación de seguridad.
- La cuantización ternaria implica una pérdida de precisión frente a pesos en BF16/FP16; no hay datos publicados que cuantifiquen esa pérdida.
- No se documenta soporte de tool calling ni de razonamiento agéntico, lo que limita su uso en pipelines de agentes.
- El formato `.ggxf` es específico de ChatOKF; la portabilidad a otros motores de inferencia no está garantizada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base upstream antes de producción.

## Enlaces

- Repositorio de este re-host: https://huggingface.co/leok7v/Ternary-Bonsai-2-2B-gguf
- Repositorio upstream: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-gguf
- Fork de llama.cpp de PrismML (rama `prism`, bloque `block_ptq1_0` en `ggml/src/ggml-common.h`): no se proporciona URL en la información disponible
- Whitepaper y benchmarks: referenciados en el repositorio upstream, sin URL directa en la información disponible
