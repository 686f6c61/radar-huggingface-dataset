# eightman999/j-eucalyptus-v3v4-extra-ckpts

## Resumen

J-Eucalyptus v3v4 Extra Checkpoints es un repositorio publicado por eightman999 que agrupa cinco puntos de control FP16 del modelo base `eightman999/j-eucalyptus-v3v4-150m-ja` (132,5 M de parámetros) y de una variante reducida de 50,3 M, todos ellos sometidos a ajuste fino supervisado (SFT) sobre datos orientados a la escritura creativa en japonés, en concreto novela. El paquete complementa los puntos de control C7NV1C2 y C7NV1C3 ya publicados y añade los entrenamientos NV1C4, NV1C4e3 (tres épocas) y NV1C5, junto con un tokenizador de 49.152 entradas y un script de inferencia `chat.py`.

La publicación se enmarca en el ecosistema "j-llm", una familia de modelos pequeños entrenados de forma independiente para generación de texto japonés. Aunque el tamaño es reducido, el interés actual reside en que permite estudiar el efecto de distintos esquemas de SFT (número de épocas, mezcla de datos, tamaño del encoder/decoder) sobre la calidad narrativa y en que estos pesos se distribuyen en abierto bajo CC BY-SA 4.0.

El repositorio tiene visibilidad muy baja (0 descargas, 0 likes en el momento de la consulta) y una licencia con cláusula share-alike que condiciona su reutilización comercial. No se han publicado parámetros de contexto, datos de entrenamiento exhaustivos ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia j-llm; no detallada en la model card) |
| Parametros totales | 132,5 M (checkpoints C7NV1C4, C7NV1C4e3, C7NV1C5) / 50,3 M (checkpoints S8d6NV1C4, S8d6NV1C5) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se publican pesos en FP16) |
| Idiomas soportados | Japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `torch` FP16 (`.pt`), formato propio de entrenamiento; `tokenizer.json` (49.152 tokens, `jtok-eucalyptus-v3`) |

## Arquitectura y entrenamiento

Se trata de modelos transformer autoregresivos de tipo decoder-only, derivados del checkpoint base `eightman999/j-eucalyptus-v3v4-150m-ja` (identificados internamente como cpt7 150m) y de una variante "small" cpt8_d6 de 50,3 M. El entrenamiento combina una fase de preentrenamiento (cpt) con fases posteriores de ajuste fino supervisado etiquetadas NV1C4, NV1C4e3 y NV1C5. Para NV1C4 se especifica 1 época con adición de "planificación de escritura T5"; NV1C4e3 repite tres épocas; NV1C5 corresponde a una mezcla posterior no descrita en detalle.

No hay información pública en la model card sobre el número de tokens consumidos en preentrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas como atención lineal, decodificación especulativa o mezcla de expertos. El autor indica que el conjunto de datos incluye material para adultos y que un checkpoint de SFT de conversación (`C7CH12_fp16.pt`) no se ha publicado por decisión expresa.

## Capacidades

- Generación de texto en japonés orientada a prosa narrativa y novela.
- Escritura creativa con instrucciones breves: el script de ejemplo pide una escena de primavera de aproximadamente 600 caracteres con el parámetro `--target 600`.
- Continuación/planificación de trama con el esquema "planificación de escritura T5" incorporado en los checkpoints NV1C4.
- Ajuste fino conversacional: no se distribuye el checkpoint de chat, por lo que la capacidad de diálogo multirrunda en los pesos publicados es limitada.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Capacidades multilingües: únicamente japonés (tag `ja`).
- Capacidades especiales: las etiquetas de la model card indican contenido no apto para todos los públicos (`not-for-all-audiences`).

## Casos de uso

- Generación de escenas narrativas breves: dados los 132,5 M de parámetros y el ajuste sobre novelas, es adecuado para producir párrafos o escenas de 300-800 caracteres japoneses controlados por prompt, especialmente en prototipado local.
- Asistente de borradores para escritores: el modelo puede continuar o reescribir fragmentos de novela en japonés, usando la "planificación de escritura T5" de los checkpoints NV1C4 para mantener coherencia de trama en un capítulo.
- Experimentación académica con SFT en japonés: los cinco checkpoints permiten comparar el efecto de 1 vs 3 épocas (NV1C4 vs NV1C4e3) y de la mezcla NV1C5 sobre la perplejidad o evaluaciones humanas, sin coste de GPU elevado.
- Sistemas de generación en el borde: la variante de 50,3 M puede ejecutarse en CPU o GPU de consumo para aplicaciones embebidas de generación de texto japonés con requisitos de latencia moderados.
- Dataset augmentation para japonés: usar el modelo para generar variantes de frases narrativas y ampliar corpus de entrenamiento, filtrando manualmente los contenidos.
- Demostraciones educativas de fine-tuning y despliegue local: el repositorio incluye `chat.py` y `tokenizer.json`, lo que facilita montar un laboratorio de inferencia reproducible con `torch` 2.x y `tokenizers==0.22.2`.
- Exploración de contenido creativo para adultos: la model card advierte de que el modelo se entrenó con datos para adultos, por lo que su uso en ese dominio es posible pero requiere revisión previa de la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 132,5 M de parámetros en FP16 requieren aproximadamente 265 MB de pesos; con activaciones y caché de clave/valor, una inferencia típica cabe en menos de 1 GB de VRAM. La variante de 50,3 M consume alrededor de 100 MB en FP16.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requieren tarjetas de centro de datos como A100 u H100. Una RTX 4090, RTX 3090, RTX 3060 o T4 ejecuta el modelo con holgura.
- GPU de consumo: sí, cabe en cualquier GPU con al menos 1 GB de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: el autor suministra `chat.py` para inferencia directa con PyTorch (`pip install torch "tokenizers==0.22.2" safetensors numpy`). Los pesos `.pt` no están en formato GGUF ni safetensors, por lo que para usar vLLM, llama.cpp, Ollama o TGI habría que convertirlos previamente a safetensors/GGUF. TGI y vLLM admiten safetensors, pero no está documentada la conversión en el repositorio.
- Latencia y throughput: no disponibles. Dado el tamaño (<150 M de parámetros) y el formato FP16, la generación en una GPU de consumo debería ser de decenas de tokens por segundo, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| J-Eucalyptus v3v4 extra ckpts | 50,3 M / 132,5 M | No disponible | Sin benchmarks | CC BY-SA 4.0 | Hugging Face (repo eightman999) |
| J-Eucalyptus v3v4 150m-ja (base) | ~150 M | No disponible | Sin benchmarks | No disponible | Hugging Face |
| Modelos pequeños japoneses tipo "japanese GPT-2 small" (p. ej. variantes entrenadas por la comunidad) | 100-150 M | 512-1024 | Sin benchmarks comparables | Varía | Hugging Face |

La información disponible no permite comparar con alternativas comerciales consolidadas (GPT-4o, Claude, Gemini) porque este modelo está pensado para experimentación educativa, no para producción.

## Limitaciones y advertencias

- Riesgo de alucinación: modelos de 50-150 M de parámetros con entrenamiento limitado producen con facilidad incoherencias, repeticiones y contenido inventado; no son fiables para generación factual.
- Contenido sensible: la model card indica explícitamente que el modelo se entrenó con datos para adultos (`not-for-all-aduences` en la etiqueta original, escrita como `not-for-all-audiences`) y recomienda revisar las salidas antes de su publicación o uso.
- Sesgos: no hay información sobre sesgos de género, culturales o de otro tipo; al entrenarse predominantemente en japonés y datos narrativos puede amplificar tópicos y estereotipos de las novelas japonesas.
- Limitaciones de idioma: solo japonés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Longitud de contexto: no se especifica, por lo que el uso más allá de unos cientos de tokens puede degradarse sin aviso.
- Licencia: CC BY-SA 4.0 obliga a mantener la misma licencia en obras derivadas y a atribuir al autor; restringe el uso comercial si la aplicación no puede publicar el modelo o sus derivados bajo CC BY-SA.
- Dependencia de versión: el autor advierte que `tokenizers==0.22.2` es obligatorio; con la 0.23 se ignora `encode_special_tokens`.
- Formato de pesos propietario (`.pt` en FP16), sin safetensors ni GGUF; requiere conversión antes de usar servidores de inferencia estándar.
- Checkpoint de chat no publicado: no hay un modelo afinado para conversación abierto en este repo, lo que limita su uso en aplicaciones de diálogo.
- Visibilidad muy baja: 0 descargas y 0 likes en el momento de la consulta; la comunidad de mantenimiento es mínima y podrían no haber correcciones posteriores.
- Sin garantías de producción: no hay evaluación de seguridad ni de calidad; se recomienda usar como base de investigación, no directamente en servicios expuestos al usuario final.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eightman999/j-eucalyptus-v3v4-extra-ckpts
- Modelo base: https://huggingface.co/eightman999/j-eucalyptus-v3v4-150m-ja
- Informe general del proyecto: https://eightman999.com/jtok-v5-report-20261226/models.html
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
