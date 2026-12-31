# kingjones777/Ling-3.0-flash-Research-Q6-AGENT-GGUF

## Resumen

Ling-3.0-flash-Research-Q6-AGENT-GGUF es una cuantización GGUF de precisión mixta del checkpoint `inclusionAI/Ling-3.0-flash`, publicada por el usuario `kingjones777`. No es un modelo nuevo ni un ajuste fino: los pesos, el comportamiento y el alineamiento son idénticos a los del modelo base; lo que cambia es la receta de cuantización, orientada a servir como referencia de máxima fidelidad dentro de la familia de builds del autor.

El repositorio emplea el formato `ftype 114` (`Q6_0_ROCMFPX_AGENT`): cuerpo de expertos y capas recurrentes en 6 bits ROCmFPX, y cabezas (`output.weight`, `token_embd.weight`) junto con la salida de atención en 8 bits ROCmFPX. El resultado son 7,38 bits por peso de media y un tamaño de 117,6 GB. La arquitectura declarada en los metadatos del GGUF es `bailingmoe3` (MoE), con 938 tensores, 43 bloques, una cabeza MTP (`nextn_predict_layers = 1` en `blk.42`) y una longitud de contexto de 262.144 tokens.

Su relevancia es acotada pero clara: sirve como techo de fidelidad para comparar cuantizaciones más agresivas (4 y 6 bits) del mismo modelo, y como build orientado a tool calling y salida estructurada gracias a mantener las cabezas en 8 bits. Requiere un build de llama.cpp con soporte ROCmFPX, por lo que no carga en llama.cpp estándar, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailingmoe3` (MoE, 43 bloques, con cabeza MTP en `blk.42`) |
| Parametros totales | 127.486.405.600 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Mixta: ROCmFPX 8-bit (8,25 bpw) y ROCmFPX 6-bit (6,5 bpw), routers y capas recurrentes en FP32; 7,38 bits por peso de media |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`general.file_type` 114, `Q6_0_ROCMFPX_AGENT`; 938 tensores) |

## Arquitectura y entrenamiento

El modelo base es `inclusionAI/Ling-3.0-flash`, una arquitectura MoE identificada en los metadatos como `bailingmoe3`. El GGUF contiene 938 tensores distribuidos en 43 bloques más una capa de predicción especulativa integrada (`nextn_predict_layers = 1`, cabeza MTP en `blk.42`), lo que permite decodificación especulativa con un borrador interno. El contexto declarado en el archivo es de 262.144 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento. La model card indica explícitamente que este build no está "uncensored" ni "ablated": es el checkpoint alineado sin modificar.

La innovación de esta publicación es exclusivamente de cuantización. La receta "research" del autor mantiene las cabezas (`output.weight`, `token_embd.weight`) y la salida de atención en 8 bits (`Q8_0_ROCMFPX`, tipo de tensor 103), mientras que el cuerpo de expertos, atención, capas recurrentes y expertos compartidos se reparten entre bloques de 8 y 6 bits. Los routers, las capas recurrentes y la cabeza de borrador se conservan en FP32 (0,22 GB). El autor descartó una sobreescritura `--output-tensor-type q6_K` porque habría degradado las cabezas nativas de 8 a 6 bits.

## Capacidades

- Generación de texto conversacional y de razonamiento, con ventana de contexto de hasta 262.144 tokens.
- Tool calling y salida estructurada reforzados por la mayor precisión de las capas de atención-output y de las cabezas.
- Uso como agente multi-paso, etiquetado en los tags del repositorio como `agent`.
- Decodificación especulativa mediante la cabeza MTP integrada (`nextn_predict_layers = 1`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio y otros modos: no disponibles.
- Modo de razonamiento extendido ("thinking"): no disponible en la información proporcionada.

## Casos de uso

- **Referencia de fidelidad para calibrar cuantizaciones**: el autor lo emplea como línea base de máxima calidad para medir si los builds de 4 y 6 bits pierden capacidades reales frente al modelo original; siendo el build de mayor precisión de la familia, cualquier degradación observada en un build ligero se contrasta contra este.
- **Agentes de tool calling en producción con memoria de sobra**: el mantenimiento de las cabezas en 8 bits protege la calidad de la salida estructurada y de las llamadas a herramientas, que es la parte más sensible a la cuantización; adecuado en entornos donde el rendimiento de la función importa más que la velocidad de decodificación (25,8 t/s).
- **Procesamiento de documentos extensos en una sola pasada**: con 262.144 tokens de contexto se pueden analizar repositorios, expedientes o informes largos sin troceado ni recuperación externa, manteniendo la fidelidad del build de referencia.
- **Evaluación comparativa de recetas de cuantización en investigación**: el fichero incluye recuentos verificables (bytes exactos, sha256, histograma de tipos de tensor, BPW por bloque) que permiten reproducir análisis de coste de precisión por componente.
- **Generación de código asistida en flujos agenticos**: los tags `agent` y `research` y la preservación de `attn_output.weight` en 8 bits lo orientan a tareas de edición y llamada a herramientas donde la salida estructura no admite errores de formato.
- **Servidor de inferencia local de alta fidelidad sobre hardware AMD**: la familia está afinada para ROCm/ROCmFPX en gfx1151 (Strix Halo), por lo que encaja en despliegues locales sobre APU AMD con 128 GB de memoria unificada cuando se prioriza calidad sobre latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento medidos en la model card son de velocidad de decodificación en hardware gfx1151 (Strix Halo):

| Build | Tamaño (bytes) | `output.weight` | Decode |
|---|---:|---|---:|
| serving 106 STRIX_LEAN | 68.136.565.408 | Q6_K | 30,7 t/s |
| research 106 | 68.020.249.248 | Q4_0_ROCMFP4_FAST (4-bit) | 32,0 t/s |
| **research 114 (esta ficha)** | **117.608.292.512** | **Q8_0_ROCMFPX (8-bit)** | **25,8 t/s** |

Prompt processing: 78,7 t/s. La diferencia frente al build de servicio es de +73 GB y −4,9 t/s de decodificación.

## Requisitos de hardware

- **VRAM/memoria estimada**: 117,6 GB de archivo GGUF, aproximadamente 112.153,77 MiB según el dry-run del autor, con 7,38 bits por peso.
- **GPU recomendadas**: el build está específicamente orientado a AMD con ROCmFPX, medido en gfx1151 (Strix Halo, APU de 128 GB de memoria unificada). No hay datos de funcionamiento en NVIDIA (A100/H100) ni en RTX 4090, puesto que los tipos de tensor ROCmFPX no forman parte del llama.cpp principal.
- **¿Cabe en GPU consumer?**: no en GPUs consumer convencionales (24 GB máximo en RTX 4090); el autor advierte de que incluso con 128 GB de Strix Halo el margen es estrecho.
- **Opciones de despliegue**: exclusivamente un build de llama.cpp con soporte ROCmFPX. No es compatible con llama.cpp estándar, Ollama ni LM Studio.
- **Latencia y throughput**: decodificación de 25,8 t/s y prompt processing de 78,7 t/s en gfx1151; el autor lo describe como "el más lento de los tres" builds de la familia.

## Comparativa con modelos similares

| Modelo | Relación | Tamaño | Bits/peso | Contexto | Velocidad (gfx1151) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Ling-3.0-flash-Research-Q6-AGENT-GGUF (este) | Cuantización research 114 | 117,6 GB | 7,38 (mixta 6/8-bit ROCmFPX) | 262.144 | 25,8 t/s decode / 78,7 t/s prompt | MIT | Hub, requiere llama.cpp ROCmFPX |
| Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF | Cuantización serving 106 | 68,1 GB | no disponible (4-bit en cabeza y cuerpo) | no disponible en el build | 30,7 t/s decode | MIT | Hub, requiere llama.cpp ROCmFPX |
| Ling-3.0-flash research 106 | Cuantización research 106 | 68,0 GB | no disponible | no disponible en el build | 32,0 t/s decode | MIT | Hub del mismo autor |
| `inclusionAI/Ling-3.0-flash` (BF16) | Modelo base | 255,1 GB (GGUF BF16 de 938 tensores) | 16 (BF16) | 262.144 | no disponible | no disponible en la información proporcionada | Hub |

Comparativas con modelos de otras familias y del mismo tamaño: no disponibles.

## Limitaciones y advertencias

- **No es un modelo diferente ni sin censura**: el propio autor aclara que "research" se refiere a la receta de cuantización, no a una modificación del modelo; los pesos, el comportamiento y el alineamiento son los del checkpoint `inclusionAI/Ling-3.0-flash`.
- **Compatibilidad de despliegue muy restringida**: los tipos de tensor ROCmFPX no están en el llama.cpp principal, por lo que llama.cpp estándar, Ollama y LM Studio no cargan el archivo; es imprescindible un build específico con soporte ROCmFPX.
- **Coste desproporcionado frente al build de servicio**: ocupa 73 GB más y decodifica 4,9 t/s menos que el build STRIX_LEAN recomendado; el autor recomienda el build de servicio salvo que se necesite explícitamente el techo de fidelidad.
- **Requisito de memoria**: 117,6 GB de archivo resultan ajustados incluso en una máquina de 128 GB; conviene verificar el margen disponible antes de descargarlo.
- **Riesgo de confusión de nomenclatura**: el tipo de tensor 103 (`Q8_0_ROCMFPX`, 8 bits) no debe confundirse con el ftype 103 (`FAST`, 4 bits); el autor advierte de esta coincidencia numérica.
- **Sesgos y riesgo de alucinación**: no se han publicado evaluaciones de sesgo ni de tasas de alucinación en la información disponible.
- **Cobertura idiomática**: no disponible; no se puede confirmar el rendimiento fuera del inglés.
- **Licencia**: MIT, sin restricciones conocidas para uso comercial derivadas del propio build; las condiciones del modelo base no se detallan en la información disponible.
- **Caveat de producción**: al ser una build marcada como referencia de fidelidad y no de servicio, la latencia y el consumo de memoria son peores que los de las alternativas del mismo autor; en producción con restricciones de memoria o de rendimiento no es la elección por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-flash-Research-Q6-AGENT-GGUF
- Build de servicio recomendado: https://huggingface.co/kingjones777/Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: inclusionAI/Ling-3.0-flash (commit `42766a814ab117e75e2e61465d5e131b72d931a3`)
- El resultado de la búsqueda web proporcionado (un artículo sobre oráculos de blockchain) no está relacionado con este modelo y no se incluye.
