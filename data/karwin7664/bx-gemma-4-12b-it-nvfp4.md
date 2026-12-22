# karwin7664/BX-Gemma-4-12B-it-NVFP4

## Resumen

BX-Gemma-4-12B-it-NVFP4 es una conversión cuantizada en formato GGUF nativo NVFP4 del modelo google/gemma-4-12B-it, publicada por el usuario karwin7664 bajo la librería blackwellxceed-dense (bxd). El repositorio no contiene un modelo nuevo, sino pesos cuantizados a FP4 E2M1 con micro-escalas FP8 E4M3, pensados para ejecutarse en GPUs Blackwell (sm_120a) con el runtime bxd, que integra decodificación especulativa mediante un drafter DFlash de 5 capas y bloque 16.

El paquete incluye dos artefactos: los pesos principales (6,25 GiB) y el drafter especulativo (390 MiB), ambos en NVFP4. Con 11.907.350.649 parámetros en el modelo base, el objetivo es reducir la huella de memoria lo suficiente para que un modelo denso de 12B quepa íntegramente en GPUs de consumo con 12-16 GB de VRAM, manteniendo generación verificada en inglés y coreano.

Es relevante porque combina tres técnicas poco habituales en un mismo paquete: cuantización NVFP4 nativa, decodificación especulativa con drafter acoplado y verificación de integridad con checksums SHA-256 sobre hardware físico. La licencia Gemma impone restricciones de uso que conviene revisar antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base google/gemma-4-12B-it); runtime blackwellxceed-dense |
| Parametros totales | 11.907.350.649 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de arranque de la model card) |
| Tipos de cuantizacion | NVFP4 nativo: FP4 E2M1 con micro-escalas FP8 E4M3 |
| Idiomas soportados | Ingles y coreano verificados en la model card; el resto no disponible |
| Licencia | gemma |
| Formato de pesos | GGUF (gemma4_12b_it_nvfp4.gguf, 6,25 GiB; gemma4_12b_it_dflash_nvfp4.gguf, 390 MiB) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-12B-it, un transformer denso de 12B parámetros en su variante instruction-tuned. Esta ficha no dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base; esos datos corresponden a la documentación oficial de Google y no aparecen en la información proporcionada.

La aportación de este repositorio es la cuantización NVFP4 nativa para Blackwell (sm_120a), que representa los pesos en FP4 E2M1 con micro-escalas compartidas en FP8 E4M3. Sobre esa base se acopla un drafter DFlash de 5 capas y bloque 16, también en NVFP4, para decodificación especulativa: el drafter propone tokens y el modelo principal los verifica en paralelo. La model card declara una tasa de aceptación esperada E[tau] de 8,50 en código y 10,20 en salidas estructuradas, medida en una V100, y una verificación sin pérdidas de la decodificación especulativa en GPU física. Todos los artefactos incluyen checksums en SHA256SUMS.txt.

## Capacidades

- Generación de texto en inglés y coreano, con verificación end-to-end declarada por el autor en ambos idiomas.
- Razonamiento y generación de código, con E[tau] reportado específicamente para prompts de código.
- Generación de salidas estructuradas, con la tasa de aceptación especulativa más alta del paquete (E[tau]=10,20).
- Decodificación especulativa integrada mediante drafter DFlash acoplado, sin necesidad de configurar un modelo borrador externo.
- Compatibilidad con endpoints (tag endpoints_compatible del Hub).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento extendido del modelo base.

## Casos de uso

- Inferencia local en GPU de consumo: con 6,25 GiB de pesos más 390 MiB de drafter, el modelo cabe completo en una RTX 5060 Ti de 16 GB o una RTX 5070 de 12 GB, lo que permite ejecutar un denso de 12B sin descarga a memoria del sistema.
- Generación de código asistida en estación de trabajo: el drafter DFlash está calibrado con E[tau]=8,50 en prompts de código, de modo que la decodificación especulativa reduce el número de pasos de verificación en completados de código largos.
- Salidas estructuradas (JSON, formularios, extracción): es el caso con mayor tasa de aceptación especulativa (E[tau]=10,20), adecuado para pipelines que generan registros estructurados de forma repetitiva.
- Servicio HTTP local con bxd: el comando `bxd serve --model gemma4_12b_it_nvfp4.gguf --drafter gemma4_12b_it_dflash_nvfp4.gguf --ctx 32768 --port 8080` expone el modelo en el puerto 8080 con 32K de contexto para integrarlo en herramientas internas.
- Asistentes en coreano e inglés: la model card declara verificación de coherencia en ambos idiomas, lo que lo hace apto para aplicaciones bilingües en esos dos idiomas concretos.
- Evaluación de cuantización NVFP4 en Blackwell: el paquete sirve como referencia reproducible para medir el impacto de FP4 E2M1 con micro-escalas FP8 frente a otras precisiones en sm_120a, con checksums para validar la integridad de los artefactos.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks en silicio real, pero sus celdas están mal formadas: la fila de configuración mezcla la descripción del prompt suite con la etiqueta de GPU y no publica valores numéricos de throughput. Los únicos datos numéricos verificables son las tasas de aceptación especulativa.

| Metrica | Valor | Notas |
|---|---|---|
| E[tau] en código | 8,50 | Verificado en V100 según la model card |
| E[tau] en salidas estructuradas | 10,20 | Verificado en V100 según la model card |
| Throughput (tok/s) | No disponible | La tabla de la model card no contiene cifras de tok/s |
| MMLU, HumanEval, GSM8K | No disponible | No publicados en la información proporcionada |

## Requisitos de hardware

- VRAM estimada: 6,25 GiB para los pesos principales en NVFP4 más 390 MiB para el drafter DFlash; en total, aproximadamente 6,65 GiB de pesos, a los que hay que sumar la caché KV para el contexto configurado (el ejemplo usa 32.768 tokens).
- GPU recomendadas por el autor: RTX 5060 Ti 16 GB, RTX 5070 12 GB, RTX 5080 y RTX 5090, todas con carga completa en VRAM más el drafter.
- Compatibilidad: los pesos NVFP4 están orientados a Blackwell (sm_120a); la model card menciona verificación en V100 para las métricas de aceptación, pero no detalla si la inferencia NVFP4 es funcional en arquitecturas anteriores.
- Despliegue: el runtime previsto es bxd (BlackwellXceed-Dense); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la model card no publica cifras de tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Gemma-4-12B-it-NVFP4 | 11,9B (denso) | 32.768 (ejemplo de la model card) | NVFP4 nativo + drafter DFlash | gemma | Hugging Face, 425 descargas |
| google/gemma-4-12B-it | 11,9B (denso) | No disponible | Pesos originales | gemma | Hugging Face (modelo base oficial) |
| z-lab/gemma4-12B-it-DFlash | No disponible | No disponible | NVFP4 (drafter, 5L B=16) | No disponible | Hugging Face (drafter referenciado) |

La comparativa se limita a los tres artefactos citados en la model card; no se dispone de datos de rendimiento de las alternativas para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- La licencia gemma impone condiciones de uso comercial que deben revisarse en los términos oficiales de Google antes de desplegar el modelo en producción.
- Los pesos están cuantizados a FP4 E2M1; la model card no publica métricas de degradación de calidad frente a los pesos originales en BF16/FP16.
- La model card solo verifica coherencia en inglés y coreano; el comportamiento en castellano u otros idiomas no está documentado.
- El repositorio tiene 0 likes y 425 descargas, con fecha de creación en diciembre de 2026; es un artefacto de un autor individual sin proceso de revisión comunitario documentado.
- La tabla de benchmarks de la model card está mal formada y no contiene cifras de throughput, por lo que no se puede validar el rendimiento real en las GPUs recomendadas.
- El runtime bxd es específico del autor; no hay evidencia en la información disponible de compatibilidad con stacks estándar como llama.cpp o vLLM.
- Riesgo de alucinación y sesgos del modelo base no cuantificados en la información proporcionada.
- El ejemplo de arranque fija 32.768 tokens de contexto; no se documenta si el modelo base soporta ventanas mayores ni cómo escala la caché KV en NVFP4.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-12B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Drafter DFlash: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Runtime BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
