# freqmodn/Cascade-3-30B-A3B-rad-iq4r-v4

## Resumen

Cascade-3-30B-A3B-rad-iq4r-v4 es una conversión cuantizada e independiente del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B (familia Nemotron 3 Nano), publicada por el usuario freqmodn en Hugging Face. Se distribuye como contenedor nativo `.rad` para el runtime Radiance, con el tronco del transformer en BF16 y solo los pesos de los expertos enrutados del MoE cuantizados en formato rotado IQ4R-V4 con calibración GPTQ. El resultado ocupa unos 18,68 GiB y está pensado para caber en una única GPU de 32 GB, como la AMD Radeon AI PRO R9700.

El modelo base es híbrido Mamba-2 más atención y MoE directo: 52 capas (23 Mamba-2, 23 MoE enrutado, 6 de atención NoPE), tamaño oculto 2.688, 128 expertos enrutados con top-6 y un experto compartido. Su contexto declarado en la configuración es de 1.048.576 tokens, aunque el vocabulario es de 131.072 tokens. Es relevante porque permite ejecutar un modelo de razonamiento y generación de texto de ~30B totales con ~3B activos en hardware de consumo profesional, con velocidades reportadas de 140 tok/s de generación y ~2.500 tok/s de prefill.

La conversión requiere un parche específico de Radiance (commit posterior a la versión 2.11.0) que añade un plugin de arquitectura `nemotronnano`, por lo que no funciona con Radiance estándar sin aplicar dicho parche.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida `NemotronHForCausalLM` (`nemotron_h`): 23 capas Mamba-2, 23 MoE directo, 6 capas de atención NoPE |
| Parametros totales | ~30B (denominación del modelo base) |
| Parametros activos | ~3B (MoE top-6 sobre 128 expertos + 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens en configuración (vocabulario 131.072) |
| Tipos de cuantizacion | IQ4R-V4 (computed-trellis rotado, códigos u4, tcq 16, FWHT-128) sólo en expertos enrutados; tronco, embeddings, cabeza y router en BF16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement 1.1 (`openmdw-1.1`) |
| Formato de pesos | Contenedor nativo Radiance `.rad` (18,68 GiB) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es `NemotronHForCausalLM` con `hybrid_override_pattern` `MEMEM*EMEMEM*EMEMEM*EMEMEM*EMEMEM*EMEMEMEM*EMEMEMEME`, que alterna bloques Mamba-2 (M), bloques MoE directos (E) y 6 bloques de atención sin codificación posicional (NoPE, marcados con `*`). El tamaño oculto es 2.688 y la atención usa 32 cabezas de consulta y 2 de clave/valor de dimensión 128. El componente MoE tiene 128 expertos enrutados con top-6, activación `relu²`, router sigmoide con `e_score_correction_bias` y escala 2,5, además de un experto compartido de 3.712. El vocabulario es de 131.072 tokens.

El modelo base fue post-entrenado a partir de `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16`. Los detalles sobre número de tokens de entrenamiento, composición del dataset y métodos de alineación (RLHF/DPO) no están disponibles en la información proporcionada. La conversión cuantizada mantiene el tronco denso, embeddings, cabeza y router en BF16 y cuantiza únicamente los pesos de los expertos enrutados, con GPTQ ajustado por experto sobre hessianas de calibración y una transformación FWHT-128 con ganancia tcq de 1,12 y damping 0,01.

## Capacidades

- Generación de texto: es un modelo textual puro, sin torre de visión ni tokens de imagen.
- Razonamiento: modelo post-entrenado de la familia Nemotron Nano, orientado a tareas de razonamiento general y código.
- Generación de código: validado anecdóticamente por el autor en una tarea de programación en Rust, con resultados "decentes".
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas no está declarado).
- Capacidades especiales: no dispone de cabeza MTP/next-token ni de drafter externo; no hay modo thinking declarado.

## Casos de uso

- **Asistente de programación local en Rust/C/C++**: el autor lo probó en una subtarea de programación en Rust dentro de la herramienta `pi` con resultados aceptables; su ventana de contexto de ~1M tokens permite pasar repositorios enteros como contexto.
- **Análisis y resumen de código a gran escala**: con un contexto de hasta 1.048.576 tokens puede procesar bases de código o logs completos en una sola pasada, útil para auditoría y documentación automática.
- **Servicio de generación con throughput alto en una sola GPU**: con 140 tok/s de generación y ~2.500 tok/s de prefill en una Radeon AI PRO R9700, es adecuado para prototipos offline y desarrollo local sin depender de la nube.
- **Pipelines de generación de texto en entonces con presupuesto de VRAM**: cuantizado a 18,68 GiB permite desplegar un modelo de ~30B en una única tarjeta de 32 GB, liberando memoria para batching concurrente.
- **Chat y atención al cliente con historial extenso**: el contexto de 1M tokens admite conversaciones multi-turno de larga duración sin truncar el historial, si bien la calidad en idioma distinto al inglés no está verificada.
- **Educación e investigación sobre arquitecturas híbridas Mamba/MoE**: el contenedor junto con el parche `nemotronnano` sirve como material de estudio para implementar y servir arquitecturas MoE directas en runtime C++.
- **Generación de documentación técnica y pruebas unitarias**: el modelo produce texto y código; se puede integrar en herramientas de línea de comandos mediante Radiance con la configuración `radiance-iq4r-v4.yaml` en el puerto 9372.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica reportada es de rendimiento en inferencia: ~140 tok/s de generación y ~2.500 tok/s de prefill en una AMD Radeon AI PRO R9700 de 32 GB, con el contenedor cuantizado.

## Requisitos de hardware

- **VRAM estimada**: 18,68 GiB para el contenedor `.rad` completo, más overhead de runtime; en la práctica está dimensionado para una tarjeta de 32 GB.
- **GPU recomendadas**: AMD Radeon AI PRO R9700 (32 GB), probada por el autor. No hay datos de ejecución en NVIDIA A100/H100 ni RTX 4090.
- **¿Cabe en consumer GPU?**: no hay confirmación para GPUs de consumo de 24 GB como la RTX 4090; el tamaño de 18,68 GiB deja margen escaso una vez sumado KV cache, por lo que no está verificado. En placas de 32 GB como Radeon AI PRO R9700 sí cabe.
- **Opciones de despliegue**: Radiance 2.11.0 con el parche `0001-Adjustments-to-run-nvidia-Nemotron-Labs-Cascade-3-30.patch` (commit `d3a8e748e3e258ff0ec554a8f8effe485990a8f1`) y el plugin `nemotronnano.so`. No hay indicios de soporte en vLLM, llama.cpp, Ollama o TGI; la etiqueta `gptq` del repo no implica compatibilidad con formatos GPTQ estándar por ser un contenedor `.rad`.
- **Latencia y throughput**: ~2.500 tok/s de prefill y ~140 tok/s de decodificación en Radeon AI PRO R9700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cascade-3-30B-A3B-rad-iq4r-v4 | ~30B totales / ~3B activos | 1.048.576 | 140 tok/s gen, ~2.500 tok/s prefill (Radeon R9700) | OpenMDW 1.1 | Hugging Face (0 descargas) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | ~30B / ~3B | 1.048.576 | no disponible | OpenMDW 1.1 | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 | ~30B | no disponible | no disponible | OpenMDW 1.1 | Hugging Face |
| Alternativas de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos de la misma familia conocidos a partir de la información proporcionada; no hay datos oficiales de terceras alternativas.

## Limitaciones y advertencias

- **Sesgos**: no hay documentación sobre sesgos en la información proporcionada; el modelo hereda los del modelo base, que no está estudiado en esta ficha.
- **Riesgo de alucinación**: esperable en modelos de generación de texto; no se han publicado tasas de error.
- **Idiomas**: el modelo no declara idiomas soportados; no hay garantía de calidad en castellano u otros idiomas distintos del inglés.
- **Licencia**: OpenMDW 1.1 (`openmdw-1.1`), que debe revisarse antes de uso comercial; el parche de Radiance se ofrece bajo Apache 2 según el autor.
- **Dependencia de un parche no oficial**: requiere Radiance 2.11.0 parcheado con el commit `d3a8e748e3...`; sin él, Radiance rechaza el checkpoint como geometría `nemotron_h` no soportada. No hay soporte en runtimes estándar como vLLM o llama.cpp.
- **Conversión independiente**: no es una publicación de NVIDIA; la calidad de la cuantización IQ4R-V4 solo se ha validado en una prueba anecdótica en Rust.
- **Cuantización parcial**: solo los expertos enrutados están cuantizados; la mezcla BF16/IQ4R puede presentar diferencias de calidad respecto al BF16 íntegro no medidas.
- **Popularidad nula**: 0 descargas y 0 likes en el momento de la ficha; el soporte comunitario y la continuidad del mantenimiento son inciertos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/freqmodn/Cascade-3-30B-A3B-rad-iq4r-v4)
- [Modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- [Modelo de post-entrenamiento nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16)
- [Licencia OpenMDW 1.1](https://openmdw.ai/license/1-1/)
