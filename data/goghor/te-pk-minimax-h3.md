# Goghor/TE-PK-Minimax-H3

## Resumen

TE-PK-Minimax-H3 es un repositorio de adaptadores de text encoder (no un modelo generativo completo) publicado por el usuario Goghor bajo licencia Apache 2.0. Su función es permitir que modelos de lenguaje y visión-lenguaje modernos —Qwen 3.5, Qwen 3.8, Gemma 4 e Inkling-2-Mini— actúen como codificador de condicionamiento para el modelo de vídeo-audio MiniMax-H3 dentro de ComfyUI, sin modificar el DiT del modelo base. El proyecto implementa una técnica denominada Plato's Key, basada en regresión Ridge en forma cerrada, combinada con segmentación forzada de tokens Qwen y un LoRA ligero de proyección y text encoder de rango 32, todo empaquetado en un único archivo `.safetensors`.

La propuesta resuelve un problema práctico de ingeniería: sustituir o alinear el espacio latente de texto de un codificador ajeno (por ejemplo Gemma 4) con el que espera MiniMax-H3, manteniendo la calidad de audio hablado y de prompts multi-plano. La versión 0.4.2 añade variantes experimentales con torre de visión y LoRA de visión calibrada sobre 420 prompts y 1.002 imágenes en cinco idiomas (inglés, chino, portugués, español y ruso), con soporte de 1 a 9 imágenes de referencia.

El repositorio ocupa 144,8 GB e incluye múltiples variantes por modelo (estándar `pk_lora`, experimental `pk_lora_vision` y cero-entrenamiento `pk_ridge`). Requiere el nodo personalizado ComfyUI-H3-Text-Encoders en versión 0.4.2 o superior. No es un modelo para inferencia de texto general, sino un componente de acondicionamiento para pipelines de generación de vídeo con audio en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de proyección sobre text encoders transformer (Qwen 3.5/3.8, Gemma 4, Inkling-2-Mini) con regresión Ridge en forma cerrada (Plato's Key), segmentación forzada de tokens y LoRA de proyección + text encoder de rango 32; variante experimental con torre de visión y Vision Tower LoRA de rango 16 |
| Parametros totales | No disponible (el repositorio contiene adaptadores, no pesos completos del modelo base; tamaño del repo: 144,8 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Los adaptadores funcionan sobre el text encoder en `bf16`, `fp8`, `int8` y `nvfp4`; los encoders Qwen 3.5 se distribuyen en `int8` (9,8 GB) y `bf16` (19,3 GB) |
| Idiomas soportados | Calibración de visión en EN, ZH, PT, ES y RU; idiomas del text encoder subyacente no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El componente central es Plato's Key, un método de alineación sin entrenamiento basado en regresión Ridge en forma cerrada que proyecta los embeddings del text encoder donante al espacio esperado por MiniMax-H3. Sobre esa base, la variante `pk_lora` añade segmentación forzada de tokens Qwen y un LoRA entrenado de proyección más text encoder de rango 32, empaquetado en un único `.safetensors`. La variante `pk_ridge` mantiene el enfoque puramente cero-entrenamiento (R² entre 0,985 y 0,992 según el modelo). La variante experimental `pk_lora_vision` incorpora una matriz de proyección calibrada `W_vision` y un Vision Tower LoRA de rango 16 aplicado solo a módulos de visión, calibrado sobre 420 prompts y 1.002 imágenes con 1 a 9 imágenes de referencia y cinco idiomas.

El diseño enruta los tokens visuales y de texto mediante etiquetas (`minimax_token_tags`): los tokens visuales se proyectan con `W_vision` y los de texto con `pk_lora`, sin cambios en el flujo de trabajo de ComfyUI y sin afectar a prompts solo de texto. La versión 0.3.3 incorpora `inject_token0_sink`, que restaura en menos de 0,01 ms el vector de atención sink de Token-0 de Qwen3-VL-32B para evitar el recorte de palabras al inicio del vídeo. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset más allá de la calibración de visión.

## Capacidades

- Acondicionamiento de texto para MiniMax-H3 en modalidades T2VA (texto a vídeo con audio), FL2VA (primer/último fotograma a vídeo con audio) y Ref2VA (referencias a vídeo con audio).
- Sustitución de text encoders entre familias (Qwen 3.5, Qwen 3.8, Gemma 4, Inkling-2-Mini) manteniendo compatibilidad con el DiT de MiniMax-H3.
- Soporte experimental de visión: enrutado de imágenes de referencia y keyframes a través de la torre de visión nativa del modelo donante con proyección calibrada.
- Manejo de prompts multi-plano y multi-imagen (1 a 9 imágenes de referencia en RefPacks).
- Mejora de audio hablado y calidad multi-shot mediante el LoRA de text encoder.
- Compatibilidad con cuantizaciones `bf16`, `fp8`, `int8` y `nvfp4` del encoder subyacente.
- Integración como nodos de ComfyUI (`PlatosKeyPatchCLIP` y `PlatosKeyHFTextEncoderLoader`) con cero cambios en el grafo del DiT.

## Casos de uso

- Generación de vídeo con audio en ComfyUI: el adaptador permite usar Qwen 3.5 9B como codificador de condicionamiento para MiniMax-H3, sustituyendo el encoder nativo sin tocar el DiT y conservando la coherencia de audio hablado.
- Migración de encoder entre familias: un equipo que ya dispone de pesos de Gemma 4 puede reutilizarlos como encoder para MiniMax-H3 mediante la variante `pk_lora` correspondiente, evitando descargar un encoder específico.
- Prompts multi-plano con audio: la segmentación forzada de tokens Qwen y el LoRA de rango 32 están orientados a mantener calidad en prompts con varios planos y diálogo, útil en cortometrajes generados por lotes.
- Referencias visuales multi-imagen: la variante `pk_lora_vision` permite pasar de 1 a 9 imágenes de referencia en RefPacks para condicionar el vídeo generado, con proyección calibrada en cinco idiomas.
- Corrección de recorte de audio inicial: `inject_token0_sink` restaura el vector sink de Token-0 para eliminar palabras cortadas al inicio de vídeos con habla, relevante en producción de clips con diálogo.
- Evaluación comparativa de encoders: las variantes `pk_ridge` (cero-entrenamiento) y `pk_lora` (entrenada) permiten medir en el mismo pipeline la diferencia de calidad (coseno y R²) entre un enfoque lineal puro y uno con LoRA.
- Investigación sobre alineación de espacios latentes: el enfoque Ridge en forma cerrada sirve como referencia reproducible para estudiar la transferencia de encoders entre modelos generativos multimodales.

## Benchmarks y rendimiento

| Variante | Modelo base | Similitud coseno | R² en H3 |
|---|---|---|---|
| `pk_lora_qwen3.5_9b` | Qwen 3.5 9B | 97,9 % | 0,912 |
| `pk_lora_vision_qwen3.5_9b` | Qwen 3.5 9B | 89,5 % (vis) | 0,493 |
| `pk_ridge_qwen3.5_9b` | Qwen 3.5 9B | 93,05 % | 0,9905 |
| `pk_lora_qwen3.5_2b` | Qwen 3.5 2B | 97,1 % | no disponible en el extracto |
| `pk_lora_vision` (Gemma 4 / Inkling-2-Mini) | Gemma 4, Inkling-2-Mini | hasta 86,8 % (vis) | no disponible |

Las cifras proceden de la model card del autor y miden la fidelidad de la proyección respecto al espacio del encoder objetivo, no el rendimiento del modelo en tareas estándar de NLP. No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 144,8 GB; conviene descargar solo la variante necesaria en lugar del repo entero.
- El encoder Qwen 3.5 9B requiere 9,8 GB en `int8` o 19,3 GB en `bf16`; el Qwen 3.5 2B requiere 4,6 GB en `bf16`.
- Con Qwen 3.5 2B en `bf16` (4,6 GB) más los adaptadores, el conjunto cabe en GPUs de consumo con 12-16 GB de VRAM, como RTX 4070 Ti o RTX 4080, siempre que el DiT de MiniMax-H3 se ejecute aparte o en cuantización.
- Con Qwen 3.5 9B en `bf16` (19,3 GB) se recomienda RTX 4090 (24 GB), A100 40 GB o H100; en `int8` (9,8 GB) puede caber en RTX 3090/4090 junto con el resto del pipeline si se gestiona la memoria.
- Despliegue mediante el nodo personalizado ComfyUI-H3-Text-Encoders (`PlatosKeyPatchCLIP` o `PlatosKeyHFTextEncoderLoader`), con ComfyUI como orquestador; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para estos adaptadores.
- Latencia y throughput no disponibles; solo se documenta que `inject_token0_sink` añade menos de 0,01 ms.

## Comparativa con modelos similares

| Componente | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| TE-PK-Minimax-H3 (`pk_lora`) | Adaptador de text encoder con LoRA | Plato's Key + segmentación Qwen + LoRA rango 32 | Apache 2.0 | Hugging Face y nodo ComfyUI |
| TE-PK-Minimax-H3 (`pk_ridge`) | Adaptador cero-entrenamiento | Regresión Ridge en forma cerrada | Apache 2.0 | Hugging Face y nodo ComfyUI |
| TE-PK-Minimax-H3 (`pk_lora_vision`) | Adaptador con visión experimental | LoRA de texto + `W_vision` + Vision Tower LoRA rango 16 | Apache 2.0 | Hugging Face y nodo ComfyUI |
| Encoders nativos de MiniMax-H3 | Text encoder original del modelo | Entrenamiento conjunto con el DiT | Según MiniMax-H3 | No disponible en esta información |

No se dispone de información sobre otros adaptadores de text encoder comparables para MiniMax-H3 en la documentación proporcionada.

## Limitaciones y advertencias

- La variante `pk_lora_vision` es experimental y, según el propio autor, no se ha probado de forma exhaustiva en todas las escenas, semillas y flujos de trabajo; podría alterar la calidad visual o de movimiento respecto a la variante solo texto.
- Las métricas publicadas (coseno, R²) miden la fidelidad de la proyección, no la calidad final del vídeo generado; no deben interpretarse como benchmarks de capacidad del modelo.
- El repositorio no contiene un modelo generativo autónomo: sin MiniMax-H3 y sin ComfyUI no es utilizable.
- Requiere el nodo personalizado en versión 0.4.2 o superior; versiones anteriores no soportan `vis_lora` ni la visión del loader de Hugging Face.
- El tamaño del repo (144,8 GB) y la multiplicidad de variantes pueden provocar descargas innecesarias y confusión si no se selecciona el archivo concreto.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni restricciones adicionales de la licencia Apache 2.0 más allá de las habituales; el uso comercial está permitido por la licencia, pero la responsabilidad sobre los pesos base (Qwen, Gemma, MiniMax-H3) depende de sus respectivas licencias.
- Los idiomas de calibración de visión son EN, ZH, PT, ES y RU; el rendimiento fuera de esos idiomas no está verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Goghor/TE-PK-Minimax-H3
- Nodo personalizado ComfyUI: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders
- Documentación PK_LORA: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders/blob/main/docs/PK_LORA.md
- Documentación CHAR_OVERLAP_V6: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders/blob/main/CHAR_OVERLAP_V6.md
- Notas de ingeniería: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders/blob/main/docs/ENGINEERING_NOTES.md
- Text encoders Qwen 3.5 en Comfy-Org: https://huggingface.co/Comfy-Org/Qwen3.5/tree/main/text_encoders
- Pesos espejo en Alissonerdx/TE-PK-Minimax-H3: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
