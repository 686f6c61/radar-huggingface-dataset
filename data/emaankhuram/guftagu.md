# emaankhuram/guftagu

## Resumen

Guftagu (V2) es un adaptador LoRA de tipo PEFT para el modelo base Qwen/Qwen2.5-0.5B, desarrollado por emaankhuram como proyecto de semestre en NUST (diciembre de 2026). Su objetivo es habilitar conversación bilingüe urdú-inglés en un modelo de tan solo 0,5 mil millones de parámetros, compensando la escasa cobertura del urdú en modelos compactos mediante un entrenamiento en dos fases.

El adaptador se entrena primero con preentrenamiento continuado (CPT) sobre 12,0 millones de tokens (80 % urdú, 20 % inglés de Wikipedia como replay) y después con ajuste supervisado (SFT) sobre 4.800 ejemplos con formato ChatML. La relevancia inmediata del proyecto es que demuestra que un LoRA de rango 8 y apenas 4,4 millones de parámetros entrenables, entrenado en una única GPU Tesla T4, puede reducir la perplejidad en urdú un 43 % respecto a la primera iteración.

La arquitectura subyacente es la del transformer decoder-only Qwen2.5-0.5B, que hereda todos sus hiperparámetros. La ficha corresponde a un adaptador publicado con licencia Apache 2.0, con 27 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only denso Qwen2.5-0.5B |
| Parametros totales | ~4,4M parámetros entrenables en el adaptador (rango 8, alpha 16); modelo base Qwen2.5-0.5B (500M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen2.5-0.5B; no se documenta en la ficha) |
| Tipos de cuantizacion | No disponible (adapter en safetensors; la cuantizacion depende del base Qwen2.5-0.5B) |
| Idiomas soportados | Urdú (ur) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere descargar el base Qwen/Qwen2.5-0.5B |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 8 con alpha 16 sobre las siete proyecciones de atención y feed-forward del transformer decoder-only Qwen2.5-0.5B. Se entrenó en dos fases consecutivas sobre una sola GPU Tesla T4: primero CPT con 12,0 M de tokens (80 % urdú de noticias limpias, CC-100 y Wikipedia urdú; 20 % inglés de Wikipedia como replay) durante 5.860 actualizaciones, y después SFT con 4.800 ejemplos ChatML (Urdu Instruct, UltraChat, traducción, resúmenes y 400 turnos de seguimiento en urdú) durante 2.400 actualizaciones. Cada respuesta termina con el token nativo `<|endoftext|>` del modelo base, y se retuvo el checkpoint con menor pérdida de validación. El número total de actualizaciones de CPT es 5.860 y el de SFT es 2.400.

La elección del replay de inglés (20 %) busca mitigar el olvido catastrófico, aunque la ficha reporta que la perplejidad en inglés sube un 7 % (11,15 → 11,92) mientras la perplejidad en urdú baja un 43 % (13,97 → 7,91). No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto bilingüe urdú-inglés con formato ChatML (`<|im_start|>`/`<|im_end|>`).
- Respuestas conversacionales multi-turno limitadas: se entrenó con 400 turnos de seguimiento en urdú.
- Tareas de control evaluadas en los 60 prompts retenidos: control de calidad (QA), resumen y traducción en ambas direcciones.
- Traducción EN → UR y UR → EN, aunque con calidad desigual (ver Benchmarks).
- Resumen de documentos en urdú e inglés.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Prototipado de chatbots bilingües en urdú-inglés sobre hardware muy limitado: el adaptador añade solo ~4,4M parámetros al base de 500M, por lo que puede ejecutarse en GPU consumer o incluso CPU con el base en cuantización.
- Investigación en preentrenamiento continuado con LoRA: el proyecto documenta el pipeline completo (CPT + SFT) y datos de entrenamiento en el repositorio GitHub, útil como referencia metodológica para idiomas de bajos recursos.
- Evaluación de técnicas de mitigación de olvido catastrófico mediante replay de inglés: la comparativa de perplejidades urdú/inglés sirve como experimento controlado.
- Generación de resúmenes en urdú: el modelo obtiene chrF UR summary de 62,0, el mejor de la comparativa publicada.
- Traducción UR → EN de textos breves: con chrF 21,4, es la tarea donde el adaptador más destaca frente al base y a Instruct, adecuada para borradores que un humano revisa.
- Demostración educativa con Gradio: el repositorio incluye `app.py` con presets de tarea, streaming, comparación con el modelo base y filtro de scripts no urdú/no latinos.
- Filtro previo en pipelines de contenido en urdú: puede usarse para detectar y enrutar texto en urdú hacia modelos de mayor tamaño en una arquitectura de enrutamiento.

## Benchmarks y rendimiento

Evaluación sobre 60 prompts bilingües retenidos (QA, resumen y traducción; 10 por idioma y tarea). El juez es Qwen2.5-3B-Instruct (escala 1–5), que según el autor resultó poco fiable en traducción; por eso se reportan también chrF contra respuestas de referencia y perplejidad en los splits de test.

| Modelo | Judge (1–5) | chrF UR→EN | chrF EN→UR | chrF EN summary | chrF UR summary | PPL urdú | PPL inglés |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B (base) | 1,98 | 6,3 | 5,0 | 27,2 | 51,2 | 14,43 | 11,21 |
| Qwen2.5-0.5B-Instruct | 3,13 | 17,8 | 7,7 | 55,4 | 32,1 | 15,68 | 11,78 |
| Primer adaptador (sft80) | 2,70 | 9,4 | 1,0 | 32,7 | 43,8 | 13,97 | 11,15 |
| sft80 + EOS nativo (eos80) | 2,95 | 14,0 | 7,8 | 55,5 | 61,8 | – | – |
| Este adaptador (V2) | 2,87 | 21,4 | 15,1 | 61,3 | 62,0 | 7,91 | 11,92 |

Lectura de los datos: V2 lidera en chrF de traducción (UR→EN 21,4; EN→UR 15,1), en resumen (61,3 EN; 62,0 UR) y en perplejidad urdú (7,91). En el juez gana Qwen2.5-0.5B-Instruct (3,13 frente a 2,87), y en perplejidad inglesa el mejor es el primer adaptador (11,15 frente a 11,92). No hay benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade ~4,4M parámetros; con el base Qwen2.5-0.5B en FP16 el conjunto ocupa aproximadamente 1 GB, y en cuantización 4-bit del base cabría en menos de 0,5 GB.
- GPU recomendadas: el propio proyecto se entrenó en una Tesla T4; para inferencia basta una GPU con ≥2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en cualquier GPU con ≥2 GB de VRAM sin cuantizar el base en FP16, y también en CPU con llama.cpp/Ollama aplicando el adaptador LoRA.
- Opciones de despliegue: `transformers` + `peft` (código de uso incluido en la ficha), demo Gradio (`app.py`) del repositorio, y conversión del base a GGUF con adaptador LoRA para llama.cpp/Ollama. No se documenta vLLM ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Rendimiento clave |
|---|---|---|---|---|---|
| Guftagu V2 (este) | 500M + 4,4M LoRA | No disponible | Apache 2.0 | ur, en | chrF UR→EN 21,4; PPL urdú 7,91 |
| Qwen2.5-0.5B (base) | 500M | No disponible | Apache 2.0 | multilingüe (incluye en, no ur) | chrF UR→EN 6,3; PPL urdú 14,43 |
| Qwen2.5-0.5B-Instruct | 500M | No disponible | Apache 2.0 | multilingüe (incluye en, no ur) | Judge 3,13; chrF UR→EN 17,8 |
| Primer adaptador del proyecto (sft80) | 500M + 4,4M LoRA | No disponible | Apache 2.0 | ur, en | chrF UR→EN 9,4; PPL urdú 13,97 |

No se conocen modelos públicos comparables de urdú-inglés en el rango de 0,5B con datos de benchmarks disponibles.

## Limitaciones y advertencias

- El autor advierte explícitamente: "Do not rely on its answers". El adaptador produce urdú fluido con frecuencia, pero falla en hechos, números y significado.
- La traducción a urdú es débil (chrF EN→UR 15,1, muy por debajo de UR→EN 21,4) y a veces cambia el sujeto de la oración (ejemplo de la ficha: "میری بہن کل لاہور جائے گی" → "I will go to Lahore tomorrow").
- El juez automático (Qwen2.5-3B-Instruct) se mostró poco fiable: puntuó 5/5 frases fluidas sin relación con la fuente y 4/5 copias del inglés de entrada.
- Olvido catastrófico parcial: la perplejidad en inglés sube un 7 % (11,15 → 11,92) tras el CPT.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado y sobre los datos de entrenamiento recae en el usuario.
- Proyecto académico de semestre con 27 descargas y 0 likes: sin garantías de mantenimiento ni de soporte.
- Longitud de contexto no documentada; no se ha validado en tareas de razonamiento, código, matemáticas ni tool calling.
- Solo cubre urdú e inglés; el autor recomienda no confiar en el modelo en producción sin revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/emaankhuram/guftagu
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio (código, datos, informe y demo Gradio `app.py`): https://github.com/emaankhuram/guftagu
- Paper: no disponible
- Blog: no disponible
