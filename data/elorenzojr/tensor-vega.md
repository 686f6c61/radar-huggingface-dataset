# Elorenzojr/Tensor-Vega

## Resumen

Tensor Vega es un motor de inferencia derivado de llama.cpp, desarrollado por Tensor Games (Elorenzojr), que aplica 14 parches al backend Vulkan de llama.cpp para acelerar la inferencia de modelos LLM y de visión en tarjetas AMD Radeon RX Vega de arquitectura GCN (2017). No es un modelo de pesos, sino un conjunto de shaders y rutinas de planificación de trabajo; la release v2.0 (identificador `vega-v2.0`) se distribuye como código fuente y parches, sin pesos ni binarios.

El problema que aborda es específico: la RX Vega 56 tiene HBM2 rápida y aritmética FP16, pero carece de instrucciones de producto punto entero y de matrices cooperativas, y solo rinde cuando cada unidad de cómputo mantiene dos grupos de trabajo. Tensor Vega reorganiza la atención de prompt y los productos de matrices en torno a esas restricciones y lee la caché K/V de 8 bits directamente sin descomprimirla.

Es relevante porque demuestra que hardware de 2017 puede ejecutar modelos de 2026 con velocidades de lectura de prompt de 791 tok/s y visión a 412 tok/s en una tarjeta de 8 GB, con una base de código pequeña (unos 730 líneas añadidas en 10 ficheros).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Motor de inferencia (parches sobre backend Vulkan de llama.cpp); no es un modelo de red neuronal |
| Parámetros totales | No aplica (los modelos ejecutados dependen de los pesos; medidos: 4B, 2B-MoE-A1.3B, 15B) |
| Parámetros activos | No aplica (en el MoE medido, Qwen3.5-2B-MoE-A1.3B, 1.3B) |
| Longitud de contexto | Hasta 131.072 tokens con 4 slots de chat compartiéndolos (ejemplo medido) |
| Tipos de cuantizacion | Formatos compatibles con llama.cpp/GGUF; medido Q4_K_M y decodificación Q3_K acelerada; caché K/V de 8 bits |
| Idiomas soportados | No disponible (heredados del modelo de pesos cargado) |
| Licencia | MIT |
| Formato de pesos | GGUF (cargador de llama.cpp); la release incluye código fuente en tarball y parches |

## Arquitectura y entrenamiento

Tensor Vega no entrena modleos: es un conjunto de modificaciones al motor llama.cpp/ggml. La base aporta carga de modelos, GGUF, backend Vulkan, servidor, soporte MTP y visión; los 14 parches de Tensor Games (10 ficheros, ~730 líneas nuevas) añaden: un shader de atención de prompt (`flash_attn_mm.comp`) con disposición de producto de matrices para cabezas de 64, 128 y 256; lectura directa de la caché K/V de 8 bits en ese shader sin copia FP16; K-splits para llenar la tarjeta en lotes pequeños; atención más rápida al escribir en chats largos; un codificador de visión más rápido mediante consultas empaquetadas; pesos de enrutamiento MoE plegados al producto de matrices; tiles de matriz mayores, decodificación Q3_K más rápida y mejor acceso a memoria compartida en GCN; y división de trabajo que trocea un prompt grande cuando llega tras pocos tokens sueltos.

Los parches se aplican sobre llama.cpp b13638, commit `cbe12fcefd4a7380bc3fafce8b91f6309e0f79f4`. Requiere Linux x86-64 (probado sobre base Ubuntu 24.04, kernel 7.0) y el driver Vulkan RADV de Mesa (probado 25.2.8); varias optimizaciones solo se activan con RADV. No necesita ROCm.

## Capacidades

- Inferencia de modelos LLM en GGUF con llama.cpp en Vulkan sobre AMD GCN/Vega.
- Atención de prompt acelerada con shader de matriz y lectura directa de caché K/V de 8 bits.
- Decodificación MTP (multi-token prediction) soportada, con 65-68 tok/s en chat nuevo sobre Qwen3.5-4B Q4_K_M.
- Codificador de visión acelerado (imagen 1920x1080, 2.066 tokens: 412 tok/s y 1.999 ms en el codificador).
- Soporte de lotes múltiples: 4 slots de chat compartiendo 131.072 tokens de contexto.
- Enrutamiento de mezcla de expertos (MoE) con pesos plegados al producto de matrices.
- Atención más rápida en chats largos (421 µs por capa a 48.384 tokens de profundidad).
- Aplicable a cualquier modelo con los formatos de peso y tamaños de cabeza cubiertos; medidos: Uni-Merge Qwen3.5-4B, Qwen3.5-2B-MoE-A1.3B y MiniCPM5 15B.
- Sin soporte probado de Windows, ROCm ni GPUs de otras arquitecturas en el alcance del proyecto.

## Casos de uso

- Servir LLM de 4B en una RX Vega 56 8 GB existente: el motor permite ejecutar Qwen3.5-4B Q4_K_M con 4 slots y 131K tokens compartidos, reutilizando tarjetas de 2017 que de otro modo quedarían fuera del parque de inferencia.
- Visión en tiempo real moderada: el codificador de visión a 412 tok/s (1.999 ms por imagen 1080p) permite procesar capturas de pantalla o fotogramas en un pipeline de clasificación de imágenes en una tarjeta de 8 GB.
- Sistemas de chat multi-usuario en un solo nodo: los 4 slots con caché K/V de 8 bits y 131K tokens compartidos sirven para asistencia multi-conversación con contexto largo en entornos de bajo presupuesto.
- Entornos sin ROCm: al usar solo RADV Vulkan, el despliegue evita la pila ROCm, útil en distribuciones Ubuntu con Mesa RADV 25.2.8 y requisitos de instalación mínimos.
- Frigorífico de inferencia para modelos MoE pequeños: Qwen3.5-2B-MoE-A1.3B con pesos de enrutamiento plegados al producto de matrices, adecuado para CPU-off en tarjetas GCN con poca memoria.
- Evaluación y desarrollo de shaders en GCN: los 14 parches con ficheros separados permiten a investigadores en GPGPU estudiar optimizaciones de atención y matrices para arquitecturas sin matrices cooperativas.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre Radeon RX Vega 56 8 GB a 165 W, Uni-Merge Qwen3.5-4B Q4_K_M, 4 slots compartiendo 131.072 tokens, caché K/V de 8 bits, `-ub 128`. "v1.0" es la versión anterior del propio motor (parches 1 a 9), no llama.cpp estándar.

| Medición | v1.0 | v2.0 |
|---|---|---|
| Lectura de prompt de 4.442 tokens | 722 tok/s | 791 tok/s |
| Lectura de imagen 1920x1080 (2.066 tokens) | 302-316 tok/s | 412 tok/s |
| Codificador de visión en esa imagen | 3.592 ms | 1.999 ms |
| Atención por capa al escribir, 48.384 tokens de profundidad | 836 µs | 421 µs |
| Escritura en chat nuevo con MTP | 63-70 tok/s | 65-68 tok/s |

No hay medición de v2.0 frente a llama.cpp estándar en Vega. La única comparación con llama.cpp estándar es en Radeon RX 580 (parches 1 a 4): lectura cruda de prompt de 280 a 350 tok/s.

## Requisitos de hardware

- VRAM: 8 GB probados (RX Vega 56); modelos de 4B Q4_K_M con 4 slots y 131K tokens de contexto compartido.
- GPU probadas: Radeon RX Vega 56 8 GB (Vega 10), desarrollada y usada en esa tarjeta.
- GPU compatibles pero no probadas: RX Vega 64, Frontier Edition, WX 9100, MI25; Vega 20 (Radeon VII, MI50, MI60) y gráficos integrados Vega; RX 580 (parches 1 a 4 medidos, v2.0 completa no).
- No recomendado: RX 5000 o posteriores, Intel y Apple (usar llama.cpp estándar; los parches 2, 3 y 14 tocan código que también ejecutan esas tarjetas y no están probados). Para NVIDIA V100/P100 el autor ofrece Tensor Volta y Tensor Pascal.
- Software: Linux x86-64 (Ubuntu 24.04, kernel 7.0), driver Mesa RADV Vulkan 25.2.8; no requiere ROCm; Windows no probado.
- Despliegue: compilación desde fuente (`build-essential`, `cmake`, `git`, `glslc`, `libvulkan-dev`, `spirv-headers`, `mesa-vulkan-drivers`, `vulkan-tools`); tarball oficial `vega-v2.0-src.tar.gz` o parche único sobre llama.cpp b13638 (`cbe12fcefd4a7380bc3fafce8b91f6309e0f79f4`).
- Latencia y throughput: 791 tok/s de prompt, 412 tok/s de visión, 65-68 tok/s de generación con MTP, 421 µs de atención por capa a 48K tokens.

## Comparativa con modelos similares

| Motor | Base | GPU objetivo | Licencia | Estado |
|---|---|---|---|---|
| Tensor Vega v2.0 | llama.cpp b13638 + 14 parches | AMD Vega/GCN (probado RX Vega 56) | MIT | Código fuente publicado 2026-12-26 |
| llama.cpp estándar (Vulkan) | upstream | Vulkan genérico | MIT | Producción; sin medición directa en Vega contra v2.0 |
| Tensor Volta | derivado de llama.cpp | NVIDIA Tesla V100 | MIT | Proyecto hermano del autor |
| Tensor Pascal | derivado de llama.cpp | NVIDIA P100 | MIT | Proyecto hermano del autor |

No hay más comparativas con otros medios de inferencia (vLLM, TGI) porque estos no cubren el backend Vulkan sobre GCN.

## Limitaciones y advertencias

- Release de código fuente: no incluye pesos ni binarios; el rendimiento depende del modelo GGUF que se cargue (Qwen3.5-4B, Qwen3.5-2B-MoE-A1.3B, MiniCPM5 15B son los medidos).
- Estabilidad de hardware no garantizada: la tarjeta de pruebas se colgó varias veces durante el desarrollo; el motor actual funciona limpio en su registro, pero el autor no probó la causa raíz.
- Solo probado en RX Vega 56 8 GB con Linux x86-64, kernel 7.0 y RADV 25.2.8; otros modelos de Vega, Polaris, Windows, Intel, Apple y RX 5000+ no están probados (los parches 2, 3 y 14 tocan código compartido con esas tarjetas).
- v2.0 no se ha comparado contra llama.cpp estándar en Vega; la única referencia con stock es en RX 580 (280->350 tok/s) y solo para parches 1 a 4.
- Sin afiliación con llama.cpp, AMD, Mesa ni Qwen; los problemas deben reportarse al autor, no a los proyectos upstream.
- Licencia MIT permisiva, aunque el autor no detalla restricciones adicionales; los idiomas y sesgos dependen del modelo de pesos.
- Proyecto recién publicado (0 descargas, 0 likes a fecha de creación); sin comunidad de usuarios ni validación independiente todavía.

## Enlaces

- Hugging Face: https://huggingface.co/Elorenzojr/Tensor-Vega
- Arcade Tensor Games: https://arcade.tensorgames.org
- Fuente completa: https://huggingface.co/Elorenzojr/Tensor-Vega/resolve/main/vega-v2.0-src.tar.gz
- Parche único: https://huggingface.co/Elorenzojr/Tensor-Vega/resolve/main/patches/vega-v2.0.patch
- Parches individuales: https://huggingface.co/Elorenzojr/Tensor-Vega/tree/main/patches
- Fuentes del proyecto: https://huggingface.co/Elorenzojr/Tensor-Vega/tree/main/source
- Checksums: https://huggingface.co/Elorenzojr/Tensor-Vega/resolve/main/SHA256SUMS
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Proyecto hermano TS: https://huggingface.co/Elorenzojr/Tensor-Volta
- Proyecto hermano Pascal: https://huggingface.co/Elorenzojr/Tensor-Pascal
