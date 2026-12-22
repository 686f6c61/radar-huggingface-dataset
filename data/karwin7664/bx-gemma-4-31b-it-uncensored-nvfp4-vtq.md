# karwin7664/BX-Gemma-4-31B-it-Uncensored-NVFP4-VTQ

## Resumen

BX-Gemma-4-31B-it-Uncensored-NVFP4-VTQ es una cuantizacion nativa en formato GGUF del modelo Gemma 4 31B IT en su variante "uncensored/heretic" (llmfan46/gemma-4-31B-it-uncensored-heretic-v1), publicada por el usuario karwin7664 bajo la libreria BlackwellXceed-Dense (`bxd`). El modelo conserva la arquitectura densa de Gemma 4 con aproximadamente 30.700 millones de parametros, pero redistribuye los pesos en precision FP4 (NVFP4, formato E2M1) y en una variante hibrida NVFP4+VTQ disenada para caber en GPUs consumer de 16 GB.

El objetivo principal es permitir la inferencia completa en VRAM de un modelo de 31B en hardware Blackwell (RTX 5070 Ti, 5080 y 5090), algo inviable con cuantizaciones convencionales de 8 o 4 bits sin perdida adicional. Para ello el repo incluye tambien dos drafters de decodificacion especulativa (DFlash, 5 capas, bloque 16) en NVFP4 y VTQ_T4, que aceleran la generacion sin alterar la distribucion de salida.

Su relevancia actual radica en que combina tres tendencias: cuantizacion nativa FP4 para sm_120a, decodificacion especulativa empaquetada y una variante sin censura del modelo base. El repo ocupa 34 GB e incluye checksums SHA256 para verificar integridad en GPU fisica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4), con drafter especulativo DFlash de 5 capas |
| Parametros totales | 30.697.345.751 (~30,7 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el ejemplo de arranque (`--ctx 32768`); el modelo base puede soportar mas, no confirmado en la informacion disponible |
| Tipos de cuantizacion | NVFP4 nativo (FP4 E2M1); hibrido Win16G NVFP4 + VTQ_T3P5 para LocFFN; DFlash en NVFP4 y VTQ_T4 |
| Idiomas soportados | No disponibles en metadatos; la model card menciona verificacion en ingles y coreano (EN + KO) |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizacion nativa BlackwellXceed-Dense) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 31B IT en su version "uncensored/heretic", es decir, un fine-tuning del Gemma 4 instruct que elimina o reduce los mecanismos de rechazo del modelo original. La arquitectura es un transformer denso estandar de la familia Gemma 4, sin mezcla de expertos. Sobre esa base, karwin7664 aplica una cuantizacion nativa en FP4 (NVFP4) orientada a las unidades tensor de Blackwell (sm_120a), y produce dos variantes: una completa en NVFP4 (16,10 GiB) y otra hibrida Win16G (13,98 GiB) que mantiene NVFP4 en atencion, FFN global y cabeza de salida, y aplica VTQ_T3P5 en las capas FFN locales para reducir huella.

El repo empaqueta ademas un drafter de decodificacion especulativa DFlash de 5 capas con bloque de 16 tokens, disponible en NVFP4 (824 MiB) y VTQ_T4 (756 MiB). La model card reporta que todos los artefactos fueron verificados extremo a extremo en GPU fisica, incluyendo generacion coherente en ingles y coreano y verificacion sin perdida de la decodificacion especulativa, con checksums en `SHA256SUMS.txt`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el fine-tuning heretic.

## Capacidades

- Generacion de texto en ingles y coreano verificado; otros idiomas no confirmados.
- Razonamiento y generacion de codigo como modelo instruct de la familia Gemma 4.
- Decodificacion especulativa integrada mediante el drafter DFlash (5 capas, bloque 16), con verificacion sin perdida.
- Comportamiento "uncensored": menor tasa de rechazos en consultas que el modelo base filtraria.
- Inferencia nativa en FP4 sobre GPUs Blackwell (sm_120a).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de cuantizacion hibrida NVFP4 + VTQ para GPUs de 16 GB.
- No se documenta en la informacion disponible soporte explicito de tool calling, vision, audio ni modo thinking.

## Casos de uso

- Despliegue local en RTX 5090 32 GB: la variante NVFP4 completa (16,10 GiB) cabe en VRAM junto con el drafter DFlash y 64K de KV cache, permitiendo servir un modelo de 31B con contexto largo en una unica GPU consumer.
- Despliegue en RTX 5070 Ti o 5080 de 16 GB: la variante Win16G NVFP4-VTQ (13,98 GiB) cabe completa en VRAM con el drafter DFlash, habilitando inferencia de 31B en GPUs de gama alta consumer bajo Windows/WDDM.
- Generacion de codigo asistida con baja latencia: el drafter DFlash con bloque 16 y E[tau] reportado de 8,79 en codigo reduce el numero de pasos de verificacion, adecuado para autocompletado o agentes de codigo en local.
- Salida estructurada (JSON, esquemas): el drafter reporta E[tau] de 13,42 en tareas estructuradas, lo que lo hace util para pipelines de extraccion y validacion de datos.
- Investigacion sobre cuantizacion FP4 y decodificacion especulativa: el repo sirve como referencia reproducible con checksums para evaluar perdida de calidad de NVFP4 y VTQ en un modelo de 31B.
- Aplicaciones que requieren menor tasa de rechazo: la variante heretic es adecuada para escenarios de investigacion o contenido creativo donde la censura del modelo instruct original resulta limitante, siempre dentro del marco de la licencia Gemma.
- Servicio local de chat multi-turno en ingles y coreano: el contexto de 32K configurado permite conversaciones largas con el drafter activo para mejorar throughput.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks en silicio real (suite `sparkDash` EN y `sparkDash-KO`, best-of-3) pero los valores de throughput aparecen como marcadores descriptivos en lugar de cifras numericas concretas. Los unicos datos numericos verificables son los de aceptacion del drafter:

| Metrica | Valor | Notas |
|---|---|---|
| E[tau] en codigo | 8,79 | Verificado en V100, drafter DFlash |
| E[tau] en tareas estructuradas | 13,42 | Verificado en V100, drafter DFlash |
| Throughput (tok/s) | No disponible como cifra numerica | La tabla original usa etiquetas descriptivas, no valores |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,10 GiB para la variante NVFP4 completa; 13,98 GiB para la variante Win16G NVFP4-VTQ; 824 MiB (NVFP4) o 756 MiB (VTQ_T4) adicionales para el drafter DFlash.
- GPU recomendadas: RTX 5090 32 GB para la variante completa con 64K de KV cache; RTX 5070 Ti 16 GB o RTX 5080 16 GB para la variante Win16G.
- Cabe en GPU consumer: si, en GPUs Blackwell de 16 GB o mas (RTX 5070 Ti, 5080, 5090). No es compatible con arquitecturas anteriores a Blackwell para el camino NVFP4 nativo.
- Opciones de despliegue: servidor `bxd` (BlackwellXceed-Dense); el formato es GGUF, por lo que en principio puede cargarse con runtimes GGUF compatibles, aunque la cuantizacion NVFP4 nativa requiere soporte Blackwell.
- Latencia y throughput estimados: no se proporcionan cifras numericas de tok/s; solo los valores E[tau] del drafter (8,79 en codigo, 13,42 en estructurado).
- Comando de arranque de referencia: `bxd serve --model gemma4_31b_it_uncensored_win16g_nvfp4_vtq.gguf --drafter gemma4_31b_it_dflash_nvfp4.gguf --ctx 32768 --port 8080`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Gemma-4-31B-it-Uncensored-NVFP4-VTQ | ~30,7 B | 32K (configurado) | NVFP4 / NVFP4+VTQ | gemma | Hugging Face, 1.699 descargas |
| llmfan46/gemma-4-31B-it-uncensored-heretic-v1 (base) | ~30,7 B | No disponible | Pesos sin cuantizar | gemma | Hugging Face |
| z-lab/gemma-4-31B-it-DFlash (drafter) | 5 capas | No disponible | NVFP4 / VTQ_T4 | No disponible | Hugging Face |
| Gemma 4 31B IT (oficial) | ~30,7 B | No disponible | Multiples | gemma | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y su drafter, ya que no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored/heretic" reduce los mecanismos de rechazo del modelo original, lo que aumenta el riesgo de generar contenido inapropiado o danoso; no es adecuada para despliegues en produccion orientados al publico general sin filtros adicionales.
- Riesgo de alucinacion propio de un modelo de 31B denso; la cuantizacion FP4 puede amplificarlo ligeramente respecto al modelo en precision completa, aunque la model card no reporta metricas de degradacion.
- La cuantizacion NVFP4 nativa requiere GPUs Blackwell (sm_120a); en hardware anterior el modelo no es utilizable por esta via.
- La licencia Gemma impone restricciones de uso comercial y de redistribucion que deben revisarse antes de cualquier despliegue.
- El contexto configurado en el ejemplo es de 32.768 tokens; no se confirma en la informacion disponible si el modelo soporta ventanas mayores.
- Los idiomas verificados son ingles y coreano; el rendimiento en castellano u otros idiomas no esta documentado.
- La model card mezcla ingles y coreano y contiene secciones en coreano no traducidas; parte de la documentacion tecnica puede resultar opaca.
- El repo tiene 0 likes y 1.699 descargas, lo que indica una adopcion limitada y poca validacion comunitaria.
- No se documenta soporte de tool calling, vision ni modo thinking, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-31B-it-Uncensored-NVFP4-VTQ
- Modelo base (uncensored heretic): https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Repositorio BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
